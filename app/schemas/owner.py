from pydantic import BaseModel, ConfigDict, Field


class OwnerBase(BaseModel):
    owner_info: str = Field(min_length=1, max_length=255)
    office_address: str = Field(min_length=1, max_length=255)
    owner_telephone: str = Field(min_length=3, max_length=32)
    owner_email: str = Field(min_length=5, max_length=255)


class OwnerCreate(OwnerBase):
    password: str = Field(min_length=8, max_length=128)


class OwnerUpdate(BaseModel):
    owner_info: str | None = Field(default=None, min_length=1, max_length=255)
    office_address: str | None = Field(default=None, min_length=1, max_length=255)
    owner_telephone: str | None = Field(default=None, min_length=3, max_length=32)
    owner_email: str | None = Field(default=None, min_length=5, max_length=255)


class OwnerLogin(BaseModel):
    owner_email: str = Field(min_length=5, max_length=255)
    password: str = Field(min_length=1, max_length=128)


class OwnerAuthCheckResponse(BaseModel):
    valid: bool


class OwnerRead(OwnerBase):
    model_config = ConfigDict(from_attributes=True)
    id: int


class OwnerWithBusinessesRead(OwnerRead):
    businesses: list["BusinessWithEnterprisesRead"] = Field(default_factory=list)


from app.schemas.business import BusinessWithEnterprisesRead  # noqa: E402
OwnerWithBusinessesRead.model_rebuild()