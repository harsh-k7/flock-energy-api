import requests
from typing import Dict, Any, Optional
from app.config import settings

def resolve_devalue(index: Any, data: list) -> Any:
    if not isinstance(index, int):
        return index
    if index < 0 or index >= len(data):
        return index
    val = data[index]
    if isinstance(val, dict):
        return {k: resolve_devalue(v, data) for k, v in val.items()}
    elif isinstance(val, list):
        return [resolve_devalue(v, data) for v in val]
    else:
        return val

class UrjaClient:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Urja-API-Wrapper/1.0',
            'Origin': settings.PORTAL_BASE_URL,
            'Referer': f"{settings.PORTAL_BASE_URL}/login"
        })
        self._login()

    def _login(self):
        login_data = {
            'email': settings.PORTAL_EMAIL,
            'password': settings.PORTAL_PASSWORD
        }
        res = self.session.post(f"{settings.PORTAL_BASE_URL}/login", data=login_data, allow_redirects=False)
        if res.status_code not in (200, 302, 303):
            raise Exception(f"Failed to authenticate with Urja portal: {res.status_code}")
        # Update referer after login for subsequent requests
        self.session.headers.update({
            'Referer': f"{settings.PORTAL_BASE_URL}/meters"
        })

    def get_meters(self, query: str = "", page: int = 1) -> Dict[str, Any]:
        url = f"{settings.PORTAL_BASE_URL}/portal/meters/search?q={query}&page={page}"
        res = self.session.get(url)
        res.raise_for_status()
        return res.json()

    def get_transformers(self, page: int = 1) -> Dict[str, Any]:
        url = f"{settings.PORTAL_BASE_URL}/portal/dts?page={page}"
        res = self.session.get(url)
        res.raise_for_status()
        return res.json()

    def get_meter_detail(self, meter_id: str) -> Optional[Dict[str, Any]]:
        url = f"{settings.PORTAL_BASE_URL}/meters/{meter_id}/__data.json"
        res = self.session.get(url)
        if res.status_code == 404:
            return None
        res.raise_for_status()
        data = res.json()
        
        # SvelteKit data structure
        nodes = data.get("nodes", [])
        if len(nodes) < 3 or not nodes[2]:
            return None
            
        detail_node = nodes[2].get("data")
        if not detail_node:
            return None
            
        resolved = resolve_devalue(0, detail_node)
        
        # Flatten the parameters into a simpler dict for our API
        parameters = {}
        detail_data = resolved.get("detail", {}).get("data", [])
        for item in detail_data:
            if "parameterName" in item and "parameterValue" in item:
                parameters[item["parameterName"]] = item["parameterValue"]
                
        # Also include hierarchy data
        hierarchy = resolved.get("hierarchy", {})
        parameters.update(hierarchy)
        
        return {
            "meterId": resolved.get("meterId", meter_id),
            "parameters": parameters
        }

# Singleton instance
urja_client = UrjaClient()
