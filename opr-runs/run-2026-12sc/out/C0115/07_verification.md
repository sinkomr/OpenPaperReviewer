# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All eight records match Crossref (`verify_citations.py`). C-001, C-002 and C-003 were checked against the arXiv copies saved earlier in this run; C-004 and C-005 by their recorded abstract quotations (neither carries a Critical or Major finding). No source is in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | De Gennes 1966 | metadata | could not open | none | stays unverified; no finding rests on it alone |
| C-007 | Zhu et al. 2017 | metadata | could not open (repository blocked by the session network) | none | stays unverified; marked so in I-5 |
| C-008 | Werthamer et al. 1966 | abstract | could not open (the 0.69 factor is not in the abstract) | none | stays unverified; marked as recalled |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources).

## 2. Numbers

Independent code: a new solver for Eqs. S4-S7 and a new colour-separation reading of the embedded figures.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 | tau_sf 1.80 ps, h_RuOx -0.0041 meV | 1.796 ps, -0.00412 meV | S4-S7, Tc 3.186/3.194 K, Tc0 6.00 K, h_GdN 0.129 meV, tau_so 0.2 ps | yes |
| D-02, I-5 | tau_so 0.1-0.4 ps: -0.0065 to -0.0029 | -0.0065 to -0.0029 meV | refit | yes |
| D-02 | h_GdN 0.065-0.26: -0.0082 to -0.0020; Tc0 4.85-6.7 K: -0.0040 to -0.0043 | -0.0082 to -0.0020; -0.0040 to -0.0043 | refit | yes |
| C-03 | 12 nm film: Tc about 3.9 K, shift about 4 mK | 3.90 K, 4.2 mK | 1/tau_sf and h scaled by 9.3/12 | yes |
| D-05, I-4 | 7.8 mK at q=0, 8.1 at 0.2, 16 near 0.57, Tc 1.1 K | 8.0, 8.4, 16 near 0.56, Tc 1.2 K | the old values used rounded h_RuOx = -0.004; D q^2 = (q xi0)^2 Delta0/hbar | corrected |
| C-02 | +2.3, -1.5 (0 mT), +1.5, -1.0 mK (50 mT) | +2.4, -1.5, +1.45, -0.9 mK (line centroids; visible-strip estimate 0.5-1.7 mK) | pixel colour separation, Fig. S8 insets | yes |
| B-01 | +8.8, -7.9 mK; ZFC 0 | +9.1, -8.1, 0.0 mK | same, Fig. 2 | yes |
| C-04 | +1.7, -1.9 mK (+-1) | +1.6, -1.5 mK | same, Fig. S9a,b | yes |
| E-03, I-2 | 0.4 mA equals about 1.4 nm | 1.35 nm (1.45 nm at 0.43 mA) | M = 9.274e-24 / 31.4e-30 = 2.95e5 A/m; t = 4e-4 / M | yes |
| D-04 | mean 8.0 to 15.9 mK; spread up to 4 mK | 8.05 to 15.95 mK; spread up to 5.3 mK | values from Fig. 4a | spread corrected |
| D-03 | ratio 32 | 32 | 0.129 / 0.004 | yes |
| A-04 | xi 11.35 nm; 13.6 nm with 0.69 | 11.34; 13.6 nm | sqrt(Phi0 / 2 pi B) | yes (factor unverified) |
| E-04 | 25 % deficiency in S11 | valence +3.4 implies 15 % | RuO(2-x): valence 4 - 2x | added |

## 3. Quotations

All 38 claim texts were matched mechanically against the paper text: 38 exact. The new quotations used in this pass ("strongly suppressed", "In this picture", "if its random-anisotropy character is confirmed") were read in the paper text.

## 4. Consistency

No mismatch found between blocks, synthesis and `claims.json` before the changes. `claims.json` was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (was Critical) | The vacancy account is offered as a proposal and model; hardness and in-plane isotropy are measured | no | verdict Unsupported to Partially Supported; severity Critical to Major | p2 "We propose ... suggests"; p6 "In this picture"; p8 "if its random-anisotropy character is confirmed"; Figs. 3b, S5. The sentence survives as a hard, in-plane-isotropic reference with a proposed vacancy origin. Not Minor: the Abstract and p8 state the origin as fact. |
| E-02 | The abstract says "attribute"; the layer is thermodynamically expected | yes | none (Major) | — |
| E-03 | S2 declines to assign a moment | yes, I-2 | none (Major): the Abstract still says weak ferromagnet | — |
| E-05 | Part of the proposed picture; S11 says "attainable" | yes | none (Major): an ordered state is asserted without calculation | — |
| C-02 | S8 says "strongly suppressed", and the residual is at the control floor | no | severity Major to Minor | S8; Fig. S9a,b (about 1.5 mK with the same sign pattern). The suppression at 12 nm stands. |
| C-03 | Stray fields and quasiparticles from GdN are tested by the GdN/Nb control and ZFC | no | severity Major to Minor | p5 control (iv), Fig. S9a,b, Fig. 2f: at most about 2 mK against 8 mK. The exclusion survives on that control, not on thickness. |
| D-01 | A ferromagnet cooled in 9 T aligns with the field | partly | answered in I-3; none (Major) | — |
| D-05 | The text says "qualitatively" and leaves q against current open | partly | none (Major): p8 attributes the amplification to the model mechanism | — |
| F-01 | The value is an estimate from a stated model | yes, I-5 | none (Major) | — |
| F-03 | "Sensitivity" is the response of Tc to the field (p7), which doubles while error bars and ZFC values do not | no | verdict Partially Supported to Supported; severity removed | Fig. 4a; p7. |

The E-04 change is a judgement experts might weigh differently: if the vacancy origin is read as a separate headline claim asserted as fact, with no narrower form, the rubric would give Unsupported and Critical.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 rated as having no surviving form | Partially Supported, Major, confidence Medium; 25 % note added | group_E, synthesis, claims.json | E-04 | yes |
| 2 | 12 nm residual treated as a Major departure | Minor; compared with the control residual | group_C, synthesis, claims.json | C-02 | no (severity) |
| 3 | Thickness argument rated Major although another control covers it | Minor | group_C, synthesis, claims.json | C-03 | no (severity) |
| 4 | Sensitivity read as signal to noise, and said not to improve | Supported | group_F, synthesis, claims.json | F-03 | yes |
| 5 | Model q values from rounded input | 8.0, 8.4, 0.56, 1.2 K | group_D, synthesis | D-05 | no |
| 6 | Current-reversal spread "up to 4 mK" | up to about 5 mK | group_D, synthesis | D-04 | no |
| 7 | Synthesis issues, summary and tables | Critical section removed; issues renumbered I-1 to I-5 | synthesis | — | — |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Final counts: 21 Supported, 13 Partially Supported, 4 Unsupported; 0 Critical, 7 Major, 10 Minor.
Sources still unverified and the statements that rest on them: C-006 (the sign argument of de Gennes-type switches, D-01); C-007 (the imported h_GdN, D-02, I-5); C-008 (the 0.69 extrapolation factor, A-04).
