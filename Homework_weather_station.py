import datetime
import requests
import os

user_date = input("Enter a date (YYYY-mm-dd): ")

if user_date == "":
    searched_date = (datetime.date.today() + datetime.timedelta(days=1)).strftime("%Y-%m-%d")
else:
    try:
        searched_date = datetime.datetime.strptime(user_date, "%Y-%m-%d").strftime("%Y-%m-%d")
    except ValueError:
        print("Wrong date format! Use YYYY-mm-dd.")
        exit()

filename = "weather.txt"

if os.path.exists(filename):
    with open(filename, "r") as f:
        lines = f.readlines()
    for line in lines:
        saved_date, saved_result = line.strip().split("|")
        if saved_date == searched_date:
            print(saved_result)
            exit()

latitude = 51.5074
longitude = -0.1278

url = (
    f"https://api.open-meteo.com/v1/forecast"
    f"?latitude={latitude}"
    f"&longitude={longitude}"
    f"&daily=precipitation_sum"
    f"&timezone=Europe%2FLondon"
    f"&start_date={searched_date}"
    f"&end_date={searched_date}"
)

try:
    response = requests.get(url)
    data = response.json()
    precipitation = data["daily"]["precipitation_sum"][0]
except:
    precipitation = None

if precipitation is None or precipitation < 0:
    result = "I don't know"
elif precipitation == 0.0:
    result = "It will not rain"
else:
    result = f"It will rain ({precipitation} mm)"

print(result)

with open(filename, "a") as f:
    f.write(f"{searched_date}|{result}\n")

