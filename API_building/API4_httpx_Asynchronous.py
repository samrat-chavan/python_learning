"""
• httpx supports async/await natively via AsyncClient, whereas requests is strictly synchronous.
• HTTP/2 support can be enabled in httpx via httpx.Client(http2=True) (requires pip install httpx[http2]).
• Strict timeouts are enabled by default in httpx (5 seconds), whereas requests waits indefinitely unless specified.
"""

import asyncio
import httpx

BASE_URL = "https://typicode.com"

async def main():
    async with httpx.AsyncClient(base_url=BASE_URL, timeout=10.0) as client:
        # GET
        get_res = await client.get("/1")
        print("Async GET:", get_res.status_code)

        # POST
        post_res = await client.post("/", json={"title": "Async Post", "userId": 1})
        print("Async POST:", post_res.status_code)

        # PUT
        put_res = await client.put("/1", json={"id": 1, "title": "Async Put", "body": "Text", "userId": 1})
        print("Async PUT:", put_res.status_code)

        # PATCH
        patch_res = await client.patch("/1", json={"title": "Async Patch"})
        print("Async PATCH:", patch_res.status_code)

        # DELETE
        del_res = await client.delete("/1")
        print("Async DELETE:", del_res.status_code)

asyncio.run(main())
