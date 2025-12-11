from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Dict, Any


class PostLog(BaseModel):
    id: int
    post_id: int
    user_id: int
    action: str
    changes: Dict[str, Any] | None = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
