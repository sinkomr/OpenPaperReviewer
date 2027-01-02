# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the downloaded sources, not the reasoning behind them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-014 (14 sources). Records: `verify_citations.py` matched 13; it has no record for the Zenodo DOI of C-012, which was confirmed on the Zenodo record page. Quotations of C-001 to C-005 and C-008 to C-011 were found in the downloaded copies; C-006 and C-007 against the OpenAlex abstracts; C-012 against the Zenodo record. C-013 and C-014 (the Comment and Reply on C-004) were mentioned in the note of C-004 without entries; they were opened as arXiv copies, their abstracts read, and added. C-004 was found to be published (Phys. Rev. B 110, 174402); the note now says so. Attribution wording was narrowed in three places (section 6, rows 4 and 5).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 | Eq. (2) from Eqs. (11,12) | same | determinant s^2 + alpha(Oe+Oi)s + (1+alpha^2)Oi Oe; X = (a s + beta Oi)nu/D with a = (1+alpha beta)/(1+alpha^2) | yes |
| D-01, I-2 | negative sign needs omega^2 > K | same | Oi = 0: Im(emf) = -omega Oe (1+alpha beta)^2/((1+alpha^2)(omega^2+alpha^2 Oe^2)); general: Im = omega[(Oe - beta^2 Oi)(K - omega^2) + small]/den. Overall sign taken as in Eq. (18); Eq. (9) read literally gives the opposite | yes |
| D-01 | sign change in numerics at about sqrt(ratio) | sqrt(ratio)/alpha | .dat files, j = 6.9e4: first f/Omega with -L > 0 is 0.031, 0.10, 0.32, 1.0, 3.2 at ratios 1e-5 to 1e-1 | **no**, corrected |
| D-01 | positive up to f/Omega = 0.3 at ratio 1e-3; all 430 ratios positive at 0.008 | 0.32; 430 of 430 | same files | yes |
| D-01 | meaning of the "-L" column | Im has the sign of minus the column | tilt-free high-frequency limit matches Eq. (18) (negative); low-current, low-frequency region is blue in Fig. 3a | yes |
| I-4, E-05 | Omega_ext about 4e10 s^-1 (up to 1e11) | 3.73e10; 1.05e11 | 2 gamma/sqrt(89); gamma sqrt(31.5/89), gamma = 1.76e11 | yes |
| I-4, E-05 | abs(Im/Re) = 3e-6 to 3e-5 at 17 Hz | 2.7e-6 to 2.9e-5 | omega/(alpha Omega_ext), omega = 2 pi 17 = 107 s^-1 | yes |
| E-05 | alpha Omega_ext about 1e3 s^-1 for 0.1 | 1.07e3 | 107/0.1 | yes |
| E-04 | C3 B^2 = 1 at 0.106 T, 1.5 at Bd | 0.106 T; 1.53 | 1/sqrt(89); 89 x 0.131^2 | yes |
| E-04 | Omega_mod negative where C3 B^2 > 1 | same | Eq. (13) gives X0 = -2 gamma B/Oe; stiffness 1 - X0^2 | yes |
| D-06 | nonlinear term Omega^-4, needs Omega^-3 | same | page image of Eq. (10): (f^2 - Oe^2) to the first power over (f^2 + Oe^2)^3; (gmuB P/(e Ms lambda))^3 j^2 = 8 nu^3/j | yes |
| D-02 | dipolar tilt frequency 1e9 to 1e10 s^-1 | 1.1e9 to 1.1e10 | Ms = 0.7 muB per 64 A^3 = 1.0e5 A/m; gamma mu0 Ms N/2, N = 0.1 to 1 | yes |
| I-1 | phase 0.31 degrees | 0.306 | atan(0.168/31.45) | yes |
| B-02, C-01, C-03 | 5.2 %; 0.53 %; about 10 % | 5.2 %; 0.53 %; 10.2 % | 1.64/31.45; 0.168/31.45; 0.168/1.64 | yes |
| E-02 | bin means 0.027 to 0.102; 0.13 to 0.16 | 0.027 to 0.102; 0.133 to 0.157 | Fig4.xlsx | yes |
| E-03 | model plateau 0.15-0.16 | 0.157 to 0.166 | Fig4.xlsx inset columns | nearly, corrected |
| 00_extraction | 8 K and high-field Im within 0.004 of zero | -0.0007 and +0.0049, s.d. 0.0034 | Fig2f.xlsx | **no** for the high-field mean, corrected |
| A-05 | zero above abs(B/Bd) about 0.12 | zero above about 0.11 T | Fig3d.xlsx (values are in tesla) | **no** (unit), corrected |

## 3. Quotations

All 35 registry claim texts were matched against `paper.txt`: 31 exact, 1 as words only (B-09), 3 not found (B-05, D-02, F-02). The four were checked by hand: they cross line breaks, page breaks or symbols, and are correctly located. Two carried extraction hyphenation ("param- eters", "Lifshitz- Gilbert"), now removed.

## 4. Consistency

The 35 rows of Appendix A were compared with `claims.json`, which was built from the registry and the blocks: tier, verdict, severity and confidence agree for all.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The signal tracks wall resistance and vanishes at 8 K and above Bd; the parasitic phase was removed; heating and spin-orbit torque are treated in supplementary items | yes, I-1 | none: those items are not in v1, and a wall-dependent artefact would also track the walls | — |
| B-06 | The Cole-Cole analysis exists, in Supplementary Note 5 | yes: Cannot Evaluate, limits stated | none; wording on what a Cole-Cole shape can separate corrected | — |
| B-08 | Supplementary Note 9 excludes heating | yes | none | — |
| D-01 | The sentence speaks of a wide range of f/Omega_ext and says behaviour depends on current; that holds in the computed window | partly | answered: the window does not reach the experiment's f/Omega_ext; severity kept | — |
| D-02 | Extended Data Fig. 4 (caption) finds negative sign everywhere; p. 9 states the weak-DMI/dipolar condition | partly | answered in the block: the observation does not show the model is in that regime, and the condition is not shown to hold | — |
| D-04 | p. 6 says "dominates" means the sliding energy scale, and p. 9 states the large tilt amplitude | yes, I-3 | none: the abstract says simulations reveal the dominance, while the ratio is an input; a headline claim that stands only narrowed is Major | — |
| D-07 | Near-degeneracy follows from material parameters in the Supplementary Notes, and DMI is weak [C-002] | yes | none: the cited works do not treat walls, and dipolar terms are unaddressed in v1 | — |
| E-04 | The two-parameter fit reproduces the plateau (Fig. 4 inset); p. 22 limits the result to pinned walls | yes | none: a fit does not make the small-field expansion valid up to Bd | — |
| E-05 | Nonlinear dynamics, or a smaller Omega_ext as in the Extended Data Fig. 5 illustration, could give the measured size | partly | answered in the block: the fit itself uses the expansion of Eqs. (18,19), and Omega_ext = 1 MHz contradicts C3 = 89 T^-2 | — |
| F-02 | It is offered as a method, not a finished measurement | yes | none: p. 4 says it is a way to quantify, and the only value obtained is not established | — |
| F-03 | A clear wall-correlated signal makes walls a platform whatever the details | yes | none: "establish" depends on B-04 and D-02 | — |

No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 implied the numerics change sign at about sqrt(ratio); they do so at sqrt(ratio)/alpha | stated both, with the likely axis unit marked as inference | group_D, synthesis I-2, claims.json | D-01 | no |
| 2 | The overall sign of the linearised result was presented as following from Eq. (9) | sign taken from Eq. (18); literal reading of Eq. (9) noted | group_D | D-01, D-06 | no |
| 3 | Defence points missing (ED Fig. 4 and 5 captions, p. 9 condition) | added | group_D, group_E, citations | D-01, D-02, E-05 | no |
| 4 | "A Cole-Cole plot alone cannot separate ... [C-003, C-004]" overstated C-004, which says the representation helps to tell heating apart | narrowed | group_B | B-06 | no |
| 5 | Heating signals and sign theory stated without their scope (current-nonlinear, disputed; spiral magnets) | scoped; Comment and Reply added as C-013, C-014 | group_B, group_D, synthesis I-1, citations | B-04, B-08 | no |
| 6 | "deposited curves reach values far above 1" in E-04 was not a meaningful statement | replaced: the fit is applied up to Bd | group_E | E-04 | no |
| 7 | Unit of the A-05 field threshold; high-field null and model plateau values | corrected | group_A, group_E, 00_extraction | A-05, E-03, B-03 | no |
| 8 | Hyphenation inside two claim quotations | removed | registry, group_D, group_F | D-02, F-02 | no |
| 9 | Summary sentence omitted the depinned-tilt exception | added | synthesis | D-02 | no |

Final sweep: no source is marked as an error, so no phase file relies on one.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-005, C-006, C-007, C-011, C-013 and C-014 were read as abstracts, captions or data statement only. The Supplementary Information and Extended Data images were not obtained.
