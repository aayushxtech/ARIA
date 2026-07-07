from enum import StrEnum

from pydantic import BaseModel, Field


class SourceType(StrEnum):
    WEBSITE = "website"
    RESEARCH_PAPER = "research_paper"
    NEWS_ARTICLE = "news_article"
    GOVERNMENT_REPORT = "government_report"
    BOOK = "book"
    PDF = "pdf"
    OTHER = "other"


class Source(BaseModel):
    id: str = Field(description="Unique identifier for the source.")

    title: str = Field(min_length=1, description="Human-readable title of the source.")

    source_type: SourceType = Field(description="Type of the source.")

    location: str = Field(
        min_length=1,
        description="Location of the source, such as a URL, DOI, or file path.",
    )
