from fastapi import FastAPI, Depends, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
import models, schemas, database, auth

app = FastAPI(title="MagicBricks Clone API", description="API for Bangalore and Mumbai property search with Auth and Favorites")

# Configure CORS so our React frontend can access it
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify the exact domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to the MagicBricks Clone Property Search API!"}

# Register / Signup Endpoint
@app.post("/api/auth/register", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
def register_user(user_data: schemas.UserCreate, db: Session = Depends(database.get_db)):
    # Check if user already exists
    db_user = db.query(models.User).filter(models.User.email == user_data.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email is already registered")
        
    hashed_password = auth.get_password_hash(user_data.password)
    new_user = models.User(email=user_data.email, hashed_password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# Login / Get Token Endpoint
@app.post("/api/auth/login", response_model=schemas.Token)
def login_user(login_data: schemas.UserLogin, db: Session = Depends(database.get_db)):
    # Find user by email
    db_user = db.query(models.User).filter(models.User.email == login_data.email).first()
    if not db_user or not auth.verify_password(login_data.password, db_user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect email or password")
        
    # Generate token
    access_token = auth.create_access_token(data={"sub": db_user.email})
    return {"access_token": access_token, "token_type": "bearer"}

# Search and filter endpoint (handles is_favorited status dynamically)
@app.get("/api/properties", response_model=List[schemas.PropertyResponse])
def get_properties(
    city: Optional[str] = Query(None, description="Filter by city (e.g. Bangalore, Mumbai)"),
    type: Optional[str] = Query(None, description="Filter by type (e.g. Rent, Buy)"),
    min_price: Optional[float] = Query(None, description="Minimum price in INR"),
    max_price: Optional[float] = Query(None, description="Maximum price in INR"),
    bhk: Optional[int] = Query(None, description="Filter by BHK count"),
    query: Optional[str] = Query(None, description="Search keyword in title, description, or locality"),
    db: Session = Depends(database.get_db),
    current_user: Optional[models.User] = Depends(auth.get_current_user_optional)
):
    db_query = db.query(models.Property)

    # City filter
    if city:
        db_query = db_query.filter(models.Property.city.ilike(city))
        
    # Rent/Buy filter
    if type:
        db_query = db_query.filter(models.Property.type.ilike(type))

    # Price range
    if min_price is not None:
        db_query = db_query.filter(models.Property.price >= min_price)
    if max_price is not None:
        db_query = db_query.filter(models.Property.price <= max_price)

    # BHK filter
    if bhk is not None:
        db_query = db_query.filter(models.Property.bhk == bhk)

    # Keyword search
    if query:
        search_filter = (
            models.Property.title.ilike(f"%{query}%") |
            models.Property.description.ilike(f"%{query}%") |
            models.Property.locality.ilike(f"%{query}%")
        )
        db_query = db_query.filter(search_filter)

    properties = db_query.all()

    # Map is_favorited status if user is authenticated
    if current_user:
        fav_ids = {f.property_id for f in current_user.favorites}
        for item in properties:
            item.is_favorited = item.id in fav_ids

    return properties

# Toggle favorite endpoint
@app.post("/api/properties/{property_id}/favorite")
def toggle_favorite(
    property_id: int,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    # Verify property exists
    db_property = db.query(models.Property).filter(models.Property.id == property_id).first()
    if not db_property:
        raise HTTPException(status_code=404, detail="Property not found")

    # Check if already favorited
    fav = db.query(models.Favorite).filter(
        models.Favorite.user_id == current_user.id,
        models.Favorite.property_id == property_id
    ).first()

    if fav:
        # Unfavorite
        db.delete(fav)
        db.commit()
        return {"is_favorited": False, "message": "Property removed from favorites"}
    else:
        # Favorite
        new_fav = models.Favorite(user_id=current_user.id, property_id=property_id)
        db.add(new_fav)
        db.commit()
        return {"is_favorited": True, "message": "Property added to favorites"}

# Get user's favorites
@app.get("/api/favorites", response_model=List[schemas.PropertyResponse])
def get_user_favorites(
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    # Retrieve all properties favorited by the current user
    favorites = db.query(models.Property).join(
        models.Favorite, models.Favorite.property_id == models.Property.id
    ).filter(models.Favorite.user_id == current_user.id).all()

    for item in favorites:
        item.is_favorited = True

    return favorites

# Detail endpoint
@app.get("/api/properties/{property_id}", response_model=schemas.PropertyResponse)
def get_property_detail(
    property_id: int,
    db: Session = Depends(database.get_db),
    current_user: Optional[models.User] = Depends(auth.get_current_user_optional)
):
    db_property = db.query(models.Property).filter(models.Property.id == property_id).first()
    if not db_property:
        raise HTTPException(status_code=404, detail="Property not found")
        
    if current_user:
        fav = db.query(models.Favorite).filter(
            models.Favorite.user_id == current_user.id,
            models.Favorite.property_id == property_id
        ).first()
        db_property.is_favorited = fav is not None

    return db_property
