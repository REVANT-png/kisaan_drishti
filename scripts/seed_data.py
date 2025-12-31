from app.services.db_service import DatabaseService
from datetime import datetime
import asyncio

async def seed_data():
    print("Connecting to Firestore...")
    try:
        db = DatabaseService()
        
        phone = "+919876543210"
        print(f"Seeding farmer: {phone}")
        
        await db.create_or_update_farmer(phone, {
            "name": "Ramesh Kumar",
            "village": "Palampur",
            "language_preference": "hi",
            "primary_crops": ["Wheat", "Rice"],
            "is_registered": True,
            "updated_at": datetime.now()
        })
        
        print("Seed complete. Verified Firestore connection.")
    except Exception as e:
        print(f"Error seeding data: {e}")
        print("Ensure GOOGLE_APPLICATION_CREDENTIALS points to a valid key.")

if __name__ == "__main__":
    asyncio.run(seed_data())
