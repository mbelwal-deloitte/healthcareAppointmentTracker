from __future__ import annotations
from typing import Any
import httpx
from app.core.config import settings


class FhirClient:
    def __init__(self, base_url: str | None = None, api_key: str | None = None) -> None:
        self.base_url = base_url or settings.EHR_FHIR_BASE_URL
        self.api_key = api_key or settings.EHR_API_KEY

    async def get_patient(self, mrn: str) -> dict[str, Any] | None:
        if not self.base_url or not self.api_key:
            return None
        headers = {"Authorization": f"Bearer {self.api_key}"}
        async with httpx.AsyncClient(base_url=self.base_url, headers=headers, timeout=5.0) as client:
            resp = await client.get(f"/Patient?identifier={mrn}")
            resp.raise_for_status()
            data = resp.json()
            return data
