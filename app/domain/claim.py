from enum import StrEnum

from pydantic import BaseModel, Field


class ClaimStatus(StrEnum):
    UNVERIFIED = "unverified"
    SUPPORTED = "supported"
    CONTRADICTED = "contradicted"


class Claim(BaseModel):
    artifact_id: str = Field(
        description="Identifier of the artifact associated with this claim."
    )
    statement: str = Field(
        min_length=1,
        description="The proposition or assertion made during the research investigation.",
    )
    confidence: float = Field(
        ge=0.0,
        le=1.0,
        decimal_places=3,
        description="Confidence score assigned to the claim, ranging from 0.000 to 1.000.",
    )
    status: ClaimStatus = Field(
        description="Current verification status of the claim based on the available evidence."
    )
