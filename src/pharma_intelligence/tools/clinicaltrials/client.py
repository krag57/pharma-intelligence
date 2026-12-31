import httpx
from typing import Any


class ClinicalTrialsClient:
    BASE_URL="https://clinicaltrials.gov/api/v2"

    def __init__(self, timeout: float=30.0):
        self.client=httpx.Client(base_url=self.BASE_URL,timeout=timeout)

    def search_studies(self,query, page_size:int=10)->dict[str,Any]:
        """
        Search ClinicalTrials.gov studies.

        Example query:
            "breast cancer AND pembrolizumab"
        """
        params = {
            "query.term": query,
            "pageSize": page_size,
            "format": "json",
        }

        response = self.client.get(
            "/studies",
            params=params,
        )

        response.raise_for_status()

        return response.json()

    def get_study(self, nct_id: str) -> dict[str, Any]:
        """
        Retrieve a specific study using its NCT identifier.
        """

        response= self.client.get(f"/studies/{nct_id}")

        response.raise_for_status()

        return response.json()

    def close(self):
        self.client.close()

