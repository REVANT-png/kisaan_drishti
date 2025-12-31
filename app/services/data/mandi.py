from typing import Dict

class MandiService:
    @staticmethod
    async def get_price(crop: str, district: str) -> Dict[str, Any]:
        """
        Get latest mandi price for crop in district.
        Source: Agmarknet (simulated)
        """
        # Mock data
        prices = {
            "wheat": {"price": 2125, "trend": "stable"},
            "rice": {"price": 1950, "trend": "up"},
            "cotton": {"price": 6200, "trend": "down"},
            "onion": {"price": 1400, "trend": "volatile"}
        }
        
        normalized_crop = crop.lower()
        data = prices.get(normalized_crop, {"price": "N/A", "trend": "unknown"})
        
        return {
            "crop": crop,
            "district": district,
            "price_per_quintal": data["price"],
            "trend": data["trend"]
        }
