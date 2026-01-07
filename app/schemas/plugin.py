from pydantic import BaseModel


class PluginCreate(BaseModel):
    name: str
    description: str | None = None
    version: str | None = None
    enabled: bool = True


class PluginOut(BaseModel):
    id: int
    name: str
    description: str | None
    version: str | None
    enabled: bool

    class Config:
        from_attributes = True
