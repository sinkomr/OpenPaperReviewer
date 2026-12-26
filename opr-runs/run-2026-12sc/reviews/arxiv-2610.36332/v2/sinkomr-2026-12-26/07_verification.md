# Verification log

Done in a fresh context: yes
Web access: yes

Record lookup: `verify_citations.py` returned 10 matches of 10 (titles flagged "not found" differ only by markup and were compared by hand). Each recorded supporting quotation was matched mechanically against the text of the downloaded arXiv PDF: 10 of 10 found. Passages behind Critical and Major findings (C-001 to C-007) were also re-read for the statement attached to them.

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources). All were read as arXiv versions.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | η = −33% at 0.3 µV | −32.7% | (7.5 − 14.8)/(7.5 + 14.8); threshold matches the arrows of Fig. 1(b) | yes |
| C-01, I-3 | 31, 15, 7, 4% at 0.5, 1, 2, 3.8 µV | 31.3, 14.9, 7.0, 3.7% | (8.1−15.5)/23.6; (12.0−16.2)/28.2; (14.6−16.8)/31.4; (16.3−17.6)/33.9, on the digitization of Fig. 1(d) | yes |
| B-04, I-1 | main step at 1.72 K near 34.0 T | 34.0 T | Fig. 2(b) inset at 600 and 300 dpi: 14 → 21 µΩcm (33.0–33.7 T), flat to 33.85 T, 21 → 33 (33.9–34.4 T) | yes |
| F-01 | Δ(0) = 3.54; q ≠ 0 for 32.82–34.6 T | 3.540; 32.82–34.64 T | independent minimization of Eq. (1), q solved exactly, M on a 10⁻⁵ grid | yes |
| F-01 | no finite q for γ2 = −33 or weaker; narrower at −50; to 30 T at −99 | none at −20, −33; 33.01–34.27 T at −50; 30–36 T at −99 | same code, scan 30–36 T | yes |
| F-01 | M ≤ 0.14 against about 0.7; q = 0 for negative H | 0.141; 0.70–0.72; q = 0 | same code; for M < 0 the q² coefficient 1 − 66M is positive | yes |
| F-02 | normal-state jump near 32.5 T | 32.50–32.52 T | global minimum of F_M | yes |
| F-03 | model η ≈ 1 at 32.8 T, zero near 34.6 T | same | Fig. 4 inset at 400 dpi | yes |
| F-04 | SC ends at 34.65 T | 34.65 T (ground state); 35.58 T (metastable low-M branch) | same code; low-M branch energies −5.00 at 34.7 T and −4.48 at 35.5 T match Fig. 7(e, f) | partly: see corrections |
| D-01 | 28 against 24 µV (1.4 K); 36 against 28 µV (34 T) | consistent | read from Figs. 2(a), 5 | yes |

## 3. Quotations

Claim texts were matched against the paper's text by `build_claims.py`: 29 exact, 4 as words only (C-01, C-07, E-04, F-06), 0 not found, of 33. The four were compared by hand; they differ only in line breaks, spacing and symbols in the text extraction. Quotations used in B-04, B-06, C-09 and F-03 were checked against §II, App. A and App. B; all are verbatim.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` were brought into line after the corrections below; `claims.json` is built from the registry and the blocks. No verdict, severity or confidence differs between them; `validate_review.py` passes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The transition is broadened; the caption says it "starts" at 33.0 T; hysteresis or temperature could shift Hm | partly | answered with evidence (second step; §II "around 34 T"; hysteresis 0.25 T and weak T dependence in C-002). Sweep direction is not given in the paper | — |
| B-06 | Mixed-phase window from 33.0 T hosts superconductivity | partly | answered with evidence: no probe of polarized volume | — |
| C-01 | The Fig. 1(b) arrows define an onset criterion just above noise | no | answered with evidence; kept Major | — |
| D-01 | 33.0 T, 4 K, 0 T and 38 T are reciprocal | yes | none | — |
| D-02 | Reciprocity at 33.0 T rules out a geometric asymmetry | yes, not explicitly | answered with evidence: rules out only a field-independent one; narrower form does not exclude extrinsic pinning, so Critical kept | — |
| E-01 | Geometry or contacts may select the sign of a spontaneous breaking; extrinsic and intrinsic can coexist | no | answered with evidence; wording on "never reverses" corrected to "between subsequent sweeps" | — |
| E-02 | Domains also give nonuniformity | no | answered with evidence: neither is observed | — |
| E-03 | §V says imaging is needed to conclude | no | answered: title and abstract do not carry the caveat | — |
| E-04 | Ranking is relative to earlier surface signatures | yes | none | — |
| F-01 | §III states γ2 must be sufficiently negative and ∆ may be multicomponent | partly | answered with evidence; triplet and parity still not computed, Major kept | — |
| F-03 | App. B: barrier hopping lowers η near onset | no: the review said it could not give a rise from zero | verdict changed to Unsupported, severity lowered to Minor | App. B (p. 7): hopping below Jc−, "one thus expects η to be large but below its perfect value". Taken to its end it would suppress η at the onset. The abstract claims only that the model "can stabilize" an FFLO state, which this leaves standing |
| C-09 | V(J) at 34 T changes from resistive (0°) to zero-voltage (10°), as a rising Hm would give | no | verdict changed to Partially Supported, severity lowered to Minor | Fig. 5(a), 0°, 5° and 10° panels; no headline conclusion rests on tracking |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-07 misread App. D: the four irreps are two pairing and two momentum irreps, not including M | Finding withdrawn | group_F, synthesis, extraction note | F-07 | Contradicted/Cosmetic → Supported |
| 2 | F-04 ignored that the Fig. 7 branch keeps superconducting solutions to about 35.6 T | Narrowed to "metastable only, not stated" | group_F, synthesis | F-04 | Contradicted → Partially Supported |
| 3 | F-03 said barrier escape cannot give a rise from zero | Block rewritten; removed from Major problems | group_F, synthesis | F-03 | Contradicted/Major → Unsupported/Minor |
| 4 | C-09 missed the angle dependence visible in Fig. 5(a) | Block rewritten; removed from Major problems | group_C, synthesis | C-09 | Unsupported/Major → Partially Supported/Minor |
| 5 | Redrawn figure hid the flat part of the 1.72 K trace (33.65–33.9 T) behind a gap | Figure redrawn, caption updated | figures, synthesis | B-04, B-06 | no |
| 6 | Authors' likely replies not addressed | Added to the blocks and synthesis | groups B–F, synthesis | B-04, B-06, C-01, D-02, E-01 to E-03, F-01, F-02 | no |

Final sweep: no source was marked as an error. A search of the phase files for the withdrawn F-07 finding and the old F-03, F-04 and C-09 verdicts found no remaining use, apart from this log.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened; the priority claim C-02 rests on a limited web search; refs. [34], [39], [70] and [84] were not read and no verdict rests on them.
