from fastapi import FastAPI


app = FastAPI()
products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000},
]


# tìm sản phẩm theo tên
@app.get("/products_find")
def get_name(keyword: str = None):
    if keyword is None:
        return {"message": "Vui lòng nhập keyword"}

    categories = []
    for item in products:
        if keyword.lower() in item["name"].lower():
            categories.append(item)

    if not categories:
        return {"message": "Không tìm thấy sản phẩm"}

    return {"message": "Đã tìm thấy", "data": categories}


# Lọc sản phẩm
@app.get("/products")
def filter_price(keyword: str = None, max_price: float = 0):
    if max_price <= 0:
        return {"message": "Tiền nhập phải lớn hơn 0"}

    result = []

    for item in products:
        # Chỉ lọc theo giá
        if keyword is None:
            if item["price"] <= max_price:
                result.append(item)
        # Lọc theo tên và giá
        else:
            if keyword.lower() in item["name"].lower() and item["price"] <= max_price:
                result.append(item)

    if not result:
        return {"message": "Không tìm thấy sản phẩm"}

    return {
        "message": "Danh sách sản phẩm",
        "data": result
    }