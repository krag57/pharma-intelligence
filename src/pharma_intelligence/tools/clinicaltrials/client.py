import httpx
from typing import Any
from pharma_intelligence.tools.clinicaltrials.schemas import ClinicalTrialSchema


class ClinicalTrialsClient:
    BASE_URL="https://clinicaltrials.gov/api/v2"

    def __init__(self, timeout: float=30.0):
        self.client=httpx.Client(base_url=self.BASE_URL,timeout=timeout)

    def search_studies(self,query, page_size:int=10)->list[ClinicalTrialSchema]:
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

        raw_data = response.json()

        return [self._normalize_study(study) for study in raw_data.get("studies", [])
        ]

    def get_study(self, nct_id: str)  -> ClinicalTrialSchema:
        """
        Retrieve a specific study using its NCT identifier.
        """

        response= self.client.get(f"/studies/{nct_id}")

        response.raise_for_status()

        return self._normalize_study(response.json())

    def _normalize_study(self, raw: dict[str, Any]) -> ClinicalTrialSchema:

        protocol = raw.get("protocolSection", {})

        identification = protocol.get("identificationModule", {})
        status = protocol.get("statusModule", {})
        design = protocol.get("designModule", {})
        conditions = protocol.get("conditionsModule", {})
        arms = protocol.get("armsInterventionsModule", {})
        sponsor = protocol.get("sponsorCollaboratorsModule", {})
        outcomes = protocol.get("outcomesModule", {})

        enrollment_info = design.get("enrollmentInfo", {})

        nct_id = identification.get("nctId")

        if not nct_id:
            raise ValueError("Clinical trial response is missing NCT ID")

        return ClinicalTrialSchema(
            nct_id=nct_id,
            title=identification.get("briefTitle", "Unknown title"),
            brief_summary=protocol.get("descriptionModule", {}).get("briefSummary"),
            overall_status=status.get("overallStatus"),
            phase=design.get("phases", []),
            study_type=design.get("studyType"),
            conditions=conditions.get("conditions", []),
            interventions=[
                item.get("name")
                for item in arms.get("interventions", [])
                if item.get("name")
            ],
            sponsor=sponsor.get("leadSponsor", {}).get("name"),
            enrollment=enrollment_info.get("count"),
            enrollment_type=enrollment_info.get("type"),
            start_date=status.get("startDateStruct", {}).get("date"),
            completion_date=status.get("completionDateStruct", {}).get("date"),
            primary_outcomes=[
                item.get("measure")
                for item in outcomes.get("primaryOutcomes", [])
                if item.get("measure")
            ],
            study_url=f"https://clinicaltrials.gov/study/{nct_id}",
        )

    def close(self):
        self.client.close()

