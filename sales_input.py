from typing import Optional
from pydantic import BaseModel

class StoreInput(BaseModel):
    Store: int
    DayOfWeek: int
    Date: str
    Open: int
    Promo: int
    StateHoliday: str = "0"
    SchoolHoliday: int
    StoreType: str
    Assortment: str
    CompetitionDistance: Optional[float] = None
    CompetitionOpenSinceMonth: Optional[float] = None
    CompetitionOpenSinceYear: Optional[float] = None
    Promo2: int
    Promo2SinceWeek: Optional[float] = None
    Promo2SinceYear: Optional[float] = None
    PromoInterval: Optional[str] = None