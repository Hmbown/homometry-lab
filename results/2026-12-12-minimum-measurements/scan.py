"""Resumable exhaustive rejection of a single shape, on the circle and line."""

import hashlib
import json
from pathlib import Path
from src.minimum_measurements import candidates, lower_chunk, masks

if __name__ == "__main__":
    points = candidates()
    span = max(s[-1] for s in points)
    here = Path(__file__).resolve().parent
    sources = [
        Path(__file__),
        Path("src/minimum_measurements.py"),
        Path("src/pell_shadows.py"),
    ]
    key = hashlib.sha256(
        b"".join(s.read_bytes() for s in sources) + repr(points).encode()
    ).hexdigest()
    for n in (3769, None):
        rows = [masks(s, n) for s in points]
        path = here / ("circle.json" if n else "line.json")
        data = json.loads(path.read_text()) if path.exists() else {}
        if data.get("key") != key or data.get("n") != n or data.get("span") != span:
            data = dict(key=key, n=n, span=span, chunks=[])
        end = (n // 3 if n else span // 2) + 1
        starts = range(1, end, 100)
        if len(data["chunks"]) > len(starts):
            raise ValueError("too many checkpoint blocks")
        for i, lo in enumerate(starts):
            hi = min(lo + 100, end)
            if i < len(data["chunks"]):
                old = data["chunks"][i]
                size = sum(
                    ((n - a) // 2 if n else span - a) - a + 1 for a in range(lo, hi)
                )
                if (old["lo"], old["hi"], old["patterns"]) != (
                    lo,
                    hi,
                    size,
                ) or not 2 * size <= old["evaluations"] <= len(rows) * size:
                    raise ValueError(f"bad checkpoint block {i} in {path}")
                continue
            block = lower_chunk(rows, n, span, lo, hi)
            data["chunks"].append(block)
            tmp = path.with_suffix(".tmp")
            tmp.write_text(json.dumps(data, indent=2) + "\n")
            tmp.replace(path)
            print(n, block, flush=True)
        print(n, sum(b["patterns"] for b in data["chunks"]), "all rejected", flush=True)
