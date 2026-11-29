from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class CompanyCreate(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    ticker: str = Field(min_length=1, max_length=20)
    exchange: str | None = None
    industry: str | None = None
    sector: str | None = None
    description: str | None = None
    website: str | None = None


class CompanyUpdate(BaseModel):
    name: str | None = Field(default=None, max_length=255)
    ticker: str | None = Field(default=None, max_length=20)
    exchange: str | None = None
    industry: str | None = None
    sector: str | None = None
    description: str | None = None
    website: str | None = None


class CompanyResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    ticker: str
    exchange: str | None
    industry: str | None
    sector: str | None
    description: str | None
    website: str | None
    created_at: datetime
    updated_at: datetime