from fastapi import APIRouter

import app.api.platform.salesforce as salesforce_platform

router = APIRouter()

router.include_router(
    salesforce_platform.router,
    prefix="/webhook",
    tags=["webhook"]
)