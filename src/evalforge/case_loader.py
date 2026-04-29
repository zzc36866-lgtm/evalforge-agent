import json
from pathlib import Path
from typing import List
from evalforge.models import EvalCase

class DatasetAgent:
    name = "DatasetAgent"

    def load(self, path: Path) -> List[EvalCase]:
        cases = []
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            item = json.loads(line)
            cases.append(EvalCase(**item))
        return cases
