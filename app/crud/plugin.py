from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.plugin import Plugin


def create_plugin(
    db: Session,
    name: str,
    description: str | None = None,
    version: str | None = None,
    enabled: bool = True,
) -> Plugin:
    plugin = Plugin(
        name=name,
        description=description,
        version=version,
        enabled=enabled,
    )
    db.add(plugin)
    db.commit()
    db.refresh(plugin)
    return plugin


def list_plugins(db: Session) -> list[Plugin]:
    return list(db.scalars(select(Plugin).order_by(Plugin.id.desc())))
