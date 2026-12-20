from app.schemas.product import ProductCreate, ProductUpdate

# Test 1: Valid product
product = ProductCreate(
    name="Women's Ethnic Kurta",
    description="Cotton printed kurta",
    price=999.00,
    stock=20,
    category_id=1
)

print("Valid product:", product)

# Test 2: Invalid price
try:
    ProductCreate(
        name="Women's Kurta",
        price=-500,
        stock=20,
        category_id=1
    )
except Exception as e:
    print("Validation error:", e)

# Test 3: Partial update
updated_product = ProductUpdate(price=899)

print("Updated fields:", updated_product.model_dump(exclude_unset=True))