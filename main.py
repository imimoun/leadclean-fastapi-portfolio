import re

from fastapi import (
    FastAPI,
    HTTPException,
)
from pydantic import (
    BaseModel,
    EmailStr,
    TypeAdapter,
    ValidationError,
    validator,
)
from typing import Optional

app = FastAPI(title="LeadClean API")

class LeadInput(BaseModel):
    full_name: str
    email: str
    company: Optional[str] = ""

class LeadOutput(BaseModel):
    full_name: str
    email: str
    company: str = ""

@app.post(
    "/",
    response_model=LeadOutput,
)
async def process_lead(lead: LeadInput):
    new_mail = ""
    try:
        new_mail = (
            TypeAdapter(EmailStr)
            .validate_python(lead.email)
        )
    except ValidationError:
        pass

    return {
        "full_name": lead.full_name.title(),
        "email": new_mail,
        "company": lead.company,
    }
