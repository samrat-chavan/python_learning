import httpx

BASE_URL = "https://typicode.com"

# Using a Client session is recommended for connection pooling
with httpx.Client(base_url=BASE_URL, timeout=10.0) as client:
    
    # 1. GET - Retrieve data
    response = client.get("/books")
    print("GET:", response.status_code, response.json())

    # 2. POST - Create a new resource
    new_post = {"title": "New Post", "body": "Content here", "userId": 1}
    response = client.post("/", json=new_post)
    print("POST:", response.status_code, response.json())

    # 3. PUT - Replace an entire resource
    updated_post = {"id": 1, "title": "Replaced Title", "body": "Replaced Body", "userId": 1}
    response = client.put("/1", json=updated_post)
    print("PUT:", response.status_code, response.json())

    # 4. PATCH - Partially update a resourcex
    partial_update = {"title": "Patched Title"}
    response = client.patch("/1", json=partial_update)
    print("PATCH:", response.status_code, response.json())

    # 5. DELETE - Remove a resource
    response = client.delete("/1")
    print("DELETE:", response.status_code)
