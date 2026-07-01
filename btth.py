from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000},
]
app = FastAPI()


class Product(BaseModel):
    id: int
    name: str = Field(...)
    price: float = Field(..., ge=0)


@app.post("/products")
def create_product(product: Product):
    new_product = product.dict()
    products.append(new_product)
    return {"status": 201, "detail": "Thêm sản phẩm thành công"}


@app.get("/products")
def get_all_product():
    return {"message": "Danh sách sản phẩm", "Data": products}


@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for p in products:
        if p["id"] == product_id:
            products.remove(p)
            return {"detail": "Xóa sản phẩm thành công"}

    raise HTTPException(status_code=404, detail="Product not found")
