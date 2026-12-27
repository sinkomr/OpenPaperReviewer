# Verification log

Done in a fresh context: yes
Web access: yes (Crossref, OpenAlex, Semantic Scholar and Crossref-registered records reached; publisher sites and techrxiv.org not reachable)

Checks in the order of Phase 7: (1) `verify_citations.py` on `citations.json` and `build_claims.py --write`; (2) sources; (3) numbers, with the figure crops re-read by pixel extraction at calibrated axes (`python3 -I`); (4) quotations; (5) consistency; (6) defence pass; (7) repair and final sweep.

## 1. Sources

Only sources whose result is error or could not open are listed; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Hoshikawa et al., TechRxiv (2026), Ref. 15 of the paper | abstract (Crossref record, opened in Phase 7) | error | misattributed (identifier) | The draft gave the DOI without the "/v1" that the paper's reference carries, got not found, and recorded the source as unreachable and "not in Crossref". The DOI with /v1 has a Crossref record (authors and year agree; polyethylene films, HS-UPS and CFS-YS, a DOS-based simulation of contact charging). Identifier fixed in `citations.json`, `ref_15.md`, `01_checklist_and_references.md`, scrutiny blocks A-02, A-04, E-01, registry E-01, synthesis. The abstract does not address A-02 (photon energy and charging), A-04 (signal-to-noise) or the CNL derivation (E-01), so A-02 and A-04 stay Cannot Evaluate and E-01 stays Low confidence; status corrected, access abstract |
| C-009 | Kunikiyo et al. (SM Ref. 6) | abstract | could not support | n/a | Abstract (re-read) concerns the band structure and hole impact ionisation in alpha-quartz and does not mention a DOS; stays unverified as recorded |
| C-010, C-011, C-012 | Refs. 11, 18, 26 | metadata | could not open | n/a | Crossref, OpenAlex and Semantic Scholar hold no abstract (Semantic Scholar: abstract elided by the publisher); stay unverified. A-07 (C-010, C-011) and E-02 (C-012) are Major and carry this limit in their blocks |
| C-014, C-015, C-017, C-018, C-019, C-020 | Refs. 21, 8, 22, SM 2, 19 and 1 | metadata | could not open | n/a | Records match; no abstract reached; stay unverified |

Valid (opened in this run, abstract level, the statement the review attaches is supported): C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-016 (9 sources). Their quotations were checked word for word against the abstracts opened in Phase 7. C-003, C-004 and C-005 had first been read by a fetch sub-agent; I opened them again. C-016 was recorded as metadata only; its abstract (OpenAlex) was opened and supports only that ion transfer is a proposed, unproved explanation of contact electrification; it does not mention water (see item 3 of section 6), so it moved to confirmed, abstract.

Record check by script: 20 of 20 records match after the C-013 fix (first author and year agree; titles are not in the paper's reference list, so were compared by hand against the review's use).

## 2. Numbers

Figure values were re-read from the crops by locating the axis ticks, calibrating pixel to value, and extracting the curve colours; reading uncertainty about ± 0.1 decade or ± 0.1 eV unless stated.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 (a); synthesis I-2 | thermal-release energy about 1.1 eV in 48 h at 300 K | 1.09 eV (1.03 to 1.26 eV for ν = 10¹² to 10¹⁶ s⁻¹) | kT = 8.617e-5 × 300 = 0.02585 eV; t = 48 × 3600 = 1.728e5 s; E = kT ln(1e13 × 1.728e5) = 0.02585 × ln(1.728e18) = 0.02585 × 42.0 = 1.09 eV | yes |
| C-04 | a trap 2.2 eV below the CBM holds for about 10²⁴ s | 9.1e23 s | t = exp(2.2/0.02585)/1e13 = 8.2e36/1e13 | yes |
| C-04 | data lie at least 1.2 eV below the CBM (CBM about 0.8 eV below vacuum) | CBM at 0.8 eV; edge at 2.0 eV gives 1.2 eV | Fig. 2 (page image): CBM dashed line at (580 − 561)/24 px per eV = 0.8 eV from the 0 eV tick; 2.0 − 0.8 = 1.2 eV | yes |
| C-04 | 1.2 eV traps would be emptied only after about 4 × 10³ h (not stated in the review) | 4.0e3 h | exp(1.2/0.02585)/1e13 = 1.4e7 s | consistent: the 1.1 eV limit lies below 1.2 eV |
| E-02 (b) | factor 10 between 200 V and annealed DOS at 4.0 eV; about 500 against pristine | 1.5e16 / 1.3e15 = 12; against pristine 1.5e16 / (1 to 3e13) = 500 to 1500 | Fig. 3 pixel extraction at 4.0 eV: purple 1.5e16, blue 4.0e15, red 1.3e15; black (pristine) 1e13 to 5e13 (read from the open circles and the 4.0 eV dots, noisy) | yes within the reading (order of magnitude unchanged) |
| E-02 (b) | σ ∝ D^½ gives about 3 and 22; the simulation would then be 2.3 times above or 3 times below the data instead of 7 above | 10^½ = 3.16; 500^½ = 22.4; 7/3.16 = 2.2 (2.3 with 3.0); 22.4/7 = 3.2 | arithmetic as shown | yes; flagged in E-02 and in the synthesis as an assumption ("an assumption, order-of-magnitude only") and the real DOS is steep |
| E-05 (b) | depth ∝ D^(−½): 500 times lower DOS lengthens it by about 20 times, more than the film | 500^½ = 22.4, so 10 nm × 22 = 220 nm > 100 nm | arithmetic as shown; a screening length λ = (ε ε₀ / (e D))^½ with D = 1e18 cm⁻³ eV⁻¹ (the plateau) gives 4.7 nm, the same order as the simulated 10 nm | yes; flagged in the E-05 block as an assumption (D^(−½), order of magnitude). E-05 is now Supported on the paper's own input and the sensitivity is carried by E-02 |
| E-04 (c) | ∫ρ dz about 0.7 against σ ≈ +0.7 mC m⁻² at φ = 5.7 eV | +0.66 against +0.67 | Fig. 5(b) green curve digitised (ρ(0) = 0.069, ρ(10 nm) = 0.0245 mC m⁻² nm⁻¹; e-fold about 10 nm), trapezoid to 46 nm = 0.656; Fig. 5(a) marker at 5.7 eV = 0.67 | yes |
| E-04 (c) | ∫ρ dz about −0.43 against σ ≈ −0.45 at φ = 5.3 eV | −0.54 against −0.58 (also +0.30 against +0.31 at 5.6 eV; −0.29 against −0.33 at 5.4 eV) | same method, magenta curve | agreement within about 10 % holds; the absolute readings in the draft were about 20 % low; corrected in E-04 and 00_extraction.md (no change to the claim) |
| D-02 (d) | ∫ΔD dE over 2–5 eV about 10¹⁶ cm⁻³ in Fig. 4(a); ΔD about 3e16 near 5 eV | 1.0e16 cm⁻³; ΔD(5 eV) = 7.1e16 − 4.1e16 = 3.0e16 | Fig. 4(a) blue and red curves extracted per pixel column, difference summed in 0.05 eV steps from 2 to 5 eV | yes |
| D-02 (d) | Fig. 4(b) integral about 2 × 10¹³, label "~10¹⁴" an upper bound dominated by noise, so ratio above 10² | blue curve alone integrates to about 1e14 over 2–5 eV; blue minus pristine read by eye at 4.6, 4.2, 3.8 eV gives about 2 to 5e13 | pixel extraction of the black pristine curve failed (hatching and axis text), so the difference is an eye reading of the 4.5–5 eV part, 4.5–3.5 eV part and the tail; ratio 1e16 / (2 to 5e13) = 200 to 500 | yes, as a reading only (not a measurement); the claim "nearly two orders" is, if anything, conservative |
| D-01 / synthesis §2 | annealed over pristine about 50 at 4.0 eV (1e15 against 2e13) | 1.3e15 / (1 to 5e13) = 26 to 130 | Fig. 3 extraction as above | yes within the stated ± 0.15 decade and the noise of the pristine curve |
| D-01 | Fermi arrows move 4.3 → 4.7 eV (about 0.4 eV) | 4.27 → 4.70 eV | arrow x positions in Fig. 3: (8 − (539 − 168.5)/99.4) and (8 − (497 − 168.5)/99.4) | yes |
| C-03 (e) | 1e16 cm⁻³ over 100 nm = 1.6e-4 C m⁻²; surface potential up to about 0.46 V (ε_r = 3.9, sheet at the surface) | σ = 1e22 m⁻³ × 1.602e-19 C × 1e-7 m = 1.60e-4 C m⁻²; V = σ d / (ε_r ε₀) = 1.60e-4 × 1e-7 / (3.9 × 8.854e-12) = 0.464 V | as shown; for a uniform charge the value halves (0.23 V) | yes; the review states it as an estimate, an upper bound if the density applies through the film |
| E-02 (random) | simulated σ −3.3 at φ = 3.6 eV, slope similar to the scaled data | −3.23 at 3.6 eV; −3.04 at 3.8 eV; −1.22 at 5.0 eV (block: −3.2 and −1.0) | Fig. 5(a) blue line digitised at 0.1 eV | yes within ± 0.2 mC m⁻²; the conclusion (similar slope) is unchanged |
| E-02 (random) | the 4.8 eV point is 1.2 mC m⁻² out of order | scaled −2.7 against scaled −1.5 at 4.2 eV: 1.2 | 0.39 × 7 = 2.7 and 0.21 × 7 = 1.5 | yes |
| A-03 (random) | peak at 7.1 eV has kinetic energy 0.6 eV at hν = 7.7 eV, equal to the CFS-YS final energy | 0.6 eV; the paper's SM gives 0.54 eV | 7.7 − 7.1 = 0.6 | yes (0.6 against 0.54: equal within the peak reading) |
| A-07 (random) | scale offset about ± 0.3 decade in the overlap, ambiguity "about 2–3" | 10^0.3 = 2.0 each way, 4 across | arithmetic | yes (Fig. S1 itself not re-read; stated reading uncertainty ± 0.3 decade) |
| C-03 (random) | the 28-h and 48-h spectra of Fig. S3 fall below the annealed one at 3–5 eV | yes (page 13 image; the paper's own caption says so) | read from SM p. 3 | yes; the paper itself states "the intensity over part of the energy range fell below that of the annealed sample" |

## 3. Quotations

All 40 claim texts were matched against the paper text by `build_claims.py` (38 exact). The two it did not find were checked by hand against `plain.txt`:

- D-02: verbatim. The paper has "the trapped-electron density, calculated by integrating the irradiation-induced DOS increase over 2–5 eV, was nearly two orders of magnitude higher in the annealed sample" (p. 5, split across a line break after "trapped-" and a line break after "orders"; the layout text drops the hyphen). Located correctly.
- F-06: verbatim. The abstract reads "highlight the importance of considering experimentally determined DOS when evaluating proposed electron-" followed by "transfer models" on the next line; the hyphen of "electron-transfer" is at the line end. Located correctly (Abstract; the conclusion has a softer version on p. 5).

Quoted strings in the synthesis, the Major scrutiny blocks and the other phase files were also matched mechanically against the paper text (ignoring spaces and hyphens). Not verbatim and corrected: "origin remains unclear" (paper: "the origin of this behavior remains unclear", SM p. 3); the I-3 heading phrase "charge near the surface" (paper: "concentrated near the surface"); "upper limit of ~30 nm" (paper: "~30 nm upper limit"); "strongly influences" (paper: "strongly influence", D-04 block); and, from a source rather than the paper, "by the method of charge neutrality levels" (the abstract of Ref. 25 says "using the method of charge neutrality levels"; scrutiny E-02 and `ref_25.md`). Quotations from the paper used as basis in the Major blocks ("is qualitative", "uncertainty in the absolute DOS", "initially empty states", "differed substantially in absolute charge density", "whereas actual CE may involve nonequilibrium processes") are verbatim.

## 4. Consistency

Verdict, severity and confidence agree between the scrutiny blocks, the synthesis Appendix A and `claims.json` for all 40 claims after the changes below (`claims.json` is built by `build_claims.py --write`; the script reported 0 problems). The only difference found was created by my own change of E-05 and was fixed in the block, the synthesis (heading, §2, §3.2 I-3 text, §9 table, Appendix A) and by rebuilding `claims.json`. The registry's headline marks were not changed.

## 5. Defence pass

Each Major claim, with the strongest reply the authors could make from the paper, re-rated on the rubric's tests alone.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 "quantitatively determined" | The SM (p. 2, Fig. S1) gives the conversion; the absolute scale is tied to a MAES spectrum and a calculated DOS; the paper itself calls DPYS "qualitative" and names "uncertainty in the absolute DOS", so the limit is stated; ratios are scale-free | yes (A-07 block: stated limits, strongest reading, ratios survive) | none; Major stands: the stated limits are in the main text, but the abstract and the conclusions use "quantitatively" and absolute densities (10¹⁶ cm⁻³, the simulation input) without an uncertainty, so the rubric's exception (conclusions go on to ignore the limit) applies, and "quantitatively" must be narrowed | — |
| C-03 "electron-trapping states are distributed" | The increase grows with the bias (100 V < 200 V) and partly decays over 48 h (Fig. S3), the signature of trapped charge and against irreversible defects; the origins are said to be unclear | yes (C-03 and C-04 blocks: no charge or surface-potential measurement, ion-gauge side effects and ESD untested, the decay does not return to the annealed baseline, thermal release excluded energetically) | none; Major stands: the claim must be narrowed to "occupied in-gap DOS increases after irradiation, consistent with trapped electrons" | — |
| E-02 "approximately reproduced the previously reported charging behavior" | The text and the caption of Fig. 5 say that the data were rescaled by seven to compare "work-function-dependent trends" and give reasons (conditions, contact area, DOS uncertainty); the conclusion says "trend" | yes (E-02 block) | none; Major stands: the factor is stated (p. 5, Fig. 5 caption), but the review's other points are not: one side of the neutral level, the zero crossing set by the CNL input, and an input spectrum whose choice moves the result by more than the factor (verified from Fig. 3: DOS ratios of about 10 and 500 at 4.0 eV); the abstract's "behavior" omits the rescaling | — |
| E-05 "charge was concentrated near the surface" | Fig. 5(b) shows about 10 nm in a 100-nm film for the DOS the authors chose after injection, which fits the ~30 nm upper limit of Ref. 26 (p. 5) | partly: E-05 block called the input-dependence a Major problem on an order-of-magnitude assumption for an input the paper does not use | verdict raised from Partially Supported to Supported (severity none, confidence Low), recorded in the block, synthesis and `claims.json` | p. 5, "The estimated charge penetration depth was approximately 10 nm", and Fig. 5(b): the claim as written (the simulation showed it) stands for the chosen input (I checked the e-fold of about 10 nm by digitising the figure); the sensitivity to the input spectrum remains under E-02 (Major), and the move from "near the surface" to "in-gap states near the surface" remains under F-04 (Major) |
| F-02 "in-gap states ... mediate electron transfer during CE" | p. 4: "The presence of in-gap states capable of retaining electrons supports their participation"; the model of Fig. 5(a) reproduces the trend; the conclusion says "participate in electron transfer and trapping", which is weaker than "mediate" | yes (F-02 block: no contact between two materials, one rescaled data set with no positive branch, ion transfer not excluded) | none; Major stands: a Tier 3 headline claim must be narrowed to "consistent with" | — |
| F-03 "experimental support for the electron-transfer model" | "Support" is not proof; the measured DOS is the first experimental input to such a model; F-08 states the equilibrium limit | yes (F-03 block: compatible with, rules out none of, the models) | none; Major stands: the narrowing from "support" to "consistent with, not discriminating" changes the conclusion as written, so it is not a caveat after which it stands as written (Minor); it overlaps with F-02 (blocked by F-02) but the rubric test is applied to the claim itself | — |
| F-04 "electron transfer ... proceeds through in-gap states near the SiO₂ surface" | Two lines of evidence: the particle film comparison (higher DOS for a high surface-to-bulk ratio) and the simulated depth of about 10 nm against the ~30 nm limit of Ref. 26; the sentence says "indicate" | yes (F-04 block and B-05, E-05: one differently prepared particle sample; the near-surface depth comes from screening in a uniform DOS, not from located states; Ref. 26 unread) | none; Major stands | — |

Result: one verdict change in the favourable direction (E-05), no severity raised, none of the six remaining Major findings lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 15 (C-013) recorded with a DOI lacking the "/v1" of the paper's reference, as "not in Crossref" and unreachable | DOI with /v1 matches a Crossref record; abstract read; status corrected (misattributed identifier), access abstract; "unreachable" wording replaced by "abstract only, body not read" everywhere | `citations.json`, `04_references/ref_15.md`, `01_checklist_and_references.md`, `02_claims_registry.md` (E-01 line), `03_scrutiny/group_A.md` (A-02, A-04), `group_E.md` (E-01), `06_synthesis.md` (opening paragraph, §4, §6, Appendix B, Appendix C) | A-02, A-04, E-01 | no (A-02 and A-04 remain Cannot Evaluate, E-01 Low) |
| 2 | Ref. 6 (C-016) described as "ion transfer through water layers" and "ion or water-mediated" and recorded as metadata; the abstract (opened) says only that ion transfer is a proposed, unproved explanation of contact electrification and does not mention water | Wording narrowed to ion transfer, with water as the reviewer's inference; C-016 confirmed at abstract level; used_for extended to F-02, F-03, synthesis | `citations.json`, `03_scrutiny/group_F.md` (F-02, F-03), `06_synthesis.md` (I-4, Appendix B, opening paragraph) | F-02, F-03 | no |
| 3 | E-04 integral and σ readings for φ = 5.3 eV (−0.43 against −0.45) about 20 % low | −0.54 against −0.58 (digitised); the agreement "within about 10 %" holds | `03_scrutiny/group_E.md` (E-04), `00_extraction.md` | E-04 | no |
| 4 | Quotation not verbatim: "origin remains unclear"; "charge near the surface"; "upper limit of ~30 nm"; "strongly influences"; Ref. 25 abstract "by the method" | Replaced by the exact words | `06_synthesis.md`, `03_scrutiny/group_E.md`, `group_D.md`, `04_references/ref_25.md` | I-2, I-3, E-02, E-04, D-04 | no |
| 5 | "read by a fetch sub-agent / as relayed" status of C-003, C-004, C-005 (not opened in this phase) | Opened again; quotations confirmed verbatim; notes and reference files updated | `citations.json`, `04_references/ref_13.md`, `ref_3.md`, `group_A.md`, `group_C.md`, `06_synthesis.md` | A-04, A-07, C-06, C-07 | no |
| 6 | E-05 judged Partially Supported, Major: the sensitivity of the depth to the input spectrum was an extrapolation to a spectrum the paper's reasoning does not use, and double counted E-02 | Defence pass: verdict Supported, severity none, confidence Low (section 5) | `03_scrutiny/group_E.md` (E-05 block and group summary), `06_synthesis.md` (I-3 heading and text, §2, §9 table, Appendix A), `04_references/ref_26.md`, `claims.json` | E-05 | yes: Partially Supported to Supported; Major to none |

Final sweep: after corrections, a search of every phase file (00 to 06, scrutiny, references) for "unreachable", "not reachable", "could not be reached", "fetch sub-agent" (as a status), "water layers", "by the method of", the old numbers and the unversioned Ref. 15 DOI found no remaining use of a source marked as an error. The remaining mentions of "fetch sub-agent" in the reference files state that the abstract was first read by a sub-agent and re-opened in Phase 7.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:
- C-010 (Ref. 11, Ohta 2017) and C-011 (Ref. 18, Ishii 1990): the PYS curve and the MAES spectrum behind the DOS conversion (A-07, Major; A-08, B-02); only how the paper uses them was checked.
- C-012 (Ref. 26, Labadz 1991): the eight charging points, the ~30 nm limit and the conditions (E-02 Major; E-03, E-04, E-05).
- C-009 (SM Ref. 6, Kunikiyo 2003): the theoretical alpha-quartz DOS used as the intensity scale (A-07); the abstract does not address it.
- C-014, C-015, C-017, C-018, C-019, C-020: records only (D-03; F-01; C-03 for Ref. 22; E-01 for SM Ref. 2; the checklist; F-07).
- C-013 (Ref. 15): corrected and read at abstract level; its body, with the photon-energy and signal-to-noise statements and the CNL derivation, was not read (A-02, A-04 Cannot Evaluate; E-01 Low).

No Critical finding and no Contradicted verdict depends on an unverified source. Final counts: 40 claims; verdicts 13 Supported, 24 Partially Supported, 1 Unsupported, 2 Cannot Evaluate, 0 Contradicted; severities 6 Major, 21 Minor, 0 Critical, 13 none.
