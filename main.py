from fastapi import FastAPI, Request
app= FastAPI()
from data import products
from dtos import ProductDTO

@app.get("/")
def home():
    return "this is the fastapi service!!"

@app.get("/products")
def get_products():
    return products


# Path Params...
@app.get("/product/{product_id}")
def get_one_product(product_id:int):
    ## if product available with the id , return product, else return error message.
    for one_product in products:
        if one_product.get("id") == product_id:
            return one_product
    return {"error": "Product not found for this id"}


@app.get("/greet")
def greet_user(request: Request):
    query_params = dict(request.query_params)
    return {
        "greet": f"Hello {query_params.get('name')}, your age is {query_params.get('age')}"
    }



##body , header  - request headers,

## different types of HTTP Methods

@app.post("/create_product")
def create_product(data:ProductDTO):
    products.append(data.model_dump())
    return {"status":"Product created successfully...","data":products}

@app.put("/update_product/{id}")
def update_product(data:ProductDTO, id:int):
    for index,oneProduct in enumerate(products):
        if oneProduct.get("id") ==id:
            products[index] = data.model_dump()
            return {"status":"product updated successfully","product":data}

    
    return {"error":"product not defined for this id"}
#POSTMAN

@app.delete("/delete_product/{product_id}")
def delete_product(product_id:int):
    for index, oneProduct in enumerate(products):
        if oneProduct.get("id") == product_id:
            deleted_product = products.pop(index)
            return {"status":"deleted successfully","product":deleted_product}

    return {
        "error":"product not found please verify details first...."
    }