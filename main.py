from fastapi import FastAPI,HTTPException,Depends
from fastapi.middleware.cors import CORSMiddleware
from model import product
from database import session,engine
import database_model
from sqlalchemy.orm import Session

app=FastAPI()
print("backend sever on")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "http://127.0.0.1:5500/FastAPI/frontend/index.html"
    ],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True
)

database_model.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "welcome i am aaron daniel"
products=[
    product(id=0,name="arul",age=18,salary=5000000),
    product(id=1,name="aaron",age=18,salary=200000),
    product(id=2,name="daniel",age=19,salary=100000),
    product(id=3,name="amrissh",age=20,salary=300000),
    product(id=4,name="bermin",age=21,salary=300000),
    product(id=5,name="vetri",age=20,salary=200000)
]

def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()

def init_data():
    db=session()
    count=db.query(database_model.product).count()
    if count==0:
        for pro in products:
            db.add(database_model.product(**pro.model_dump()))
        db.commit()
init_data()

@app.get("/products")
def all_products(db:Session=Depends(get_db)):
    db_product=db.query(database_model.product).all()
    return db_product

@app.get("/pro/{id}")
def get_product(id:int,db:Session=Depends(get_db)):
    db_product=db.query(database_model.product).filter(database_model.product.id==id).first()
    if db_product is None:
        raise HTTPException(
            status_code=404,
            detail="product not found"
        )
    return db_product
    

@app.post("/products")
def add_product(item:product,db:Session=Depends(get_db)):
    db.add(database_model.product(**item.model_dump()))
    db.commit()
    return "product added successfully"

@app.put("/products")
def update_products(product_id:int ,product_details:product,db:Session=Depends(get_db)):
    db_product=db.query(database_model.product).filter(database_model.product.id==product_id).first()
    if db_product:
        db_product.name=product_details.name
        db_product.age=product_details.age
        db_product.salary=product_details.salary
        db.commit()
        return "updated successfully"
    else:
        return "error"

@app.delete("/products")
def delete_products(product_id:int,db:Session=Depends(get_db)):
    db_product=db.query(database_model.product).filter(database_model.product.id==product_id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "product deleted successfully"
    else:
        return "product not found"
    
