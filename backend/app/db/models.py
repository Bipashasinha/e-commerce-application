
from sqlalchemy import Column, Integer, String, Text, Numeric, ForeignKey

from app.db.database import Base


class Category(Base):

    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), unique=True, nullable=False)


class Product(Base):

    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(200), nullable=False)

    description = Column(Text)

    price = Column(Numeric(10, 2), nullable=False)

    stock = Column(
        Integer,
        default=0,
        nullable=False
    )

    category_id = Column(
        Integer,
        ForeignKey("categories.id"),
        nullable=False
    )
