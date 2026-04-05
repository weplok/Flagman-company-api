from pydantic import BaseModel, ConfigDict, Field


class EnterpriseBase(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    address: str = Field(min_length=1, max_length=255)
    coordinates: str | None = Field(default=None, max_length=128)
    work_hours_start: str = Field(min_length=1, max_length=32)
    work_hours_end: str = Field(min_length=1, max_length=32)
    category: str = Field(min_length=1, max_length=128)
    contacts: str | None = Field(default=None, max_length=255)
    description: str | None = None


class EnterpriseCreate(EnterpriseBase):
    business_id: int


class EnterpriseUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    address: str | None = Field(default=None, min_length=1, max_length=255)
    coordinates: str | None = Field(default=None, max_length=128)
    work_hours_start: str | None = Field(default=None, min_length=1, max_length=32)
    work_hours_end: str | None = Field(default=None, min_length=1, max_length=32)
    category: str | None = Field(default=None, min_length=1, max_length=128)
    contacts: str | None = Field(default=None, max_length=255)
    description: str | None = None
    business_id: int | None = None


class EnterpriseRead(EnterpriseBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    business_id: int


class EnterpriseWithMenuItemsRead(EnterpriseRead):
    menu_items: list["MenuItemRead"] = Field(default_factory=list)


from app.schemas.menu_item import MenuItemRead  # noqa: E402
EnterpriseWithMenuItemsRead.model_rebuild()
