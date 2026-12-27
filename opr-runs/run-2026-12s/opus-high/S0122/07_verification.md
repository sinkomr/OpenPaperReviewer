# Verification log

Done in a fresh context: yes
Web access: yes (arxiv.org, export.arxiv.org, api.crossref.org and nature.com reachable; publisher sites of APS, ACS, Elsevier and IOP outside this session's network policy)

Read in full: 06_synthesis.md, 02_claims_registry.md, the scrutiny blocks of every Critical, Major and Contradicted claim (A-01, A-02, A-11, B-02, B-05, B-06, B-09, B-11, B-12, D-01, D-02, D-04, D-05, E-05, E-06, E-07, E-13, E-14), the Phase 4 deep-dive files and the checklist. Other passages were found by searching. Mechanical checks were run first: `verify_citations.py` on `citations.json`, then `build_claims.py --paper paper_raw.txt --write`.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Feenstra, Stroscio & Fein, Surf. Sci. 181, 295 (1987) | metadata | could not open | — | kept as unverified practice benchmark; no verdict rests on it |
| C-010 | Egerton, Li & Malac, Micron 35, 399 (2004) | metadata | could not open | — | kept as unverified practice benchmark; no verdict rests on it |
| C-011 | Rossnagel et al., PRB 63, 125104 (2001) [43] | metadata | could not open | — | unverified; E-10 rests on [5] and [42] |
| C-012 | Zhou et al., PRB 99, 125104 (2019) [34] | metadata | could not open | — | unverified; E-01 stays Partially Supported (5.4 GPa unchecked) |
| C-013 | Claessen et al., PRB 54, 2453 (1996) [23] | metadata | could not open | — | unverified; not a basis of any verdict |
| C-014 | Dette et al., Nano Lett. 14, 6533 (2014) [44] | metadata | could not open | — | unverified; E-11 stays Cannot Evaluate |
| C-015 | Al-Kuhaili et al., J. Phys. D 35, 910 (2002) [45] | metadata | could not open | — | unverified; E-11 stays Cannot Evaluate |
| C-016 | Chastain & King, Handbook of XPS (1992) [41] | none | could not open | — | unverified; C-08 judged on internal consistency only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

Records: `verify_citations.py` matched 13 identifiers. C-006 is reported as a first-author mismatch: the Crossref record gives the first author as "Sky Zhou" (J. S. Zhou), with title, journal and year agreeing, so it matches on inspection, as Phase 1 found. C-013 failed on HTTP 429 in the second run; it matched in the first run of this phase. "Title not found" notes for C-003, C-005, C-012 and C-014 come from MathML or `<sub>` markup in the record titles; compared by hand, they agree. C-016 has no identifier. No correction or retraction was reported on any record.

Sources opened in this phase. Every source that a Critical or Major finding or a Contradicted verdict cites was reopened:
- C-001 (D-01, D-04, A-11, B-02): full text at nature.com. It confirms "a negative band gap of about −0.8 eV", bulk lattice constants "3.777 (6.495) Å", the 92 ± 3 K single-layer CDW, no CDW in two-layer and multilayer films, and STS at 4.2 K.
- C-004 (B-05): full text of arXiv:1206.4407v1. It confirms "Td ∈ [5, 7] eV for all studied compounds", with TiTe2 among them, and the MoTe2 threshold of 5.9 eV, about 270 keV. The published PRL record matches.
- C-005 (A-01, A-02, A-11): the abstract from the Crossref record confirms that the TiX2 crystals were grown by CVT "using iodine as a transport agent" and characterised "by compositional and structural analyses". The IOP full text was refused by the network policy, so the review's remark that conventional ampules run near atmospheric pressure remains a judgement, as the review already says.
- C-008 (A-11): abstract from the Crossref record; the quotation agrees. Phase 4 had recorded no URL for it.
- C-003 (B-06): the arXiv abstract confirms the start of the monoclinic (C2/m) transition at about 8 GPa. Phase 4 had read the full text.
- C-002, C-006 and C-007: the recorded quotations were compared with the abstracts as fetched in this phase, and all agree. For C-007 the full abstract goes further than Phase 4 recorded. Its closing sentences report the sulphide structure, two square PbS domains on Pb(100). Phase 4 had stated that the sulphide part was "not reached". That was an error in the review's reading of the source, not in the citation, and it is corrected under E-04 (section 6).
- An arXiv title search for [34], [43], [23] and [44] found no preprints.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, I-3 | N2 fill ≤ 0.026–0.028 atm at 900–1000 °C | 0.0262–0.0284 atm | (5 Torr / 760) × (1173–1273 K / 295 K) | yes |
| A-01 | Te2 vapour 4–14 atm if all vaporised | 3.7–14.1 atm | 0.81 mmol × 0.08206 × (1173 K / 21.2 cm³ … 1273 K / 6.0 cm³); V = π r² × 12 cm, bore 0.8–1.5 cm | yes (3.7 rounds to 4) |
| A-03, I-4 | 1.103 mmol Ti, 1.623 mmol Te, Te/Ti = 1.47, ≤ 74% as TiTe2 | 1.1031, 1.6230, 1.471, 73.6% | 0.0528/47.867; 0.2071/127.60; 1.623/(2 × 1.103) | yes |
| A-10, I-4 | SAED spot spacing 0.089 Å⁻¹ vs 0.306 Å⁻¹, factor 3.4 | 0.088–0.095 Å⁻¹ (re-measured); 0.3057 Å⁻¹; factor 3.2–3.5 | autocorrelation of native Fig. 3(a): nearest vectors 46.5, 49.5 and 50.4 px; scale bar ≈ 106 px = 0.2 Å⁻¹; 2/(√3 × 3.777 Å) | yes |
| D-01, I-1 | 27 nm RMS ≈ 40 layers | 41.9 | 27.23 / 0.6495 | yes |
| D-04, I-2 | 3.53 kBT ≈ 90 meV at 298 K; 8.22 meV = 0.32 kBT; ratio ≈ 11 | 90.6 meV; 0.320; 11.0 | kB = 8.617 × 10⁻⁵ eV/K × 298 K = 25.68 meV | yes |
| D-04 | set point 1.1 GΩ gives 20 pA at 22 mV; Fig. 9(a) 80 pA; Fig. 9(b) ≈ 1 nA at 22 mV | 20 pA; Fig. 9(a) re-read 80 pA at +22 mV; Fig. 9(b) ±1 nA at −22/+24 mV | 22 mV / 1.1 GΩ; native Fig. 9 images re-read | yes |
| D-05 | zero-current region ≈ 16 ± 2 mV (−9 to +7 mV) | ≈ 14–16 mV (about −8 to +6.5 mV) | read from the native Fig. 9(b) | yes, within the stated ± 2 mV |
| B-05, I-6 | Te knock-on E_max = 3.9 eV at 190 keV | 3.87 eV | 2E(E + 2mc²)/Mc² = 2·190·1212 keV² / (127.60 × 931494 keV) | yes |
| Random: A-09 | c from (00l): 6.28, 6.396, 6.424, 6.452 Å; Nelson–Riley ≈ 6.49 Å | 6.281, 6.396, 6.424, 6.452; intercept 6.486 Å | c = lλ/(2 sin θ), λ = 1.5418 Å; linear fit of (002)–(004) against ½(cos²θ/sin θ + cos²θ/θ) | yes |
| Random: A-09 | quoted c 1.2% below 6.495 Å | 1.23% | (6.495 − 6.415)/6.495 | yes |
| Random: B-02 | 0.320 ± 0.010 nm fringes | 0.3195 nm (range 0.311–0.329) | 10 nm / 205 px × 6.55 px (6.37–6.74 px) | yes |
| Random: B-02 | d(100) = 0.327 nm; d(002) = 0.325 nm | 0.3271; 0.3248 nm | √3 × 0.3777/2; 0.6495/2 | yes |
| Random: synthesis §2 | Ti 2p splitting 6.07 eV; Te 3d 10.39 eV | 6.07; 10.39 eV | 461.07 − 455; 582.53 − 572.14 (paper, p. 8) | yes |

Figure images were looked at again only for values that a Critical, Major or Contradicted finding rests on: Fig. 9(a,b) (D-04, D-05), Fig. 3(a) (the SAED scale point in A-11) and Fig. 5 (B-05, B-11, B-12). In Fig. 5 the "Cu" line sits at ≈ 0.27 keV and rises strongly after exposure, as stated. The Si line at 1.74 keV is near baseline before exposure and prominent after it, with Ti, Te and Cu K all falling. The Fig. 3(b) lattice-vector lengths (B-06) were not re-measured: the Major finding on B-06 rests on the absence of indexing and of a tilt control, not on those lengths.

## 3. Quotations

All 64 claim texts were matched mechanically against `paper_raw.txt`. Of these, 61 matched exactly. The other three, D-04 ("metalto-semiconductor"), D-07 ("airexposed") and E-17 ("highpressure"), fail only because pdftotext drops the hyphen at a line break. Checked by hand at paper_raw.txt lines 28–29, 263 and 75–76, they are verbatim and correctly located.

The 140 quoted strings in 06_synthesis.md, 05_methods.md and the scrutiny files were also matched mechanically. Every quotation from the paper was found, including "inert to ambient air" (p. 2), "very stable in air" (p. 4), "breaking down of the crystal into different diffraction planes … grain boundaries … domain formation" (p. 6), the set point "1 nA … 1.1 V" (p. 4) and "repeated several times" (p. 4). The unmatched strings were quotations from outside sources, which were checked against those sources in section 1, or fragments split by the matcher across two quotations. One more string was not a quotation at all: in A-02, "higher pressure than conventional" was a paraphrase set in quotation marks, and it was reworded (correction 2).

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write`: 0 problems. The verdict, severity and confidence of all 64 claims in Appendix A of the synthesis were compared programmatically with `claims.json`. Before the corrections there were no differences. After correction 1 (E-04), the block, Appendix A and `claims.json` agree again. The section 3 issue headings (I-1 Critical; I-2 to I-7 Major) agree with the severities of the claims they list. The headline rule holds: D-01 is Unsupported and Critical; the other nine headline claims are Partially Supported and Major, except B-07, which is Supported.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | STM topography was measured ("All topography images and dI/dV measurements are made with the STM", p. 4). The two values are real measurements, and the adlayer is confirmed by XPS. | yes, in I-1 and D-01: no image, scan size or uncertainty appears anywhere in the paper (Figs. 1–9 searched again). Roughness depends on the scan area, and XPS supports the adlayer (D-02) but not the roughness values. | none | — |
| D-02 | The adlayer is shown by XPS and STS, so the conclusion holds whatever the roughness. | yes, in D-02: the adlayer is kept in that narrower form (XPS), and the roughness inference is not shown | none | — |
| D-04 | Fig. 9(b) shows a clear zero-current region and the fresh surface is ohmic. Re-cleaving restores the metallic curve (p. 8), so the change is a surface electronic transition. | yes, in D-04 (i)–(iv) and I-2. The set points are inconsistent, and the bias window lies inside the thermal window. A double-barrier junction from an insulating adlayer is not excluded. Rechecked here: at 298 K a gap of ±8 meV leaves f(−8 meV) − f(+8 meV) = tanh(8/51.4) ≈ 0.15 of the thermal window, so a real 8 meV gap would barely suppress zero-bias conductance. That supports the review's point. The narrower statement, a changed and non-linear junction, stands. | none | — |
| D-05 | The value is a rough estimate ("around 8.22 meV"), with no claim to resolution. | yes, in D-05: the extraction is not stated, and 8.22 meV matches neither the plateau width nor its half-width. The paper builds further inferences on it (E-12, E-13). | none | — |
| A-01 | Te vapour, not the N2 fill, gives more than 1 atm at 900–1000 °C. | yes, in A-01 "Alternatives" and "Strongest reading". The paper attributes the pressure to the pumping procedure, which cannot produce it, and states no Te pressure or volume. | none | — |
| A-02 | The sealed, N2 back-filled ampule with no transport agent differs from standard iodine CVT, so "unlike conventional" holds. | yes, in A-02 and I-3. A modified route is granted as the narrower statement, but "higher pressure" is not shown and no conventionally grown comparison is made. | none | — |
| A-11 | The c spacing within 0.1% of 1T-TiTe2 after extrapolation, hexagonal SAED, Ti and Te in EDS, and telluride XPS positions together are the usual identification of a known compound. | yes, in A-11 and I-4. The charge is Te-deficient (Te/Ti = 1.47, recomputed). No composition is measured. The SAED scale is inconsistent, re-measured here at 0.088–0.095 Å⁻¹ against 0.306 Å⁻¹. The paper attributes its anomalies to the growth, so composition is the competing explanation, which makes this more than a caveat. | none | — |
| B-05 | The paper hedges ("potentially forming"). Ethanol is the obvious source of –OH. | yes, in B-05: the hedge covers the products, not the attribution to ethanol. No solvent-free control or dose is given. C, Si and O rise together in Fig. 5 (re-read here), and knock-on of Te is ruled out by C-004 (reopened). | none | — |
| B-06 | The body says "monoclinic-like", a hedge, and Fig. 3(b) is measurably non-hexagonal. | yes, in B-06 and I-5. The abstract states "a distorted monoclinic phase" and credits XRD, but no XRD after exposure is shown. The non-hexagonal distortion is kept as the narrower statement. | none | — |
| B-09 | It is called only "reminiscent of" and a "possible" superlattice, and the paper itself offers domain formation (p. 6). | yes, in B-09. The hedge is in the text, but the conclusions go on to use the superlattice as evidence: E-13 in the abstract, and E-07's "additional diffraction spots corresponding to … oxides and hydroxides". By the rubric's exception, the stated limitation does not cap the severity at Minor. | none | — |
| B-11 | "Supports our hypothesis" is modest wording, and the paper notes that H cannot be detected (p. 6). | yes, in B-11, which cites the p. 6 caveat on H. EDS gives no chemical state, and the O rise comes with C and Si rises. The oxide/hydroxide conclusion of Sec. IV.ii–iii, which E-07 reuses, must be narrowed to "more oxygen". | none | — |
| E-05 | That bulk TiTe2 is air-stable is common knowledge in the field. | yes, in E-05. It is stated three times without citation and without a reference sample. No source either way was found, and the review does not claim it is false. | none | — |
| E-06 | It is a qualitative "point towards" interpretation. | yes, in E-06: it combines specimens with different treatments without a linking measurement, and its inputs (B-09, B-05) fail | none | — |
| E-07 | The SAED shows extra spots. | yes, in E-07 and B-09: the spots are split fundamental spots, none is indexed to an oxide, and the specimens differ | none | — |
| E-13 | "Suggests" and "possible" are hedged, and XPS shows a non-stoichiometric surface. | yes, in E-13 and I-7. The narrower statement (a partially oxidised surface, not pure TiTe2) is granted. No Ti:Te ratio is measured, so TixTey itself is not shown. | none | — |
| E-14 | XPS and photographs show rapid oxidation. | yes, in E-14: the oxidation is granted as the narrower form, and "against convention" rests on E-05 | none | — |

Re-rating on the rubric's tests alone gives the same severities. D-01 is a headline claim with no data shown in any form, so it is Critical. Each of the other nine headline findings leaves a narrower form standing, so they are Major. The non-headline Major findings (A-01, B-05, B-11, D-05, E-05, E-06, E-07) each force the narrowing of a headline claim or of a substantial conclusion of the paper. No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 was Partially Supported because the sulphide LEED result of [38] was said to be "not reached" in its abstract. The full abstract (Crossref record) reports it: "The sulphide structure is similar to that observed when the atomically clean Pb(100) surface is sulphided at 420 K", with two square PbS domains. | E-04 set to Supported, severity none, confidence Medium (abstract only). The citation verdict for [38] set to Supports. Synthesis §2, §4, §6 and Appendix A updated, as were the Group E summary counts. | 03_scrutiny/group_E.md; 04_references/ref_38.md; 06_synthesis.md; claims.json (rebuilt); citations.json (C-007 note) | E-04 | yes: Partially Supported/Minor → Supported/none |
| 2 | A-02 block set a paraphrase in quotation marks ("higher pressure than conventional"). | Reworded as plain text. | 03_scrutiny/group_A.md | A-02 | no |
| 3 | Synthesis §2 gave c ≈ 6.40–6.45 Å as the value from "their positions". That range comes from (002)–(004); (001) gives 6.28 Å. | Stated which reflections give the range. | 06_synthesis.md | A-08, A-09 | no |
| 4 | The Komsa et al. record (C-004) was given as "published version not looked up". | Published record doi:10.1103/PhysRevLett.109.035503 looked up and matched; used as the identifier in citations.json. | 04_references/ref_komsa2012.md; citations.json | B-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was found to be in error. The only error found was the review's reading of C-007, and the search for "sulph" and "not reached" now finds only the corrected wording.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-009 Feenstra et al. 1987: normalised conductance as standard STS practice (P-26, D-04 literature, methods Topic 2). It is a practice benchmark, not a verdict basis.
- C-010 Egerton et al. 2004: dose reporting as standard practice (P-27, B-05, methods Topic 4). It is a practice benchmark, not a verdict basis.
- C-011 [43]: E-10 (Partially Supported, Minor), judged from [5] and [42] instead.
- C-012 [34]: the 5.4 GPa value in E-01 (Partially Supported, Minor).
- C-013 [23]: E-09 and the "[22-24]" range remark (Minor). Only its title was used.
- C-014 [44], C-015 [45]: E-11 (Cannot Evaluate).
- C-016 [41]: C-08 (Minor), judged on internal consistency.
- No Contradicted verdict and no Critical severity rests on an unverified source.
