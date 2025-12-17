from fastapi import APIRouter, Depends

from app.schema.salesforce.salesforce_schema import SalesforceSchema
from auth.auth import authenticate

router = APIRouter()

@router.get("/")
def salesforce():
    return {"message": "Hello! from Salesforce Service"}

@router.post("/case-status")
def case_status(salesforce_schema: SalesforceSchema, authenticated: str = Depends(authenticate)):
    return {"message": "Case status received", "salesforce_schema": salesforce_schema}