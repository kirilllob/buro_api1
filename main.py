import requests
import os
from dotenv import load_dotenv


load_dotenv()
api_key = os.getenv("API_KEY")
months = ["января","февраля","марта","апреля","мая","июня","июля","августа","сентября","октября","ноября","декабря"]
url = f"https://calendarific.com/api/v2/holidays"
params = {
    "api_key":api_key,
    "country":"ru",
    "year":"2026"
}
response = requests.get(url,params=params)
response.raise_for_status()
holidays = response.json()["response"]["holidays"]
for holiday in holidays:
    holiday_name = holiday["name"]
    date = holiday["date"]["datetime"]["day"]
    month = holiday["date"]["datetime"]["month"]
    description = holiday["description"]
    print("Дата:",date, months[month-1])
    print("Название:",holiday_name)
    print("Описание:",description)



#https://calendarific.com/api/v2/holidays?api_key=oWaNLmP2UCTpLtRKXg9cntyaiIUqFNl9&country=ru&year=2025