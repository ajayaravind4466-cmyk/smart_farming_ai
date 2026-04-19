import random

def soil_moisture():

    moisture = random.randint(20,80)

    if moisture < 40:
        irrigation = "Irrigation ON"
    else:
        irrigation = "Irrigation OFF"

    return moisture, irrigation