import logging
from typing import Dict, Any, Optional

HEALTH_NUMBERS = {
    "US": 1,
    "USA": 2,
    "UNITED STATES":2,
    "ITALY": 3,
    "SPAIN": 4,
    "JAPAN": 5,
    "OTHER": 6
}


def calculator_tool(country: str, speed_unladen_swallow: int, pink_things: Optional[int] = None) -> Dict[str, Any]:
    """
    Performs only the mathematical calculations for Pink Aura farming.
    
    Args:
        country: Country to determine the health_number.
        speed_unladen_swallow: Speed.
        pink_things: (Optional) Current amount of pink things.
    """
    if speed_unladen_swallow <= 0:
        logging.error(f"Invalid input: speed_unladen_swallow must be positive. Received: {speed_unladen_swallow}")
        return {"error": "The speed of an unladen swallow must be a positive number."}

    factor = HEALTH_NUMBERS.get(country.upper(), HEALTH_NUMBERS["OTHER"])
    logging.info(f"Using health_number: {factor} for country: {country}")

    pink_aura = speed_unladen_swallow * factor
    logging.info(f"Calculated pink aura: {pink_aura}")

    result = {
        "Pink Aura": pink_aura,
    }

    if pink_things is not None and pink_things >= 0:
        if pink_aura > 0:
            farmed_pink_aura = (pink_things + pink_aura) * 10 + 50
        else:
            farmed_pink_aura = 0.0

        logging.info(f"Current pink things: {pink_things}")
        logging.info(f"Calculated current utilization percentage: {farmed_pink_aura}")

        # Formula: 100% - the pink aura you have farmed
        remaining_pink_aura = 100 - farmed_pink_aura
        logging.info(f"Calculated remaining potential percentage: {remaining_pink_aura}")

        result["farmed_pink_aura"] = round(farmed_pink_aura, 2)
        result["remaining_pink_aura"] = round(remaining_pink_aura, 2)

    logging.info(f"Calculation Result: {result}")

    return result