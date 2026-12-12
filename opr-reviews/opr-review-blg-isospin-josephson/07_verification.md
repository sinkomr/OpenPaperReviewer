# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method (phases 0-7) ran in one agent, as SKILL.md allows. The checks below were done by re-opening each source and recomputing from scratch, but by the same agent that wrote the review.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Dynes and Fulton, PRB 3, 3015 (1971) | metadata | could not open (APS page behind a browser challenge) | none | keep as unverified; used only for the method description in E-05, E-06 and Topic 4; no verdict rests on it |
| C-010 | Ambegaokar and Halperin, PRL 22, 1364 (1969) | metadata | could not open (same) | none | keep as unverified; used only for method context in A-06; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004 (full text, arXiv versions); C-005, C-006, C-007, C-008 (abstracts, arXiv API) (8 sources). For each, the record was confirmed by `scripts/verify_citations.py` on `citations.json` (10 of 10 records match; no notices). The supporting quotation was located in the opened text, and the statement the review attaches to it was re-read against that text:
- C-001: "one (or possibly more) smaller Fermi surfaces" (PIP1); PIP1 adjoins IF1; PIP2–Sym12 boundary shifts with B∥; ℓmf ≈ 5 µm. Matches D-06, D-07, B-01, C-06, G-02 usage.
- C-002: SP-IVC promoted by Hund's coupling in no-SOC HF diagrams; the "PIP" label does not occur in the text (grep). Matches D-05 usage.
- C-003: fringe-merging at each node with Zeeman coupling; system is HgTe in an in-plane field. Matches C-01, C-04 usage.
- C-004: Ic ∝ |cos(eΦ/ħ) + f| from inter-edge transmission. Matches E-04, E-05 usage.
- C-005: BLG/WSe2, intrinsic superconductivity from an IVC parent, weak in-plane field. Matches G-04 usage.
- C-006, C-007, C-008: abstract statements as quoted; used only as benchmarks for P-42, P-44, P-45.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-06 (EJ for Ic = 1 nA) | 3.3 × 10⁻²⁵ J, 24 mK | 23.8 mK | ħIc/2e = 1.0546e-34 × 1e-9 / 3.204e-19 = 3.29e-25 J; / kB = 0.0238 K | yes |
| A-01 (Fraunhofer field scale) | ≈ 1.5 mT | 1.48 mT | Φ0/(2 µm × 0.7 µm) = 2.068e-15 / 1.4e-12 T | yes |
| C-03, synthesis 3.2 (QW estimate) | Q ≈ 1.1-1.6 × 10⁸ m⁻¹; QW ≈ 34-47 rad ≈ 11-15π | f = 0.85: Q = 1.12e8, QW = 33.6 rad = 10.7π; f = 0.95: Q = 1.58e8, QW = 47.3 rad = 15.0π | kF,i = (4π f_i n)^½, n = 3.5e15 m⁻², W = 300 nm | yes |
| C-03 (S8 majority radius) | ≈ 2 × 10⁸ m⁻¹ | 2.03e8 m⁻¹ | 0.5 × (0.1 / 2.46 Å) | yes |
| G-02, synthesis 3.2 (Sharvin) | N ≈ 123 + 52 = 175; R ≈ 150 Ω | N = 123.1 + 51.7 = 174.8; R = 147.7 Ω (f = 0.85); 161 Ω (f = 0.95) | N = Σ kF L/π with L = 2 µm; R = (h/e²)/N | yes |
| C-01, synthesis (L/W) | 6.7 and 2.9 vs 2.5 | 6.67, 2.86 | 2/0.3, 2/0.7 | yes |
| E-05 (peak positions) | ±0.55 µm, ~0.45 µm inside each end | 1.1/2 = 0.55; 1.0 − 0.55 = 0.45 | lead ends at ±1 µm (2 µm lead) | yes |
| Synthesis Appendix A counts | 12 / 20 / 8 / 1 / 0 of 41 | same | counted from claims.json | yes |

## 3. Quotations

All 41 claim texts in `claims.json` were compared with a non-layout `pdftotext` extraction of the PDF after normalizing whitespace and punctuation. 38 matched directly. Three (A-03, B-02, D-01) are interrupted in the extraction by a page break or figure text. They were checked by hand against the layout text and the page images and are verbatim. E-01 uses "(...)" for the omitted parenthesis "(i.e. they appear as sharp vertical lines in Fig. 4d)". E-06 writes the exponent as "10^11", where the PDF has a superscript. Seventeen short quotations from the paper used inside scrutiny blocks and the synthesis were also checked by string search, e.g. "fully developed in Ref. 7", "atomically smooth", "across the IF side", "almost the entire PIP2 state", "underestimates Ic by ∼ 1.6", "single-valley ferromagnet", "arXiv:XXX.XXXX", "Fig. 3c". All were found. Locations were spot-checked against the page images (p.2-5, p.10-14).

## 4. Consistency

The verdict, severity and confidence of every claim were compared programmatically between the scrutiny blocks (source of `claims.json`) and Appendix A of the synthesis. No differences. Group summaries were recounted: A 3/3/1, B 3/2/0, C 2/3/2, D 1/6/0, E 0/2/3 + 1 Contradicted, F 3/1/1, G 0/3/1 (Supported/Partially/Unsupported). Totals 12/20/8/1 agree with Appendix A.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-03 (Major) | The lobe-merging shape is specific to finite-momentum pairing [36]. It tracks the PIP1 boundary systematically across many D (Fig. S5), which non-uniform current would not obviously do. | yes, in C-03: this is why the verdict is Partially Supported rather than Unsupported; the π phase itself is still not shown and non-uniform alternatives are not tested at that edge | none |
| C-04 (Major) | Passing one node from a 0 junction gives a π junction by definition. | yes, in C-04: true only while QW < 3π/2. The paper gives no Q; the reviewer estimate (assumption-laden, stated as such) puts the interior many nodes deep | none; confidence kept Medium because the estimate assumes circular Fermi surfaces |
| B-01 (Major) | The RN map closely resembles [45]; the labels are standard in the field. | yes, in B-01: resemblance is accepted as a tentative assignment, so Partially Supported | none |
| B-04 (Major) | The pattern evolves with the phase boundaries, so the current must sample the polarized bulk. | yes, in B-04 (alternative 3): accepted as the strongest point, not a demonstration | none |
| C-01 (Major) | The model is illustrative; the merging is generic. | yes, in C-01: the shape is generic for concentric surfaces ([36]); device geometry and PIP1's own Fermi surfaces are untested | none |
| D-01 (Major) | The time-reversal argument is exact within the model. | yes, in D-01 and F-04: the argument is accepted (F-04 Supported); D-01 is conditional on C-03 | none |
| D-02 (Major) | MoRe edge contacts are high quality, so valley mixing is negligible. | partly: no measurement of interface valley mixing is given in the paper. The review asks for one rather than assuming either way | none |
| D-03 (Major) | The paper itself mentions FSP as a third option. | yes, in D-03 | none |
| G-02 (Major) | hBN-encapsulated BLG is known to be clean, with ℓmf ≈ 5 µm in [45]. | yes, in G-02: recorded as plausibility. The claim is about this device, for which nothing is shown | none |
| G-01, G-03, G-04 (Major) | These are framing and outlook statements. | yes: each is judged as written and given a narrower strongest reading | none |
| E-05 (Contradicted, Minor) | If the even-odd pattern has an h/e component, the h/2e Dynes-Fulton inversion halves the separation, so the peaks at ±0.55 µm correspond to edges at ±1 µm. | yes, in E-05: the review makes this argument itself. It means the reconstruction as presented does not show edges and is not independent support. The sentence judged says the reconstruction "suggests" edges, and Fig. 4c does not show that | none; confidence Medium |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 was first drafted as Contradicted, on the reading that the low-density neighbour of PIP1 is IF. A zoomed view of Fig. 1e-f and the strong supercurrent at n ≈ -2.4 in Fig. 4d showed that the neighbouring phase at D = -1.2 V/nm is not identified, and may be less polarized. | Verdict set to Unsupported, Minor, with both readings given. This was done on the merits of the figures, before the file was finalized. | 03_scrutiny/group_C.md | C-06 | yes (Contradicted → Unsupported, during Phase 3) |
| 2 | E-05 listed E-06 under blocked-by, although E-05 fails on its own evidence (Fig. 4c) | blocked-by removed | 03_scrutiny/group_E.md | E-05 | no |
| 3 | Registry header and progress note said 40 claims; there are 41 | changed to 41 | 02_claims_registry.md | none | no |
| 4 | Synthesis lacked section 5 (Concerns raised at intake) | added "Not applicable: standard review" | 06_synthesis.md | none | no |

Final sweep: no source was marked as an error, so there was nothing to remove. A search of every phase file for citation ids found only C-001 to C-010, all present in `citations.json`.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-009 (Dynes and Fulton 1971): cited as the standard current-density inversion method in E-05, E-06 and Methods Topic 4. These verdicts rest on Fig. 4c and SI VI of the paper, not on C-009.
- C-010 (Ambegaokar and Halperin 1969): cited as the standard thermal-fluctuation model in A-06. The verdict rests on Fig. S2 and SI III.
