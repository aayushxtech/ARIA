from enum import StrEnum

from pydantic import BaseModel, Field


class ObjectiveStatus(StrEnum):
    DRAFT = "draft"
    APPROVED = "approved"


class ResearchObjective(BaseModel):
    artifact_id: str = Field(
        description="Identifier of the artifact associated with this research objective."
    )

    statement: str = Field(
        min_length=1,
        description="The research goal or objective that guides the investigation.",
    )

    status: ObjectiveStatus = Field(
        description="Current lifecycle status of the research objective."
    )
