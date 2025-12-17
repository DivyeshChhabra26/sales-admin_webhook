from fastapi import Header, HTTPException
from config import settings

def authenticate(auth_secret: str = Header(..., alias="X-Webhook-Secret")):
    if auth_secret != settings.salesforce_auth_secret:
        raise HTTPException(
            status_code=401,
            detail="Not Authorized - Invalid Authentication Token"
        )
    
    return auth_secret