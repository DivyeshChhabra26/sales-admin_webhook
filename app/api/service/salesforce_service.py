from fastapi import APIRouter

router = APIRouter()

@router.get("/case-status")
def salesforce():
    return {"message": "Case status received"}