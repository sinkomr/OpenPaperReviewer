# Verification log

Done in a fresh context: no. No sub-agent tool was available in this session, so the whole review, including this phase, was done by one agent in one context, as SKILL.md allows. A checker that has not seen the reasoning would be more reliable; a qualified reader should treat this log with that in mind.
Web access: yes

## 1. Sources

All 16 sources in `citations.json` were looked up again with `scripts/verify_citations.py` (16 records match after the correction in §6, row 2). Each source the review treats as confirmed was opened in this run (full text from arXiv, or abstract from OpenAlex), and its quotation was compared with the opened text.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Pfeiffer & Schooley, JLTP 2, 333 (1970) | metadata | could not open | — | kept as unverified; no verdict rests on it negatively; statements about samples HR33/Nb20 marked unverified in synthesis §6 and Appendix C |
| C-005 | Müller et al., SSC 8, 549 (1970) | metadata | could not open | — | kept as unverified; E-07 magnitude and size statements marked unverified |
| C-013 | Erratum to Edge et al., PRL 117, 219901 (2016) | metadata | could not open | — | recorded as a notice on [4] only |
| C-014 | El-Awady et al., JMPS 57, 32 (2009) | metadata | could not open | — | possible misplacement of ref. [79] reported as a flag, not a finding |
| C-015 | Uchic et al., Science 305, 986 (2004) | metadata | could not open | — | used only as checklist benchmark (P-43, P-45) and a cosmetic note; unverified judgement |
| C-016 | Giannuzzi & Stevie, Micron 30, 197 (1999) | metadata | could not open | — | used only as checklist benchmark (P-44); unverified judgement |

Valid: C-001, C-002, C-003, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (10 sources).

Checks of what each valid source is used for:
- C-001: arXiv v1 searched for "strain" and "pressure": no hits; supports only the general QC statement. Used that way (F-02, F-03).
- C-002: the quoted sentence and the biaxial-mode passage were found verbatim; "on the range of 0.3%" found verbatim.
- C-003: quoted Fig. 1 caption, "the enhancement is relative (not absolute)", sample size 2 x 0.2 x 10 mm3 and carrier concentration found verbatim.
- C-006, C-007, C-008, C-011, C-012: quotations match the OpenAlex abstracts. The review uses each only for what the abstract says, and marks the rest unchecked (E-07 magnitude, E-08, F-13).
- C-009: abstract sentence and "Young’s modulus ~270 GPa" (Fig. 1 caption) found verbatim; the material is 0.2% Nb-doped STO at 300 K, as the review states.
- C-010: "The penetration depth of optimally-doped strontium titanate is 870nm." found verbatim. The review's statement "larger at lower doping" rests on the abstract's statement that superfluid density equals carrier density on the underdoped side. The table values (~1–1.6 μm) were read from a garbled text extraction, so the review uses the range only as an illustration.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, Topic 3 | 0.1% strain; ≈0.037–0.04% with E≈270 GPa | 0.100%; 0.037% | 0.1 GPa / 100 GPa; 0.1 GPa / 270 GPa | yes |
| Topic 3, synthesis §7 | E underestimated ~2.7x | 2.7 | 270 / 100 | yes |
| E-02, synthesis 3.2.3 | ~7 nm shortening | 6.7 nm | 12 μm × 0.00056 | yes |
| B-03 | 81%, 72%, 36% | 80.6%, 71.7%, 36.2% | 1−12/62; 1−13/46; 1−30/47 | yes |
| B-06, B-07 | ratios 2.4–4.4; 2.9, 4.0, 3.8, 4.4, 4.0, 3.9, 2.4, 1.8 | 2.92, 3.96, 3.81, 4.43, 4.03, 3.89, 2.40, 1.83 | 181/62, 182/46, 179/47, 155/35, 117/29, 35/9, 12/5, 2.2/1.2 | yes |
| B-06, C-04, Topic 1, synthesis 3.2.2 | screened fraction 0.51 (λ=0.87 μm) to 0.28 (λ=1.6 μm); max gain ~2–3.6 | 0.514 / 1.95; 0.279 / 3.59 | f = 1 − (2λ/R)·I1(R/λ)/I0(R/λ), R = 3 μm; gain = 1/f (Bessel series evaluated numerically) | yes |
| C-03 | ≈ −0.35 Φ0/A signal, ±0.08 noise at 405 mK | −0.35; ±0.075 | −70/200; 15/200 (display units / x200) | yes |
| C-05 | 282 mK: ≈ −90 (Fig. 2) vs ≈ −117 (Fig. 4a); 328 mK: −32 vs −35; 356 mK: −11.6 vs −12 | −90; −31.7; −11.6 | −180/2; −190/6; −185/16 | yes (readings ±2–3 display units) |
| F-13 | ≈135 MPa for −0.05% strain | 135 MPa | 0.0005 × 270 GPa | yes |
| F-14 | factor ≈2 below 100 MPa | 2 | 100 / 50 | yes |

## 3. Quotations

All 52 claim texts were compared by script with the whitespace-normalized pdftotext of the paper: 50 match exactly; B-03 ("70-100%") and F-05 ("strain-tuning") match except for a line-break hyphen in the extracted text and are verbatim as printed. All 41 full-form "Claim (verbatim)" lines in the Phase 3 files match the registry. The other quotations from the paper used in the review were also checked: "The exact dimensions of Pfeiffer’s samples are unknown to us", "Experiments with c-axis compression should suppress the superconducting state for the same reasons", "approximately 4 V for all temperatures", "huge tunable strains, structural homogeneity, and sample versatility", and the data-availability statement. All are verbatim. Locations were checked against the page map in `00_extraction.md`.

## 4. Consistency

`claims.json` was generated from the registry and the Phase 3 blocks by script. Appendix A of the synthesis was generated from `claims.json`. §9 of the synthesis maps Partially Supported → "established in part" and Unsupported → "not established", and agrees with `claims.json`. No claim differs between the three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-04 (Critical) | The c-axis assignment follows from the known alignment of SrTiO3 domains under stress [65,66,72] and the steps in Fig. S1; the signs then match soft-mode models. | yes: E-04/E-05 (orientation not stated, no structural probe; steps not specific), F-02 ([11] allows either sign) | none |
| F-05 (Critical) | Size-dependent domain mobility is well documented ([65], [78]); the micropillar is the extreme small-size case and behaves differently from bulk. | yes: F-05 (earlier sample sizes unknown per p. 11; [C-003] bulk non-monotonic with a different explanation; [C-006] bulk reorients fully) | none |
| A-07 | The pickup loop is centred on the pillar and the base is 35 μm below; the signal is dominated by the pillar. | yes: the gradual approach curve vs the abrupt Ti approach (Fig. 2 vs 3) suggests otherwise, and no coupling estimate is given | none |
| B-04 | The Ti control shows contact effects are small, so the large drop must be intrinsic. | yes: D-03 (different thermal conductance, same-sign dip growing near Tc) | none |
| B-06 | Ti shows no rise, so the rise is intrinsic to SrTiO3. | yes: accepted as intrinsic to the SrTiO3 sample; the issue is the pillar's share and the size of the rise vs a screening bound | none; confidence kept Medium because the screening model is approximate |
| B-10 | Fig. 2 plainly shows both branches at all temperatures. | yes: the observation is credited; the "low stress" attribution is the problem | none |
| C-02 | The blue curve reaches zero at ~250 mK, which defines the suppressed Tc. | yes: offsets of +1 to +3 Φ0/A and non-monotonic values make that criterion unreliable | none |
| C-03 | A clear signal at 405 mK under stress and none at zero stress shows Tc > 405 mK. | yes: partially credited; amplification of a sub-noise signal not excluded | none |
| D-03 | Identical procedure on a superconducting pillar with similar Tc is the right control. | yes: credited as a good control; heating and geometry differences remain | none |
| E-02 | The steps' size and abruptness are what domain switching gives; Ti shows none. | yes: the size is plausible (≈7 nm computed); stick–slip not excluded; Ti geometry differs | none |
| E-04 | Small samples are monodomain [65] and simulations show c along the pillar axis [72]. | yes: [65] not readable, [72] is BaTiO3 and the detail is unchecked; orientation not stated | none |
| E-05 | The combination of non-monotonic susceptibility, stress steps and literature makes domains the natural explanation. | yes: Partially Supported credits plausibility | none |
| E-06 | "suggest" is hedged. | yes: generalization from one pillar is the issue, not the hedge | none |
| F-01 | Follows logically from the domain picture. | yes: blocked by B-04, E-04 | none |
| F-02 | [11] does show that modes parallel and perpendicular to c respond oppositely, which is the paper's point. | yes: credited as Partially Supported | none |
| F-06 | The statement is a reasoned expectation. | yes: worded as "This manuscript shows", which one sample cannot | none |
| F-11 | The technique is new and worked. | yes: credited in narrower form | none |
| F-14 | 50 MPa vs 100 MPa is a factor of 2, and [91] used mobile-domain samples. | yes: uncertainty of stress and of [91] value make the factor inconclusive | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 and C-03 were marked headline in the registry, though neither the abstract nor the conclusions make a Tc claim (Phase 0 had listed them as candidates). As headline claims, C-02 (Unsupported) would have required Critical. | Headline flag set to no, with the reason recorded in the registry. The verdicts and severities were judged on the merits and are unchanged. | 02_claims_registry.md, 03_scrutiny/group_C.md, claims.json | C-02, C-03 | no |
| 2 | C-013 reference text lacked authors, so the record check reported a mismatch. | Authors added. | citations.json | none | no |
| 3 | "Blocked by" was listed for C-02, C-04 and E-06, which fail on their own evidence. | Removed. | 03_scrutiny/group_C.md, group_E.md | C-02, C-04, E-06 | no |
| 4 | In Phase 1, the Crossref search returned wrong DOIs for refs [53], [63], [86]. | Re-searched; correct records found and matching. | 01_checklist_and_references.md | none | no |
| 5 | The synthesis said the factor 2.9–4.0 occurred "at 13 mK"; it spans 13–48 mK (2.9 at 13 mK). | Wording corrected in the synthesis and in Topic 1. | 06_synthesis.md, 05_methods.md | B-06 | no |
| 6 | Garbled control example in D-03 ("above 105 K-structured differently"). | Rewritten. | 03_scrutiny/group_D.md | D-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was found to be in error; the six sources that could not be opened are used only as unverified, and none is the basis of a negative verdict.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-004 (Pfeiffer & Schooley 1970): the paper's account of samples HR33 and Nb20 and of Pfeiffer's view on domain switching (F-05, F-08, F-10 context).
- C-005 (Müller et al. 1970): the stress magnitude for domain alignment (E-07) and the size dependence of domain states (E-04, F-05 context).
- C-013 (erratum to [4]): content unknown.
- C-014 (El-Awady et al.): possible misplacement of ref. [79], reported as a flag.
- C-015, C-016: benchmarks for ad hoc checklist items P-43–P-46 (unverified judgement).
