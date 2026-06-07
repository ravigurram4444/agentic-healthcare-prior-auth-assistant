from fastapi import APIRouter
from pydantic import BaseModel

from app.workflow import run_prior_auth_workflow


router = APIRouter()


class PriorAuthRequest(BaseModel):
    clinical_note: str
    requested_procedure: str


@router.post("/prior-auth")
def generate_prior_auth(request: PriorAuthRequest):
    result = run_prior_auth_workflow(
        clinical_note=request.clinical_note,
        requested_procedure=request.requested_procedure
    )
    return result