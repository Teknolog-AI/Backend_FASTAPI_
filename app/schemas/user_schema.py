from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str
    
#Bu şimdilik bizim veri kutumuz.    