
from fastapi import APIRouter
from app.schemas import PlotRequest
from app.services.carbon import calculate_carbon
from app.services.ndvi import get_ndvi

router = APIRouter()

@router.get("/")
def health():
    return {"status": "ok"}

@router.post("/analyze")
def analyze(data: PlotRequest):
    ndvi = get_ndvi(data.geojson)
    carbon = calculate_carbon(data.area_hectares, data.land_type)

    return {
        "ndvi": ndvi,
        "carbon": carbon
    }
