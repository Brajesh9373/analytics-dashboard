"""Service for handling template CRUD operations stored as JSON files."""
import json
from pathlib import Path

from ..config import TEMPLATE_DIR
from ..models.template import TemplateCreate, TemplateRead, TemplateUpdate

class TemplateService:
    def _path(self, template_id: str) -> Path:
        return TEMPLATE_DIR / f"{template_id}.json"

    def list_all(self):
        return [TemplateRead(**json.loads(p.read_text())) for p in TEMPLATE_DIR.glob("*.json")]

    def get(self, template_id: str) -> TemplateRead:
        p = self._path(template_id)
        if not p.exists():
            raise FileNotFoundError(f"Template {template_id} not found")
        return TemplateRead(**json.loads(p.read_text()))

    def create(self, payload: TemplateCreate) -> TemplateRead:
        p = self._path(payload.template_id)
        if p.exists():
            raise FileExistsError("Template ID already exists")
        p.write_text(payload.json(indent=2))
        return TemplateRead(**payload.dict())

    def update(self, template_id: str, payload: TemplateUpdate) -> TemplateRead:
        tmpl = self.get(template_id).dict()
        # merge only provided fields
        for key, value in payload.dict().items():
            if value is not None:
                tmpl[key] = value
        p = self._path(template_id)
        p.write_text(json.dumps(tmpl, indent=2))
        return TemplateRead(**tmpl)

    def delete(self, template_id: str):
        p = self._path(template_id)
        p.unlink(missing_ok=True)
