from pydantic import BaseModel
from datetime import date
from typing import Optional  





class DocumentCreate(BaseModel):
    name : str
    category: str
    expiry_date: date
class DocumentUpdate(BaseModel):
    name : str
    category : str
    expiry_date: date


class DocumentPatch(BaseModel):
    name :Optional[str] = None
    category : Optional[str] = None
    expiry_date : Optional[date] = None



class DocumentResponse(BaseModel):
    id: int
    name: str
    category: str
    expiry_date: date
    days_remaining: int
    status: str

    

