from langchain_core.tools import tool

from pharma_intelligence.tools.clinicaltrials.client import ClinicalTrialsClient

# Create API client
client = ClinicalTrialsClient()

@tool
def search_clinical_trials(query: str,page_size: int = 10) -> list[dict]:
    """
    Search ClinicalTrials.gov for clinical trials.

    Use this tool to find clinical trials based on a drug,
    disease, treatment, or other research keywords.

    Example:
        query = "breast cancer AND pembrolizumab"
    """
    try:
        clinical_trials=client.search_studies(query,page_size)
        return [trial.model_dump() for trial in clinical_trials]
    except Exception as e:
        return {"error": str(e),"query": query}
    
@tool
def retrive_a_trial(nct_id: str) -> dict:
    """
    Retrieve detailed information about a clinical trial
    using its NCT identifier.

    Example:
        nct_id = "NCT02614794"
    """

    try:
        trial=client.get_study(nct_id)

        return trial.model_dump()
    except Exception as e:
        return {"error": str(e),"nct_id": nct_id}
    

