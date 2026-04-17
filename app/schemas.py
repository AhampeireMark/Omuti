
from pydantic import BaseModel
from typing import Dict

class PlotRequest(BaseModel):
    area_hectares: float
    land_type: str
    geojson: Dict
