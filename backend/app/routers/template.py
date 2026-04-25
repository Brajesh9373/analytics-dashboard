"""Router for template CRUD operations."""

from fastapi import APIRouter, HTTPException
from typing import List

from ..models.template import TemplateCreate, TemplateRead, TemplateUpdate
from ..services.template_service import TemplateService

router = APIRouter()
service = TemplateService()

@router.get("/", response_model=List[TemplateRead])
def list_templates():
    return service.list_all()

@router.post("/", response_model=TemplateRead)
def create_template(payload: TemplateCreate):
    try:
        return service.create(payload)
    except FileExistsError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/{template_id}", response_model=TemplateRead)
def update_template(template_id: str, payload: TemplateUpdate):
    try:
        return service.update(template_id, payload)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{template_id}")
def delete_template(template_id: str):
    service.delete(template_id)
    return {"detail": "deleted"}
