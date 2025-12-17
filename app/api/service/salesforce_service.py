from fastapi import APIRouter

from app.schema.salesforce.salesforce_schema import SalesforceSchema

router = APIRouter()

@router.get("/")
def salesforce():
    return {"message": "Hello! from Salesforce Service"}

@router.post("/case-status")
def case_status(salesforce_schema: SalesforceSchema):
    print(salesforce_schema)
    return {"message": "Case status received", "salesforce_schema": salesforce_schema}