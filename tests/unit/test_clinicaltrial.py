from pharma_intelligence.tools.clinicaltrials.client import ClinicalTrialsClient
from pharma_intelligence.tools.clinicaltrials.schemas import ClinicalTrialSchema


def test_search_clinical_trials():

    client = ClinicalTrialsClient()

    try:
        trials = client.search_studies(
            query="breast cancer AND pembrolizumab",
            page_size=5,
        )

        # 1. Check that we received results
        assert len(trials) > 0

        # 2. Check that results are Pydantic objects
        assert all(
            isinstance(trial, ClinicalTrialSchema)
            for trial in trials
        )

        # 3. Check that important fields exist
        for trial in trials:
            assert trial.nct_id.startswith("NCT")
            assert trial.title
            assert trial.study_url.startswith(
                "https://clinicaltrials.gov/study/"
            )

            print("\n------------------------------")
            print(f"NCT ID: {trial.nct_id}")
            print(f"Title: {trial.title}")
            print(f"Status: {trial.overall_status}")
            print(f"Phase: {trial.phase}")
            print(f"Conditions: {trial.conditions}")

    finally:
        client.close()