from pydantic import BaseModel, Field
from typing import Optional


class ClinicalTrialSchema(BaseModel):
    nct_id: str

    title: str
    brief_summary: Optional[str]= None

    overall_status: Optional[str] = None
    phase: list[str] = Field(default_factory=list)
    study_type: Optional[str] = None

    conditions: list[str] = Field(default_factory=list)
    interventions: list[str] = Field(default_factory=list)

    sponsor: Optional[str] = None

    enrollment: Optional[int] = None
    enrollment_type: Optional[str] = None

    start_date: Optional[str] = None
    completion_date: Optional[str] = None

    primary_outcomes: list[str] = Field(default_factory=list)

    study_url: str
