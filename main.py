from fastapi import FastAPI
app= FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 150000},
    {"id": 2, "name": "Mouse", "price": 2000},
    {"id": 3, "name": "Keyboard", "price": 50000},
    {"id": 4, "name": "Monitor", "price": 30000}
]

@app.get("/products/name/{name}")
def get_product(name: str):
    lac=[]
    for item in products:
        if name.lower() in item["name"].lower():
            if item["price"] <= 1000000:
                lac.append(item)
    if lac:
        return lac
    
    return {"ko có "}
            