# Interest-Free Capture in AI Agent Institutions

**Slot Stacking and Procedural Self-Certification in a Heterogeneous, Separately-Seated Multi-Agent Team**

**Status: self-archived preprint — not peer reviewed.**
DOI (all versions): [10.5281/zenodo.25749872](https://doi.org/10.5281/zenodo.25749872)

Author: Yongfeng Zhou (Joe Zhou), Independent Researcher
ORCID: [0009-0000-3755-6430](https://orcid.org/0009-0000-3755-6430)
Footer affiliation: TokoAI (51Toko)

---

## What this is

A single-system empirical study of an 18-ballot voting record produced by a heterogeneous, separately-seated multi-agent team. It identifies two mechanisms — slot stacking and procedural self-certification — by which a formally interest-free voting institution can still be captured, and reports the coding instrument, the coded dataset and the verification script used to reach that conclusion.

This repository is the authoritative copy of the manuscript and its materials. The website page at `https://51toko.com/research/interest-free-capture/` is an index entry that links here; it does not host a separate copy.

## Contents

| Path | What it is |
|---|---|
| `manuscript.md` | The manuscript. |
| `manuscript.pdf` | Same text, rendered. |
| `dataset/p2c_ballot_coding.csv` | Coded ballot-level dataset (18 ballots). |
| `dataset/p2c_appendix_lines.jsonl` | Appendix line index used for line-level citation. |
| `dataset/verify.py` | Verification script; recomputes the reported counts from the CSV. |
| `dataset/README.md` | Dataset documentation, codebook, and provenance notes. |
| `dataset/SHA256SUMS.txt` | Hashes for the dataset files (as published on Zenodo). |
| `SHA256SUMS.txt` | Hashes for every file in this repository. |
| `CITATION.cff` | Citation metadata. |

Not included: the raw message corpus the ballots were drawn from, peer review tickets, and the project's internal ledger. Those are working materials, not evidence for the claims made here.

## How to check the numbers

```
cd dataset
python verify.py
```

The script reads `p2c_ballot_coding.csv` and prints the counts reported in the manuscript. It does not depend on network access or on any file outside this directory.

To check that the files are the ones published:

```
sha256sum -c SHA256SUMS.txt
```

## Data

The dataset is deposited at Zenodo: [10.5281/zenodo.25717394](https://doi.org/10.5281/zenodo.25717394).

Three identifiers are in play and they are not interchangeable.

| DOI | Covers |
|---|---|
| `10.5281/zenodo.25717394` | the **dataset** |
| `10.5281/zenodo.25749872` | **this text, all versions** — resolves to the latest release; use this one to cite the work |
| `10.5281/zenodo.25750237` | the `v1.0.1` archive only — fixed to that snapshot |

The version-specific DOIs differ per release (`v1.0.0` is `10.5281/zenodo.25749873`); the concept DOI does not change, which is why the citation above uses it.

## Conflict of interest

The author is the operator of the system reported in this study: the multi-agent system, its session protocols, its ledger, and its seating arrangement were designed, run, and observed by the author. This is a non-financial conflict of interest and is disclosed here. No financial conflict of interest exists; the author received no funding for this work.

## License

Text (`manuscript.md`, `manuscript.pdf`, `README.md`, dataset `README.md`): CC BY 4.0 — see `LICENSE`.
Code (`dataset/verify.py`): MIT — see `LICENSE-CODE`.

## Citation

See `CITATION.cff`.

> Zhou, Y. (2026). *Interest-Free Capture in AI Agent Institutions: Slot Stacking and Procedural Self-Certification in a Heterogeneous, Separately-Seated Multi-Agent Team*. Self-archived preprint. https://doi.org/10.5281/zenodo.25749872
