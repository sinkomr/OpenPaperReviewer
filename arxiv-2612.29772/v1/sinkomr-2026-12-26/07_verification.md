# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source in `citations.json` is an error or could not be opened. Record lookup (`verify_citations.py`): 12 of 12 match. Opened again in this phase: C-001, C-002, C-004, C-005, C-006, C-007, C-009, C-010 (downloaded copies, preprints where the table says so) and the abstracts of C-003, C-008, C-011 and C-012 (OpenAlex). The publisher PDF of [43] was tried once more and returned HTTP 503; arXiv lists v1 only.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (12 sources).

One statement about a valid source was wrong (correction 4).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 | µ0HK of [43] about 1.1 T | 1.11 T | 2 × 3.6e5 J/m3 / 6.5e5 A/m; Keff read again from Fig. 4E | yes |
| C-07, Topic 3 | µ0Ms 0.57, 0.63, 0.69 T | same | V = (√3/2)(4.04)²(29.2)/15 = 27.5 Å³; µ0 m µB / V for m = 1.34, 1.48, 1.63 | yes |
| C-07 | 1.4 meV and 0.025 meV per Fe | 1.38 and 0.024 meV | 50 meV × 0.11/4; 1.34 µB × 5.79e-5 eV/T × 0.62 T / 2 | yes (spin-orbit constant is recall) |
| C-02 | HK means and 53 % drop (45 to 61 %) | 1.181, 1.153, 0.540 T; 53 % | zero crossings printed in Fig. 3 | yes |
| B-06 | 17.8 %, 9.5 %, 1.1 sigma, PFY 0.90 and 0.88 | same | 0.29/√(0.1² + 0.25²) = 1.08 | yes |
| D-02, D-03 | 32 % (C), 37 % (B) | same | 0.43/1.36, 0.52/1.41 from Fig. 4b | yes |
| D-05 | log-log slope 0.26 to 0.90; free β near 1.0, TC 375.7 K; fixed-β residual 0.034 to 0.041 µB | 0.33 to 0.94; β = 1.1, TC 376 K; 0.036 to 0.040 µB | sample A points digitized again from Fig. 4b at 600 dpi, same fits | yes, within digitization; conclusion unchanged |
| D-08 | 10 % limit with t in nm; zi/zb 0.57 in unit cells | same | 1 − 0.600/0.667; solve z(1.79)/z(2.14) = 0.87 | yes |
| D-09 | 1.15, 1.45, 1.32 µB; A 16 % high | same | TEY remanence/saturation × Msat | yes |

## 3. Quotations

All 31 claim texts were matched against `paper_raw.txt`: 29 exact. C-04 (split by a page break) and D-09 (split by a line break) were checked by hand and are verbatim and correctly located. The printed formula ΔmL = mL(NI) − mL(GI) and the sentences after it were checked on the rendered page 6. Source quotations in `citations.json` were found in the copies or abstracts opened.

## 4. Consistency

No difference between blocks and synthesis table before the changes below. `claims.json` did not yet exist; it was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 (Critical) | The formula is a misprint: every sentence after it treats positive ΔmL as favouring in-plane, so the values are mL(GI) − mL(NI) and the trend agrees with Bruno | no | verdict lowered, Contradicted → Unsupported; severity stays Critical | Sec. 2, p. 6, the sentences from "For 11nm film" to "reduce HK by ∼50%". The sign objection is not decidable without NI spectra. The claim still does not survive: ΔmL has no correction or uncertainty and its steps do not track HK |
| B-07 (Major) | ±0.1 is quoted and PFY independently shows a lower signal at 5 nm | yes, in B-07 | none; a headline claim that holds only in narrower form is Major | — |
| B-06 (Major) | PFY corroborates the reduction; the conclusion claims only a moderate reduction | partly | severity lowered, Major → Minor | Sec. 3, p. 7: "Only a moderate reduction of the magnetic moment". That conclusion stands without the 18 % figure or the purely-thickness attribution, which are not in the abstract or Sec. 3 |
| C-04 (Major) | The comparison is a side remark; no abstract or conclusion rests on it | no | severity lowered, Major → Minor | Abstract and Sec. 3 do not use it; Sec. 2, p. 5 uses it only for a hedged "These facts suggest". The HK results come from Fig. 3 |
| C-06 (Major) | The claim only reports the values found | yes, in C-06 | none: they are the sole evidence for the headline mechanism and lack correction and errors | — |
| D-02 (Major) | p. 6 says the B and C values are rough | yes, in D-04 | none: the introduction and Sec. 3 go on to treat TC as showing little thickness dependence | — |
| D-05 (Major) | The paper fits within the usual critical window and quotes an error | yes, refit in D-05 | none | — |
| D-06 (Major) | p. 6 says the universality class cannot be fixed | yes, in D-06 | none: the 3D statement itself ("it is clear that") has no surviving form | — |
| E-01 (Major) | Same growth recipe as [58], where intercalation was shown by diffraction | yes, in E-01 | none; headline claim holding in narrower form | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-07 called Contradicted on the printed sign alone, without weighing that the following text uses the opposite sign | Unsupported, Critical, confidence Medium; added the sign-independent step-size argument; synthesis I-1, summary, assessment rewritten; [75] verdict now "supports in part" | 03 group C, 04 ref_75, 06 | C-07 | yes: Contradicted → Unsupported; confidence High → Medium |
| 2 | C-04 rated Major although no conclusion depends on it | Minor; moved to synthesis Sec. 4 | 03 group C, 04 ref_43, 06 | C-04 | severity only |
| 3 | B-06 rated Major although the conclusions stand without it | Minor | 03 group B, 06 | B-06 | severity only |
| 4 | B-07 said the 1.62 µB of [58] is higher than all three 2 K values; sample B is 1.63 | Corrected | 03 group B | B-07 | no |
| 5 | A-02 called Contradicted, although a looser definition of probing depth (about three 1/e depths) reaches the lower end of the quoted range and the cited ref. [3] was not opened | Partially Supported | 03 group A, 06 | A-02 | yes: Contradicted → Partially Supported |
| 6 | Verification line said partial although every source the review relies on was opened | all | 06, run.json | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. Published versions of [43], [58], [62], [68] and [71] were not opened (preprints read). Refs. [3], [28], [64] and [72] of the paper were not opened and no finding rests on them. The 2 nm TC of [43] stays unchecked (E-04, Cannot Evaluate). The spin-orbit constant in the C-07 magnitude estimate is recall; the verdict does not depend on it.
