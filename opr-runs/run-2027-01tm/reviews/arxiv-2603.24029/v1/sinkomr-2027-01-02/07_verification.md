# Verification log

Done in a fresh context: yes
Web access: yes

Run date 2027-01-02. Records of all 17 entries were looked up with `verify_citations.py` (17 match).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Wang et al. 2023 ([38]) | abstract | could not open (full text) | — | status set to unverified: the abstract confirms a Mn3Sn z-polarization study but not the device orientation, which is what A-04 turns on |

Valid: C-001 to C-013, C-015 to C-017 (16 sources).

- C-001 to C-007, C-009, C-011, C-016: compared with the copies opened in the run. C-001 to C-004 and C-016, which Major findings or Contradicted verdicts rest on, support the statements attached to them. C-001: the recorded quotation had the preprint's wording under the published URL; replaced by the published wording. C-003, C-006, C-011: quotations contain transliterated symbols or broken lines and were compared by eye.
- C-004: tensor elements (sigma^y_zx = -18, sigma^z_yx = -115) and "up to 3%" (said of Mn3Ge) checked against Table II and Sec. III.B of arXiv v2.
- C-002: the 2% figure of D-04 was not found in the main text; the supplementary was not opened.
- C-008, C-012, C-013, C-015: abstract only; the statements made need no more than the abstract.
- C-010: was abstract only. The arXiv copy listed by OpenAlex (2607.10189) was opened; it contains the quotation. Access raised to full text.
- C-017: added. The synthesis cited the correction to [18] without a table entry. The publisher page was opened.

## 2. Numbers

Points were re-extracted from a new SVG of page 3 and refitted independently (least squares, -sin2phi (a sin phi + b)).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Fit amplitudes (uV), Fig. 3a,b,c,d | a/b: 0.66/-2.55; 32.92/-0.34; 1.375/-1.94; 21.27/-1.57 | 0.660/-2.547; 32.918/-0.344; 1.375/-1.944; 21.267/-1.567 | refit of 63, 63, 71, 70 points | yes |
| D-01, D-02, D-05 | 0.065, -0.077, -0.091 | 0.0646, -0.0774, -0.0914 | 1.375/21.27; -2.549/32.92; -1.944/21.27 | yes |
| I-2 | factor 3.0 (2.9 to 3.3) | 2.99 (2.88 to 3.27) | 11/(2.94 x 1.25); g 2.0 to 2.1, Hr 1.20 to 1.30 kOe. Eqs. (2),(3) checked on the page image: the root is in V_A only | yes |
| D-07 | -0.014 +/- 0.005 and -0.045 +/- 0.007, 3.4 sigma | same | difference 0.031 +/- 0.009 | yes, but model dependent (correction 2) |
| D-04 | in-plane ratios scale by about 1.067 | about 0.94 | reference = measured/(1 - 0.063), so ratio x 0.937 | no (correction 1) |
| D-04, D-07 | gap 0.027 after renormalisation | 0.027 | (-0.0914 + 0.0725) - (0.0187 - 0.0646) | yes |
| E-04 | SSW/MSHE 1.5 to 3 | about 0.9 to 3 | 0.231/0.076 = 3.0; 0.231/0.149 = 1.55; 0.139/0.148 = 0.94 (SSW taken from the out-of-plane sum) | no (correction 3) |
| D-06 | -0.073 | -0.0737; -0.0735 from the embedded fit report | -1.567/21.27 | yes |
| D-09 | elements differ by 6.4 | 6.39 | 115/18 | yes |
| C-04 | V_S 2.08 and 3.01 uV | 2.08, 3.01 | fitted curve at 45 and 225 deg | yes |
| Methods Topic 3 | theta = 8.2 xi | 8.19 | e x 1.0 T x 20 nm x 270 nm / hbar | yes |
| I-6 | -0.90 +/- 0.18 uV; 0.66 to -0.24 or 1.55 | same | refits with cos phi, cos 3phi | yes |

## 3. Quotations

All 43 claim texts were matched against plain and raw extractions of the PDF. 30 match exactly. Of the other 13, six differ only by line-break hyphenation or symbols that a letters-only match resolves (A-01, A-04, E-01, E-09, E-10, F-05), and seven contain equations (D-02, D-04, D-05, D-06, D-07, D-08, E-05), checked by eye against page 4. None was found to be misquoted or mislocated.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks with `build_claims.py` (0 problems). The synthesis table was compared with it after the repairs. The registry listed [25] among the references cited for the A-04 sentence; the sentence does not cite it, and the entry was corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (Critical) | The factor leaves SSW and MSHE within about 3, which is "comparable"; SSW equality is a stated assumption | partly: the review overstated what the factor does | answered with evidence and reworded; Critical kept | none for the equality: p. 4 states it and gives "same fabrication process", which does not address the different crystal face. This is the closest call in the review |
| D-01, D-02, D-05 | The factor may already be in the plotted V_S | yes: quoted values equal the bare ratios; Fig. 2 lineshapes are nearly antisymmetric | none | — |
| D-07 | The two in-plane and out-of-plane estimates agree if the residual is a cos 3phi term | no | answered: Contradicted now rests first on the missing factor; dependence on the residual model stated | — |
| B-04 | The in-plane constant term is SSW alone and the out-of-plane sin(phi) term SHE alone; the sentence also invokes octupole reversal | no | verdict lowered, Contradicted to Partially Supported (Major kept) | Eqs. (6),(8) and (9), p. 3: two sources have their own angular term; the narrower statement is that MSHE needs the two-device comparison and equal SSW (p. 4) |
| C-02 | The out-of-plane z terms are constant over a full turn, so no reversing torque is present | no | severity lowered, Major to Minor (verdict kept) | Fig. 3(c),(d) and the sweep protocol in Sec. III. Refit with an added sign(sin phi) term: 0.15 +/- 0.51 uV in V_A against 1.3 uV expected. The separation needs only that the torque assigned to MSHE does not follow the field |
| D-08, E-01, E-03, G-01 | The devices differ strongly in the V_A constant term, as MSHE predicts | yes | none; the review already keeps this as Partially Supported | — |
| D-09, E-09 | Same fabrication process gives similar interfaces | yes: faces, current directions and imaging differ | none (E-09 wording changed) | — |
| E-02, F-05 | The term is constant, octupole independent, and no gradient is seen | yes: a perpendicular Oersted field and other interface mechanisms give the same signature | none | — |
| E-05, E-08 | Mn3Sn shows such compensation [28] | yes: other material, and equal SHE untested | none (E-08 summary reworded) | — |
| E-06 | All fitted terms are needed by the data | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 said in-plane ratios scale by 1.067 | they shrink by about 0.94 | group_D | D-04 | no |
| 2 | The 3.4 sigma mismatch was given without saying it depends on the residual: a cos 3phi term removes it | stated; D-07 basis now leads with Eqs. (2),(3) [C-003] | group_D, group_E, 05, 06 | D-07, E-09 | no |
| 3 | E-04 and I-1 said the ratio is at least 1.5 to 3 and that the factor changes the comparison threefold | about 0.9 to 3; the factor alone does not rule out "comparable"; Critical rests on the untested SSW equality | group_E, 06 | E-04 | no |
| 4 | The review said the MSHE values need equal SHE as well as equal SSW | D-07 and D-08 need only equal SSW; equal SHE is needed for the compensation reading | group_D, group_E, 06 | D-09, E-04, E-05 | no |
| 5 | B-04 judged Contradicted | Partially Supported | group_B, 06 | B-04 | yes |
| 6 | C-02 rated Major; full-turn data not used | Minor; full-turn evidence added | group_C, 05, 06 | C-02 | severity only |
| 7 | E-04 and E-09 lacked Blocked by | D-09 added | group_E | E-04, E-09 | no |
| 8 | Out-of-plane thickness said to be not given | only a generic value of about 250 nm | group_D, 05 | D-09 | no |
| 9 | Citation table: C-001 quotation wording; C-010 access; C-014 status; C-017 missing; A-04 reference list | fixed | citations.json, 04, 06, 02 | A-02, A-04, A-05 | no |

Final sweep: no source was found to be misattributed, unsupported or nonexistent, so none had to be removed from use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 ([38]), for A-04's open point on the orientation used in that study. No Critical or Major finding and no Contradicted verdict rests on it.
