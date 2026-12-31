from pydantic import BaseModel, Field, HttpUrl, field_validator

ALOWED_HOST = ["books.toscrape.com"]

MAX_LEN = 2048


class UrlsSCHEMAS(BaseModel):
    model_config = {"extra": "forbid"}

    url: HttpUrl = Field(examples="http://test.com")

    @field_validator("url")
    @classmethod
    def validate_url(cls, v: HttpUrl) -> str:
        if len(v) > MAX_LEN:
            raise ValueError("Password must be least than 2048 characters")
        if v.host not in ALOWED_HOST:
            raise ValueError("Password must start either http or https")
        return v
