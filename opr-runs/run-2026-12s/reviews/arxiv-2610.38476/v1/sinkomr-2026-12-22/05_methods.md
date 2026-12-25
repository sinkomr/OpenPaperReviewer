# Methods deep-dive

## Topic 1: SGM acquisition and switching current

**What the paper does.** V-Ibias sweeps at every pixel, threshold Isw, linear-fit G; faster lock-in G maps (p.2-4).

**What standard practice requires.** Stated threshold, sweep rate and repeat statistics for a stochastic switching quantity (unverified judgement).

**Assessment.** Sound: two independent acquisitions give the same fringes, at 300 mK with a stated tip height and markers for positioning. Gap: threshold value, repeat scatter and a tip-off reference map are missing.

**Claims affected.** B-01, B-03, B-08, E-05.

**What would close it.** Threshold and sweep rate; repeated cuts; a tip-grounded map.

## Topic 2: Conductance calibration

**What the paper does.** Uses G from a DC fit and from a lock-in as interchangeable (p.4, p.10-11).

**What standard practice requires.** One definition per quantity, or a stated offset.

**Assessment.** Gap: the two differ by about 45 % in absolute value; patterns agree with Pearson r of about 0.5 after a (-500, -180) nm shift. Series and contact resistance are not discussed.

**Claims affected.** B-06, B-07.

**What would close it.** Both quantities from one sweep and bias.

## Topic 3: Background subtraction, kF mapping and Fourier analysis

**What the paper does.** Subtracts a 2D polynomial (Fig. S3), maps VBG to kF,eff with one lever arm, takes FFTs (p.5-6).

**What standard practice requires.** Stated order and window settings; resolution compared with the effect sought (unverified judgement).

**Assessment.** Sound: the background subtraction is shown with the raw data beside it. Gap: order, window and lever-arm uncertainty not stated; Fourier resolution (about 56 nm in Lc, calculation) is coarser than a fringe-moving change (14-27 nm), though the stripe positions of Fig. 2d limit a uniform change to about 25 nm.

**Claims affected.** C-04, C-05.

**What would close it.** Row-by-row phase-sensitive fits and a lever-arm sensitivity scan.

## Topic 4: Analytical model

**What the paper does.** Semiclassical FP sum per x-slice with a tip phase (p.6, p.12-13).

**What standard practice requires.** Parameters fixed independently or stated as fitted; expansion parameter small; consistent limits [C-001].

**Assessment.** Gap: ηVtip reaches 1, above what the measured lever arm suggests; interface law not derived in [20]; S7 limits inconsistent with Eq. 2; which L enters Eq. 3 and the origin of η, R and Lc = 530 nm (against 460 and 427 nm measured) not given.

**Claims affected.** D-01 to D-05.

**What would close it.** Electrostatic calibration of the tip and a quantitative fit.

## Topic 5: Numerical simulation

**What the paper does.** Kwant coarse-grained tight binding with disorder, Lorentzian tip, µ proportional to √|V| (p.14-15).

**What standard practice requires.** Comparison on the same area and scale, with a stated measure.

**Assessment.** Sound: parameters are tabulated. Gap: match of fringes is poor; the √ mapping is applied to VBG and Vtip separately without the CNP offset, whereas the measured CNP shift is linear in Vtip; disorder realizations not stated; the earlier barrier term [C-004] is absent without comment.

**Claims affected.** E-04, E-05.

**What would close it.** Full-area maps, a correlation value, gate mapping that adds densities.

## Topic 6: Superconducting-state analysis

**What the paper does.** Infers an Andreev-state mechanism from Isw fringes (p.8-9).

**What standard practice requires.** A calculation or measurement sensitive to bound states [C-002].

**Assessment.** Gap: none presented, although the same group has computed Ic for this device type [C-004].

**Claims affected.** F-01, F-02, F-03.

**What would close it.** BdG Ic maps with the tip.

## Topic 7: Data, code and replication

**What the paper does.** One device in the main text; no data or code statement.

**What standard practice requires.** A repository or a reason.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit raw V-I maps, lock-in maps and analysis and Kwant scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 7 |
| P-2 | uncertainties | departs | B-03, C-04; Topic 3 |
| P-3 | effect-absent comparison | departs | E-02; Topic 1 |
| P-4 | alternatives tested | departs | C-06, D-05 |
| P-5 | processing described | not enough detail to tell | Topic 3 |
| P-6 | conclusions match results | departs | F-03, F-04 |
| P-7 | values consistent | departs | B-07, C-04 |
| P-8 | numbers recomputable | departs | B-05, D-01, E-03 |
| P-9 | replication | departs | A-01; Topic 7 |
| P-10 | tip strength calibrated | departs | D-02; Topic 4 |
| P-11 | Fourier resolution | departs | C-05 |
| P-12 | consistent with FP theory | departs | D-01 |
| P-13 | quantitative comparison | departs | D-03, E-04 |
| P-14 | superconducting test | departs | F-01, F-02 |

## Effect on verdicts

No verdict changed in Phase 5. Changes made in Phase 7 are logged in 07_verification.md.
