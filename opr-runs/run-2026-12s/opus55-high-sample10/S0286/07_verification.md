# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the work folder, but not the reasoning that produced them)
Web access: yes (through a proxy: api.crossref.org and iopscience.iop.org answered; api.semanticscholar.org answered HTTP 429; RSC, Wiley, Elsevier, ACS, Science and xdb.lbl.gov were not tried again, having been blocked in the review phases)

## 1. Sources

Collect: a search of all phase files for citation ids and for sources named in the text found C-001 to C-013 from Appendix B, plus four sources the review describes without an id: the paper's [33] (deep-dived in `04_references/ref_33.md`), [53] (A-10), [50] and [68] (F-10, synthesis §4). They were added as C-014 to C-017. `verify_citations.py` on `citations.json`: 15 matches, 2 with no identifier (C-013, C-014); no mismatch.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Hirschorn et al. 2010, J. Electrochem. Soc. 157, C452 | abstract (iopscience, re-opened) | error | unsupported | patch in place: F-01 said the source shows "many kinds of distribution produce CPE behaviour" and E-08 "several kinds of distribution"; the abstract says CPE behaviour "may be attributed to the distribution of physical properties in films, in the direction normal to the electrode surface". Wording narrowed in E-08, F-01, ref_62 and synthesis §6. No verdict changes: E-08 and F-01 rest on the paper. |
| C-005 | Dunn, Kamath, Tarascon 2011, Science 334, 928 | abstract (Crossref record) | error | unsupported | patch in place: D-06 said [76] "is not a source for the method"; an abstract cannot show what the full text omits. D-06 now says the abstract does not mention scan-rate or b-value analysis, as ref_76 and the synthesis already did. |
| C-014 | Marcus 1994, Chem. Rev. 94(5), 1445, as cited ([33]) | none | could not open | — | ref_33 and the synthesis said "the cited volume and pages belong to a different article". The record Crossref returned (Alberty, doi:10.1021/cr00030a001) is Chem. Rev. 94(6), 1457–1482: another issue and page range, so that statement was not supported. Replaced by "no matching record found; the closest match is a different article in another issue". |
| C-003, C-004, C-006 | Augustyn 2014; Brug 1984; Córdoba-Torres 2015 | metadata | could not open | — | publisher sites blocked; Semantic Scholar 429. Method background only; no verdict rests on them. Kept as unverified. |
| C-007 to C-011, C-016, C-017 | Crossref records for mismatched or irrelevant paper references; Simonov 2020 | metadata | could not open | — | record-level facts only (re-confirmed by `verify_citations.py`); kept as unverified; no verdict rests on them. |
| C-013 | X-ray Data Booklet (recall) | none | could not open | — | kept unverified; A-10 is Minor, Low confidence and does not rest on it. |

Valid: C-002 (Kettle 2011; abstract re-read, supports B-01, B-08, B-10 uses), C-012 (Woodford 2010; publisher abstract and erratum page opened, the erratum doi:10.1149/1945-7111/acf346 is real; upgraded from unverified to confirmed), C-015 (He 2003; abstract read, an introduction to 2D XRD that does not mention fluorescence) (3 sources).

## 2. Numbers

All the review-derived figures behind Critical and Major findings and Contradicted verdicts, then five others chosen at random (marked *).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| group E calc. 1; E-07, F-01 (phase bound) | NiHCF 67°, n ≥ 0.74; Fe 66° (n ≥ 0.73); Co 58° (n ≥ 0.64); n = 0.60 caps at 54° | 66.8°, 0.743; 65.8°, 0.731; 58.0°, 0.645; 54.0° | arctan(9350/4000), arctan(600/270), arctan(5800/3620); 0.60 × 90°. Bound: every element's −phase lies in [0°, 90°), so the sum's phase cannot exceed the largest, max(n·90°, 45°) | yes |
| group E calc. 2; E-05 (forward simulation, 0.1 Hz) | Fe 141 − 15j / 1434 − 1308j; Co 3540 − 1391j / 5324 − 3175j; Ni 1645 − 1488j / 2537 − 2380j Ω | 141 − 15j / 1434 − 1308j; 3540 − 1391j / 5324 − 3176j; 1645 − 1488j / 2537 − 2380j | Z = Rs + R/(1 + RQ(jω)ⁿ) + W term, ω = 0.628 s⁻¹; W as σ(1 − j)/√ω or 1/(Y₀√(jω)), Table 6 values | yes |
| E-03, E-04 (impedance ratio) | ≈15 (|Z| and Z′); 35 / 1.54 decades for Table 5; 1.17 decades | |Z| 10170/658 = 15.5; Z′ 4000/270 = 14.8; 9000/260 = 34.6, log 1.54; log 14.8 = 1.17 | from Fig. 8a points and Table 5 | yes |
| E-06 (R ratio) | 68 | 68.5 | 8.9 × 10³ / 1.3 × 10² | yes |
| D-07, D-08 (NiHCF b) | Fig. 7 points 0.28 ± 0.18; Fig. 6c anodic 0.86; cathodic ≈1.2 | 0.27 ± 0.17; 0.86 ± 0.07; 1.22 | OLS of log j on log ν: (10, 25, 50; 0.0060, 0.0097, 0.0091); (10, 25, 50; 0.008, 0.016, 0.032); log(0.133/0.008)/log(10) | yes (within rounding) |
| D-07, D-08 (figure re-read) | Fig. 6c 50 mV s⁻¹ markers ≈ +0.032 and −0.037 mA cm⁻²; 100 mV s⁻¹ cathodic ≈ −0.133 | re-read from the 600-dpi crop: markers at ≈ +0.032 (0.40 V) and ≈ −0.037 (0.55 V); 100 mV s⁻¹ cathodic minimum ≈ −0.133 at 0.55 V; 100 mV s⁻¹ anodic is a shoulder, not a peak | figure image | yes (nuance on the anodic branch added to D-07) |
| E-07, F-01 (figure re-read) | NiHCF lowest-frequency point Z′ ≈ 4.0 × 10³, −Z″ ≈ 9.35 × 10³ Ω | ≈ 4.0 × 10³, ≈ 9.4 × 10³ Ω | Fig. 8a embedded image against axis ticks | yes |
| group D calc.; D-10, D-11 (deposit thickness) | 1.04 µmol cm⁻², 1.66 µm; 200 nm needs ≈12 mC cm⁻² | 1.036 µmol cm⁻², 1.656 µm; 12.1 mC cm⁻² | 0.1 C cm⁻² / 96485; ρ = 4 × 307 / (N_A × (10.2 Å)³) = 1.92 g cm⁻³; t = n·M/ρ | yes |
| D-10 (electroactive content) | ≈80-fold | 83 | 2.9 / 0.035 mA cm⁻² | yes |
| group A calc.; A-04, A-06 (resolution) | 0.05° → 0.03 Å; 0.1 mm height → 0.020–0.027 Å | 0.029 Å; 0.035–0.047° → 0.020–0.027 Å | Δa = a·cotθ·Δθ at 2θ = 17.52°; Δ2θ = 2s·cosθ/R, R = 240–320 mm | yes |
| A-04 (Table 1 differences) | +0.04, +0.21, −0.01 Å | same | Table 1 subtraction | yes |
| A-01* (indexing) | (220) at 28.95–29.34°, (311) at 34.09–34.55° for a = 9.99–10.12 Å | (220) 28.95–29.34°, (311) 34.55° at 9.99 Å | Bragg's law, λ = 1.78896 Å | yes |
| A-02* (Kα doublet; Si lines) | Kα1–Kα2 ≈0.04° at 17.4°; Si(111) 33.15°, Si(200) 38.46° | 0.038°; 33.15°; 38.46° | Δ2θ = 2tanθ·Δλ/λ; Bragg with a_Si = 5.431 Å | yes (Si(200) is forbidden in the diamond structure but often appears from wafers by multiple diffraction; the review already calls this a hypothesis) |
| A-05* (NaCl CoHCF lattices) | 10.23–10.27 Å and 9.99–10.03 Å | a(17.36°) = 10.27, a(17.78°) = 10.03 Å | a = λ√3/(2 sinθ) | yes |
| A-09* (LiCl FeHCF) | −0.09 Å; (111) at 17.71° | 10.03 − 10.12 = −0.09; a(17.71°) = 10.07 Å | Table 1; Bragg | yes (the figure reading gives 10.07 Å, within the ±0.03 Å reading uncertainty of Table 1's 10.03; verdict rests on Table 1) |
| B-07* (269 cm⁻¹ component) | half height at ≈2343 cm⁻¹ | 2343.1 | 2208.6 + 269/2 | yes |

## 3. Quotations

All 62 claim texts were matched by `build_claims.py` against the `pdftotext -layout` text: 52 exact, 6 as words only (B-05, B-07, B-08, C-05, C-06, D-05), 4 not found (B-02, D-06, D-11, F-02). All ten were then checked by hand against a plain `pdftotext` extraction and the layout text. All are verbatim and correctly located. The misses are extraction artefacts: subscripts in NH4+ and NH4Cl, "cm−1", hyphenation at a line break ("diffusion-influenced"), a page break with Table 1 inside D-11, line breaks in the two-column abstract (F-02, B-05), and the ellipsis in B-02. Quotations of the paper inside blocks were spot-checked for the Critical and Major findings (§2.3 "without baseline correction", §3.4.1 "outside the scope", §3.5 "relative fitting errors below 10%", Table 5 and 6 values): verbatim, with one misquotation of Table 5 in E-04 (FeHCF 2.7 × 10² and CoHCF 3.62 × 10³ Ω given for the table's 2.6 × 10² and 3.6 × 10³ Ω), corrected.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write` (0 problems). Each claim's verdict, severity, confidence and tier in the synthesis Appendix A was compared programmatically with `claims.json`: 62 of 62 agree. The headline table in synthesis §9 agrees with the verdicts. Totals: 14 Supported, 17 Partially Supported, 17 Unsupported, 14 Contradicted; 7 Critical, 14 Major, 27 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 (Critical) | The body admits vacancies were not quantified; the abstract summarizes indicators (O content, Raman widths, cracking) that the PBA literature [47–49] associates with vacancies. | yes, in A-07 (alternatives: water, amorphous fraction, second phase, oxidation state) and A-06 (no XRD broadening, so microstrain is not seen) | none. Re-rated: the stated limitation (§3.3 p. 7) is ignored by the abstract and conclusions, so the cap at Minor does not apply; vacancy formation and microstrain hold in no narrower form (a weaker statement, "NaCl films are more hydrated and heterogeneous", is a different claim, B-06), so Unsupported and Critical stand | — |
| B-03 (Critical) | "Defect concentration" in the abstract is shorthand for the disorder indicators that vary. | yes, in B-03 and A-07 | none; the abstract states as observed what §3.2 and §3.3 say was not measured | — |
| D-08 (Critical) | The NiHCF peaks are swamped by the rising anodic tail, so the authors extracted smaller, corrected currents, and the peak vanishes at 100 mV s⁻¹. | partly; answered here with evidence | answered with evidence (added to D-07): §2.3 p. 3 says peak currents were taken "directly from the corresponding peak maxima without baseline correction", and the Fig. 6 caption says the markers are the currents used; those markers (+0.032, −0.037 mA cm⁻² at 50 mV s⁻¹) are 3.5–4 times the Fig. 7 values. Only the anodic 100 mV s⁻¹ peak becomes a shoulder; the cathodic one is the clearest. Fe–Co difference is within uncertainty. Contradicted and Critical stand | — |
| F-01 (Critical) | n is only a descriptor (§3.5), and the fit may be valid over most of the spectrum. | yes, in E-07, E-08 and F-01 | none. The phase bound applies at every frequency, and the drawn NiHCF fit line itself ends at ≈60°, above the 54° that n = 0.60 allows; the abstract's "strong correlation" claims more than a descriptor | — |
| F-02 (Critical) | §3.4.1 p. 9 states that electrolyte-specific kinetics are outside the scope. | yes, in F-02 and synthesis I-2 | none: the limitation is stated in the body but the abstract's headline claims the electrolyte–transport correlation, so the paper's conclusions ignore it | — |
| F-05 (Critical) | Defect-network language is interpretation, flagged as such. | yes, in F-05 | none; no measurement of organization or connectivity, and the abstract says "these results demonstrate" | — |
| F-06 (Critical) | §3.6 argues that larger lattices "here" come with more disorder, so expansion alone does not explain transport. | yes, in F-06 | none; the electrolyte series has no transport data and the KCl series co-varies with lattice size | — |
| A-04 (Major) | Fe and Co both expand; Ni is within error. | yes, in A-04 | none; headline narrowed, so Major | — |
| A-06 (Major) | "Broadening" may mean the broad humps under the Bragg peaks. | yes, in A-06 (humps are a background, not Bragg broadening) | none | — |
| D-04 (Major) | The paper itself puts kinetics outside the scope (§3.4.1). | yes, in D-04 | none; the conclusions (F-07, F-09) still use the CVs to rank electrolytes | — |
| D-07 (Major) | As for D-08. | answered here with evidence (see D-08) | answered with evidence | — |
| D-10, D-11 (Major) | §3.5 p. 9: thin films used for stability; "films of identical thickness". | yes, in D-10 and D-11 (thickness not measured, 50 mC gives ≈1.7 µm, 80-fold current difference) | none | — |
| E-05 (Major) | "Relative fitting error" may be a modulus-weighted mean over many high-frequency points. | yes, in E-05 (iv) and (ii): Table 6 parameters reproduce none of the spectra under either reading of W | none | — |
| E-07 (Major) | A different circuit could give lower n. | yes, in E-07 (the paper reports this circuit) | none | — |
| F-03, F-07, F-08, F-11 (Major) | The KCl series does show impedance rising with Raman width; KCl beats NaCl and LiCl. | yes; each verdict already states the narrower form | none; headline claims narrowed, so Major | — |
| F-04 (Major) | Insertion in PBAs couples ions and electrons by definition. | yes, in F-04 | none; "governed by" coupled transport is not separated from ionic transport | — |
| F-09 (Major) | §3.7 is offered as interpretation of Eq. 2. | yes, in F-09 | none; "lowest transport resistance" among electrolytes has no comparison | — |

No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-001 (Hirschorn) cited for "many kinds" / "several kinds of distribution" producing CPE behaviour | statements narrowed to the abstract's "may be attributed to the distribution of physical properties in films, in the direction normal to the electrode surface"; status confirmed → corrected | 03_scrutiny/group_E.md, 03_scrutiny/group_F.md, 04_references/ref_62.md, 06_synthesis.md (§6, App. B) | E-08, F-01 | no |
| 2 | C-005 (Dunn 2011) cited as "not a source for the method", which an abstract cannot show | D-06 now says the abstract does not mention scan-rate or b-value analysis and the full text was not read; status confirmed → corrected | 03_scrutiny/group_D.md, 06_synthesis.md (App. B) | D-06 | no |
| 3 | [33] Marcus: "the cited volume and pages belong to a different article", not supported by the Alberty record (94(6), 1457–1482) | replaced by "no matching record; closest match is a different article in another issue"; added as C-014 | 04_references/ref_33.md, 03_scrutiny/group_F.md, 06_synthesis.md (§6, App. B) | F-09 | no |
| 4 | Sources described without a citation id: [53], [50], [68] | added as C-015 (abstract read: confirmed), C-016, C-017 (records only); A-10 and F-10 now cite them | 03_scrutiny/group_A.md, 03_scrutiny/group_F.md, 06_synthesis.md (App. B) | A-10, F-10 | no |
| 5 | C-012 (Woodford erratum) marked metadata/unverified | publisher abstract and erratum page opened; erratum is J. Electrochem. Soc. 170, 099001 (2023); status → confirmed | 06_synthesis.md (App. B, App. C) | F-09 (synthesis §4) | no |
| 6 | E-04 misquoted Table 5 (FeHCF 2.7 × 10², CoHCF 3.62 × 10³ Ω) | corrected to the table's 2.6 × 10² and 3.6 × 10³ Ω | 03_scrutiny/group_E.md | E-04 | no |
| 7 | D-07 did not answer the strongest defence (background-corrected currents; anodic peak lost at 100 mV s⁻¹) | added §2.3 p. 3 ("without baseline correction"), the Fig. 6 caption on the markers, and the anodic-shoulder nuance; basis extended to §2.3 p. 3 | 03_scrutiny/group_D.md | D-07, D-08 | no |
| 8 | Appendix B lacked sources found in Step 1; its "statements resting on unverified sources" line omitted them | Appendix B extended to C-017; unverified-statement line updated | 06_synthesis.md | F-10, F-09 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The superseded statements ("many kinds of distribution", "several kinds of distribution", "not a source for the method", "belong to a different article", "multiple-origin") no longer occur in any phase file other than this log.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-003 (Augustyn 2014), C-004 (Brug 1984), C-006 (Córdoba-Torres 2015): method background in the checklist (P-27, P-28), D-06, D-08, E-05, E-08; no verdict rests on them.
- C-007 to C-010, C-016, C-017: record-level facts in the reference triage (synthesis §4), including that [50] and [68] do not address Li+ desolvation (F-10, from titles).
- C-011 (Simonov 2020): context only in F-05.
- C-013 (recall of X-ray energies): A-10, Unsupported, Minor, Low confidence.
- C-014 ([33] as cited): that no matching record was found (F-09, synthesis §4 and §6).
No Contradicted verdict and no Critical severity rests on an unverified source: all seven Critical findings and all Contradicted verdicts have bases in the paper.
