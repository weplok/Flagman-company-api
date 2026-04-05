from pydantic import BaseModel, ConfigDict, Field


class OwnerBase(BaseModel):
    owner_info: str = Field(min_length=1, max_length=255)
    office_address: str = Field(min_length=1, max_length=255)
    owner_telephone: str = Field(min_length=3, max_length=32)
    owner_email: str = Field(min_length=5, max_length=255)


class OwnerCreate(OwnerBase):
    pass


class OwnerUpdate(BaseModel):
    owner_info: str | None = Field(default=None, min_length=1, max_length=255)
    office_address: str | None = Field(default=None, min_length=1, max_length=255)
    owner_telephone: str | None = Field(default=None, min_length=3, max_length=32)
    owner_email: str | None = Field(default=None, min_length=5, max_length=255)


class OwnerRead(OwnerBase):
    model_config = ConfigDict(from_attributes=True)
    id: int


class OwnerWithBusinessesRead(OwnerRead):
    businesses: list["BusinessWithEnterprisesRead"] = Field(default_factory=list)


from app.schemas.business import BusinessWithEnterprisesRead  # noqa: E402  circular import guard
OwnerWithBusinessesRead.model_rebuild()
