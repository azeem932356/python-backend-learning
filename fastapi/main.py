from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to my first API"}


food_items= {
    'indian': ['Butter Chicken', 'Paneer Tikka', 'Biryani'],
    'italian': ['Pizza', 'Pasta', 'Lasagna'],
    'american': ['Burger', 'Hot Dog', 'Fried Chicken'],
}

@app.get("/get_items/{cuisine}")
def get_items(cuisine):
    return food_items.get(cuisine, "Cuisine not found")