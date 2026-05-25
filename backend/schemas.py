from pydantic import BaseModel, EmailStr
from typing import Optional, List

class PropertyBase(BaseModel):
    title: str
    description: Optional[str] = None
    city: str
    locality: str
    type: str # "Rent" or "Buy"
    price: float
    bhk: int
    bathrooms: int
    area: int
    image_url: Optional[str] = None
    features: Optional[str] = None # JSON list serialized as string

class PropertyCreate(PropertyBase):
    pass

class PropertyResponse(PropertyBase):
    id: int
    is_favorited: Optional[bool] = False

    class Config:
        from_attributes = True

class UserCreate(BaseModel):
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: str

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None
