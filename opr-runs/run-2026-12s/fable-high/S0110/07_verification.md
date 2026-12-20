# Verification log

Done in a fresh context: yes. Phase 7 was done by a separate agent that had the phase files, the paper and the downloaded sources, but not the reasoning that produced Phases 0 to 6.
Web access: yes (arxiv.org, export.arxiv.org and api.crossref.org; publisher sites and the cryocooler manufacturer's site were not reachable)

Mechanical checks run, in the method's order: `verify_citations.py` on `citations.json` (14 records match, 1 entry has no identifier); `build_claims.py --paper … --write` (38 claims, 0 problems, 4 claim texts not matched mechanically); `validate_review.py` at the end (passes).

## 1. Sources

Every citation id used in Phases 1 to 6 (C-001 to C-015) has an entry in `citations.json`; no id is used that the table lacks. The paper's own references that Phase 1 only looked up as records ([2], [6], [13], [15], [16], [17], [35], [36], [37]) are not cited by the review for any statement of content and have no entry; the lookup was repeated here and all 15 records still match (the review's sentence "All 15 reference records looked up match" holds).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Gurevich and Mints, Rev. Mod. Phys. 59, 941 (1987) | metadata | could not open | — | stays unverified; no statement rests on its content |
| C-013 | Viña et al., Phys. Rev. B 68, 224506 (2003) | metadata | could not open | — | stays unverified; no statement rests on its content |
| C-014 | SHI Cryogenics, RDK-101D product page | none | could not open | — | stays unverified; the 0.16 to 0.2 W figure remains flagged as an unverified indication (E-04) |
| C-015 | Xie, Phys. Teach. 50, 237 (2012) | metadata | could not open | — | stays unverified; E-06 rests on the paper's own description of the simulation |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources).

How each was checked. Records: identifier lookup for all 14 entries with a DOI or arXiv id (C-013 and one of the paper's entries report "title not found" only because of how YBa₂Cu₃O₇₋δ is typeset; compared by hand, they agree). The arXiv records of C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009 and C-010 were fetched again from export.arxiv.org and match the local copies in authors and title. Sources behind Major findings and Contradicted verdicts, opened and read at the passages used: C-001 (Fig. 1 caption and Eq. 7), C-002 (the passage separating Ic± from Ir±), C-003 (abstract and introduction), C-009 (the passage on Ihs, the SBT prediction and the condition for hysteresis), and the Crossref abstract of C-004. Recorded quotations of C-005, C-006, C-007 and C-008 were matched against the local full texts; those of C-010 and C-011 against the abstracts fetched again from arXiv and Crossref. Every quotation is verbatim and within 40 words.

One point of attribution was tightened, not an error of record: the review cited C-004, of which only the abstract was read, together with C-009 for the statement that the hotspot-sustaining current rises with heat removal. The abstract of C-004 says only that the hotspot is maintained by Joule heating and causes hysteresis at low temperatures; the dependence on thermal boundary conductance and bath temperature is in the full text of C-009. The two sentences were reworded so that each source carries only what was read in it (correction 6).

C-001 remains "taken to be the preprint" of the paper's reference [3]: the arXiv record still carries no journal reference or DOI, and the journal version could not be opened.

## 2. Numbers

Values read off figures were read again independently: Fig. 1 from the path coordinates of the vector graphics (`p4.svg`), calibrated on the tick marks; Fig. 4 by pixel analysis of the embedded raster (`p7-000.png`), calibrated on the tick marks.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, C-02, I-1: Fig. 1(b), forward sweep | zero at −2 to +12 mA; −29.9 mV at −4 mA; +103.1 mV at +14 mA | zero at −2 to +12 mA; −29.8 mV at −4 mA; +103.1 mV at +14 mA | x ticks −20, 0, +20 mA at 256.74, 306.68, 356.63; y ticks ±0.18 V at 429.88, 354.17; vertices every 4.99 units = 2 mA | yes |
| C-01, C-02: Fig. 1(b), backward sweep | zero at +2 to −12 mA; +29.9 mV at +4 mA; −103.8 mV at −14 mA | same values | as above | yes |
| C-01: backward curve is the forward curve rotated by 180° | within 1.5 mV | largest difference 1.3 mV | max of abs(V_back(I) + V_fwd(−I)) over the 15 vertices | yes |
| C-01, I-1: bound on the standard asymmetry, 4.5 K | 0.08 | 0.077 | 2/26 | yes |
| C-05, C-06, I-1: last zero-voltage current, Fig. 1(c), 0 to 0.5 T | 17, 15, 14, 14, 13, 12 mA for both polarities | +17/−17, +15/−15, +14/−14, +14/−14, +13/−13, +12/−12 mA | x ticks −20, 0, +20 mA at 421.28, 460.30, 499.34; vertices 1 mA apart | yes |
| C-05: return currents, Fig. 1(c) | 4 → 3 mA at 0 to 0.2 T; 3 → 2 mA at 0.4, 0.5 T; exception at 0.3 T (+4 → +3, −3 → −2) | same | same paths | yes |
| C-05, I-1: bound at 4 K, zero field | 0.03 | 0.029 | 1/35 | yes |
| C-03, C-04, I-1: η in the CCR | 0.71; range 0.50 to 0.75 | 0.714; 0.50 to 0.75 | (12−2)/(12+2); (12−4)/16; (14−2)/16 | yes |
| D-01, D-02: resistive branch in the CCR | 7.4 Ω | 7.36 to 7.43 Ω | 147.1 mV / 20 mA; 148.5 mV / 20 mA (Fig. 1b = Fig. 4a) | yes |
| D-01, D-02: normal resistance in Fig. 1(a) | 7.55 Ω | 7.54 to 7.60 Ω from 6.4 K to 15 K | inset markers of Fig. 1(a), vector data | yes |
| D-01, D-02, I-2: resistive branch in the 14 T system | 2.7 Ω (53.8 mV at 19.8 mA; 21.4 mV at 8.0 mA) | 2.68 to 2.79 Ω | 23.7 mV / 8.85 mA; 45.8 mV / 16.72 mA; 50.8 mV / 18.68 mA; −44.1 mV / −15.82 mA (Fig. 4b; 11.19 px/mA, 2.381 px/mV) | yes |
| D-01, I-2: ratio of the two resistances | 2.7 | 2.74 | 7.4/2.7 | yes |
| D-01, E-05, I-2: switching current in the 14 T system | 4.0 ± 0.4 mA | last zero-voltage point 3.7 to 4.0 mA on the positive side and 3.6 to 3.8 mA on the negative side; resistive by 4.9 mA | where the forward (blue) and backward (red) traces leave the zero line in Fig. 4(b) | yes, within the stated uncertainty |
| D-01, E-05, I-2: return current in the 14 T system | 3.0 ± 0.4 mA | first zero-voltage point 3.1 mA (positive side), 3.0 to 3.1 mA (negative side); last resistive point about 4.5 mA | same traces | yes |
| D-01, I-2: fall in switching current | about threefold | 3.0 to 3.5 | (12 to 14)/4.0 | yes |
| D-01, I-2: slope of the switching current and the temperature for 4 mA | 6 to 12 mA/K; about 5.2 K or above | 6 to 12 mA/K; 5.17 K at the least | (17−14)/0.5 and (18−12)/0.5; 4.5 + (12−4)/12 | yes |
| D-01: "within half a kelvin of the transition" | 0.5 K | 0.12 K below the last zero-resistance point (5.29 K); 0.6 K below the 5.8 K onset | 5.29 − 5.17; 5.78 − 5.17 | ambiguous as written; reworded (correction 5) |
| D-02: fraction still superconducting if the geometry were the same | about two thirds | 0.64 | 1 − 2.7/7.4 | yes |
| D-03, E-01, I-3: Mo power after switching and at the return point | 1.4 mW; 0.12 mW | 1.44 mW; 0.12 mW | 14 mA × 103 mV; 4 mA × 30 mV | yes |
| D-03, D-04, I-2: NbN in the CCR | jump at 11 to 12.5 mA (forward), −11.7 to −12.8 mA (backward); 0.84 V after the jump; 1.3 V at 20 mA; 65 Ω; about 10 mW and 26 mW | jump at about 11.5 to 12.3 mA and −11.8 to −12.6 mA; 0.82 V at 12.6 mA; 1.27 V at 20 mA; 64 Ω; 10.3 mW and 25.5 mW | Fig. 4(c): 11.09 px/mA, 94.6 px/V | yes, within the stated reading uncertainty |
| D-04, I-2: NbN in the 14 T system | ±58 mV at ±3.9 mA; 15 Ω; 0.23 mW; about ±1 mV at ±1 mA | −57.9 and +57.7 mV at ∓3.9 mA; 14.9 Ω; 0.226 mW; 0.6 ± 0.5 mV at 1 mA; also ±4 mV at ±2 mA, ∓24.6/+23.3 mV at ∓3 mA, ∓47.9/+47.3 mV at ∓3.5 mA | Fig. 4(d): 55.4 px/mA, 2.704 px/mV; the trace ends at ±4 mA inside a frame that extends to about ±5 mA | yes for the values; the statements "finite voltage at all currents" and "never switches" were not borne out and were changed (correction 1) |
| D-04, D-07, I-2: ratios (as received; the rewritten D-04 block no longer states the first two) | a third of the current; a hundredth of the power; fivefold range | 0.33; 1/113; 5 | 4/12; 0.23/26; 20/4 | yes |
| D-05: η for NbN in the CCR | 0.84 | 0.84 (0.83 to 0.85) | (11.5−1)/(11.5+1); with 11.0 and 12.5 mA | yes |
| E-05: power at the last resistive point, 14 T system | about 0.05 mW | 0.05 mW | 4.5 mA × 11 mV (read here: 11.1 mV at 4.47 mA) | yes |
| E-06, I-3: diffusion times | 3 ms; 0.5 s | 3.1 ms; 0.52 s | (500 µm)² × 2329 × 700 / 130; (200 µm)² × 1420 × 1090 / 0.12 | yes |
| Other, C-04 | 77.5%; 4.4-fold; 14 T value 0.14, range 0.03 to 0.26 | 77.5%; 4.44; 0.143, 0.03 to 0.26 | (0.71−0.16)/0.71; 0.71/0.16; (4.0−3.0)/7.0, (3.6−3.4)/7.0, (4.4−2.6)/7.0 | yes |
| Other, B-04 | sin²θ ratios 3 : 3.96 : 7.89 : 10.84 : 11.84; λ/a = 0.178; (110) expected at 18.39°; λ = 0.753 Å; a = 4.22 to 4.25 Å | 3 : 3.96 : 7.89 : 10.84 : 11.84; 0.1774 to 0.1786; 18.39°; 0.753 Å; 4.22 to 4.25 Å | sin²(θ) of 17.80°, 20.47°, 29.07°, 34.21°, 35.80°; 2 d sin θ with d = 4.867/2 Å | yes |
| Other, B-01 and B-03 | R = 0 up to 5.29 K; 7.25 Ω at 5.78 K; R(294 K)/R(6.4 K) = 0.91 | 0 at 5.29 K; 7.25 Ω at 5.78 K; 6.89/7.55 = 0.913 | markers of Fig. 1(a), vector data | yes |
| Other, B-03 | N₂ impingement 8.6 × 10¹⁸ m⁻² s⁻¹; Mo arrival 9.1 × 10¹⁸ m⁻² s⁻¹ | 8.62 × 10¹⁸; 9.14 × 10¹⁸ | P/√(2πmkT) at 3 × 10⁻⁴ Pa, 300 K; (128 nm / 900 s) × 10 240 kg m⁻³ / (95.95 u) | yes |
| Other, E-07 and E-06 | Fig. 6: 14.5 °C against 3.6 °C after 30 s; five equal layers; 0 to 50 °C scale; about 22 °C at 4 min | consistent by eye with the plotted end points and the image | Fig. 6 image | yes |
| Other, B-05 (Contradicted) | strongest peaks carry MoO₂ and MoO₃ markers; Mo markers on the tail near 19° and on a bump near 32° | as stated | Fig. 3(a) image and its legend | yes |

No recomputed number differs from the review beyond the reading uncertainty the review states. Two statements built on the Fig. 4(d) reading were wrong in what they inferred, not in the numbers (section 5, D-04 and D-05).

## 3. Quotations

All 38 claim texts were compared with the paper's plain-text extraction by `build_claims.py`: 34 match exactly. The four that do not (C-05, E-02, E-05, F-04) were checked by hand against the text and are verbatim; in each the extraction joins a word hyphenated at a line end ("fielddependent", "polaritydependent", "heatremoval", "weaklink"). Their locations are as given.

Every other quoted passage of three words or more in the scrutiny files, the reference deep-dives, the methods file and the synthesis (116 strings) was matched against the paper's text and the texts of the opened sources with punctuation and spacing removed: all are found, except strings that are abstracts fetched from arXiv or Crossref (C-004, C-010, C-011), which were compared with the fetched records and are verbatim, and the C-001 quotation, where the source typesets "≠" as a symbol the extraction renders differently; it was read in the source and is verbatim.

Not matched and not checked by hand: none.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write`, before and after the corrections. After the corrections the verdict, severity, confidence and tier of all 38 claims agree between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (compared by script). The counts line (8 Supported, 19 Partially Supported, 7 Unsupported, 4 Contradicted, 0 Cannot Evaluate) agrees. The 14 Major claims each appear in exactly one issue heading of section 3; the eight headline claims are the eight rows of section 9. The files as received were consistent too: the 35 claims this phase did not touch agree now, and the three it changed (D-05, E-02, F-02) had the same values in their blocks and in Appendix A before the change.

The `used_for` lists in `citations.json` were compared with where each citation id is actually used; entries were missing for C-007, C-009, C-010, C-011, C-012, C-013 and C-014 and were added (correction 8).

Block lengths: counting every word of a block, the verbatim claim and the field labels included, the blocks this phase rewrote or extended are within the rubric's limits (D-04 347 of 350, D-05 324, C-02 342, E-05 342, D-01 597 of 600). The validator does not check these limits.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | "Current-direction asymmetry" means the difference between the branches labelled I+ (forward) and I- (backward), which the figures plainly show. | yes, in the block: those labels are sweep directions, and the difference between them is the hysteresis, counted once | none; headline claim narrowed to hysteresis, so Major by the headline rule | — |
| C-02 | The paper calls both transitions "switching current" (Eq. 1 definition, p. 8); within one sweep the transition on the negative side (2 to 4 mA) and on the positive side (12 to 14 mA) do differ. | in part; the block noted the pairing but not the paper's own vocabulary | answered with evidence: both sweep directions are plotted in Fig. 1(b), each polarity shows the same pair of currents (12 to 14 mA and 2 to 4 mA, re-read from the vector data), so the difference belongs to the sweep direction, and the response is not nonreciprocal. Sentence added to the block. Verdict and severity kept | — |
| C-03 | Eq. 1 is defined openly and called a "diode-like shift", not a diode efficiency; p. 8 says the asymmetry is not "direct evidence that the intrinsic critical current differs between the two current polarities". | yes: the block credits the explicit definition; the finding is that the quantity measures hysteresis, and the paper goes on to report it as a current-direction asymmetry and a "diode-like response" that "vanishes" | none. Re-rated: the caveat on p. 8 does not say that the switching currents are equal for both polarities, and the conclusion still speaks of "pronounced current-direction asymmetry", so the limitation rule does not apply; Major stands | — |
| C-05 | The I+ and I- branches do remain distinct at every field. | yes: the block shows the two polarities give the same six switching currents; what stays distinct is switching and return | none. Re-rated: the finding is the 1 mA-resolution evidence that headline claim C-01 must be narrowed; Major stands | — |
| E-02 | The sentence says what the review says: the asymmetry comes from sweep history and thermal conditions, not from polarity. | in part: the block credits the first half and "sweep history", and holds that relaxation time and boundary conditions are untested | answered, with the remaining disagreement stated: read loosely the sentence comes close to the review's own reading. Verdict kept (two of the three named ingredients are not tested: no time parameter is varied, and the cryostat comparison is confounded); confidence lowered from High to Medium because the verdict depends on how the sentence is read. Major by the headline rule | — |
| F-02 | The claim says "apparent" diode-like transport; hysteresis mistaken for a diode effect is exactly that. | in part: the block says the claim survives in that form | answered, with the remaining disagreement stated: the paper holds that an apparent current-direction asymmetry is present in the data, and the data show none unless unlike currents are paired. Verdict kept; confidence lowered from High to Medium. Major by the headline rule | — |
| D-01 | The same film was measured in the same four-probe configuration (p. 3) and the response is visibly more symmetric; vapour cooling is an obvious improvement. | yes: switching current 12 to 14 mA against about 4 mA, resistive branch 7.4 Ω against 2.7 Ω, return current unchanged (all re-read here) | none; the observation stands, the attribution does not; Major by the headline rule | — |
| D-02 | "Same configuration" means the same four-probe method and instruments, which the paper states. | yes: the block grants the instruments and rests on the 2.7-fold difference in the resistance of the resistive branch | none. Re-rated: if right, headline claim D-01 lacks the evidence that the sample was in the same state; Major stands | — |
| D-03 | Two materials and two cryostats point the same way. | yes: the CCR hysteresis in two materials is credited; the two cross-cryostat comparisons are confounded | none beyond the rewording that follows from D-04; Major by the headline rule | — |
| D-04 | Fig. 4(d) is a negative-to-positive sweep: its negative half is the return branch and its positive half the onset branch. It is antisymmetric, so there is no hysteresis, exactly as claimed, and the temperature is stated. | no. The review said the panel "never switches" and "cannot test for hysteresis" | answered with evidence and the statement corrected: re-reading Fig. 4(d) gives ∓24.6/+23.3 mV at ∓3 mA and ∓57.9/+57.7 mV at ∓3.9 mA, a smooth onset of resistance near 2 to 3 mA and no hysteresis at 12 K up to 4 mA. The observation in the claim holds; the comparison with 10 K, ±20 mA and 10 to 26 mW in the CCR is still not like for like, so "suppressed" by the cryostat is not shown. Verdict Partially Supported kept; Major kept: the temperatures are stated in the text and caption, but the abstract and the conclusion go on to use the comparison as evidence, so the limitation rule's exception applies | — |
| D-05 (Major when this phase began) | By Eq. 1 the antisymmetric sweep of Fig. 4(d) gives η = 0, and the text gives both temperatures. | no. The review said zero "is not a value of η" | severity lowered from Major to Minor; verdict kept | Eq. 1 and its definition, Sec. 3.2.4, p. 8, with Fig. 4(d): in one negative-to-positive sweep through a single-valued antisymmetric curve the return current on the negative side equals the onset current on the positive side, so Eq. 1 gives zero; and the sentences before the claim on p. 8 state T = 10 K and T = 12 K. The two numbers stand as written. What remains is a caveat, that the two values belong to different conditions; the conclusion drawn from the comparison is judged under D-04, which stays Major |
| D-07 | Temperature is not an electrical condition; the instruments and configuration were the same. | in part | answered with evidence: the trace of Fig. 4(d) ends at ±4 mA inside a frame that extends to about ±5 mA and shows one sweep direction, against ±20 mA and two directions in Fig. 4(c); current range and sweep protocol are electrical conditions. Sentence added to the block; the synthesis now says "contradicted by the figure", not "by the caption". Verdict and severity kept | — |
| E-01 | "Finite thermal relaxation" only means the film stays warm after switching; [32] and [33] support the mechanism. | yes: self-heating is credited as the established reading; no time parameter is varied; the environment comparison is D-01 | none; Major by the headline rule | — |
| E-05 | A sample in helium vapour is better coupled than one in vacuum on a cold finger; this is ordinary cryogenics (Fig. 5). | yes: called a reasonable expectation that is not measured; the return current does not show it | none. Re-rated: if right, the "improved sample thermalization" of headline claim D-01 lacks its evidence; Major stands | — |
| E-06 | Sec. 3.2.5 states that the simulation is qualitative, uses room-temperature constants and no heat source. | yes: the block says the conclusion drops those limits and says "reproduce" | none. Re-rated: the limits are stated in Sec. 3.2.5, which would make this at most Minor, but the conclusion (p. 11) says the simulations "reproduce the distinct equilibration dynamics of the two cooling configurations" and link the transport response to them; the conclusion ignores the stated limits, so Major stands | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 4(d) was read as a panel that "never switches", contains "no switching current and no return current" and "cannot test for hysteresis". A single negative-to-positive sweep contains a return branch and an onset branch; the curve shows a smooth onset of resistance near 2 to 3 mA and is antisymmetric within about 1 mV, so it does show the absence of hysteresis at 12 K up to 4 mA, and η = 0 is what Eq. 1 gives. "Finite voltage at all currents" was not supported at the reading precision | Blocks D-04 and D-05 rewritten; one clause of D-03 reworded; the NbN paragraph of issue I-2 rewritten; section 2 of the synthesis now states what Fig. 4(d) establishes; Topic 3 and the P-13 row of the methods file corrected, with a note under "Effect on verdicts" | `03_scrutiny/group_D.md`, `05_methods.md`, `06_synthesis.md`, `claims.json` | D-03, D-04, D-05 | No verdict changed. Severity of D-05 lowered from Major to Minor (reason and passage in section 5) |
| 2 | D-05 was listed as Major in the heading of issue I-2 and in Appendix A | Removed from the heading of I-2; added to section 4 as a minor point; Appendix A row changed | `06_synthesis.md` | D-05 | no |
| 3 | Confidence High on E-02 and F-02, whose verdicts depend on how the words "thermal relaxation" and "apparent" are read | Confidence set to Medium in the blocks and in Appendix A; a sentence in each block says what the verdict depends on; a line added to Appendix C | `03_scrutiny/group_E.md`, `03_scrutiny/group_F.md`, `06_synthesis.md`, `claims.json` | E-02, F-02 | no (confidence only) |
| 4 | The C-02 and D-07 blocks did not answer the authors' strongest replies (the paper's own use of "switching current"; temperature not being an electrical condition) | One or two sentences added to each block; in the synthesis D-07 is now "contradicted by the figure" (current range and sweep directions), not "by the caption" | `03_scrutiny/group_C.md`, `03_scrutiny/group_D.md`, `06_synthesis.md` | C-02, D-07 | no |
| 5 | "Within half a kelvin of the transition" (D-01) was ambiguous: 5.17 K is 0.12 K below the last zero-resistance point and 0.6 K below the 5.8 K onset | Reworded in the block ("within about 0.1 K of the foot of the transition at 5.29 K") and in the synthesis ("at the foot of its transition"). To keep the block within the length limit the sentence "The paper mentions none of this." was removed | `03_scrutiny/group_D.md`, `06_synthesis.md` | D-01 | no |
| 6 | C-004, read as an abstract only, was cited together with C-009 for the dependence of the hotspot-sustaining current on heat removal, and alone for "hysteresis vanishes in any cryostat" near the transition | Each sentence now gives C-004 only what its abstract says and takes the rest from C-009 (full text); C-009 added to the Literature and Basis lines of D-04 | `03_scrutiny/group_E.md`, `03_scrutiny/group_D.md`, `06_synthesis.md`, `citations.json` | D-04, E-05 | no |
| 7 | The F-01 block compared 0.71 and 0.84 with "most reported diode efficiencies" without a source | Marked in the block as general knowledge not checked against a source, and listed under "Recalled, not checked" in Appendix C | `03_scrutiny/group_F.md`, `06_synthesis.md` | F-01 | no |
| 8 | `used_for` lists in the citations table were incomplete | `synthesis` added for C-007, C-009, C-010, C-011, C-012, C-013, C-014; `references` for C-007; `D-04` for C-009; notes of C-001, C-004 and C-009 extended | `citations.json` | — | no |

`claims.json` was rebuilt with `build_claims.py --write` after the corrections. The registry needed no change. `run.json`: `review.finished` was compared with the system clock at the end of this phase (`date -u +%F` gave 2026-12-20, the value already recorded); `citation_verification` stays `partial`; `verification_context` stays `separate`.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error. The phrases corrected under 1 ("never switches", "cannot test for hysteresis", "not a value", "has no inputs") no longer occur in Phases 1 to 6. Phase 0 keeps its open question Q-6 ("Is hysteresis testable from a single sweep direction that never reaches a switching event?") as it was asked; the answer this phase gives is in section 5 under D-04.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-012 (the paper's [32]) and C-013 (the paper's [33]): no statement of the review rests on their content. A-03 is judged on C-002, C-003 and C-004; the synthesis says in section 6 and Appendix C that they could not be read.
- C-014 (manufacturer's page for the cold head): the remark under E-04 that a search summary indicated about 0.16 to 0.2 W at 4.2 K. It is marked unverified where it appears and no verdict rests on it; E-04 is Unsupported because the paper gives no source.
- C-015 (the paper's [34]): no statement rests on its content; E-06 is judged on the paper's own description of the simulation.

No verdict of Contradicted and no Major finding rests on an unverified source. The four Contradicted verdicts (B-05, C-02, C-05, D-07) each rest on a location in the paper that was looked at again in this phase.

Not checked in this phase: the journal version of the paper's reference [3]; block-level checks of Minor claims beyond the samples in section 2; the bulk Tc of Mo and the low-temperature thermal properties, which the synthesis lists as recalled.
