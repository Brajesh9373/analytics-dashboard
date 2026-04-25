"""Pydantic models for template handling."""
from pydantic import BaseModel, Field
from typing import Literal, List, Optional

class InputSource(BaseModel):
    type: Literal["csv", "bigquery"]
    path: Optional[str] = None  # used for CSV
    bq_table: Optional[str] = None  # used for BigQuery

class OutputSpec(BaseModel):
    formats: List[Literal["csv", "excel"]]
    excel_template_path: Optional[str] = None

class TemplateBase(BaseModel):
    template_id: str = Field(..., description="unique identifier")
    name: str
    description: Optional[str] = None
    input_source: InputSource
    sql: str
    output: OutputSpec

class TemplateCreate(TemplateBase):
    pass

class TemplateUpdate(BaseModel):
    name: Optional[str]
    description: Optional[str]
    input_source: Optional[InputSource]
    sql: Optional[str]
    output: Optional[OutputSpec]

class TemplateRead(TemplateBase):
    pass
