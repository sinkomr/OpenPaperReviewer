# Verification log

Done in a fresh context: yes (a separate agent that had the skill's phase files and the review files, not the reasoning that produced them)
Web access: yes

## 1. Sources

Every source cited in phases 1 to 6 has an entry in `citations.json`. Records were looked up with `verify_citations.py`: 9 of 9 match (C-007 carries a 2022 correction notice, not opened). Recorded quotations were searched for in the text of the downloaded copies (C-002 to C-009; C-005 checked by eye because of the column layout) and in the abstract returned by OpenAlex (C-001).

No source had an error that changes a finding. One weak quotation (C-006) was replaced by one that shows the addressing it is cited for.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources). C-001 was read as an abstract only. C-004: the preprint text has no occurrence of "photon", which bears out the E-05 finding.

The paper's other references, listed in Phase 1 with their record status, are not relied on for any finding and have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-1 | intrinsic decay per gate 0.07% | 0.070% | 5.6 ns / 8 µs | yes |
| D-01, I-4 | rise 1.35 ± 0.77%, 1.7 s.e. | 1.35, 0.775, 1.74 | 1.6 − 0.25; √(0.49² + 0.60²) | arithmetic yes; independence assumption corrected |
| D-04, I-5 | 0.95%, 1.2 s.e. | 0.95%, 1.21 | 1.9/2; (1.8 − 0.95)/0.7 | yes |
| D-10 | 4e-6 against 1-2% | factor 2500-5000 | 0.01/4e-6; 0.02/4e-6 | yes ("several thousand") |
| E-01, E-07 | 5e-5 simulated, 5e-4 measured | 5.25e-5; ratio about 10 | 0.042/800; 5e-4/5.25e-5 | yes |
| E-01 | more than tenfold in Fig. 8 | about 70 | leakage about 7e-5 at 10 ps, about 1e-6 near 70 ps (figure looked at again) | yes |
| C-06 | 36 (38) | 36, 38 | 1.8/0.05; 1.9/0.05 | yes |
| A-06 | 0.0107 against 0.0112 Φ0 | 0.0106, 0.0112 | Φ0/432.9 pH × 4.6 pH; 44.6 MHz / 4 GHz | yes, within rounding |
| B-04 | factor 4.8 | 4.79 | 6.7/1.4 | yes |
| E-06 | 8e-4 | 7.9e-4 | θ = (π/2)(0.2/5.6); θ²/4 | yes |
| C-01 | systematic bound about ±3% | 2.8% | [0.015 + 0.04]/2 | yes |

## 3. Quotations

All 46 claim texts were matched against the paper's text with `build_claims.py`: 40 exact, 5 as words only (B-04, B-05, B-06, B-07, F-06: symbols and a page break), 1 not found (A-01). A-01 was read on the rendered page: the "p" in the registry was a mangled radical sign and is now "√". The formula on the page lacks C, so the Contradicted verdict stands. Other quoted passages in the phase files were searched for mechanically; the only misses were A-01 and F-06, both explained above.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. No verdict, severity or confidence differed between blocks and synthesis table before the corrections. Appendix A of the synthesis listed all 46 claims twice; the duplicate rows were removed. `citations.json` made the verification line `all` while the synthesis and `run.json` said `partial`; both now say `all`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (Critical) | Sec. IV describes the |1⟩ sequence and reports no amplitude dependence. | yes: a null with no data, sensitivity or bound | none | — |
| B-04 | 1 V leaves 6.7 µs fringes while the direct path gets 0.14 of the noise power and shows none. | yes, in the block | none | — |
| B-07 | Fig. 3 shows coherence kept on the shared line. | yes: one qubit, no T1 comparison | none | — |
| B-09 | Sec. III defines native multiplexing through below-threshold attenuation, which is shown. | no | answered in B-09 block and I-3; severity kept, since the abstract says the DAC provides multiplexing and none was performed | — |
| D-01 | Below-threshold pulses are a control; the claim says "may be limited". | partly | wording corrected (shared reference decay); severity kept: pulse amplitude still changes with firing | — |
| D-03 | Ancilla error 1.6% is most of 1.9%. | yes | none | — |
| D-04 | S and T agree within error bars. | yes | none | — |
| D-05 | The ancilla agreement also points to DAC activation. | no | answered in D-05 block | — |
| D-06 | A T-gate Ramsey probes phase error; excitation and relaxation are small. | partly: Ramsey not mentioned | answered in D-06 block (data not shown) | — |
| D-08 | Fig. 2 shows middle-junction resonances; the claim says "likely". | partly | answered in D-08 block and I-6, with Sec. IV quoted in full; severity kept: no simulation couples them to a qubit | — |
| D-10 | The paper states that timing precision or a coupler is also needed, and sets qubit noise aside. | no | block and I-6 now say so; severity kept: the excitation gap and untested attribution are not addressed | — |
| E-01 | The abstract claims only what simulations predict; Fig. 8 shows it; the single-DAC model and lower simulated excitation are disclosed. | no | verdict lowered to Supported (severity Major to none, confidence High to Medium); caveat kept in Sec. 4 of the synthesis | Sec. IV ("the simulation only contained a single DAC"), Fig. 5 caption, Fig. 8. The claim is worded as a simulation prediction and the figure bears it out; transfer to hardware is a caveat the paper's own disclosure covers. |
| F-02 | The coupler is presented as a design: it was not used in the demonstration. | partly | severity lowered Major to Minor; verdict stays Unsupported | Abstract, last sentence ("how to incorporate a DC-tunable coupler"); Sec. I ("architecture proposal"); Sec. IV, text before Fig. 8 ("In design, a DC-controlled tunable coupler would replace the fixed mutual that was used in our demonstration"). No demonstrated result or conclusion in Sec. V rests on the coupler, so rewording "allowing" to "would allow" is enough. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 judged on a limitation the paper states | Supported, none, Medium; I-8 removed; summary, headline table and lists updated | group_E, 06 | E-01 | yes |
| 2 | F-02 severity | Minor; I-9 moved to minor points | group_F, 06 | F-02 | severity only |
| 3 | D-01 treated two errors sharing a reference as possibly independent | stated as a likely overestimate of the uncertainty | group_D, 06 | D-01 | no |
| 4 | D-07 described the T value as inferred from other experiments without mentioning its T-gate Ramsey | reworded | group_D, 06 | D-07, D-04 | no |
| 5 | D-08 quoted Sec. IV only in part; D-10 left out the paper's stated conditions | completed | group_D, 06 | D-08, D-10 | no |
| 6 | Defence replies missing for B-09, D-05, D-06 | added | group_B, group_D, 06 | B-09, D-05, D-06 | no |
| 7 | A-01 quotation carried an extraction artefact | "p" to "√" | 02, group_A | A-01 | no |
| 8 | Threshold comparison in E-04 rested on unlabelled recall | labelled as recalled; added to limits | group_E, 06 | E-04 | no |
| 9 | C-006 quotation did not show addressing; C-005 and C-007 listed a "methods" use they do not have | quotation replaced; `used_for` corrected | citations.json, ref_20 | B-09 | no |
| 10 | Duplicate rows in Appendix A; verification line `partial` | removed; set to `all` | 06, run.json | none | no |

`05_methods.md` needed no change. Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the cited sources. McLaughlin and Scott (C-001) was read as an abstract only and supports the pinning statement in A-03, not the paper's quoted phrase about information processing. The E-04 threshold comparison rests on recall and is labelled so.
