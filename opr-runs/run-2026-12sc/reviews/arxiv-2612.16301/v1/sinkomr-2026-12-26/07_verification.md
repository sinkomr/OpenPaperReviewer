# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open, except as below.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Denev et al., J. Am. Ceram. Soc. 94, 2699 (2011) | metadata | could not open (not opened) | — | kept as unverified; no verdict rests on it (B-05 rests on written-out algebra) |

Valid: C-001 to C-011 and C-013 (12 sources). Records: `verify_citations.py` on the citations table gave 13 matches (titles of C-004 and C-006 differ only in markup). Quotations of C-004 to C-009, C-013 and C-003 were compared with Europe PMC abstracts; C-001, C-002 and C-010 with the stored full text. The C-003 quotation was corrected to the published wording (capital and leading words).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-02, Fig. 3c (110), 0 V | ≈1×10^5 | 1.3×10^5 | 8×10^8 / 6×10^3 | yes |
| F-02, Fig. 3d (111), 0 V | ≈8×10^5 | 7.5×10^5 | 6×10^9 / 8×10^3 | yes |
| F-02, Fig. 3f, 300 K | ≈60 | 59 | 1×10^6 / 1.7×10^4 | yes |
| F-02, Fig. 3h, 300 K | ≈700 | 670 | 2×10^7 / 3×10^4 | yes |
| I-1 (before), 10 nA on 2×10^10 Ω | 200 V | 200 V | 10^-8 × 2×10^10 | arithmetic yes; framing no (correction 3) |
| B-05 | mm2 has no in-plane output at normal incidence | same | d16 = d21 = d22 = 0 for axis along z; the in-plane terms d15, d24 need Ez | yes |
| B-08 | 4mm has no in-plane output | same | only d15 = d24, d31 = d32, d33 | yes |
| D-05, Fig. 5b against ref. 34 Fig. 1f | same seven values | same | 0.54, 0.51, 0.43, 0.36, 0.29, 0.13, 0.00 on both figure images | yes |
| D-04 | 6 × 0.23 nm = 1.4 nm | 1.38 nm | a/√3 with a = 0.399 nm (lattice constant from recall) | yes |
| B-06 | 3.5:2.2:1 and 32:8.5:1 | 3.45:2.2:1; 32:8.5:1 | 3000:1900:870; 320:85:10 | yes |
| New, F-03: Fig. 3g against ref. 34 pristine curve | same curve | correlation 0.99 (0.68–2.0 K), 0.75 on the noise floor (0.72–1.52 K) at zero offset, ≤0.37 at offsets of 0.07 K or more | red pixels digitized from the 400 dpi page and the preprint's embedded panel | — |

Values read again from page images: Fig. 2b switching near +6 and −30 V, Fig. 3c–h levels. They agree with the review.

## 3. Quotations

`build_claims.py` compared all 39 claim texts with `paper_raw.txt`: 36 exact; B-03, B-07 and B-08 not matched because the extraction joins "inversion-symmetry" across a line break ("inversionsymmetry"); checked by hand, verbatim apart from that hyphen.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was edited for B-05, B-08, D-01, D-03 and F-03 to match the blocks. `validate_review.py` was run at the end.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | "[110]" means an inclined <110> axis with an in-plane component | partly | confidence High → Medium; verdict and Major kept | — (Fig. 4b draws [110] as the normal) |
| B-08 | "interfacial inversion-symmetry breaking" covers a lower-symmetry reconstruction or miscut; the sentence is hedged | no | severity Major → Minor | p. 9, reconstructed layer "may account for the SHG response"; abstract "likely". The absence of switching (Figs. 2a,d,g, 3b) does not depend on it |
| C-04 | (100) is an internal null grown identically | yes | none | — |
| C-05 | squares are visible in e, f, h, i | yes | none | — |
| D-01 | 0.4 ± 0.4 nm is consistent with zero, and is one unit cell, the reconstructed layer | no | verdict Contradicted → Partially Supported; severity Major → Minor | Fig. 4d error bar; p. 9 "approximately one-unit-cell-thick region". The (100) null stands within that bound |
| D-02 | Fig. 4b shows the (110) displacement | yes | none | — |
| D-03 | the statement draws on iDPC and earlier (111) work; DFT uses (111) only | no | verdict Contradicted → Unsupported (lack of data is not contrary data); severity Major → Minor | p. 10, DFT "investigated the LAO/KTO(111) heterointerface"; ref. 34 cited p. 4 holds (111) data. No conclusion rests on (110) oxygen data |
| E-01, E-02 | twelve configurations all give displacements | yes (all have vacancies) | none | — |
| F-02 | the ratio is read from the loop, which is shown | yes | none; explanation of the R(T) difference updated | — |
| F-03 (new) | the pristine curve stands for the low state, which recovers it at 300 K | — | Supported → Partially Supported, Major | the source's +50 V curve overlaps pristine at high temperature but not below 1.7 K |
| F-04 | the source shows recovery of superconductivity after +50 V | added | Major kept: that recovery has a lower Tc and is not this paper's curve | — |
| G-01, G-02 | abstract says "consistent with" | yes | none (Discussion says "observed", "established") | — |
| G-03 | (111) > (110) > (100) in SHG and tdp | yes | none | — |
| G-04 | the abstract only says "suggesting" | partly | none: title and Discussion ("strongly coupled") are not hedged | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-03 said reuse of the (111) curves "cannot be judged" and rated the claim Supported; the curves can be matched, and the low one is the never-written state | verdict, check text, new figure `figures/fig3gh_vs_ref34.png`, synthesis I-1 and summary | group_F, synthesis, ref_34, 05_methods, citations | F-02, F-03, F-04 | F-03 yes |
| 2 | F-02 attributed the loop/R(T) difference to unknown delays | the source's stated 3 s and 10 h added | group_F | F-02 | no |
| 3 | The 200 V argument compared the read voltage with the tip bias and said the V_tip axis needed checking; the caption says reading followed each write step, and 200 V is only the peak value | removed from I-1 and F-02; kept as a reporting gap in methods | synthesis, group_F, 05_methods | F-02 | no |
| 4 | Defence-pass changes for B-05, B-08, D-01, D-03 | as in section 5 | group_B, group_D, synthesis (I-3, I-4, section 4, table) | B-05, B-08, D-01, D-03 | D-01, D-03 yes |
| 5 | Checklist pointed to B-04 for the symmetry algebra | B-05 | 01_checklist | — | no |
| 6 | C-003 quotation not exact | corrected | citations, ref_35 | G-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Denev et al.), cited as the standard reference for SHG tensors in B-05, checklist item P-11 and methods topic 2; no verdict depends on it.
