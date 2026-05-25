from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    city = Column(String, nullable=False)        # "Bangalore" or "Mumbai"
    locality = Column(String, nullable=False)
    type = Column(String, nullable=False)        # "Rent" or "Buy"
    price = Column(Float, nullable=False)        # Value in Rupees (INR)
    bhk = Column(Integer, nullable=False)
    bathrooms = Column(Integer, nullable=False)
    area = Column(Integer, nullable=False)       # in sq ft
    image_url = Column(String, nullable=True)
    features = Column(String, nullable=True)     # JSON string of amenities e.g. ["Parking", "Gym"]

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)

    favorites = relationship("Favorite", back_populates="user", cascade="all, delete-orphan")

class Favorite(Base):
    __tablename__ = "favorites"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    property_id = Column(Integer, ForeignKey("properties.id", ondelete="CASCADE"), nullable=False)

    user = relationship("User", back_populates="favorites")
    property = relationship("Property")
