# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source ended as error or could not open.

Valid: C-001 to C-011 (11 sources). C-001 to C-009: each recorded quotation was found mechanically in the retrieved text, and the passages behind the Major and Contradicted findings (C-001 to C-005) were re-read. C-010 (ref. 33, abstract) and C-011 (ref. 18, full text) were named by the review but had no entry and had not been opened; both were opened in this phase and added. No Critical or Major finding rests on them.

Record lookups: C-001 to C-009 match, except that C-007 and C-009 differ by one year between the arXiv posting and the journal (compared by hand, both correct). The journal DOIs of C-001 to C-003 and C-005 to C-009 also resolve to the works named.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-1 | Δ0(TB), Δ1(TB) = 0.945, 0.341 meV; paper's values 1.55-1.56 times larger | 0.9447, 0.3413; 1.556, 1.553 | 1.03 − 0.256/3; 4 × 0.256/3; 1.47/0.945; 0.53/0.341 | yes |
| E-03, I-1 | f isotropic through fourth order | yes | f = (1/3) Σ cos(q·e_i), three unit vectors 120° apart: Σ(q·e)² = 3q²/2, Σ(q·e)⁴ = 9q⁴/8, both angle independent | yes; the synthesis wording "1 − π²k²/4 up to fourth order" omitted the isotropic k⁴ term and was fixed |
| E-03 | little angular variation on the pockets | peak-to-peak 2×10⁻⁵ at q = 0.8, 0.017 at q = 0.8π | evaluated over 721 angles | yes |
| E-03, E-04, 05 | outer/inner 1.2/0.6 (1.47, 0.53); 0.8/0.4 (0.945, 0.341) | bulk/surface gaps 1.18/0.54 and 0.76/0.35 (7QL: 1.14/0.47, 0.73/0.30) | independent first-order estimate: Δ(k,z) averaged over the normal-state eigenvectors at each Fermi crossing, one momentum direction, four cases | yes |
| 05 table | 5QL 38 meV and 7QL 29 meV | identical | the review's model rerun for these two cases | yes |
| E-03, I-1, 05 | outer 0.68-0.74 (E-03) or 0.68-0.72 (synthesis, 05) with shorter Ld | 0.66-0.72, inner 0.28-0.32 | run3.py rerun: Ld = 20 (5QL) gives 0.72/0.30 and 0.72/0.32; Ld = 26 (7QL) gives 0.66/0.28 and 0.68/0.28 | no; fixed |
| E-04 | 0.80 and 0.34-0.44 at the paper's Ld | 0.78-0.84 and 0.32-0.44 | all cases and both unit conventions in the stored results | range widened |
| D-01 | min \|E\| about 0.003 printed, 5.0 corrected | 0.002-0.004; 5.0 | eq11.py rerun | yes |
| E-01 | offsets +12, +20, −9, −34 meV | same | 50−38, 80−60, 20−29, 46−80 | yes |
| C-04 | sharp features shift 15, 19 meV | same | 350−335; 264−245 (Fig. 3d,e viewed again) | yes |
| A-02 | 0.00345 meV = 40.0 mK | 40.04 mK | 0.00345/0.086173 K | yes |
| C-05 | peaks about 357/303 and 319/332 nS | consistent with the figure | Fig. 3(f,g) viewed | yes |

The amplitude check does not depend only on the reimplementation: the paper's single-gap panels (Figs. 4, 5, outer peaks near 0.65) correspond to a unit amplitude near 1, since the bulk-weighted mean of the profile is about 0.57-0.59.

## 3. Quotations

All 23 claim texts were matched against the plain-text extraction: 22 exact, C-03 as words only (its numbers were checked by hand on p. 3 and agree), 0 not found. Eq. (11), Eq. (15) and Fig. 6 were checked on rendered pages.

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` was found before the changes below. `claims.json` was rebuilt from the registry and blocks afterwards. Counts: 6 Supported, 11 Partially Supported, 4 Unsupported, 2 Contradicted; 1 Critical, 6 Major, 10 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (Critical) | 1.47 and 0.53 keep the fitted ratio and may be model units; even with the formula values the anisotropic case is too large at the stated Ld | yes: the single-gap panels use a unit of about 1, and Ld has no stated basis; with shorter Ld the 7QL case matches within 0.01-0.03 (5QL outer peak remains about 0.1 high at Ld = 20) | kept Unsupported, Critical, High | — |
| E-04 (Major) | at the paper's own Ld the gap is still too large with correct amplitudes | yes, in the block: by about 0.15-0.2, not the amount shown, and Ld is free | kept | — |
| E-01 (Major) | E_C carries an uncertainty, and the 7QL simulation values differ by about the shift of the sharp features | partly | answered in the block; kept (the paper states no fit, and the 5QL offsets remain) | — |
| E-02 (Major) | the model reproduces energies and trend, and ARPES shows both channels | yes | kept | — |
| C-06 (Major) | line cuts show weights changing where bands move | yes | kept (headline claim with a narrower form) | — |
| E-06 (Major) | "double-gap feature" only reports what is seen | yes: "intrinsic" depends on E-02 and E-03 | kept | — |
| F-01 (Major) | the mechanism meant is control by local chemical potential, not thickness | no: the block conceded the point but kept Contradicted | verdict lowered to Partially Supported; severity kept Major | p. 2 ("considerably less attention has been devoted to local chemical potential") and p. 6 ("Unlike thickness tuning"): the sources show the two-channel picture is old but none opened varies local chemical potential. The novelty sentence still has to be narrowed |
| C-04 (Major) | the chemical potential does differ between the two positions, which is what the argument uses | partly: the block's own "strongest reading" granted this | verdict lowered from Unsupported to Partially Supported; severity Major to Minor | Fig. 3(b) and p. 3: the line cut shows the direction of the shift, so the dependence argument (C-06) stands. The only use of the values -80 and -29 meV is the model comparison, already rated Major in E-01 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 rated Unsupported although a narrower form holds | Partially Supported, Minor | group_C, synthesis (I-2, §4, table), claims.json | C-04 | yes |
| 2 | F-01 rated Contradicted although a narrower form holds | Partially Supported, narrower statement given | group_F, synthesis, claims.json | F-01 | yes |
| 3 | refitted-Ld range misstated and inconsistent between files | 0.66-0.72 / 0.28-0.32 | group_E, 05_methods, synthesis | E-03, E-04 | no |
| 4 | wording of the expansion of f; angular variation not quantified | O(k⁴) stated; bound added | synthesis, group_E | E-03 | no |
| 5 | possible reply on 7QL simulation values not addressed | added | group_E | E-01 | no |
| 6 | refs. 18 and 33 named without table entries | opened; C-010, C-011 added; statements updated | citations.json, group_B, group_D, 04_references, synthesis | B-02, D-02 | no |
| 7 | C-008 quotation did not state the 0.4 K it was cited for; its second resolution value not noted | quotation replaced, note added | citations.json, ref_35 | A-02, B-02 | no |
| 8 | C-001 entry gave the journal title as the arXiv title | reference text fixed | citations.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits that remain: arXiv versions rather than journal versions were read for most sources; ref. 33 was read as an abstract only; ref. 18's equation images were not inspected; the model results rest on a reimplementation with reviewer-chosen broadening and sampling.
