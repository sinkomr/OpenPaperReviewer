# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all 13 entries were looked up with verify_citations.py: 12 match; C-013 differs only in the year (the reference text for an erratum was first written without one; the record gives 2026, now included). Sources behind the Major findings and the Contradicted verdict were checked in the copies of the arXiv texts saved during the review (C-001 read at its conclusion, Sec. IV and App. A). Other quotations were matched mechanically against those copies.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Klimov et al. 2018 | full_text | error (quotation not verbatim: "(TLS)" inserted) | other | quotation replaced with the source's wording |
| C-008 | Burnett et al. 2019 | full_text | error: the review said it reports no non-exponential decay; it reports revivals and T1 switching within a trace | unsupported | statement corrected; C-06 re-judged |
| C-011 | Pop et al. 2014 | metadata | could not open (not opened) | — | stays unverified; no verdict rests on it |
| C-012 | Publisher correction on the record of C-008 | metadata | could not open (not opened) | — | added to the table; described as a volume-wide publisher correction |
| C-013 | Erratum to Peruzzo et al. | metadata | could not open (not opened) | — | added to the table; no claim uses it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-009, C-010 (8 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 (B-01) | Qi/Qc ≈ 19 | 19.0 | 1.65e6 / 87e3 | yes |
| I-1 | 5% leakage comparable to internal loss | 5.7e-7 against 6.1e-7 | 0.05/87e3; 1/1.65e6 | yes (order of magnitude) |
| I-1, B-01 (Fig. 6, enlarged at 400 dpi) | maxima about 1.0, 1.5, 0.75, 2.0, 1.05e6; 4.08 GHz below 1e6 | same | panel reading | yes |
| I-2 (C-07) | mean 82 µs | 81.7 | (103+78+64)/3 | yes |
| C-10 | 7.7 fF | 7.65 fF | 9.8 × 8.854e-12 × (420e-9)² / 2e-9 | yes |
| C-10, C-11 | tan δ 1.3e-4 (7.65 fF), 1.1e-4 (8.8 fF) | 1.32e-4, 1.14e-4 | 1/(4.47e6 × C_J/(50 × 90 fF)) | yes |
| C-05 (digitized Fig. 3c, script rerun) | two exponentials rms 0.0143, Eq. (5) 0.0144 | 0.01431, 0.01440 | least squares, unweighted | yes |
| C-04 (Fig. 3b refit) | T̃qp ≈ 169 µs, TR ≈ 411 µs | 169.0, 410.6 | same script | yes |
| B-07 | <n> = 1.01 at -153 dBm | 1.01 | 2 Ql² P/(Qc ħω²) | yes |
| C-02 | Q = 3.88, 3.97, 4.47e6 | same | 2π f T1/e | yes |
| C-01 | χ agrees within a few per cent | -1.16, -0.37, -0.99 MHz | 2g²Kt/(Δ(Δ+Kt)) | yes |

## 3. Quotations

All 27 claim texts were matched against the paper. Corrected in the registry and blocks: line-break hyphens dropped by extraction ("Dolanbridge", "Fockstate", "bosonicqubit" now hyphenated) and flattened exponents (now written 10⁶, 10⁻¹, 10⁻⁴). build_claims.py still reports 5 as words only (B-06, B-08, C-02, C-11, D-01: superscripts, symbols, hyphenation) and 4 as not found (A-05, C-01, C-07: restored hyphens; B-02: a figure interrupts the sentence in the extraction). These were compared with `pdftotext -raw` output; the differences are of those kinds only.

## 4. Consistency

Verdicts, severities and confidences agree between blocks, synthesis table and claims.json after the changes below. claims.json was built from the registry and blocks. The registry's coverage table mapped Conclusion 7 to A-03, but that sentence makes no robustness claim; the mapping is corrected to A-02, D-02.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | Sec. III A states that over-coupling increases the uncertainty; the same-chip CPW and the time-domain Q support low loss | partly (time domain) | CPW point added to I-1; severity kept, since the abstract and Sec. IV state Qi > 10⁶ without the caveat | — |
| C-07 (Major) | "Approximately 100 µs" describes the trace of Fig. 3d (device A) | yes: Table I, in the block | none: the conclusion presents it as a general result and B and C give 78 and 64 µs | — |
| A-03 (Major) | Robustness is a known property of the bridge-free technique; Sec. I says only "potentially"; App. B reports high yield | partly | block now notes the Sec. I hedge; kept, since the abstract states robustness without it and no yield is given | — |
| C-05 (was Major) | Secs. I and IV claim only consistency with, and a contribution from, quasiparticles | yes (hedged wording noted) | severity lowered to Minor | Sec. IV "suggesting a contribution from non-equilibrium quasiparticles"; Sec. I "consistent with the influence of quasiparticle dynamics". Removing the preference over TLS leaves every conclusion as written |
| D-01 (was Major) | The paper offers the environment only as a possibility; poor shielding lowered Qi (App. E 1) | partly | severity lowered to Minor | Sec. III B "which may be attributed to differences in their coupling"; Sec. IV "suggest". The measured Qi and Q and the conclusions on them do not depend on the explanation |
| C-10 (Contradicted, Minor) | A different d or area was used | yes: the stated inputs are what is tested, and the loss-tangent bound matches 7.65 fF | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Burnett et al. said to report no non-exponential decay | Source reports it; C-06 rewritten | 03_scrutiny/group_C.md, 04_references/ref_45.md, ref_44.md, 06_synthesis.md, citations.json | C-06 | yes: Partially Supported (Cosmetic) to Supported, confidence Medium. The claim is a survey of prior work and the cited set supports it; one reference reporting only fluctuations does not narrow it |
| 2 | Klimov quotation not verbatim | replaced | 04_references/ref_44.md, citations.json | C-06 | no |
| 3 | C-05 severity | Major to Minor; issue moved from 3.2 to section 4 | 03_scrutiny/group_C.md, 06_synthesis.md | C-05 | severity only |
| 4 | D-01 severity | Major to Minor; issue moved from 3.2 to section 4 | 03_scrutiny/group_D.md, 06_synthesis.md | D-01 | severity only |
| 5 | Extraction artefacts in claim texts | hyphens and exponents restored | 00, 02, 03 files | A-05, B-01, B-08, C-01, C-02, C-07, C-11 and B-06 | no |
| 6 | Coverage table and headline note overstated where robustness is claimed | corrected | 00_extraction.md, 02_claims_registry.md, 03_scrutiny/group_A.md | A-03 | no |
| 7 | Notice on ref. [45] not identified | described as a publisher correction, not opened | 01, 04, 06, citations.json | — | no |
| 8 | "uncertain by a factor that grows with the coupling" | "by an amount that grows" | 06_synthesis.md | B-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (listed for the quasiparticle model; the model's form was confirmed from C-004); C-012 (the statement that ref. [45] carries a publisher correction, from the record only); C-013 (mention of an erratum in the reference triage).
