from pydantic import BaseModel, Field, HttpUrl, field_validator

ALLOWED_HOST = ["books.toscrape.com"]

class UrlsSCHEMAS(BaseModel):
    model_config = {"extra": "forbid"}

    url: HttpUrl = Field(examples=["http://test.com"])

    @field_validator("url")
    @classmethod
    def validate_url(cls, v: HttpUrl) -> HttpUrl:
        if v.host not in ALLOWED_HOST:
            raise ValueError("Url must be one of allowed")
        return v
