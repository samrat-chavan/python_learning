### Accessing an API (Client Side) ###
# The standard way to fetch or send data to an external API is using the requests library.

import requests
from requests.exceptions import HTTPError, RequestException

BASE_URL = 'https://typicode.com'

# 1. Setup common Headers (e.g., Auth tokens, Content-Type)
my_headers = {
    "Authorization": "Bearer YOUR_API_TOKEN_HERE",
    "Accept": "application/json"
}


# 2. Using a Session
with requests.Session() as session:
    session.headers.update(my_headers)

    try:
        # ---------------------------------------------------------
        # GET: Retrieve data (with Query Parameters)
        # ---------------------------------------------------------
        queary_param = {"userId":1, "_limit":2}
        get_resp = session.get(f"{BASE_URL}/posts", params=queary_param, timeout=5)
        get_resp.raise_for_status()  # Raises an exception for 4xx/5xx errors

        responce = get_resp.json()
        print("GET Response:", responce)



        # ---------------------------------------------------------
        # POST: Create a new resource
        # ---------------------------------------------------------
        new_post = {
            "title": "Python REST Guide",
            "body": "Covering all HTTP methods",
            "userId": 1
        }
        # Using `json=` automatically serializes the dict and sets Content-Type to application/json
        post_resp = session.post(f"{BASE_URL}/posts", json=new_post, timeout=5)
        post_resp.raise_for_status()

        responce_code = post_resp.status_code
        print("POST Response (Status):", responce_code)
        responce = post_resp.json()
        print("POST Data:", responce)


        # ---------------------------------------------------------
        # PUT: Completely replace/update an existing resource
        # ---------------------------------------------------------
        updated_post = {
            "id": 1,
            "title": "Completely Replaced Title",
            "body": "Completely replaced body content",
            "userId": 1
        }
        put_resp = session.put(f"{BASE_URL}/posts/1", json=updated_post, timeout=5)
        put_resp.raise_for_status()

        responce = put_resp.json()
        print("PUT Data:", responce)
        


        # ---------------------------------------------------------
        # PATCH: Partially update an existing resource
        # ---------------------------------------------------------
        partial_update = {
            "title": "Only Title Updated"
        }
        patch_resp = session.patch(f"{BASE_URL}/posts/1", json=partial_update, timeout=5)
        patch_resp.raise_for_status()

        responce = patch_resp.json()
        print("PATCH Data:", responce)



        # ---------------------------------------------------------
        # DELETE: Remove a resource
        # ---------------------------------------------------------
        del_resp = session.delete(f"{BASE_URL}/posts/1", timeout=5)
        del_resp.raise_for_status()

        responce_code = del_resp.status_code
        print("\nDELETE Status Code:", responce_code)  # Usually 200 or 204


    except HTTPError as http_err:
        print(f"HTTP error occurred: {http_err} (Status Code: {http_err.response.status_code})")
    except RequestException as err:
        print(f"Network/Request error occurred: {err}")

