from fastapi import FastAPI, HTTPException, Request, Depends
from fastapi.responses import JSONResponse
from config.database import SessionLocal, engine
from schemas.product_model import Product
from models import database_model
from sqlalchemy.orm import Session
app = FastAPI()

database_model.Base.metadata.create_all(bind=engine)

products = [
    Product(id=1, name="Laptop", description="A high-end laptop", price=1500.00, quantity=10),
    Product(id=2, name="Smartphone", description="A latest model smartphone", price=800.00, quantity=25),
    Product(id=3, name="Headphones", description="Noise-cancelling headphones", price=200.00, quantity=50),
    Product(id=4, name="Monitor", description="4K UHD Monitor", price=400.00, quantity=15),
    Product(id=5, name="Keyboard", description="Mechanical keyboard", price=100.00, quantity=30),
    Product(id=6, name="Mouse", description="Wireless mouse", price=50.00, quantity=40),
]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    #load default abov edata in db. use only once. once data loaded in db, dont call this method
    db = SessionLocal()
    for product in products:
        db.add(database_model.Product(**product.model_dump()))
    db.commit()
# init_db()
@app.get("/products", response_model=list[Product])
def get_all_products(db : Session = Depends(get_db)):
    db_products = db.query(database_model.Product).all()
    return db_products

@app.get("/product/{id}", response_model=Product)
def get_product_by_id(id:int, db:Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        return db_product
    else:
        raise HTTPException(status_code=404, detail="Product not found Exception")
    # for product in products:
    #     if product.id == id:
    #         return product
    # raise HTTPException(status_code=404, detail="Product not found Exception")

@app.post("/product", response_model=Product)
def creat_product(product:Product,db:Session = Depends(get_db)):
    db.add(database_model.Product(**product.model_dump()))
    db.commit()
    return db.refresh(product)
    # products.append(product)
    # return product

@app.put("/product/{id}", response_model = Product)
def update_product(product_id:int, product:Product, db:Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == product_id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return db_product
    # for i in range(len(products)):
    #     if products[i].id == product_id:
    #         products[i]= product
    #         return products[i]
    # raise HTTPException(status_code=404, detail="Product not found")

@app.delete("/products/{id}", response_model = str)
def delete_product(id:int, db:Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted successfully"
    # for i in range(len(products)):
    #     if products[i].id == id:
    #         products.pop(i)
    #         return "Product deleted successfully"
    # raise HTTPException(status_code=404, detail="Product not found")

@app.exception_handler(HTTPException)
def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code = exc.status_code,
        content = {
            "error": "Internal Server Error",
            "message": exc.detail,
            "path": request.url.path
        }
    )
