
from sqlalchemy.orm import Session

from app.db.models import Product, Category
from app.schemas.product import ProductCreate, ProductUpdate


# 1. Get all products
def get_all_products(db: Session):

    return db.query(Product).all()


# 2. Get product by ID
def get_product_by_id(db: Session, product_id: int):

    return db.query(Product).filter(
        Product.id == product_id
    ).first()


# 3. Create a product
def create_product(db: Session, product_data: ProductCreate):

    # Check whether the category exists
    category = db.query(Category).filter(
        Category.id == product_data.category_id
    ).first()

    if not category:
        raise ValueError("Category not found")

    # Convert Pydantic schema into dictionary
    product_dict = product_data.model_dump()

    # Create SQLAlchemy Product object
    new_product = Product(**product_dict)

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


# 4. Update a product
def update_product(
    db: Session,
    product_id: int,
    product_data: ProductUpdate
):

    product = get_product_by_id(db, product_id)

    if not product:
        return None

    update_data = product_data.model_dump(exclude_unset=True)

    # Validate category if category_id is being changed
    if "category_id" in update_data:
        category = db.query(Category).filter(
            Category.id == update_data["category_id"]
        ).first()

        if not category:
            raise ValueError("Category not found")

    for key, value in update_data.items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)

    return product


# 5. Delete a product
def delete_product(db: Session, product_id: int):

    product = get_product_by_id(db, product_id)

    if not product:
        return None

    db.delete(product)
    db.commit()

    return product
