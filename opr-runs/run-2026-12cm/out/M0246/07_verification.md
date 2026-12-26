# Verification log

Done in a fresh context: yes (a separate agent that read the phase files and the output folder, not the reasoning behind them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Cannon and White 1988 | none | could not open | none | stays unverified; only E-02 (Cannot Evaluate) rests on it |
| C-008 | Yakovenko et al. 2010 | metadata | could not open | none | DOI found and record confirmed; stays unverified; only E-02 rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Records looked up with verify_citations.py: 7 match; C-008, which then had no identifier, was checked at Crossref. C-001 was re-read for the passages and Fig. 5 behind A-03; the supporting text of C-002, C-003, C-005 and C-006 was compared with their abstracts, that of C-004 with its full text.

## 2. Numbers

Fits below use points digitized from Fig. 3b and curves from Fig. 3c, not raw data.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, second minimum | J1 −17.7, J2 −34.7 K; χ² 1095 v. 661 | same | multi-start, 60 random starts over J2/J1 0.1–5.6, M0 free | yes; "describes the data comparably" was too strong |
| C-01, M0 = 0 | 1362 v. 1346 | 1362 v. 1345 | same with M0 fixed | yes |
| C-01, M0 ≥ 0 | not stated | 1362 v. 661 | same with bound | added |
| D-02, D2 = −D1 | χT within 2.1 % at 5 K, parameters fixed | χ² 661, 660, 659, 653, 636 at \|D1\| = 1, 2, 5, 10, 20 K (661 at 0) | refit of 7 parameters, 108-state Hamiltonian, powder M(H) | yes, and stronger |
| D-02, check of code | Table S4: Δχ² 83 at 0.5 K | 83 | D2 = 0 | yes |
| C-05 | "J1 ≈ −232 K with triplet below singlet" | reproduced, but M(H) χ² 2711 | the isotherm input was computed by the authors at n = 0.73, so an n = 1 refit cannot test it | sentence removed |
| C-09 | 0.58408, 0.72072, 0.89046, 2.76588 | same | level sum | yes |
| C-03 | 12–15 % high at 2 K, 6 % low at 30 K | 1.42 and 1.46 v. 1.267; 1.80 v. 1.909 | refit and Table 2 parameters | yes |
| A-03 | cell reflections 8.3, 9.6° | 8.29–8.34, 9.59–9.64° | d-spacings of the triclinic cell, Cu Kα | yes |
| A-03 | ≤ 24 µB per cell; 16 stable at 60–90 µB | same | 2 × 2 × (5/2 + 5/2 + 1); ref. 14 Fig. 5a viewed | yes |
| B-05 | 1.27–1.29 v. 1.43 | about 1.27 | Fig. 3a,b viewed | yes |
| C-07 | D(Ni) of tens of K splits triplet by 2–3 K | 2.5–2.9 K at ±29 K | diagonalization | yes |
| E-04 | 1.12 T; 0.2–1.2 T | 1.12; 0.22–1.19 T | Δ/(2 × 0.6717) | yes |
| A-05, B-07, E-02 | 732.8 g/mol; 2 × 10⁻⁵ emu; 99.2 cm⁻¹ | same | 710.73 + 22.05; 3.3e-6 × 6; 142.7/1.4388 | yes |

## 3. Quotations

All 38 claim texts were matched by build_claims.py against the paper's text: 37 exactly. E-05 failed only on a line-break hyphen ("para-phenylene") and was checked by hand. Quoted phrases in the blocks of Major findings ("to be settled by Rietveld comparison", "statistical metal distribution") are in the paper.

## 4. Consistency

claims.json was rebuilt from the registry and blocks; the appendix table of 06_synthesis.md was updated to match. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Fig. S1 indexes the peaks to a contracted MIL-88B cell | partly | block now says so; verdict kept: no refinement or composition | — |
| A-03 | All structures were relaxed; the platform may have tested it outside ref. 14 | now | answered | — |
| A-04 | Both candidate nets use the trimer | yes | none | — |
| C-01, C-02 | With M0 free, which the fit needs, the paper's branch wins by Δχ² ≈ 430 | no | wording narrowed; verdict and severity kept: no search reported, tie at M0 = 0, ±15 K narrower than the paper's range | — |
| C-03 | The misfit is confined to low temperature | yes | none | — |
| C-04 | The paper says only "likely" | now | split from the number (C-11) | — |
| C-07 | The 0.3 K end comes from the poor n = 1 fit; all others give 1.35–1.71 K | now | answered; kept (normalization unexplained, one technique) | — |
| C-10 | Table 2 states the gap range | now | kept Major: abstract and Sec. 8 quote 1.5 K alone | — |
| D-02 | Equal circulation is the usual geometry | now | answered: the paper imposes no such restriction | — |
| E-03 | χT alone shows strong exchange and no order | partly | none: the gap and the size of J depend on the fit | — |
| E-04 | The 0–2 T window proposed covers the range | now | blocked by C-07; headline rule keeps Major | — |
| E-07 | χT at 400 K excludes low-spin Fe(III) | no | verdict lowered, Unsupported → Partially Supported; severity Major → Minor | Table 1 (χT 6.2 at 400 K), Table S3 (n): large moments are needed for the nominal composition, so only the wording "require" S = 5/2 needs a caveat |
| E-08 | One success shows synthesizability | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Second minimum said to describe the data comparably | Stated as worse with M0 free (and needing negative M0), tied at M0 = 0 | 03, 05, 06 | C-01, C-02 | no |
| 2 | C-05 cited a refit (J1 −232 K) that the input data cannot support | Removed | 03 | C-05 | see 3 |
| 3 | One verdict on a sentence that holds for J1, J2, ρ and fails for Δ | Split into C-05 and C-10 | 02, 03, 06 | C-05, C-10 | C-05 Contradicted/Major → Supported; C-10 Contradicted/Major |
| 4 | One verdict on a supported number and an unsupported attribution | Split into C-04 and C-11 | 02, 03, 06 | C-04, C-11 | C-11 Supported |
| 5 | D-02 understated: cancellation tested at fixed parameters only | Refit added | 03, 05, 06 | D-02, D-01 | no |
| 6 | E-07 judged Unsupported although χT does require large Fe moments | Narrowed | 03, 06 | E-07 | yes (section 5) |
| 7 | Literature line in C-01 and alternative suggesting the small-J set removes a tension with molecular trimers, not supported by any source read | Removed | 03 | C-01 | no |
| 8 | C-008 said to have no findable record | DOI added, access metadata | citations.json, 01, 04, 06 | E-02 | no |
| 9 | Ref. 14 and PXRD statements lacked their conditions (the paper's cell; the cell as calculated) | Added | 06 | A-03 | no |

Final sweep: no source is marked as an error, so none remains in use in that state.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. 18) and C-008 (ref. 23): the paper's comparison of J with molecular carboxylates (E-02, Cannot Evaluate). No Major or Contradicted finding rests on them.
