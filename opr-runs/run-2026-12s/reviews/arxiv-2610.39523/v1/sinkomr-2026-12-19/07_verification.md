# Verification log

Done in a fresh context: yes (a separate agent that had the skill, the output folder, the paper and the work folder, and had not seen how the review was made)
Web access: yes

Model and effort of this Phase 7 agent: claude-sonnet-5-5; its context shows a reasoning-effort setting of 10. `run.json` now lists effort "high" for phases 0 to 6 and "10" for phase 7, as this agent reported (entry added by the reviewing agent after this log was written).

## 1. Sources

All outside sources cited in phases 1 to 6 (searched by id C-001 to C-010 and by author and title) are in `citations.json`; no other outside source is named. The record lookup (`verify_citations.py`) matched all 10 records (C-007 and C-010: "title not found in the reference text", compared by hand: the titles agree).

I opened myself: C-001, C-002 and C-003 (fresh arXiv PDF downloads, text extracted; the recorded quotations are present: "there should be no difference between Ic+ vs. |Ic-| or Ir+ vs. |Ir-|", "a SDE occurs when Ic+ ≠ Ic−" in the Fig. 1 caption, and "emergence of the peaks at 820 and 1000 cm-1, fingerprints of the MoO3 structure"); C-005, C-004 and C-008 (Crossref abstract field; the recorded quotations are in the abstracts). C-001 does describe the four-branch sweep protocol in both orders and the sweep-order argument that Joule heating would exchange I_c+ and |I_c−|, as the review says. C-005's abstract states the hot-spot origin of the I-V hysteresis; only the abstract could be read, so statements resting on it are at Medium confidence. C-006, C-007, C-009 and C-010 have no abstract in Crossref and are paywalled: not opened, unverified (statements that rest on them: the paper's own citations for the electrothermal argument [32], [33] in D-01 and D-02, and the number of the Hu et al. reference, F-04).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Gurevich and Mints, Rev. Mod. Phys. 59, 941 (1987) | metadata | could not open | none | stays unverified; the hot-spot picture is carried by C-005 (abstract) |
| C-007 | Viña et al., Phys. Rev. B 68, 224506 (2003) | metadata | could not open | none | stays unverified; same |
| C-009 | Hu, Wu, Dai, Phys. Rev. Lett. 99, 067004 (2007) | metadata | could not open | none | stays unverified; F-04 is Cosmetic, Low |
| C-010 | G. Hu et al., Nano Research 18 (2025) | metadata | could not open | none | stays unverified; same |

Valid: C-001, C-002, C-003, C-004, C-005, C-008 (6 sources). C-008 was upgraded from metadata to abstract and from unverified to confirmed. No source was an error.

## 2. Numbers

Readings from the figures were redone by me from the 300 dpi crops: axis ticks located by pixel position (Fig. 4a 25.15 px/mA, Fig. 4c 22.2 px/mA, Fig. 1c 16.3 px/mA, Fig. 4b 22.4 px/mA) and the trace corners at V = 0 read from the colour of each line (line width about 0.4 mA, hence the ±0.4 mA).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, Fig. 4a switching currents | +12.1 and −12.0 mA | +12.0 (forward) and −12.1 mA (backward); returns −2.1 and +2.1 mA; ±0.4 mA | read from the pixels; (11.96 − 12.08)/(11.96 + 12.08) = −0.005 ± 0.02 (review 0.004) | yes |
| B-03, Fig. 4c (NbN) | +11.6 and −12.1 mA; −0.02 | +11.55 and −12.1 mA; returns −1.0 to −1.3 and +1.2 mA | (11.55 − 12.1)/23.65 = −0.023 ± 0.02 | yes |
| B-03/B-05, Fig. 1c 0 T | +17.2 and −17.4 mA | +17.0 and −17.0 mA | 0.00 ± 0.02 | yes within ±0.4 |
| B-03/B-05, Fig. 1c 0.5 T | +12.3 and −13.1 mA; −0.03 ± 0.03 | +12.0 and −12.0 mA (the −13.1 mA reading belongs to the 0.4 T trace: +13.0/−13.0); also 0.1 T +14.9/−15.0, 0.3 T +14.0/−14.0 | 0.00 ± 0.02 | no (1.1 mA off); corrected in B-03, B-04, B-05, B-06, the synthesis and the extraction. The conclusion (no polarity difference) is unchanged |
| C-03, η CCR | 0.72 (paper 0.71) | 0.71 | (12.0 − 2.06)/(12.0 + 2.06) = 0.71 | yes |
| C-03, η 14 T | 0.17 (paper 0.16) | 0.08 to 0.17 | Fig. 4b: switching +4.0/−3.9, return +3.4/−3.3 mA (±0.4): (4.0 − 3.4)/7.4 = 0.08; review reading (4.2 − 3.0)/7.2 = 0.17 | consistent within the uncertainty only; text now says so |
| C-09, η NbN CCR | 0.80 to 0.82 (paper 0.84) | 0.81 | (11.55 − 1.2)/12.75 = 0.81 | yes |
| C-04 | 77.5 % and 4.4-fold | 77.5 % and 4.44 | 1 − 0.16/0.71 = 0.775; 0.71/0.16 = 4.44 | yes |
| C-01, I_r/I_sw from η | η = 0.71, 0.16, 0.84 ↔ 0.17, 0.72, 0.087 | same | (1 − η)/(1 + η) = 0.29/1.71 = 0.170; 0.84/1.16 = 0.724; 0.16/1.84 = 0.087 | yes |
| D, R_n | 7.5 Ω | 7.3 to 7.5 Ω | Fig. 4a: 0.147 V/20 mA = 7.35 Ω; Fig. 1a plateau 7.5 Ω | yes |
| Fig. 4b resistive slope | 2.8 ± 0.3 Ω | 2.7 Ω | (0.0545 − 0.0131) V / (20.1 − 4.6) mA = 2.67 Ω | yes |
| D, power at switching | 1.1 mW; 30 µW | same | (12.1×10⁻³ A)² × 7.5 Ω = 1.10×10⁻³ W; (2.0×10⁻³ A)² × 7.5 Ω = 3.0×10⁻⁵ W | yes |
| D, conductance for 1.3 K | 0.85 mW/K | 0.85 mW/K | 1.10 mW / 1.3 K | yes |
| D, tape conductance | 14 mW/K, "16 times" | 14.4 mW/K, 17 times | 0.12 W/(m K) × 24×10⁻⁶ m² / 2×10⁻⁴ m = 1.44×10⁻² W/K; 14.4/0.85 = 17 | rounding; corrected to 17 |
| I-2, effective temperature | 5.0 to 5.35 K | 5.04 to 5.36 K | k = 1 − 4.5/5.8 = 0.2241; ratio r = 4.1/12.1 = 0.34; n = 1: 5.8 (1 − 0.2241 × 0.34) = 5.36 K; n = 2: 5.8 (1 − 0.2241 × 0.34^0.5) = 5.04 K | yes (text now 5.0 to 5.4 K, covering the 4.0 to 4.2 mA range) |
| I-4, diffusion times | 3 ms; 0.5 s | 3.1 ms; 0.52 s | Si: D = 130/(2329 × 700) = 8.0×10⁻⁵ m²/s, (5×10⁻⁴ m)²/D = 3.1 ms; tape: D = 0.12/(1420 × 1090) = 7.75×10⁻⁸ m²/s, (2×10⁻⁴ m)²/D = 0.52 s | yes; the inference "minutes set by the model boundary" was softened (domain size and boundary conditions are not stated) |
| D-05, T_sample at 4.4 min | "about 22 °C" | about 22 °C with convection (from 2 min on), about 21 °C without, at 4.4 min | Fig. 6c, ±1 °C | text made exact |
| A-03, rate | 8.5 nm/min | 8.53 nm/min | 128 nm / 15 min | yes |
| A-02, R(300 K)/R(10 K) | 0.93 ± 0.05 | 0.91 to 0.93 | Fig. 1a: 6.9 Ω / 7.5 to 7.6 Ω | yes |
| Return-current ratio, h | 2.3 (1.4 to 3.9) | 2.3 (1.2 to 3.8) | (3.0/2.0)² = 2.25; (1.1)² = 1.2 and (1.95)² = 3.8 | corrected range in 05_methods (not load-bearing) |

Uncertainty of my own readings of Fig. 4a, 4c, 1c: ±0.4 mA each (one line width), so the polarity parameter is known to ±0.02. The equality of the polarity switching currents holds in every trace I could separate (Fig. 4a, 4c and five of the six traces of Fig. 1c).

## 3. Quotations

`build_claims.py` matched 33 of the 37 claim texts exactly. The four it could not match (B-05, C-02, D-04, E-03) I matched by hand: each is verbatim once hyphenation at line breaks ("field-dependent", "heat-removal", "polarity-dependent", "weak-link") is allowed. I also matched every quoted string of 30 or more characters in all phase files against the paper text: two quotations were not verbatim and were corrected (the extraction's "with the same four-probe configuration, current source, and nano-voltmeter" is now the paper's sentence; E-03's "cannot be attributed solely to ... a superconducting-diode mechanism" now gives the full phrase "an intrinsic weak-link or superconducting-diode mechanism"). The other mismatches were quotations from outside sources (checked in section 1) or pairing artefacts of the search.

Locations: I checked each claim's page against the PDF pages. Corrected: B-03 (p. 5 → p. 4), C-01 (p. 7 → p. 8), C-05 (p. 7 → p. 8), C-10 (p. 3 → pp. 3–4), D-05, F-01 and F-02 (Conclusion p. 10 → p. 11), D-02, D-07 and E-03 (Conclusion → pp. 10–11), F-04 (Introduction p. 2 → pp. 1–2), B-01 ("Ic+ ≠ Ic-" in the Introduction: p. 2 → p. 1), and the matching page references in the scrutiny blocks and the synthesis.

## 4. Consistency

After the corrections below, `build_claims.py --write` rebuilt `claims.json` from the registry and the blocks (15 Partially Supported, 12 Supported, 5 Unsupported, 4 Contradicted, 1 Cannot Evaluate; 1 Critical, 13 Major, 10 Minor, 1 Cosmetic). The synthesis table (Appendix A) was updated by hand for C-05 and E-03 and compared line by line with `claims.json` by the validator. Group C's summary count was corrected (4 Partially Supported, 2 Contradicted). No other difference between blocks, table and `claims.json` was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 / I-1 (Critical) | "Asymmetry" means the separation of the forward (I+) and backward (I−) branches, as the legends, Eq. 1 (one negative-to-positive sweep) and p. 8 ("separation of the positive and negative branches") show; the paper itself says on p. 8 that this is not direct evidence of a polarity difference | partly (the block named the possibility and dismissed it by two quotations) | answered with evidence; severity kept Critical (a polarity-difference claim, "nonreciprocal", has no narrower form in these data; branch separation is hysteresis, which B-02 already records as Supported). I added the p. 8 passages, the Abstract definition and the point that polarity and sweep direction coincide in this protocol, so a polarity effect cancelling a sweep-direction effect cannot be excluded but needs a coincidence which the equality at five fields makes unlikely | Sec. 3.1, p. 4 ("the switching currents differ between the two current polarities ... nonreciprocal"); Introduction, p. 1 ("Ic+ ≠ Ic-"); Abstract; Fig. 4a, 4c, 1c |
| C-05 (was Contradicted, Major) | "Diode-like shift" is the authors' name for the branch separation, which η quantifies as defined | no | verdict lowered: Contradicted → Partially Supported (the narrower statement that stands: η is an index of the width of the hysteresis); severity Major kept (the quantitative support for the headline is a hysteresis index) | Eq. 1 and its definition, p. 8; Fig. 1b caption ("diode-like asymmetry") and p. 1 for the polarity meaning of "diode" |
| C-01 (Major) | Fig. 4b is visibly narrower; η falls 0.71 → 0.16 | yes (C-01) | none; Fig. 4b readings revised (I_r/I_sw 0.7 to 0.9) | Fig. 4a–b |
| C-02 (Major) | He vapour adds a cooling path (Fig. 5), and the paper says the nominal capacity is lower in the 14 T system | yes | none | Sec. 3.2.4, p. 8; no measurement of sample temperature |
| C-07 (Major) | same as C-05 for NbN | yes (same block logic) | none; Contradicted kept: the claim "nonreciprocal" is checkable against Fig. 4c (+11.6/−12.1 mA) | Fig. 4c; Sec. 3.2.4, p. 8 |
| C-08 (Major) | The text says only that NbN "is not expected to develop" oxide weak links | no | answered: the Conclusion restates it as "the absence of the oxide-mediated weak-link structure" and the NbN film has no characterization; text added to the block | Sec. 3.2.4, p. 7; Conclusion, p. 10 |
| C-09 (Major) | With no hysteresis, η = 0 follows from Eq. 1 | no | answered and verdict kept Partially Supported: η = 0 is a defensible convention for a smooth trace, but the 14 T trace is one sweep leg, ±4 mA, 12 K, so it cannot be compared with 0.84; text revised | Fig. 4c–d axes; Sec. 3.2.4, p. 8 |
| C-10 (Major) | "Electrical conditions" means source, meter and four-probe configuration, which Sec. 2 says were the same; temperatures are stated in the captions | no | answered: the verdict is restricted to the current range and sweep legs, which are electrical conditions and do differ; temperature listed as a further difference outside the verdict; Major kept because the paper's NbN "controlled comparison" depends on it, though the practical consequence is already in C-09 | Sec. 2, pp. 3–4 ("The same four-probe configuration, current source, and nanovoltmeter"); Fig. 4c–d |
| D-01 (Major) | Narrower loop with better cooling is the standard hot-spot signature (C-005); the nominal-capacity argument shows the authors know cooling capacity is not the point | yes | none | Fig. 4a–b; Sec. 3.2.4, p. 8 |
| D-04 (Major) | The paper itself says the response is thermalization-controlled, not polarity-dependent heating | yes (the block agrees it is a sweep-history effect) | none | Abstract; Sec. 3.2.4, p. 8 |
| D-05 (Major) | Sec. 3.2.5 calls the simulation "a qualitative representation" and says it does not model helium vapour | yes | severity kept Major: the limitation is stated in Sec. 3.2.5, but the Conclusion (p. 11) says the simulations "reproduce the distinct equilibration dynamics" and link the response to thermalization, so it is ignored (rubric rule on stated limitations); inference on time scales softened | Sec. 3.2.5, pp. 9–10; Conclusion, p. 11 |
| D-07 (Major) | Suppression in Mo plus a hysteretic NbN loop is what a thermal origin predicts | yes | none | Fig. 4a–d |
| E-03 (was Major) | The sentence is hedged ("cannot be attributed solely") | partly | severity lowered Major → Minor: the sentence stands as written once the caveat of I-2 is added; the narrowing of the thermal attribution is carried by C-02 and D-01 | Conclusion, pp. 10–11 |
| F-01 (Major, headline) | "Apparent diode-like" is in quotation-like hedged form and the paper says p. 8 it is not an intrinsic Ic difference | yes | none; Major kept (a narrower form, thermally dependent hysteresis, stands) | Conclusion, p. 11; Sec. 3.2.4, p. 8 |
| F-02 (Major) | The statement is a recommendation, supported by the cryostat dependence | yes | none; Major kept ("establish" is not shown without a genuine diode sample) | Conclusion, p. 11 |

Re-rating on the rubric's tests alone: all other severities stand. The thermal-interpretation findings (C-02, D-01, D-04, D-07, F-01) are rated Major, not Critical: each leaves a narrower form standing (the hysteresis of the Mo loop is narrower in the 14 T system, consistent with self-heating).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 1c readings at 0.5 T (−13.1 mA) and 0 T (±17.2/−17.4) off by up to 1.1 mA; polarity parameters −0.006 and −0.03 | Re-read from pixels: ±17.0 and ±12.0 mA; parameter 0.00 ± 0.02 | 00_extraction, group_B, 06_synthesis | B-03, B-04, B-05, B-06 | no |
| 2 | Page numbers of nine claims | Corrected (see section 3) | 02_claims_registry, groups B, C, D, E, F, 06_synthesis | B-01, B-03, C-01, C-05, C-10, D-02, D-05, D-07, E-03, F-01, F-02, F-04 | no |
| 3 | C-05 judged Contradicted although the authors' use of the label is a name for branch separation | Partially Supported (narrower statement stated), reply added; Group C counts fixed | group_C, 06_synthesis, claims.json | C-05 | yes: Contradicted → Partially Supported |
| 4 | E-03 rated Major although the sentence is hedged and stands with a caveat | Minor, reasoning added; I-2 heading and Minor list updated | group_E, 06_synthesis, claims.json | E-03 | severity only |
| 5 | B-03's reply to the "branches" reading was incomplete; confound of polarity and sweep direction not noted | Added the paper's own passages, the Abstract definition and the confound | group_B, 06_synthesis | B-03 | no |
| 6 | Fig. 4b readings (I_r +3.9 mA on the backward leg) and η(14 T) uncertainty; effective-temperature range | Re-read: I_sw 4.0 to 4.2, I_r 3.0 to 3.9 mA; η(14 T) 0.08 to 0.17; T_eff 5.0 to 5.4 K | group_C, 05_methods, 06_synthesis, 00_extraction | C-01, C-03, I-2 | no |
| 7 | C-09 said η is "undefined, not zero" | η = 0 acknowledged as a convention; comparison issue kept | group_C, 06_synthesis | C-09 | no |
| 8 | C-08 did not answer "not expected to develop" | Added the Conclusion's restatement as fact | group_C | C-08 | no |
| 9 | C-10 included temperature among "electrical conditions" | Verdict restricted to current range and legs shown | group_C | C-10 | no |
| 10 | D-05 time-scale inference over-firm; T_sample reading imprecise | Softened; Fig. 6c reading made exact | group_D, 06_synthesis | D-05 | no |
| 11 | Heat-balance arithmetic rounding (16 → 17 times) and h range | Corrected | group_D, 05_methods | D-06-related numbers (not load-bearing) | no |
| 12 | Two quotations not verbatim | Corrected | 00_extraction, group_E | none | no |
| 13 | C-008 listed as metadata/unverified although its abstract can be opened | Abstract opened, status confirmed; synthesis Appendix B, Section 6 and Appendix C updated | citations.json, 06_synthesis, group_D | D-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was). The old Fig. 1c readings (17.2, 17.4, 12.3, 13.1) occur only in the corrections log and in a parenthetical in B-03.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 and C-007 (the paper's [32] and [33], cited by the paper for electrothermal hysteresis; the review relies on C-005 at abstract level for the hot-spot picture); C-009 and C-010 (the paper's [27] and [15], for the Hu et al. citation number, F-04, Cosmetic). No Contradicted verdict or Critical severity rests on an unverified source: B-03 rests on Fig. 4a, 4c, 1b, 1c of the paper, C-001 and C-002 (both opened in full text).
Not checked: the manufacturer's cooling capacity for the RDK-101D (D-06, Cannot Evaluate); the full text of C-005; the XRD reference patterns; the paper's references [31]–[37] (not opened beyond [31]'s abstract and [34]'s abstract).
