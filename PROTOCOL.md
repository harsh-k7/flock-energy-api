# Urja Portal Reverse-Engineering Protocol

This document outlines the investigation process used to understand the Urja Meter Ops portal's underlying architecture and data retrieval methods.

## Investigation Process

1. **Initial Exploration (Portal)**
   The Urja Meter Ops portal (`https://urja-ops.flockenergy.tech`) appears to be a standard web application. Upon initial load, unauthenticated users are redirected to `/login`.

2. **Frontend Framework (SvelteKit)**
   Inspecting the HTML source code of the portal revealed elements and attributes specific to SvelteKit, such as `<body data-sveltekit-preload-data="hover">` and imports from `_app/immutable/entry/start.*.js`. This is critical because SvelteKit fetches data using internal JSON APIs rather than traditional server-side rendering for every click.

3. **Authentication (Session Cookie)**
   The login form submits a `POST` request to `/login` with `email` and `password`. The server strictly enforces CSRF protection by verifying the `Origin` and `Referer` headers. Once these headers are supplied correctly, the server responds with a 303 Redirect and a `__Secure-better-auth.session_token` cookie. This session cookie is used to authenticate all subsequent requests.

4. **Internal JSON Endpoints**
   By intercepting network requests in the background, we observed that the portal does not fetch HTML tables on navigation. Instead, it hits internal JSON endpoints:
   - `/portal/meters/search` for meters.
   - `/portal/dts` for transformers.
   These endpoints return clean JSON payloads containing the exact data rendered in the tables.

5. **Pagination**
   Both internal endpoints utilize a standard `?page=N` query parameter. The JSON response includes `total`, `page`, and `pageSize` fields, making it trivial to paginate through the entire dataset.

6. **Search Parameter**
   The `/portal/meters/search` endpoint accepts a `q` parameter (e.g., `?q=J100001&page=1`) which powers the frontend search bar, allowing for server-side filtering of meters by ID or serial number.

7. **Meter Details Endpoint**
   Unlike lists, detailed meter views rely on SvelteKit's native data loading mechanism. When navigating to a specific meter, the app fetches `/__data.json` (e.g., `/meters/J100001/__data.json`). This returns a complex, flattened graph (Svelte's "devalue" format) where objects reference their properties by index. We built a custom `resolve_devalue` parser to recursively reconstruct this graph into a standard JSON object containing the meter's parameters and hierarchy.

## Project Philosophy

Instead of exposing the legacy portal directly, this service provides a stable REST API with consistent resource names, simplified responses, and clear documentation. The portal remains the single source of truth while the wrapper isolates clients from legacy implementation details.
