import json
from database import SessionLocal, Base, engine
from models import Property

def seed_database():
    # Recreate tables
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    properties_data = [
        # Bangalore Rent Properties (10 listings)
        {
            "title": "Cozy 1 BHK Apartment in HSR Layout",
            "description": "Perfect for single professionals or couples. Located in a quiet, green lane close to HSR Sector 3 market. Features a modular kitchen, balcony, and bike parking.",
            "city": "Bangalore",
            "locality": "HSR Layout Sector 3",
            "type": "Rent",
            "price": 18000.0,
            "bhk": 1,
            "bathrooms": 1,
            "area": 650,
            "image_url": "cozy_studio",
            "features": json.dumps(["Semi-Furnished", "Bike Parking", "24/7 Water", "Balcony"])
        },
        {
            "title": "Elegant 2 BHK Near Koramangala Social",
            "description": "Modern 2 BHK flat in the heart of Koramangala. Walking distance to popular cafes and corporate offices. Fitted with premium wardrobe units and chimney in kitchen.",
            "city": "Bangalore",
            "locality": "Koramangala 4th Block",
            "type": "Rent",
            "price": 35000.0,
            "bhk": 2,
            "bathrooms": 2,
            "area": 1100,
            "image_url": "suburban_house",
            "features": json.dumps(["Gated Community", "Car Parking", "Security", "Power Backup", "Gym"])
        },
        {
            "title": "Spacious 3 BHK in Indiranagar 100ft Road",
            "description": "Luxury living in one of Bangalore's most upscale residential zones. Large living room, modular kitchen, and modern wardrobes. Top-tier fittings and private terrace access.",
            "city": "Bangalore",
            "locality": "Indiranagar 100ft Road",
            "type": "Rent",
            "price": 65000.0,
            "bhk": 3,
            "bathrooms": 3,
            "area": 1800,
            "image_url": "luxury_apartment",
            "features": json.dumps(["Fully Furnished", "2 Car Parkings", "Power Backup", "Security", "Elevator"])
        },
        {
            "title": "Premium 2 BHK near ITPL Whitefield",
            "description": "Ideal for IT professionals working in ITPL or nearby tech parks. Modern highrise apartment with excellent amenities, close to malls and metro stations.",
            "city": "Bangalore",
            "locality": "Whitefield ITPL Road",
            "type": "Rent",
            "price": 28000.0,
            "bhk": 2,
            "bathrooms": 2,
            "area": 1200,
            "image_url": "apartment_interior",
            "features": json.dumps(["Swimming Pool", "Gym", "Clubhouse", "Security", "Power Backup"])
        },
        {
            "title": "Budget-friendly 3 BHK in Electronic City",
            "description": "Spacious 3 BHK in a calm gated community. Offers modular kitchen, fans, lights, and excellent ventilation. Perfect for families.",
            "city": "Bangalore",
            "locality": "Electronic City Phase 1",
            "type": "Rent",
            "price": 25000.0,
            "bhk": 3,
            "bathrooms": 2,
            "area": 1450,
            "image_url": "suburban_house",
            "features": json.dumps(["Security", "Children Play Area", "Power Backup", "Rainwater Harvesting"])
        },
        {
            "title": "Premium 2 BHK in Jayanagar 4th Block",
            "description": "Spacious residential flat situated in a prime residential locality. Close proximity to metro, Jayanagar shopping complex, and top parks. Modular kitchen with piped gas.",
            "city": "Bangalore",
            "locality": "Jayanagar 4th Block",
            "type": "Rent",
            "price": 26000.0,
            "bhk": 2,
            "bathrooms": 2,
            "area": 1150,
            "image_url": "townhouse",
            "features": json.dumps(["Prime Locality", "Security", "Piped Gas", "Wardrobes"])
        },
        {
            "title": "Cozy 1 BHK in Malleshwaram near Temple",
            "description": "Excellent option for students or young professionals. Walking distance to Malleshwaram 8th cross market and temples. Very peaceful residential surroundings.",
            "city": "Bangalore",
            "locality": "Malleshwaram Temple Street",
            "type": "Rent",
            "price": 15000.0,
            "bhk": 1,
            "bathrooms": 1,
            "area": 550,
            "image_url": "cozy_studio",
            "features": json.dumps(["24/7 Water", "Semi-Furnished", "Calm Area", "Bike Parking"])
        },
        {
            "title": "Luxury 3 BHK in Sadashivanagar",
            "description": "Magnificent high-end flat facing a green canopy. Italian marble floors, central air conditioning, luxury fixtures, and double indoor car parking.",
            "city": "Bangalore",
            "locality": "Sadashivanagar Canopy Road",
            "type": "Rent",
            "price": 90000.0,
            "bhk": 3,
            "bathrooms": 3,
            "area": 2000,
            "image_url": "luxury_apartment",
            "features": json.dumps(["Italian Marble", "AC", "2 Car Parkings", "High Security", "Lift"])
        },
        {
            "title": "Spacious 2 BHK in Koramangala 1st Block",
            "description": "Well maintained flat with modular woodwork, broad balconies, and excellent security. Located in a posh residential pocket of Koramangala.",
            "city": "Bangalore",
            "locality": "Koramangala 1st Block",
            "type": "Rent",
            "price": 38000.0,
            "bhk": 2,
            "bathrooms": 2,
            "area": 1250,
            "image_url": "suburban_house",
            "features": json.dumps(["Modular Kitchen", "Power Backup", "Car Parking", "Balcony"])
        },
        {
            "title": "Charming 1 BHK in Indiranagar Double Road",
            "description": "Fully furnished studio apartment. Walking distance to Metro station, shops, and eateries. Ready to move in immediately.",
            "city": "Bangalore",
            "locality": "Indiranagar Double Road",
            "type": "Rent",
            "price": 22000.0,
            "bhk": 1,
            "bathrooms": 1,
            "area": 600,
            "image_url": "cozy_studio",
            "features": json.dumps(["Fully Furnished", "WiFi Included", "AC", "Power Backup"])
        },
        
        # Bangalore Buy Properties (10 listings)
        {
            "title": "Modern 2 BHK Apartment for Sale in HSR",
            "description": "Ready to move in 2 BHK flat. Modern construction with premium materials. Located in a prime residential locality of HSR Layout.",
            "city": "Bangalore",
            "locality": "HSR Layout Sector 1",
            "type": "Buy",
            "price": 8500000.0,  # 85 Lakhs
            "bhk": 2,
            "bathrooms": 2,
            "area": 1150,
            "image_url": "suburban_house",
            "features": json.dumps(["Underground Parking", "Lift", "Intercom", "24/7 Security"])
        },
        {
            "title": "Premium 3 BHK Flat in Prime Koramangala",
            "description": "Spacious premium flat with high quality marble flooring and false ceiling design. Excellent natural ventilation and Vaastu compliant.",
            "city": "Bangalore",
            "locality": "Koramangala 3rd Block",
            "type": "Buy",
            "price": 16000000.0,  # 1.6 Crore
            "bhk": 3,
            "bathrooms": 3,
            "area": 1750,
            "image_url": "apartment_interior",
            "features": json.dumps(["Vaastu Compliant", "Marble Flooring", "Reserved Parking", "CCTV"])
        },
        {
            "title": "Luxury 4 BHK Villa in Whitefield Gated Society",
            "description": "An exquisite 4 BHK villa with private garden, servant quarters, and state-of-the-art modular kitchen. Fully private yet in a secured premium community.",
            "city": "Bangalore",
            "locality": "Whitefield Prestige Lakeshore",
            "type": "Buy",
            "price": 35000000.0,  # 3.5 Crore
            "bhk": 4,
            "bathrooms": 4,
            "area": 3600,
            "image_url": "modern_villa",
            "features": json.dumps(["Private Garden", "Servant Quarters", "Swimming Pool", "Clubhouse", "Gym"])
        },
        {
            "title": "1 BHK Studio Apartment in Electronic City",
            "description": "Great investment property for regular rental yields. Studio concept apartment with contemporary layout and basic amenities. Close to tech hubs.",
            "city": "Bangalore",
            "locality": "Electronic City Phase 2",
            "type": "Buy",
            "price": 4500000.0,  # 45 Lakhs
            "bhk": 1,
            "bathrooms": 1,
            "area": 600,
            "image_url": "cozy_studio",
            "features": json.dumps(["High Rental Yield", "Lift", "Security", "DG Backup"])
        },
        {
            "title": "Ultra-Luxury 3 BHK in Indiranagar Defense Colony",
            "description": "Highly coveted residential street, quiet green canopy surroundings. Imported Italian marble, central air-conditioning, double car parking.",
            "city": "Bangalore",
            "locality": "Indiranagar Defense Colony",
            "type": "Buy",
            "price": 22000000.0,  # 2.2 Crore
            "bhk": 3,
            "bathrooms": 3,
            "area": 2200,
            "image_url": "penthouse",
            "features": json.dumps(["Italian Marble", "Central AC", "2 Car Parkings", "Posh Locality"])
        },
        {
            "title": "Classic 3 BHK Apartment in Jayanagar",
            "description": "Pristine flat in Jayanagar with wooden work. Large bedrooms, modern bathrooms, and excellent cross-ventilation. Near Metro station.",
            "city": "Bangalore",
            "locality": "Jayanagar Metro Street",
            "type": "Buy",
            "price": 18500000.0,  # 1.85 Crore
            "bhk": 3,
            "bathrooms": 3,
            "area": 1800,
            "image_url": "apartment_interior",
            "features": json.dumps(["Near Metro", "Wooden Work", "Vaastu Compliant", "Lift"])
        },
        {
            "title": "Vastu Compliant 2 BHK in Malleshwaram",
            "description": "Superb 2 BHK in a vintage yet well-maintained block. Features natural lighting, security gates, and central location. Ideal for home buyers.",
            "city": "Bangalore",
            "locality": "Malleshwaram Central",
            "type": "Buy",
            "price": 9500000.0,  # 95 Lakhs
            "bhk": 2,
            "bathrooms": 2,
            "area": 1050,
            "image_url": "townhouse",
            "features": json.dumps(["Vastu Compliant", "Central Location", "Low Maintenance", "Parking"])
        },
        {
            "title": "Superb 4 BHK Penthouse in Sadashivanagar",
            "description": "Double storey duplex penthouse featuring expansive private open deck, personal home theater space, and stunning views of the palace grounds.",
            "city": "Bangalore",
            "locality": "Sadashivanagar Palace Link",
            "type": "Buy",
            "price": 48050000.0,  # 4.8 Crore
            "bhk": 4,
            "bathrooms": 4,
            "area": 4200,
            "image_url": "penthouse",
            "features": json.dumps(["Duplex", "Private Deck", "Home Theater", "Palace Views", "Luxury Lobby"])
        },
        {
            "title": "Premium 3 BHK near HSR Layout Club",
            "description": "Excellently maintained residential flat in JSS road HSR. Includes premium wardrobes, large utility balcony, and covered garage parking.",
            "city": "Bangalore",
            "locality": "HSR Sector 2",
            "type": "Buy",
            "price": 14500000.0,  # 1.45 Crore
            "bhk": 3,
            "bathrooms": 3,
            "area": 1650,
            "image_url": "apartment_interior",
            "features": json.dumps(["Covered Garage", "Piped Gas", "Utility Area", "Clubhouse"])
        },
        {
            "title": "Luxury 4 BHK Townhouse in Whitefield",
            "description": "Modern contemporary townhouse with high-ceilings, modular wardrobes, private backyard deck, and club access. High security zone.",
            "city": "Bangalore",
            "locality": "Whitefield Palm Meadows",
            "type": "Buy",
            "price": 42000000.0,  # 4.2 Crore
            "bhk": 4,
            "bathrooms": 4,
            "area": 3800,
            "image_url": "townhouse",
            "features": json.dumps(["Private Backyard", "Club Access", "High Ceilings", "Secured Zone"])
        },

        # Mumbai Rent Properties (10 listings)
        {
            "title": "Chic 1 BHK in Lokhandwala Andheri West",
            "description": "Centrally located, close to shopping centers, cinema, and dining. Modern interiors, high floor with a beautiful open city view.",
            "city": "Mumbai",
            "locality": "Andheri West Lokhandwala",
            "type": "Rent",
            "price": 40000.0,
            "bhk": 1,
            "bathrooms": 1,
            "area": 550,
            "image_url": "cozy_studio",
            "features": json.dumps(["Semi-Furnished", "Modular Kitchen", "High Floor", "Piped Gas"])
        },
        {
            "title": "Prime 2 BHK on Carter Road Bandra West",
            "description": "Walk to the sea face! Highly desirable, ventilated flat in Carter Road. Has contemporary layout, split ACs in all rooms, and modern closets.",
            "city": "Mumbai",
            "locality": "Bandra West Carter Road",
            "type": "Rent",
            "price": 85000.0,
            "bhk": 2,
            "bathrooms": 2,
            "area": 850,
            "image_url": "sea_view_flat",
            "features": json.dumps(["Sea View Nearby", "AC Installed", "Modular Kitchen", "Society Security"])
        },
        {
            "title": "Super Premium 3 BHK Sea View Flat in Worli",
            "description": "Breathtaking views of the Arabian Sea and Sea Link. Ultra-luxury apartment complex with high-end club membership, private elevator access.",
            "city": "Mumbai",
            "locality": "Worli Sea Face",
            "type": "Rent",
            "price": 250000.0,
            "bhk": 3,
            "bathrooms": 3,
            "area": 1600,
            "image_url": "sea_view_flat",
            "features": json.dumps(["Panoramic Sea View", "High Security", "Infinity Pool", "Concierge Service"])
        },
        {
            "title": "Modern 1 BHK in Hiranandani Powai",
            "description": "High quality apartment in Hiranandani township. Superb walking paths, cafes, and premium community vibe. Ready to occupy.",
            "city": "Mumbai",
            "locality": "Powai Hiranandani",
            "type": "Rent",
            "price": 35000.0,
            "bhk": 1,
            "bathrooms": 1,
            "area": 600,
            "image_url": "suburban_house",
            "features": json.dumps(["Gated Township", "Superb Ambience", "Gas Pipeline", "Fitness Center"])
        },
        {
            "title": "Comfortable 2 BHK Apartment in Chembur",
            "description": "Spacious, well-connected 2 BHK flat near Eastern Freeway. Excellent commute access to BKC and South Mumbai.",
            "city": "Mumbai",
            "locality": "Chembur Fine Colony",
            "type": "Rent",
            "price": 50000.0,
            "bhk": 2,
            "bathrooms": 2,
            "area": 900,
            "image_url": "apartment_interior",
            "features": json.dumps(["CCTV Security", "Lift", "Close to Freeway", "24hr Water"])
        },
        {
            "title": "Historic 1 BHK in Colaba Causeway",
            "description": "Charming vintage-style high-ceiling flat in South Mumbai. Beautiful colonial architecture view, updated bathrooms, and walking distance to Gateway.",
            "city": "Mumbai",
            "locality": "Colaba Causeway Link",
            "type": "Rent",
            "price": 55000.0,
            "bhk": 1,
            "bathrooms": 1,
            "area": 700,
            "image_url": "cozy_studio",
            "features": json.dumps(["Colonial Styling", "High Ceiling", "Gateway Proximity", "AC"])
        },
        {
            "title": "Charming 2 BHK in Juhu Beachfront",
            "description": "Watch beautiful sunset views directly from the balcony. Fully renovated flat in a peaceful gated society on Juhu beach lane.",
            "city": "Mumbai",
            "locality": "Juhu Tara Road",
            "type": "Rent",
            "price": 120000.0,  # 1.2 Lakhs
            "bhk": 2,
            "bathrooms": 2,
            "area": 1000,
            "image_url": "sea_view_flat",
            "features": json.dumps(["Beach Access", "Balcony View", "Fully Renovated", "Modular Kitchen"])
        },
        {
            "title": "Budget-friendly 1 BHK in Thane West",
            "description": "Perfect compact flat for starting out. Safe residential society with community gardens, security, and close to Thane station.",
            "city": "Mumbai",
            "locality": "Thane West Ghodbunder",
            "type": "Rent",
            "price": 22000.0,
            "bhk": 1,
            "bathrooms": 1,
            "area": 580,
            "image_url": "cozy_studio",
            "features": json.dumps(["Gated Society", "Low Rent", "Water Storage", "Security"])
        },
        {
            "title": "Modern 2 BHK in Bandra East near BKC",
            "description": "Save travel time. Posh corporate-friendly flat just 5 mins from Bandra Kurla Complex. Fitted with modern bathrooms and styling.",
            "city": "Mumbai",
            "locality": "Bandra East Link",
            "type": "Rent",
            "price": 65000.0,
            "bhk": 2,
            "bathrooms": 2,
            "area": 880,
            "image_url": "luxury_apartment",
            "features": json.dumps(["BKC Proximity", "Corporate Style", "Elevator", "Gas Pipeline"])
        },
        {
            "title": "Premium 3 BHK in Andheri West Link Road",
            "description": "Broad 3 BHK on high floor with clear suburban views. Gated project with gym, squash courts, and 24/7 power backup.",
            "city": "Mumbai",
            "locality": "Andheri West Link Road",
            "type": "Rent",
            "price": 95000.0,
            "bhk": 3,
            "bathrooms": 3,
            "area": 1400,
            "image_url": "apartment_interior",
            "features": json.dumps(["High Floor", "Gym", "Squash Court", "Power Backup"])
        },

        # Mumbai Buy Properties (10 listings)
        {
            "title": "Premium 1 BHK Flat Hiranandani Gardens Powai",
            "description": "Own a piece of luxury in Hiranandani's classic architecture. Semi-furnished flat with wooden paneling, modular fittings, and classic design.",
            "city": "Mumbai",
            "locality": "Powai Hiranandani Gardens",
            "type": "Buy",
            "price": 12000000.0,  # 1.2 Crore
            "bhk": 1,
            "bathrooms": 1,
            "area": 630,
            "image_url": "suburban_house",
            "features": json.dumps(["Classic Architecture", "Piped Gas", "Security", "Clubhouse Access"])
        },
        {
            "title": "Spacious 2 BHK for Sale in Versova Andheri",
            "description": "Very close to the beach and Versova Metro Station. Peaceful and green neighborhood, well-maintained cooperative society.",
            "city": "Mumbai",
            "locality": "Andheri West Versova",
            "type": "Buy",
            "price": 25000000.0,  # 2.5 Crore
            "bhk": 2,
            "bathrooms": 2,
            "area": 950,
            "image_url": "sea_view_flat",
            "features": json.dumps(["Near Versova Beach", "Metro Access", "Cooperative Society", "Parking"])
        },
        {
            "title": "Luxury 3 BHK Apartment in Bandra Pali Hill",
            "description": "Prestigious address. Quiet neighborhood surrounded by Bollywood stars and corporate icons. Highly secured block, custom Italian design layout.",
            "city": "Mumbai",
            "locality": "Bandra West Pali Hill",
            "type": "Buy",
            "price": 55000000.0,  # 5.5 Crore
            "bhk": 3,
            "bathrooms": 3,
            "area": 1400,
            "image_url": "modern_villa",
            "features": json.dumps(["Pali Hill Address", "Italian Decor", "Double Garages", "Top Security"])
        },
        {
            "title": "Breathtaking 4 BHK Penthouse in Worli Tower",
            "description": "Spectacular 360-degree views of the Arabian Sea. Expansive private deck, private pool, and ultra-high security specifications. Truly a home in the sky.",
            "city": "Mumbai",
            "locality": "Worli Omkar 1973",
            "type": "Buy",
            "price": 180000000.0,  # 18 Crore
            "bhk": 4,
            "bathrooms": 5,
            "area": 4800,
            "image_url": "penthouse",
            "features": json.dumps(["Arabian Sea View", "Private Infinity Pool", "Private Deck", "5-Star Amenities"])
        },
        {
            "title": "Elegant 2 BHK Apartment in Chembur Society",
            "description": "Ready to occupy premium 2 BHK in an excellent residential society. Gated setup with landscape gardens and indoor clubhouse.",
            "city": "Mumbai",
            "locality": "Chembur Sindhi Society",
            "type": "Buy",
            "price": 18000000.0,  # 1.8 Crore
            "bhk": 2,
            "bathrooms": 2,
            "area": 980,
            "image_url": "townhouse",
            "features": json.dumps(["Landscaped Garden", "Clubhouse", "Children's Park", "Intercom"])
        },
        {
            "title": "Heritage 2 BHK Apartment in Colaba",
            "description": "Grand heritage high-ceiling flat in South Mumbai's classic district. Solid stone architecture, teak wood details, completely updated modern plumbing.",
            "city": "Mumbai",
            "locality": "Colaba heritage",
            "type": "Buy",
            "price": 42000000.0,  # 4.2 Crore
            "bhk": 2,
            "bathrooms": 2,
            "area": 1200,
            "image_url": "apartment_interior",
            "features": json.dumps(["Heritage Block", "Teakwood Details", "South Mumbai Locality", "Parking"])
        },
        {
            "title": "Sea Facing 3 BHK Flat in Juhu Scheme",
            "description": "Premium luxury apartment block on Juhu beach road. Enjoy beautiful coastal views from the floor-to-ceiling glass windows. High level celebrity society.",
            "city": "Mumbai",
            "locality": "Juhu Vile Parle Scheme",
            "type": "Buy",
            "price": 85000000.0,  # 8.5 Crore
            "bhk": 3,
            "bathrooms": 3,
            "area": 1700,
            "image_url": "sea_view_flat",
            "features": json.dumps(["Full Sea View", "Celebrity Society", "Gym", "Private Elevator"])
        },
        {
            "title": "Modern 2 BHK Condo in Thane Towers",
            "description": "Fabulous layout flat in a mega township containing internal malls, gardens, school, and sports stadium. Best lifestyle buy.",
            "city": "Mumbai",
            "locality": "Thane West Hiranandani Estate",
            "type": "Buy",
            "price": 11000000.0,  # 1.1 Crore
            "bhk": 2,
            "bathrooms": 2,
            "area": 920,
            "image_url": "townhouse",
            "features": json.dumps(["Mega Township", "High Floor", "Gym", "Power Backup"])
        },
        {
            "title": "Premium 3 BHK in Chembur Gated Block",
            "description": "Posh residential high-rise. Spacious rooms, Vaastu compliant layouts, modular fixtures, double parking garages. Close to Freeway.",
            "city": "Mumbai",
            "locality": "Chembur Colony Link",
            "type": "Buy",
            "price": 24000000.0,  # 2.4 Crore
            "bhk": 3,
            "bathrooms": 3,
            "area": 1450,
            "image_url": "apartment_interior",
            "features": json.dumps(["Freeway Proximity", "Double Garages", "Vaastu Compliant", "Lift"])
        },
        {
            "title": "Luxury 3 BHK Flat in Worli Sea-Link View",
            "description": "Spacious flat with prime views of the Sea Link. World-class clubhouse, spa, sports area, and complete concierge services.",
            "city": "Mumbai",
            "locality": "Worli Sea-Link view",
            "type": "Buy",
            "price": 68000000.0,  # 6.8 Crore
            "bhk": 3,
            "bathrooms": 3,
            "area": 1650,
            "image_url": "sea_view_flat",
            "features": json.dumps(["Sea Link Views", "Clubhouse & Spa", "Concierge Service", "High Security"])
        }
    ]

    for p in properties_data:
        db_property = Property(**p)
        db.add(db_property)

    db.commit()
    db.close()
    print("Database successfully seeded with 40 properties!")

if __name__ == "__main__":
    seed_database()
