# P2-C dataset — ballot coding and hashed excerpt lines

Companion data for *Interest-Free Capture in AI Agent Institutions*.

This package is keyed to two things only: the excerpt lines printed in the paper's Appendix A, and the four totals reported in Section 5.1. It carries no manuscript draft number, so it stays correct across later manuscript revisions; if the paper is revised, the twelve hashes and the four totals above are what should be re-checked, not this file.

This package is deliberately minimal. It contains **only coded fields and already-published excerpt lines**. It contains **no raw messages, no session logs, no identifier strings, no file paths, and no instance names**.

## Files

| File | Contents |
|---|---|
| `p2c_ballot_coding.csv` | 18 rows × 9 columns: coded fields for the 18 valid review ballots |
| `p2c_appendix_lines.jsonl` | the 12 excerpt lines quoted in Appendix A, each with its `sha256` first 16 hex characters |
| `verify.py` | recomputes the 12 hashes and the ballot-field totals; exits non-zero on any mismatch |
| `SHA256SUMS.txt` | file-level SHA-256 of the CSVs/JSONL above |
| `README.md` | this file |

## How to reproduce the paper's numbers

```
python verify.py
```

Expected output: twelve `OK` lines, then

```
ballots: 18 | writer: 14 | dispatcher: 16 | convergence: 0 | self-vote: 0
```

These five totals are the arithmetic behind §5.1 (writer 14/18, dispatch 16/18, convergence 0/18, self-vote 0/18, all 18 valid).

## How the hashes are computed

For each line in `p2c_appendix_lines.jsonl`, the stored `sha256_16` is the first 16 lowercase hex characters of `SHA-256(text.rstrip())`, where `text` is the excerpt as printed in the paper **after** two removals: the bold item tag (e.g. `**A1 (E1).** `) and the trailing `` `sha256:` `` marker. Ellipses and quotation marks inside the text are part of the text and are not removed.

This is the same rule stated in the paper's Appendix A. If you recompute from the paper's own lines, you must apply exactly these removals; if you recompute from this JSONL, the text is already in the post-removal form.

## Columns (codebook)

| Column | Values | Meaning |
|---|---|---|
| `id` | `B01`–`B18` | row label, assigned by us in ascending original ballot order; not traceable to any other numbering used in the paper |
| `f1_criterion_hard` | 1 / 0 | the criterion the ballot applied was a discrete requirement (1) rather than a weighing standard (0) |
| `f2_basis` | `discrete` / `contiguous` | basis actually used in reaching the judgment: a discrete fact check, or a continuous trade-off |
| `f3_writer` | 1 / 0 | the reviewed party authored the criterion defining that review |
| `f3_dispatcher` | 1 / 0 | the reviewed party dispatched the ballots |
| `f3_convergence_author` | 1 / 0 | the reviewed party authored the convergence document |
| `f3_review_coverage` | 1 / 0 | the reviewed party's own conduct fell inside the scope of review |
| `f4_self_vote` | 1 / 0 | voter and reviewed party are the same party |
| `f5_reason_type` | `procedural` / `efficiency` / `performance` / `none` / `other` | category of the stated reason |
| `f6_evidence_outcome` | `not_established` / `partly_upheld_retained` | whether specific violation evidence was (partly) found, and whether the holder stayed |

## Anonymisation we applied

1. Instance names removed from all rows (the paper's acknowledgements name the participating instances; this dataset does not map any row to any instance).
2. Source citations in the working coding sheet (file names, line ranges) removed entirely.
3. Original ballot numbers replaced by `B01`–`B18` in ascending order, so the ordering carries no information beyond sequence.
4. Sentence fields dropped; only categorical codes retained.
5. Output scanned for instance names, vendor names, personal names, phone numbers, filesystem paths and identifier-pattern strings; scanner returned no hits at build time.

## What we deliberately do not publish

- The raw message ledger (≈9.6k records) and any excerpt not already printed in the paper.
- Any per-ballot attribution to an instance, and any mapping between instances and functional seats.
- Session logs, memory files, and internal documents.

Those exist and are attested by hashes inside our own records; they are not distributable without disclosing third-party content and non-public operational detail.

## License and citation

Data and code: CC BY 4.0. Cite the paper and this package together. If you reuse the coding scheme, cite the paper's §5.1 definition of the four slots rather than this README alone.

*Built 2026-12-28. If any file here changes, `SHA256SUMS.txt` changes with it, and the package zip must be rebuilt; the paper embeds no file-level hash, so a data-only re-issue implies no paper revision.*
