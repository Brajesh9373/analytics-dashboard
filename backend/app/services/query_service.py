"""Service for loading templates, validating and executing SQL queries."""
from ..utils.sql_validator import validate_sql
from ..utils.duckdb_helper import run_duckdb
from ..services.template_service import TemplateService

class QueryService:
    def __init__(self):
        self.template_srv = TemplateService()

    def get_template(self, template_id: str):
        return self.template_srv.get(template_id)

    def validate_sql(self, sql: str):
        validate_sql(sql)

    def run(self, sql: str, input_source: dict):
        if input_source.get("type") == "csv":
            # CSV path is relative to repo root; duckdb_helper expects absolute path
            from pathlib import Path
            csv_path = Path(input_source.get("path"))
            if not csv_path.is_absolute():
                # Resolve relative to repo root
                csv_path = Path.cwd() / csv_path
            return run_duckdb(sql, csv_path)
        else:
            raise NotImplementedError("Only CSV input source is implemented in this MVP")
