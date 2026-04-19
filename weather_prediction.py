import random

def weather_forecast():

    temperature = random.randint(25,35)

    humidity = random.randint(50,90)

    if humidity > 70:
        rain = "Rain Expected"
    else:
        rain = "No Rain"

    return temperature, humidity, rain