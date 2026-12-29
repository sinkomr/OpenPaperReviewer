# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the output files, the paper, the sources and the earlier figure-reading scripts, not the reasoning that produced the review)
Web access: yes

## 1. Sources

No source has the result error or could not open among those checked. C-012 (Kalinikos and Slavin) stays unverified: record only, not opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-013 (12 sources).

- `verify_citations.py`: 13 of 13 records match (C-006 title to be compared by hand: the reference and record agree).
- C-004 to C-011 (except the unopened ones) and C-013: the recorded quotation was matched mechanically in the downloaded preprint. C-001 to C-003 rest on the abstracts recorded in Phase 4, which were not fetched again.
- C-004 was described in the synthesis as a strain at which "SAW experiments" work. The 5e-5 is a micromagnetic-simulation value in an experimental and numerical study. Wording corrected; the source itself stands.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, control strain | 0.99e-3 | about 1e-3 | figure image of Fig. 4(g)-(i) against its right axis; vector-path read not repeated for this value | yes |
| B-05, energy ratio | 1/10 | 1/10 | (1e-3)^2 / (10 x (1e-3)^2) | yes |
| B-05, scaled control | 1.5e-2 | 1.49e-2 | 4.7e-3 x sqrt(10), linear | yes |
| A-10, field per harmonic | 13.7 mT | 13.66 mT | 2 x 8.8e6 x 1e-3 / 1.288e6 | yes |
| A-10, static tilt | 8.4e-3 | 8.4e-3 | 13.7 / (1618.6 + 9.5) | yes |
| A-10, factor | 15-25 | 16-35, median about 22 | independent linear LLG estimate, ten harmonics, three fields, against a new least-squares decomposition of the vector paths | range restated |
| A-05, f at k to 0 | 3.58 GHz | 3.58 GHz | 28.02 x sqrt(0.010 x 1.629) | yes |
| A-05, crossing II | 830 rad/µm, 450 GHz | 824 rad/µm, 446 GHz | same dispersion with exchange, against 3.4 km/s | yes |
| C-04 | about 2 pi | 6.3 | 7.917 µm / 763 m/s = 10.4 ns = 2 pi x 1.65 ns | yes |
| C-01, expected length | about 5 µm | 5.1 µm | (3.4 - 0.314) km/s x 1.66 ns | yes |
| F-01 / methods, strain ratio | 1e2 to 1e3 | 20 to 1000 | 1e-3 / 5e-5; 1e-3 / 1e-6 | no; corrected |
| Fundamental wavelength | 9.6 µm | 9.600 µm | 3400 / 354.167e6 | yes |
| Lorentzian lifetime | 1.385 ns | 1.385 ns | 1 / (pi x 229.8 MHz) | yes |

## 3. Quotations

`build_claims.py --paper all.txt`: 36 of 38 claim texts found exactly. A-05 (Fig. 1 caption) and E-03 (hyphenation in "floating-electrode") were checked by hand and are verbatim. Paper phrases added in this phase were matched against the paper's text.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis appendix was updated to match. B-05 is no longer marked headline in the registry and block.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 (Critical) | The response is linear, so rescaling a single-frequency control does not make it pulsed; the contrast in shape stands. | partly | severity lowered to Major; marked not headline (a premise of the headline result B-04). Verdict unchanged. | Sec. II B ("predominantly linear") and suppl. Sec. SV (coherent sum): the headline contrast holds without the energy qualifier. |
| A-05 (Contradicted, Minor) | Fig. 1 only illustrates two crossings, and they exist. | yes | none: the page image shows a main curve near 1.6 GHz against an inset near 3.6 GHz | — |
| A-10 (Contradicted, Major) | The plotted strain is exactly as stated; the mismatch could lie in B2, Eq. (4) or a normalisation. | no | verdict lowered to Partially Supported; severity stays Major | Fig. 4(d)-(f): the strain curve has 1e-3 per harmonic. The amplitude of the drive that acted on m is still not established. |
| B-03 (Major) | Any periodic pulse train gives a periodic pattern; within each period the envelope falls behind the pulse. | no: the review treated periodicity as evidence against a wake | verdict raised to Supported | Fig. 4(e): envelope about 9e-3 just behind the pulse, about 3e-3 at 6.5-8 µm; Fig. 4(h) has no such envelope. |
| B-06 (Contradicted, Major) | The shape contrast does not depend on this clause. | yes | verdict unchanged; severity lowered to Minor | Sec. II B and suppl. Sec. SV: in the linear regime the shape is independent of amplitude. |
| B-09 (Major) | The paper says "evidence rather than proof", and a trailing wake is what a fast source with slow waves leaves. | no | verdict Partially Supported; severity Minor | Sec. IV ("rather than a proof that separates the two") and Sec. I A (complementary descriptions): the matching conclusion (B-02) stands. |
| C-01 (Major) | The supplement already says the length is shaped by window and transients and is not vg x tau. | partly | severity re-tested, stays Major: the main text and Sec. IV give the number without the caveat | — |
| E-02 (Major) | The paper claims only a "basis" and says phase control is still required. | no | severity lowered to Minor | Sec. II B ("basis") and Sec. III C ("for developing"; "controlled phase relationship"). |
| F-01 (Major) | The claim is "in principle", and drive amplitude is named as a key parameter. | no | severity lowered to Minor | Sec. III C (claim wording) and Sec. IV (drive amplitude among "key parameters"). |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Periodicity was read as showing no decaying wake | Argument removed; verdict revised | group_B, 05, 06 | B-03 | Partially Supported to Supported |
| 2 | B-08 rested on the same argument | Re-judged | group_B, 06 | B-08 | Partially Supported (Minor) to Supported |
| 3 | B-09 overstated that the wake adds nothing and ignored the paper's caveat | Re-judged | group_B, 06 | B-09 | Unsupported (Major) to Partially Supported (Minor) |
| 4 | A-10 called the strain statement contradicted although the plotted strain matches it | Re-judged; linear estimate added | group_A, 05, 06 | A-10 | Contradicted to Partially Supported |
| 5 | Severity of B-05 | Major; not headline | registry, group_B, 06 | B-05 | no |
| 6 | Severities of B-06, E-02, F-01 | Minor | groups B, E, F, 06 | B-06, E-02, F-01 | no |
| 7 | C-01 text relied on periodicity and omitted the supplement's caveat | Reworded | group_C, 06 | C-01 | no |
| 8 | Strain ratio and "SAW experiments" wording for C-004 | Corrected | 05, 06, group_F, citations.json | F-01 | no |
| 9 | Doubled "et al." in the sources table | Fixed | 06 | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-012 (Kalinikos-Slavin formula), used from recollection in A-05, B-01 and the methods check of the dispersion. A-05 does not depend on it alone: the paper's inset and supplement show the same disagreement with Fig. 1. C-001 to C-003 were read as abstracts only.
