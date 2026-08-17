from pydantic import BaseModel, ConfigDict, Field


class DenominationBase(BaseModel):
    value: int = Field(gt=0)
    available_count: int = Field(default=0, ge=0)


class DenominationCreate(DenominationBase):
    pass


class DenominationUpdate(BaseModel):
    available_count: int = Field(ge=0)


class DenominationResponse(DenominationBase):
    id: int

    model_config = ConfigDict(from_attributes=True)