from fastapi import APIRouter

import app.api.service.salesforce_service as salesforce_service

router = APIRouter()

router.include_router(
    salesforce_service.router,
    prefix="/salesforce",
    tags=["salesforce"]
)