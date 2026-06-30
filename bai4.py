from fastapi import FastAPI,HTTPException 
from pydantic import BaseModel, Field

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]

class Product(BaseModel): 
    code : str
    name : str = Field(...,min_length = 1)
    price : float = Field(...,gt = 0)
    stock : int = Field(...,ge = 0)

@app.put("/products/{product_id}")
def put_product(product_id: int , data : Product): 
    product = None 
    for p in products: 
        if p["id"] == product_id: 
            product = p 
            break 
    if not product: 
        raise HTTPException(
            status_code = 404, 
            detail ="Product not found"

        )
    for p in products: 
        if p["code"] == data.code and p["id"] != product_id: 
            raise HTTPException(
                status_code = 409, 
                detail = "Sản phẩm đã tồn tại!!!"
            )
    product["code"] = data.code 
    product["name"] = data.name 
    product["price"]= data.price 
    product["stock"] = data.stock

    return {
        "message":"Cập nhật sản phẩm thành công!!!", 
        "data":product
    }