from fastapi import FastAPI, status
from pydantic import BaseModel, ConfigDict, Field


app = FastAPI()

# Временная база данных
product_list = []
product_id_counter = 1

# BEGIN (write your solution here)
class Product(BaseModel):
    name: str
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)


@app.post("/product", status_code=status.HTTP_201_CREATED)
async def add_product(product: Product):
    global product_id_counter

    new_product = {
        "id": product_id_counter,
        **product.model_dump()
    }

    product_list.append(new_product)
    product_id_counter += 1

    return {
        "message": "Product added successfully",
        "product": new_product
    }


@app.get("/products")
async def get_products():
    return {"products": product_list}
# END