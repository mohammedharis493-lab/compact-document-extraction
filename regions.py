"""Model-independent text-region contract; no model or external upload."""
from dataclasses import dataclass


@dataclass(frozen=True)
class TextRegion:
    page: int
    left: float
    top: float
    right: float
    bottom: float
    text: str
    confidence: float


def validated_reading_order(regions: list[TextRegion]) -> tuple[TextRegion, ...]:
    for item in regions:
        if item.page < 1 or min(item.left, item.top) < 0:
            raise ValueError("Page numbers and coordinates must be valid")
        if item.right <= item.left or item.bottom <= item.top:
            raise ValueError("Region dimensions must be positive")
        if not 0 <= item.confidence <= 1:
            raise ValueError("Confidence must be within [0,1]")
        if not isinstance(item.text, str):
            raise ValueError("Extracted text must be a string")
    return tuple(sorted(regions, key=lambda r: (r.page, r.top, r.left)))


def low_confidence(regions: list[TextRegion], cutoff: float = 0.75) -> tuple[TextRegion, ...]:
    if not 0 <= cutoff <= 1:
        raise ValueError("Cutoff must be within [0,1]")
    return tuple(r for r in validated_reading_order(regions) if r.confidence < cutoff)
