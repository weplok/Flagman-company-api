from pydantic import BaseModel, ConfigDict, Field


class BusinessBase(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    inn: str = Field(min_length=1, max_length=32)
    ogrn: str = Field(min_length=1, max_length=32)


class BusinessCreate(BusinessBase):
    owner_id: int


class BusinessUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    inn: str | None = Field(default=None, min_length=1, max_length=32)
    ogrn: str | None = Field(default=None, min_length=1, max_length=32)
    owner_id: int | None = None


class BusinessRead(BusinessBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    owner_id: int


class BusinessWithEnterprisesRead(BusinessRead):
    enterprises: list["EnterpriseWithMenuItemsRead"] = Field(default_factory=list)


from app.schemas.enterprise import EnterpriseWithMenuItemsRead  # noqa: E402
BusinessWithEnterprisesRead.model_rebuild()
