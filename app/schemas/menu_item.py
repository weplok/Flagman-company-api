from pydantic import BaseModel, ConfigDict, Field


class MenuItemBase(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    description: str | None = None
    weight_grams: int | None = Field(default=None, ge=0)
    card_image_url: str | None = Field(default=None, max_length=512)


class MenuItemCreate(MenuItemBase):
    enterprise_id: int


class MenuItemUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = None
    weight_grams: int | None = Field(default=None, ge=0)
    card_image_url: str | None = Field(default=None, max_length=512)
    enterprise_id: int | None = None


class MenuItemRead(MenuItemBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    enterprise_id: int
