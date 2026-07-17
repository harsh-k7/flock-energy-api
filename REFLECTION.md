# Reflection

- **What assumptions did you make?**
  I assumed that the authentication mechanism (using standard login headers and a session cookie) will remain stable and that the `__data.json` devalue format used by SvelteKit is structurally consistent across all meter detail pages.
- **Which part was the most difficult, and how did you get unstuck?**
  Parsing the specific meter details from the portal was tricky because navigating to a meter didn't make a standard REST API call; it requested `__data.json`, which returned Svelte's "devalue" format (a flattened array of references). I got unstuck by analyzing the payload, writing a custom recursive resolving function in Python to reconstruct the graph, and extracting exactly the parameter fields needed.
- **If you had another day, what would you improve?**
  I would implement a Redis caching layer to temporarily store meter data and significantly speed up responses. I'd also write comprehensive automated tests for the endpoints and use `httpx.AsyncClient` to make the wrapper fully asynchronous.
- **What mistake did you make while solving this?**
  Initially, I attempted to hit the login endpoint without explicitly setting the `Origin` and `Referer` headers, which resulted in a 403 Forbidden error due to CSRF protection. I realized my mistake after reviewing the response headers and quickly corrected it by spoofing those values. 
- **If you were reviewing your own submission, what would you criticise?**
  I would criticize the use of the synchronous `requests` library inside a `FastAPI` (ASGI) application. While it works reliably, blocking the event loop on every request goes against the asynchronous nature of FastAPI. Using `httpx` and `asyncio` would be the more "correct" approach for a high-performance wrapper.
