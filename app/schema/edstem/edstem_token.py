from datetime import datetime
from pydantic import BaseModel, SecretStr


class EdstemToken(BaseModel):
    access_token: SecretStr
    expires_at: datetime
