from pydantic import BaseModel,EmailStr
from typing import Optional

class Test(BaseModel):
    name: str
    email: EmailStr
    address: str
    phone_number : str
    complete : bool = False
    image: Optional[str] = None
    pdf: Optional[str] = None
    document : Optional[str] = None