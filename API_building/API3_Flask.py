from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory mock database
books: dict[int, dict] = {
    1: {"id": 1, "title": "1984", "author": "George Orwell"},
    2: {"id": 2, "title": "Dune", "author": "Frank Herbert"},
}
next_id = 3


### 1. GET (All items)
@app.route("/books", methods=["GET"])
def get_books():
    return jsonify(list(books.values())), 200


### 2. GET (Single item by ID)
@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    book = books.get(book_id)
    if not book:
        return jsonify({"error: Book Not Found"}), 404
    return jsonify(book), 200


### 3. POST (create a new item)
@app.route("/books", methods=["POST"])
def create_book():
    global next_id
    data = request.get_json()
    print(data)
    if not data or "title" not in data or "author" not in data:
        return jsonify({"error": "Both 'title' and 'author' are required"}), 404
    
    new_book = {
        "id": next_id,
        "title": data["title"],
        "author": data["author"]
    }
    books[next_id] = new_book
    next_id += 1
    return jsonify(new_book), 201


### 4. PUT (Full replacement of an existing item)
@app.route("/books/<int:book_id>", methods=["PUT"])
def replace_book(book_id):
    if book_id not in books:
        return jsonify({"error": "Book not found"}), 404

    data = request.get_json()
    if not data or "title" not in data or "author" not in data:
        return jsonify({"error": "Both 'title' and 'author' are required for PUT"}), 400

    books[book_id] = {
        'id': book_id,
        'title': data['title'],
        'author': data['author']
    }
    return jsonify(books[book_id]), 200


### 5. PATCH (Partial update of an existing item)
@app.route("/books/<int:book_id>", methods=["PATCH"])
def update_book(book_id):
    book = books.get(book_id)
    if not book:
        return jsonify({"error": "Book not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "No update data provided"}), 400

    if "title" in data:
        book["title"] = data["title"]
    if "author" in data:
        book["author"] = data["author"]

    return jsonify(book), 200


### 6. DELETE (Remove an item)
@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    if book_id not in books:
        return jsonify({"error": "Book not found"}), 404

    deleted_book = books.pop(book_id)
    return jsonify({"message": "Book deleted", "book": deleted_book}), 200



if __name__ == "__main__":
    app.run(port=8000, debug=True)


