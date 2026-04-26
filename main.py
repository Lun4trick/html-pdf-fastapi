from subprocess import PIPE, CalledProcessError, run

from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel, Field


PDF_CONVERTER_COMMAND: tuple[str, ...] = (
    "wkhtmltopdf",
    "--page-size",
    "A4",
    "--encoding",
    "UTF-8",
    "--quiet",
    "-",
    "-",
)


class HtmlToPdfRequest(BaseModel):
    """Request body for HTML to PDF conversion."""

    html: str = Field(min_length=1)


app: FastAPI = FastAPI(title="HTML to PDF service")


@app.get("/health")
def get_health() -> dict[str, str]:
    """Return service health status."""
    return {"status": "ok"}


@app.post("/pdf")
def create_pdf(request: HtmlToPdfRequest) -> Response:
    """Convert HTML content to an A4 PDF file."""
    try:
        converter_result = run(
            PDF_CONVERTER_COMMAND,
            input=request.html.encode("utf-8"),
            stdout=PIPE,
            stderr=PIPE,
            check=True,
        )
    except FileNotFoundError as err:
        raise HTTPException(status_code=500, detail="PDF converter is not installed") from err
    except CalledProcessError as err:
        error_message: str = err.stderr.decode("utf-8", errors="replace")
        raise HTTPException(status_code=422, detail=error_message or "Invalid HTML input") from err
    return Response(
        content=converter_result.stdout,
        media_type="application/pdf",
        headers={"Content-Disposition": 'attachment; filename="document.pdf"'},
    )
