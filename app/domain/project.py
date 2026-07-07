from datetime import UTC, datetime
from enum import StrEnum

from pydantic import BaseModel, Field

from app.domain.objective import ResearchObjective


class ProjectStatus(StrEnum):
    ACTIVE = "active"
    COMPLETED = "completed"
    ARCHIVED = "archived"


class ResearchProject(BaseModel):
    id: str = Field(description="Unique identifier for the research project.")

    name: str = Field(
        min_length=3, description="Human-readable name of the research project."
    )

    description: str = Field(
        min_length=3,
        description="Brief summary describing the purpose and scope of the research project.",
    )

    status: ProjectStatus = Field(
        default=ProjectStatus.ACTIVE,
        description="Current lifecycle status of the research project.",
    )

    objective: ResearchObjective = Field(
        description="Research objective that defines the goal and scope of this project."
    )

    artifact_ids: list[str] = Field(
        default_factory=list,
        description="Identifiers of the artifacts currently associated with this research project.",
    )

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
        description="Timestamp indicating when the project was created.",
    )

    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
        description="Timestamp indicating when the project was last modified.",
    )
