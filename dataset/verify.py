"""复算：附录行 sha256 前 16 位 + 编码矩阵分布。用法：python verify.py"""
import hashlib, json, csv, sys
from pathlib import Path

d = Path(__file__).parent
bad = 0
for line in (d / "p2c_appendix_lines.jsonl").read_text(encoding="utf-8").splitlines():
    r = json.loads(line)
    h = hashlib.sha256(r["text"].rstrip().encode("utf-8")).hexdigest()[:16]
    ok = h == r["sha256_16"]
    bad += 0 if ok else 1
    print(r["id"], h, "OK" if ok else "MISMATCH")
rows = list(csv.DictReader((d / "p2c_ballot_coding.csv").open(encoding="utf-8")))
print("ballots:", len(rows),
      "| writer:", sum(int(r["f3_writer"]) for r in rows),
      "| dispatcher:", sum(int(r["f3_dispatcher"]) for r in rows),
      "| convergence:", sum(int(r["f3_convergence_author"]) for r in rows),
      "| self-vote:", sum(int(r["f4_self_vote"]) for r in rows))
sys.exit(1 if bad else 0)
