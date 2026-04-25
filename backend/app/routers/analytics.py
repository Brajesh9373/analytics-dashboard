"""Analytics endpoints: run queries, download results."""

from fastapi import APIRouter, HTTPException, Body
from ..models.query_result import QueryResult
from ..services.query_service import QueryService
from ..services.ai_service import AIService
from ..services.output_service import OutputService

router = APIRouter()
query_service = QueryService()
ai_service = AIService()
output_service = OutputService()

@router.post("/run", response_model=QueryResult)
def run_query(
    template_id: str = Body(..., embed=True),
    start_date: str = Body(...),
    end_date: str = Body(...),
    ai_prompt: str | None = Body(None),
):
    # 1. Load template
    tmpl = query_service.get_template(template_id)

    # 2. Render dates
    sql = tmpl.sql.replace("{{start_date}}", start_date).replace("{{end_date}}", end_date)

    # 3. Optional AI modification
    if ai_prompt:
        sql = ai_service.modify_sql(sql, ai_prompt)

    # 4. Validate
    try:
        query_service.validate_sql(sql)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    # 5. Execute
    try:
        df = query_service.run(sql, tmpl.input_source.dict())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Execution error: {e}")

    # 6. Store temporary result for download
    result_id = output_service.store_temp(df)

    return QueryResult(
        result_id=result_id,
        rows_preview=df.head(100).to_dict(orient="records"),
        total_rows=df.shape[0],
    )

@router.get("/download/{result_id}/{fmt}")
def download_result(result_id: str, fmt: str):
    if fmt not in ("csv", "excel"):
        raise HTTPException(status_code=400, detail="Invalid format")
    try:
        path = output_service.stream_file(result_id, fmt)
        return path  # FastAPI will treat Path as FileResponse
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Result not found")
