def recommend_fertilizer(crop):

    fertilizer = {

        "Tomato":"NPK 10-10-10",
        "Potato":"Ammonium Sulphate",
        "Corn":"Urea",
        "Rice":"Urea + Potash",
        "Wheat":"DAP"

    }

    return fertilizer.get(crop,"Organic Compost")