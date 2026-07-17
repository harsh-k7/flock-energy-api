# Urja Meter Ops API Service

A clean, RESTful wrapper around the Urja Meter Ops legacy portal. 

## Project Philosophy

Instead of exposing the legacy portal directly, this service provides a stable REST API with consistent resource names, simplified responses, and clear documentation. The portal remains the single source of truth while the wrapper isolates clients from legacy implementation details.

## Setup & Installation

### Requirements
- Python 3.9+
- `pip`

### Installation
1. Clone the repository and navigate to the root directory.
2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the API
Start the FastAPI server using Uvicorn:
```bash
uvicorn app.main:app --reload
```
The API will be available at `http://localhost:8000`. You can view the interactive OpenAPI documentation at `http://localhost:8000/docs`.

## Architecture Diagram

```mermaid
graph TD
    Client(API Client) -->|HTTP GET| FastAPI(FastAPI Wrapper)
    FastAPI -->|Extracts query params & page| ClientService(UrjaClient)
    ClientService -->|Requires session cookie| Session[requests.Session]
    Session -->|POST /login| Portal[Urja Ops Portal]
    Portal -->|Set-Cookie| Session
    Session -->|GET /portal/meters/search| Portal
    Session -->|GET /meters/{id}/__data.json| Portal
    Session -->|GET /portal/dts| Portal
    Portal -->|Raw JSON / Devalue Format| Session
    Session -->|Parses & Transforms| ClientService
    ClientService -->|Pydantic Models| FastAPI
    FastAPI -->|Clean JSON Response| Client
```

## API Examples

### Check Health
```bash
GET /health
```
**Response:**
```json
{
  "status": "ok"
}
```

### List & Search Meters
```bash
GET /meters?page=1
```
**Response:**
```json
{
  "data": [
    {
      "meterId": "J100001",
      "serialNo": "GE84132",
      "make": "L&T",
      "phaseType": "single",
      "installStatus": "Installed",
      "dtCode": "DT-002"
    }
  ],
  "total": 403,
  "page": 1,
  "pageSize": 20
}
```

### Get Meter Details
```bash
GET /meters/J100001
```
**Response:**
```json
{
  "meterId": "J100001",
  "parameters": {
    "Meter ID": "J100001",
    "Serial No": "GE84132",
    "Make": "L&T",
    "Phase Type": "single",
    "Installation Status": "Installed",
    "Installation Type": "CT Operated",
    "Zone": "Jaipur Zone 2 (Z-02)",
    "Circle": "Circle 2 (C-02)",
    "Division": "Division 2 (D-02)",
    "Subdivision": "Subdivision 2 (SD-02)",
    "Sub Station": "Substation 2 (SS-02)",
    "Feeder": "Feeder 2 (F-002)",
    "DT": "Mansarovar DT 2 (DT-002)"
  }
}
```

### List Transformers
```bash
GET /transformers?page=1
```
**Response:**
```json
{
  "data": [
    {
      "code": "DT-001",
      "name": "Malviya Nagar DT 1",
      "feederCode": "F-001",
      "capacityKva": 100
    }
  ],
  "total": 40,
  "page": 1,
  "pageSize": 20
}
```

## Assumptions
- The Urja portal's authentication mechanism (email and password with `Origin` and `Referer` headers) is stable and will not implement captchas or MFA in the immediate future.
- The `__data.json` devalue format used by the SvelteKit frontend is consistent across all meter detail pages.
- The credentials provided (`operator@urja.local` / `urja-ops-2026`) have access to all meters and transformers.

## Trade-offs
- **Real-time fetching vs. Caching**: The API currently proxies requests synchronously to the portal on every call. This ensures data freshness but means our API's latency is strictly bound by the portal's latency. We prioritized finishing the core features robustly over implementing a caching layer.
- **Synchronous HTTP Client**: We used `requests` (synchronous) rather than an asynchronous HTTP client to keep the session management and proxy logic extremely simple and robust. This limits the concurrent throughput under very heavy load but ensures solid stability for programmatic access.

## Future Improvements
- **Caching Layer**: Implement Redis or an in-memory cache to store meter and transformer data with a short TTL (e.g., 5 minutes) to reduce load on the portal and improve response times.
- **Async Client**: Migrate from `requests` to `httpx.AsyncClient` to fully leverage FastAPI's asynchronous capabilities under heavy load.
- **Network Hierarchy Endpoint**: Implement a `GET /network` endpoint that combines data from meters and transformers to expose the full distribution hierarchy (DT -> Feeders -> Meters) in a single tree structure.
