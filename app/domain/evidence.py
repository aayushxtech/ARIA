from pydantic import BaseModel, Field


class Evidence(BaseModel):
    artifact_id: str = Field(
        description="Identifier of the artifact associated with this evidence."
    )

    claim_id: str = Field(
        description="Identifier of the claim this evidence supports or contradicts."
    )

    source_id: str = Field(
        description="Identifier of the source from which this evidence was extracted."
    )

    content: str = Field(
        min_length=1,
        description="Evidence extracted from the source relevant to the associated claim.",
    )
