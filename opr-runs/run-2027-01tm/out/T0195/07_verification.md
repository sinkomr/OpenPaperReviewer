# Verification log

Done in a fresh context: yes
Web access: yes

Model: Claude Sonnet 5.6 (claude-sonnet-5-6).

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Hikami, Larkin and Nagaoka (1980) | metadata | could not open | | no finding rests on it |
| C-013 | JCGM 100:2008 | metadata | could not open (not opened) | | checklist benchmark only |
| C-014 | Wilkinson et al. (2016), FAIR | metadata | could not open (not opened); record lists an addendum | | checklist benchmark only |

Valid: C-001 to C-010 and C-012 (11 sources). Records of all 14 entries match (`verify_citations.py`). C-001, C-002, C-003, C-004, C-006, C-007 and C-010 were reopened in this phase and their quotations matched mechanically (C-004: VP2 is in Table III). C-005, C-008 and C-009 were rechecked against the OpenAlex abstract. C-012 was reopened and its quotation replaced with one that supports the statement made.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01 | 61 and 84 µΩ cm | 61, 84 | 1/1.64e4; 1/1.19e4 S/cm | yes |
| F-01 | tan θ_H 0.19 vs 0.04 | 0.19, 0.040 | 2490/12900; 7.3/181 | yes |
| F-02 | a few S/cm at 1 T | 1.2 S/cm | e²/(8π²ħ l_B), l_B = 25.7 nm | yes |
| F-02 | 0.4-1.4 S/cm per valley | 0.45-1.43 | Lu-Shen Eq. (5), lϕ → ∞, l = 94 and 10 nm | yes |
| F-02 (added) | 60-90 S/cm | 61 (0.62 nm), about 90 (0.42 nm) | (e²/4π²ħ)[ψ(1/2+Bϕ/B) − ln(Bϕ/B)]/d, Bϕ = 0.127 T | added |
| F-03 | 1.8e5 S/m at 3 T | 1.84e5 | Eq. (4) as printed, α = 1.7e9 | yes |
| F-08 | 1.7 S/cm "as printed" | 1.7e-38 S/cm | densities of 10^-19 as printed; 1.7 S/cm needs 10^+19 | no, corrected |
| F-08 | 1.7e4 S/cm | 1.70e4 | e(5.6e19×500 + 7.1e19×1100) | yes |
| C-09 | 0.22 % (0.34 % for VAs2) | 0.223 %, 0.339 % | C/0.375 | yes |
| E-04 | ratio about 1.2; data 2.2 and 3.5 | 1.17; 2.2, 3.5 | 0.56/0.48; 140/64; 140/40 | yes |
| C-02 | 100.6, 82.2, 90.0 µΩ cm | 100.6, 82.2, 90.0 | Eqs. (1)-(3), Table I | yes |
| C-06, C-07 | 5.87e-5, 1.02e-5; −6.7e-5 | same | χ0 + C/(T ∓ 13.6 K) | yes |
| E-02 | about 64 % | 64 % | 156/(229/2.40) − 1 | yes |
| Methods, topic 3 | mean free path 90 nm (60 nm) | 92 (58) | ħk_Fµ/e | yes |
| A-03 | 2.12 | 2.12 | 213.36/100.88 | yes |

## 3. Quotations

All 47 claim texts were matched against the paper's text. C-06 was not verbatim after its ellipsis (words from the skipped clause were kept); corrected. C-08 (matches as words only), E-01 (split across a column break) and F-07 (hyphenated line break) were checked on the page and are verbatim. G-01's text is verbatim from the Abstract, but the Conclusions word the sentence differently; the location now says so.

## 4. Consistency

After the repairs, `build_claims.py` reports no difference between blocks and `claims.json`; the synthesis table and text were updated to match. Appendix B of the synthesis had doubled "et al."; fixed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 | the −ln B form is 2D; channels may be stacked 2D sheets | partly | answered with evidence (60-90 S/cm per layer channel) | — |
| G-01 | "evidenced by Hall" refers to the coexisting electron and hole pockets | no | verdict lowered, severity lowered (Critical to Major) | Sec. IV, p. 6: pockets "evidenced by the Hall resistivity measurements with a multi-band characteristics". The multiband statement and the calculated nodal lines (B-02) survive; only Hall evidence for the topology fails |
| B-02 | nodal lines are calculated, and [27] lists VP2 | yes | none | — |
| C-03 | good fit, moments seen in χ(T) | yes | none | — |
| C-09 | 2.24 % follows another convention | yes | none | — |
| C-10 | same species as in VAs2 | yes | none | — |
| E-04 | the sentence concerns resistivity anisotropy, not MR | no | answered with evidence (1.47 against about 1.05) | — |
| E-06 | a quadratic model cannot give the observed shape | yes | none | — |
| E-07 | angle dependence and 2-40 K Kohler collapse show orbital MR | yes | none | — |
| F-01 | Hall data come from another crystal or geometry | yes | none | — |
| F-03 | Eq. (4) has a typographical error | partly | answered: no reading reproduces the printed values without changing them | — |
| F-04 | α counts channels per unit thickness | no | answered with evidence | — |
| F-06 | other materials show −ln B without a torus [8], [43] | partly | answered | — |
| F-08 | units typo; corrected values match σxx(0) | partly | kept Major: the fitted tensor itself conflicts with Figs. 2-3 (F-01) | — |
| F-09 | the fit matches Fig. 3(h) | yes | none | — |
| G-02 | half-Heusler precedent | yes (G-03) | none | — |

C-09 was re-rated and kept Major: the wrong factor of ten is in a value the abstract states.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | G-01 ignored the Conclusions' wording | Partially Supported, Major, Medium | group_G, registry, synthesis, claims.json | G-01 | yes |
| 2 | "As printed" two-carrier σ(0) given as 1.7 S/cm | 1.7e-38 as printed; 1.7 with exponent sign fixed | group_F, synthesis | F-08 | no |
| 3 | Blocked-by listed on claims that fail on their own | removed | group_F, claims.json | F-03, F-04, F-08, F-09 | no |
| 4 | Defence points not addressed | added | group_E, group_F, synthesis | E-04, F-02, F-04, F-06 | no |
| 5 | C-012 quotation covered only carrier density | quotation, access and statement updated | citations.json, group_D | D-07 | no |
| 6 | Standard HLN prefactor stated without saying it is not source-checked | marked | group_F | F-03 | no |
| 7 | C-06 claim text not verbatim | fixed | registry, claims.json | C-06 | no |
| 8 | Author field of C-013; doubled "et al." | fixed | citations.json, synthesis | none | no |

Final sweep: no source is marked as an error, so none remains in use in that state.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the paper's HLN reference; no finding rests on it; the usual-prefactor remark in F-03 is from textbook knowledge), C-013 and C-014 (checklist benchmarks for uncertainty and data availability). Paper references [8], [18], [21], [34], [43] are mentioned in scrutiny notes as not opened or not checked; no verdict rests on their content.
