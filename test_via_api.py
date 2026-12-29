import requests

payload = [
    {
        "Store": 100,
        "DayOfWeek": 5,
        "Date": "2016-07-31",
        "Open": 1,
        "Promo": 1,
        "StateHoliday": "0",
        "SchoolHoliday": 1,
        "StoreType": "c",
        "Assortment": "a",
        "CompetitionDistance": 1270.0,
        "CompetitionOpenSinceMonth": 9.0,
        "CompetitionOpenSinceYear": 2008.0,
        "Promo2": 0,
        "Promo2SinceWeek": None,
        "Promo2SinceYear": None,
        "PromoInterval": None
    },
    {
        "Store": 245,
        "DayOfWeek": 5,
        "Date": "2015-07-31",
        "Open": 1,
        "Promo": 1,
        "StateHoliday": "0",
        "SchoolHoliday": 1,
        "StoreType": "c",
        "Assortment": "a",
        "CompetitionDistance": 5870.0,
        "CompetitionOpenSinceMonth": 11.0,
        "CompetitionOpenSinceYear": 2007.0,
        "Promo2": 1,
        "Promo2SinceWeek": 13.0,
        "Promo2SinceYear": 2010.0,
        "PromoInterval": "Jan,Apr,Jul,Oct"
    }
]

response = requests.post("http://127.0.0.1:8000/predict", json=payload, timeout=30)
response.raise_for_status()
print(response.status_code)
print(response.json())

