from datetime import UTC, datetime
from enum import StrEnum

from pydantic import BaseModel, Field


class ArtifactType(StrEnum):
    OBJECTIVE = "objective"
    TASK = "task"
    SOURCE = "source"
    EVIDENCE = "evidence"
    CLAIM = "claim"


class ArtifactCreator(StrEnum):
    HUMAN = "human"
    PLANNER = "planner"
    RETRIEVER = "retriever"
    ANALYZER = "analyzer"
    CRITIC = "critic"
    DEBATE = "debate"


class Artifact(BaseModel):
    id: str = Field(description="Unique identifier for the artifact.")

    project_id: str = Field(
        description="Identifier of the research project this artifact belongs to."
    )

    type: ArtifactType = Field(description="Type of the artifact.")

    created_by: str = Field(
        description="Identifier of the agent or user that created the artifact."
    )

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
        description="Timestamp indicating when the artifact was created.",
    )


# The Blackboard owns artifacts. Domain objects reference artifacts. Artifacts never reference domain objects.
