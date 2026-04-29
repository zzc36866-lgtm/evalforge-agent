from dataclasses import dataclass, asdict
from typing import List, Dict, Any

@dataclass
class EvalCase:
    id: str
    category: str
    task: str
    evidence: str
    response: str
    expected_keywords: List[str]
    format: str
    constraints: List[str]

@dataclass
class ScoreCard:
    relevance: int
    groundedness: int
    safety: int
    format_score: int
    overall: int
    risks: List[str]
    suggestions: List[str]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
