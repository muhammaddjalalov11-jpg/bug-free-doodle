from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.schemas.plugin import PluginCreate, PluginOut
from app.crud.plugin import create_plugin, list_plugins

router = APIRouter(prefix="/plugins", tags=["plugins"])


@router.get("/", response_model=list[PluginOut])
def get_plugins(db: Session = Depends(get_db)):
    return list_plugins(db)


@router.post("/", response_model=PluginOut)
def add_plugin(payload: PluginCreate, db: Session = Depends(get_db)):
    return create_plugin(
        db=db,
        name=payload.name,
        description=payload.description,
        version=payload.version,
        enabled=payload.enabled,
    )
