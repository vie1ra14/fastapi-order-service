# type: ignore
from sqlalchemy import create_engine, Column, String, Integer, Boolean, \
    Float, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

db = create_engine("sqlite:///database/database.db")

Base = declarative_base()


class User(Base):
    __tablename__ = 'users'

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    name = Column("name", String)
    email = Column("email", String, nullable=False)
    password = Column("password", String)
    active = Column("active", Boolean)
    admin = Column("admin", Boolean)

    def __init__(self, name, email, password, active=True, admin=False):
        self.name = name
        self.email = email
        self.password = password
        self.active = active
        self.admin = admin


class Order(Base):
    __tablename__ = 'orders'

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    status = Column("status", String)
    user = Column("user", ForeignKey("users.id"))
    price = Column("price", Float)
    items = relationship("ItemOrder", cascade="all, delete")

    def __init__(self, user, status="PENDING", price=0):
        self.user = user
        self.status = status
        self.price = price

    def total(self):
        self.price = sum(item.price * item.qtd for item in self.items)


class ItemOrder(Base):
    __tablename__ = "items_orders"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    qtd = Column("qtd", Integer)
    color = Column("color", String)
    size = Column("size", String)
    price = Column("price", Float)
    order = Column("order", ForeignKey("orders.id"))

    def __init__(self, qtd, color, size, price, order):
        self.qtd = qtd
        self.color = color
        self.size = size
        self.price = price
        self.order = order
