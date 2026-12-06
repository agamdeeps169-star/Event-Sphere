"""Event Sphere monitoring and conflict-resolution helper.

Compares newly observed event attributes from official club/department feeds
against stored records and resolves conflicts using source authority rank
(1 = Official Notice/Circular, 2 = Department/Cell Guidelines,
3 = Official Portal Page, 4 = Club/Partner Feed, 5 = Secondary/Social Post)
and publication date.
"""

from dataclasses import dataclass
from datetime import date
from typing import Dict, List, Optional


@dataclass(frozen=True)
class SourceObservation:
    field: str
    value: str
    source_url: str
    authority_rank: int
    published_on: date


def resolve_conflict(
    current_value: str,
    observations: List[SourceObservation],
) -> Dict[str, Optional[str]]:
    if not observations:
        return {"action": "keep", "value": current_value, "review_status": "verified"}

    # Sort by highest authority (lowest rank number) then newest publication date
    ranked = sorted(observations, key=lambda o: (o.authority_rank, -o.published_on.toordinal()))
    top = ranked[0]

    disagreeing_official = [
        o for o in observations if o.authority_rank <= 2 and o.value != top.value
    ]
    if disagreeing_official:
        return {
            "action": "flag_conflict",
            "value": current_value,
            "proposed_value": top.value,
            "review_status": "pending_review",
        }

    if top.value != current_value:
        return {
            "action": "queue_update",
            "value": current_value,
            "proposed_value": top.value,
            "review_status": "pending_review",
        }

    return {"action": "refresh_verified_date", "value": current_value, "review_status": "verified"}
