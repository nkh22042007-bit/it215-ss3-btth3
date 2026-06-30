from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="Hệ thống Thống kê Thư viện",
    description="API tĩnh phục vụ Dashboard hiển thị số liệu thư viện",
    version="1.0.0"
)


books = [
    {
        "id": 1,
        "title": "Python Programming",
        "author": "John Doe",
        "category": "programming",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "category": "programming",
        "year": 2008,
        "is_available": True
    },
    {
        "id": 3,
        "title": "Learning Web Development",
        "author": "Jane Smith",
        "category": "web",
        "year": 2021,
        "is_available": False  # Đang mượn 1
    },
    {
        "id": 4,
        "title": "SQL Database Design",
        "author": "Alex Mercer",
        "category": "database",
        "year": 2026,
        "is_available": True
    },
    {
        "id": 5,
        "title": "Computer Networking",
        "author": "James Bond",
        "category": "network",
        "year": 2015,
        "is_available": False  # Đang mượn 2
    },
    {
        "id": 6,
        "title": "FastAPI Basic",
        "author": "Nguyen Van A",
        "category": "web",
        "year": 2026,          # Cuốn mới nhất
        "is_available": True
    }
]

# thống kê sách


@app.get("/books/statistics")
def get_statistics():

    if not books:
        return {
            "message": "Chưa có quyển sách nào",
            "data": []
        }

    available_books = len([b for b in books if b.get("is_available", None)])

    borrowed_books = len([b for b in books if not b.get("is_available", None)])

    return {
        "total_books": len(books),
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

# API 2: Lấy danh sách thể loại sách


@app.get("/books/categories")
def get_categories():

    if not books:
        return {
            "message": "Chưa có quyển sách nào",
            "data": []
        }

    list_categories = set([b.get("category", "Không xác định") for b in books])

    return {
        "message": "Danh sách các quyển sách",
        "data": list_categories
    }

# API 3: Lấy sách mới nhất


@app.get("/books/latest")
def get_latest_books():

    if not books:
        return {
            "message": "No books available",
            "data": []
        }

    latest_books = [b for b in books if b.get("year", 2000) >= 2026]

    return {
        "message": "Danh sách các sách mới sản xuất",
        "data": latest_books
    }
