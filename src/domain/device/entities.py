from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Optional

@dataclass
class Device:
    name: str
    type: str
    owner: str
    status: str = "available"
    id: Optional[str] = None
    created_at: Optional[datetime] = None

    def to_dict(self):
        d = asdict(self)
        if d['created_at']:
            d['created_at'] = d['created_at'].isoformat()
        return d