
from typing import Union

from fastapi import FastAPI, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from typing import List
from typing import Optional
from sqlalchemy import ForeignKey
from sqlalchemy import String,select
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from settings import settings
from hashing import hash,token
from scrapper import scrape


class Price_drop(BaseModel):
    pass

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True,autoincrement=True)
    email: Mapped[str] = mapped_column(String(100),nullable=False,unique=True)
    password: Mapped[str] = mapped_column(String(100), nullable=False,unique=False)
    created_at = mapped_column(TIMESTAMP)

class Products(Base):
    __tablename__ = "products"
    
    id: Mapped[int] = mapped_column(primary_key=True,autoincrement=True)
    product_name: Mapped[str] = mapped_column(String(255),nullable=False)
    url: Mapped[str] = mapped_column(String(500),nullable=False,unique=True)
    current_price: Mapped[float] = mapped_column(nullable=False,default=0.00)

class user_products(Base):
    __tablename__ = "user_products"

    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"),primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"),primary_key=True) 

engine = create_engine(settings.db_url)

app = FastAPI()

class Tracks(BaseModel):
    url: str
    target_price : float
    
class Usercreate(BaseModel):
    email: str
    password: str

class Product(BaseModel):
    usr_token: str
    product_name: str
    url: str
    current_price: int

@app.get("/")
async def read_root():
    engine = create_engine(settings.db_url)
    Base.metadata.create_all(engine)
    return {f"Hello": "World"}

# create a user
@app.post("/create-user")
async def create_user(user: Usercreate):
    email = user.email
    password = hash.encode(user.password)
    
    try:
        session = Session(engine)
        newUser = User(email=email,password=password)
        session.add(newUser)
        session.commit()
        return JSONResponse(content={"message":"new user added"}, status_code=status.HTTP_200_OK)
    except Exception as e:
        session.rollback()
        print(f"Session operation failed : {e}")
        return JSONResponse(content={"message": "operation failed"},status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    finally:
        session.close()



# login as a user
@app.post("/login")
async def login(user: Usercreate):
    email = user.email
    passwd = user.password
    try:
        session = Session(engine)
        stmt = select(User).where(User.email == email)
        usr = session.scalars(stmt)
        usr_email = ""
        usr_passwd = ""
        for row in usr:
            usr_id = row.id
            usr_email = row.email
            usr_passwd = row.password
        checkFlag = hash.verify(passwd=passwd,hashed_passwd=usr_passwd)
        if checkFlag:
            payload = {
                "id": usr_id,
                "email": usr_email
            }
            from hashing import Jwt
            abc = Jwt()
            
            jwtToken = abc.encode(payload)
            print("reached here -----934934934839489348")
            return JSONResponse(content={"token": jwtToken}, status_code=status.HTTP_200_OK)
    except Exception as e:
        session.rollback()
        print(f"Session operation failed : {e}")
        return JSONResponse(content={"message": "operation failed"},status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)   
    
#add a product
@app.post("/add_product")
async def add_product(product: Product):
    usr = product.usr_token
    product_name = product.product_name
    current_price = float(product.current_price)
    url = product.url
    print("here")
    usr_email = token.decode(usr)['email']
    # print(f"Decoded token : {usr_email}")
    print(f"Decoded email: {usr_email}")

    try:
        session = Session(engine)
        newProduct = Products(product_name=product_name,current_price=current_price,url=url)
        session.add(newProduct)
        session.commit()
        stmt = select(User).where(User.email == usr_email)
        usr = session.scalars(stmt)
        usr_id = ""
        for row in usr:
            usr_id = row.id
        stmt = select(Products).where(Products.product_name == product_name)
        prdts = session.scalars(stmt)
        product_id = ""
        for row in prdts:
            product_id = row.id

        session = Session(engine)
        newUsrprdt = user_products(user_id=usr_id,product_id=product_id)
        session.add(newUsrprdt)
        session.commit()
        return JSONResponse(content={"message":"new product added"}, status_code=status.HTTP_200_OK)
    except Exception as e:
        session.rollback()
        print(f"Session operation failed : {e}")
        return JSONResponse(content={"message": "operation failed"},status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    finally:
        session.close()




### TODO implement a feature to schedule a cron job from will go off 12 hours from the time of adding a new product by the user
@app.get("/price_drop_check")
async def Price_drop_check():
    engine = create_engine(settings.db_url)
    Base.metadata.create_all(engine)
    try:
        session = Session(engine)
        stmt = select(user_products)
        result = session.execute(stmt)
        user_product_list = []
        for i in result:
            s = {
                "user_id": str(i.user_id),
                "product_id": str(i.product_id)
            }
            user_product_list.append(s)

        user_details = {}
        for i in user_product_list:
            stmt = select(Products).where(id=i.product_id)
            rslt = session.execute(stmt)
            stmt1 = select(User).where(id=i.user_id)
            rslt1 = session.execute(stmt1)
            product_details = {}
            user_details = {}
            for j in rslt:
                product_details['product_name'] = j.product_name
                product_details['current_price'] = j.current_price
                product_details['url'] = j.url
            for k in rslt1:
                user_details['email'] = k.email
            
            price = scrape.scraper(url=product_details["url"])

            if price < product_details["current_price"]:
                pass
    except Exception as e:
        pass


@app.get("/items/{item_id}")
async def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}