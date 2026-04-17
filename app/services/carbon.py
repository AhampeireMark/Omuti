
def calculate_carbon(area, land_type):
    factors = {
        "forest": 120,
        "cropland": 40,
        "grassland": 25
    }

    biomass = factors.get(land_type, 15)
    carbon_fraction = 0.47

    return round(area * biomass * carbon_fraction * 3.67, 2)
