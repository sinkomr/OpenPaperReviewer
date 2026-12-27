# Verification log

Done in a fresh context: yes
Web access: yes (source copies downloaded in this run were re-read; records looked up with verify_citations.py)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-011 (11 sources). All 11 records match by DOI; all 11 quotations were matched mechanically against the arXiv text. All were read as arXiv versions, in the parts relevant to the claims. Two statements built on valid sources were incomplete and were completed (corrections 5 and 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-3 | zero-field modes 0.919, 1.081 μ0 | 0.919, 1.081 | eigenvalues of Eq. 1 at H = 0: 0.550, 0.647, 1.453; μ0 = (0.550+0.647)/2 = 0.598 | yes |
| D-05 | upper branch 1.04 meV at 8 T, 1.24 at 11.1 T | 1.045, 1.247 | eigenvalue at H/H* = 0.816, 1.133, divided by 0.598, times 0.6 meV | yes |
| C-08 | high mode 1.88 meV at 11.1 T; 1.52-1.60 meV at about 4-6 T | 1.884; 1.52-1.60 | same method, third eigenvalue | yes |
| E-05, I-1 | k_B T = 0.0034 meV; 0.5% of 0.7 meV | 0.00345; 0.49% | 0.08617 meV/K × 0.04 K | yes |
| E-05 | 8 T is 1.8 T (18%) below H_Q | 1.8 T, 18% | 9.8 − 8; 1.8/9.8 | yes |
| C-01 | 1.09 ± 0.22, about 5σ | 1.10 ± 0.23, 4.8σ | (0.95+1.10+1.25)/3; 0.4/√3 | yes, within reading error |
| C-07 | 0.29 ± 0.17, 1.7σ | 0.29 ± 0.17, 1.7σ | four points; 0.33/√4 | yes |
| C-02 | within about 0.15 meV and 25% of zero-field energy | up to 0.18 meV, 33% | 0.72 − 0.54; 0.72/0.54 | no; corrected to about 0.2 meV |

## 3. Quotations

All 28 claim texts were matched against the paper's text: 26 exact, 2 (A-02, D-05) as words only, 0 not found. A-02 spans a page break and D-05 has an ellipsis; both were read in the text and are correct. E-04 had been cut after the words "our framework establishes that", which change its strength; the words were restored in the registry and the block.

## 4. Consistency

claims.json was built from the registry and blocks. The synthesis appendix was updated for B-03, C-05, D-05 and E-02; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | It is a proposed association; symmetry leaves A_g as the only singlet channel; the 8 T signal may be fluctuations, and the 8 T fit is assumption-dependent | partly | kept Unsupported, Critical; reply added; confidence High to Medium | — |
| E-03 | The model ties the branches to triplet states; Stock et al.'s argument assumes an isotropic triplet | partly | kept; reply added: no measurement in the paper separates the readings | — |
| E-04 | "can be" probes; p. 8 says a microscopic theory is still needed | yes | kept Critical: the sentence says "our framework establishes"; blocked-by E-02 removed because the claim also fails on its own | — |
| A-03 | Song et al. argue that anisotropic exciton accounts conflict with the Ising character; the new mode is unexplained by magnetic models | no | kept Partially Supported, Major; reply added: other magnetic accounts remain | — |
| B-04 | Stock et al. place their extrapolation near the Q-phase field; p. 2 says "towards zero energy" | partly | kept Unsupported, Major; reply added: neither shows zero at 9.8 T | — |
| C-05 | The dashed feature is visible only in Fig. 3a, and it is only "further evidence" | partly | severity lowered Major to Minor; verdict kept | p. 4 and Fig. 3f-h: the peak vanishing at 12 T carries the resonance identification; p. 4 calls the dispersion "further evidence", so C-01 and the identification stand without it |
| D-05 | Parameters are "representative"; quantitative theory is left open; Fig. 4c shows the zero-field pair | no | severity lowered Major to Minor; text corrected | p. 6 "For a representative choice of parameters"; p. 8 "A microscopic theory will, however, be needed"; Fig. 4c,d: the trend and ratio at intermediate field stand, as a model illustration |
| D-06 | The calculation is in the supplement | yes | none: the text itself compares with 8-11.1 T data although Methods open the channel only above H_Q | — |
| E-01 | The paper calls it an interpretation and says a microscopic theory is needed | yes | none: the abstract's "unified interpretation" of intensities and the new mode still needs narrowing | — |
| E-05 | The sentence says "may be related" | yes | none: the offered mechanism does not reach 8 T | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Review said the text does not mention the zero-field doublet; the Fig. 4c caption names the "split pair" and the panel draws it | Restated: shown but not compared with the observed single peak; D-05 severity Minor | 03 group_D, 05, 06 | D-05 | severity Major to Minor |
| 2 | C-05 rated Major although no conclusion needs it | Severity Minor; synthesis issue moved to minor points; issues renumbered (old I-6 is I-5) | 03 group_C, 06 | C-05 | severity Major to Minor |
| 3 | B-03 judged Unsupported although the sentence cites Refs. 16, 21 for the identification and a narrower form stands | Partially Supported, confidence Medium | 03 group_B, 06 | B-03 | Unsupported to Partially Supported |
| 4 | E-04 claim text truncated | Words restored | 02, 03 group_E | E-04 | no |
| 5 | Song et al.'s objection to the anisotropic-exciton reading was omitted | Added | 03 group_A, 04 ref_21, 06 | A-03 | no |
| 6 | Raymond and Lapertot's Ising result was set against the triplet reading although the model's lowest mode is c-polarized | Said that it does not discriminate; added that Ref. 31 sees ordinary linewidths below about 9.2 T | 03 group_E, 06 | E-03, E-05 | no |
| 7 | E-02 confidence High for a judgement that depends on the 8 T fit | Medium | 03 group_E, 06 | E-02 | confidence only |
| 8 | E-04 listed as blocked by E-02 | Removed; dependency kept | 03 group_E | E-04 | no |
| 9 | C-02 closeness figures wrong | "about 0.2 meV" | 03 group_C | C-02 | no |
| 10 | A-01 did not say where δ ≈ 0.06 could come from | Noted the static Q-phase value (C-005) | 03 group_A | A-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened.
