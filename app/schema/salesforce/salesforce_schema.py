from pydantic import BaseModel
from datetime import datetime

class SalesforceSchema(BaseModel):
    task_id: str
    o_id: str
    associated_agent_name: str
    account_owner_email: str
    new_status: str
    old_status: str
    completed_at: datetime