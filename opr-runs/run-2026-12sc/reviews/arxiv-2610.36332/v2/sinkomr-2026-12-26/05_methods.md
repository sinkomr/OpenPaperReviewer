# Phase 5: Methods deep-dive

## Topic 1: Critical-current extraction from dc pulsed V(J)

**What the paper does.** Keithley 6221–2182A pulse-delta mode, 5 ms on, 1 s off; up and down sweeps overlaid (App. A.2). Jc and η are shown (Figs. 1(e), 3(b)) with no stated criterion.

**What standard practice requires.** A stated criterion, preferably as an electric field, and an asymmetry shown not to depend on its choice (unverified judgement).

**Assessment.** Gap. The low-duty-cycle pulsing, the field-sign check and the raw V(J) curves are sound. The missing criterion matters: digitizing Fig. 1(d), |η| is 33% at 0.3 µV, 15% at 1 µV and 7% at 2 µV.

**Claims affected.** C-01, C-05.

**What would close it.** Criterion, contact spacing and cross-section; η against criterion; repeat sweeps with scatter.

## Topic 2: Locating the metamagnetic transition

**What the paper does.** Takes the point where the 1.72 K resistivity bends up (33.0 T) as the transition (§II, Fig. 2b) and compares it with loss of zero resistance at 1.11 K (33.8 T).

**What standard practice requires.** Hm from the magnetization jump [C-001] or the main resistivity step [C-002].

**Assessment.** Gap. The main step at 1.72 K is near 34.0 T. No magnetization, torque or magnetostriction was measured on the sample.

**Claims affected.** B-04, B-06, C-09, C-10, D-01.

**What would close it.** A thermodynamic probe on the same mounted sample, with up and down sweeps.

## Topic 3: Controls against extrinsic vortex diodes

**What the paper does.** Both field signs (Fig. 3); 4 K normal state (Fig. 2a); 0 T near Tc and 38 T on S2 (Fig. 6); two samples.

**What standard practice requires.** Extrinsic barrier and geometry asymmetries give field-odd diodes and need to be excluded before finite-momentum pairing is inferred [C-007, C-008].

**Assessment.** The field-sign and normal-state checks are sound and argue against polarity-even heating and a simple instrumental offset. Gap: no change of geometry, contacts or surface; no V(J) from 0 to 33 T; residual asymmetry at 1.4 K and at 34 T is not discussed.

**Claims affected.** D-01, D-02, E-01 to E-04.

**What would close it.** η(H,T) over the whole superconducting region and on a deliberately shaped crystal.

## Topic 4: Samples and replication

**What the paper does.** One main sample (RRR ~100) and a second, S2, with three V(J) panels.

**Assessment.** The second sample is a real replication of the nonreciprocity. Gap: S2's RRR, Tc and Hm are not given; numbers of sweeps and cooldowns are not given.

**Claims affected.** C-08, C-10.

**What would close it.** A sample table and a sweep/cooldown log.

## Topic 5: GL modelling

**What the paper does.** Eq. (1) with hand-set coefficients (App. B), minimized at fixed q.

**Assessment.** The functional and all coefficients are listed, which allowed this review to reproduce Fig. 4's order parameters. Gaps: coefficients not tied to data; no sensitivity study; single amplitude although the symmetry argument needs two components; no spin structure; Fig. 7 follows a different branch from the global minimum above about 34.65 T.

**Claims affected.** F-01 to F-04.

**What would close it.** Code, parameter scan, two-component calculation with both field signs.

## Topic 6: Availability

**What the paper does.** Data "will be uploaded" to the Cambridge Apollo repository before publication; no code statement.

**Assessment.** Gap at this version: V(J) data and code are not yet available.

**Claims affected.** C-01, F-01.

**What would close it.** A repository DOI with raw V(J) and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code availability | departs | Topic 6; F-01 |
| P-3 | Uncertainty on Jc, η | departs | C-01, C-05 |
| P-4 | Uncertainty carried into η | departs | C-01 |
| P-5 | Thermometry, field calibration | not enough detail to tell | A-02 |
| P-6 | Control where effect absent | departs | D-01 |
| P-7 | History and ordering protection | not enough detail to tell | C-08 |
| P-8 | Alternatives tested | departs | D-02; Topic 3 |
| P-9 | Jc extraction described | departs | C-01; Topic 1 |
| P-10 | Raw V(J) shown | complies | Figs. 1–3 |
| P-11 | η robust to criterion | departs | C-01; Topic 1 |
| P-12 | Evidence for tier-3 claims | departs | B-06, E-01 to E-03 |
| P-13 | Independent second line | departs | E-02, E-03 |
| P-14 | Conclusions match results | departs | D-01, E-03 |
| P-15 | Priority and limits stated | complies | C-02 |
| P-16 | Same samples and values | departs | A-01 (S2 not characterized); sign of η, C-01 |
| P-17 | Numbers recomputable | departs | F-02, F-04 |
| P-18 | Figures show what text says | departs | B-04, C-09 |
| P-19 | Separate measurements, separate data | complies | no duplicated trace noticed beyond the stated replot in Fig. 2(b) |
| P-20 | Samples, sweeps, cooldowns | departs | C-08; Topic 4 |
| P-21 | Effect sizes with uncertainty | departs | C-01 |
| P-22 | Selection disclosed | not enough detail to tell | C-09 |
| P-23 | Scatter fits noise | complies | C-03 |
| P-24 | Extrinsic diode sources tested | departs | D-02; Topic 3 |
| P-25 | Both field and current signs | complies | C-04 |
| P-26 | Hm by defining signature | departs | B-04; Topic 2 |
| P-27 | Overlap compared with prior reports | departs | B-06 |
| P-28 | Model parameters and sensitivity | departs | F-01, F-03 |

## Effect on verdicts

No verdict changed.
