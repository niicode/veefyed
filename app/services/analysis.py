import hashlib
from typing import Dict, List

SKIN_TYPES = ["Oily", "Dry", "Combination", "Normal", "Sensitive"]
POTENTIAL_ISSUES = [
    "Hyperpigmentation",
    "Acne",
    "Fine lines",
    "Redness",
    "Uneven texture",
]


def mock_analysis(image_id: str, metadata: Dict) -> Dict[str, object]:
    digest = hashlib.sha256(image_id.encode()).hexdigest()
    value = int(digest, 16)
    skin_type = SKIN_TYPES[value % len(SKIN_TYPES)]

    issues: List[str] = []
    if value % 2:
        issues.append(POTENTIAL_ISSUES[value % len(POTENTIAL_ISSUES)])
    if value % 3 == 0:
        issues.append(POTENTIAL_ISSUES[(value // 2) % len(POTENTIAL_ISSUES)])

    confidence = 0.75 + ((value % 16) * 0.01)
    confidence = min(confidence, 0.99)

    return {
        "image_id": image_id,
        "skin_type": skin_type,
        "issues": issues or ["None detected"],
        "confidence": round(confidence, 2),
    }
