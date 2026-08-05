from dataclasses import dataclass, field


@dataclass
class NewsArticle:
    title: str
    summary: str
    source: str
    link: str
    published: str

    category: str = ""
    confidence: float = 0.0

    relevance_score: int = 0
    virality_score: int = 0
    freshness_score: int = 0
    credibility_score: int = 0

    total_score: int = 0


@dataclass
class VideoScene:
    scene: int
    duration: float

    query: str
    description: str

    caption: str

    media_type: str

    transition: str