# Phase 5: Methods deep-dive

## Topic 1: Crystals and characterization

**What the paper does.** Al-flux growth, powder Rietveld fit, Laue orientation, EDS (pp. 2–4).

**What standard practice requires.** Refined composition and site occupancy, and EDS accuracy with standards [C-006].

**Assessment.** Sound for phase identification. Gap: EDS uncertainties of 0.01–0.02 % are repeatability at best; no refined occupancies; number of crystals and which crystal gave which data are not stated.

**Claims affected.** A-01 (stands), A-02.

**What would close it.** A sample table and refined occupancies.

## Topic 2: Heat capacity

**What the paper does.** Relaxation-type Cp on a Dynacool to 14 T, B ∥ a (Fig. 4); γ from a Cp/T vs T² line at about 2–2.8 K.

**What standard practice requires.** A non-magnetic analogue and treatment of magnetic and nuclear terms before quoting γ; [C-002] uses LuAlGe as the lattice and electron reference.

**Assessment.** The peaks are clean and agree with [C-002]. Gaps: γ is not extracted from an electronic regime (B-12); the curve labelled 5 T in Fig. 4a has TN1 at 38.7 K against 37.4 K for 5 T in Fig. 4c, so one label or data set is probably wrong; no magnetic entropy is reported.

**Claims affected.** B-12, B-13 (stands on panels b, c).

**What would close it.** LuAlGe reference, entropy balance, and a check of the Fig. 4a field label.

## Topic 3: Magnetization and magnetocaloric analysis

**What the paper does.** M(T) and M(B) to 14 T on three axes; Curie–Weiss fits; Maxwell-relation ΔS from isotherms (Figs. 2, 3, 5).

**What standard practice requires.** A stated protocol for isotherms through hysteretic transitions, since Maxwell-relation estimates can fail at first-order transitions [C-007].

**Assessment.** Magnetometry is sound and the three-axis comparison is a real strength. Gaps: no demagnetization statement; no protocol for the MCE isotherms; the Fig. 5 caption says 0.025 T steps while about 20 curves are plotted between 0 and 7 T; sign of ΔS is over-interpreted.

**Claims affected.** B-14, B-15, B-16.

**What would close it.** Protocol, raw isotherms, corrected caption.

## Topic 4: Transport and high-field magnetoresistance

**What the paper does.** i ∥ c, B ∥ a and b to 14 T; B ∥ a to 41.5 T; symmetrized MR (Figs. 6, 7).

**What standard practice requires.** Contact geometry, current, sweep rate and history; how hysteretic loops were symmetrized; one crystal or a stated correspondence between instruments.

**Assessment.** The high-field data are clear and the 17–18 T steps are striking. Gaps: symmetrizing hysteretic data needs up and down branches paired correctly, and the procedure is not given; Figs. 6c and 7 differ in sweep-direction assignment and in MR at 14 T (about 87 against 102–110 %); the absolute ρ (270 μΩ-cm at 300 K) is about 12–15 times that of an independent crystal in the same current direction (about 21.5 μΩ-cm [C-002]), which suggests a geometry-factor or unit error in one of the two and is not resolvable from the paper. Ratios (RRR, MR) are unaffected.

**Claims affected.** A-04, C-04, C-05, D-01, D-03.

**What would close it.** Dimensions and contact geometry, raw unsymmetrized sweeps for both field polarities.

## Topic 5: Identifying transitions and building the diagram

**What the paper does.** TN and T* from dχ/dT; MMT fields from up-sweep "shoulders"; MR colour map with interpolated lines (Fig. 8).

**What standard practice requires.** A written criterion, derivative curves, uncertainties, and data points distinguished from guides.

**Assessment.** Gap: no derivative curves are shown, criteria are brief, the MMT3 line changes feature at 5 and 7 K, the dotted line is unexplained, and the region above 14 T rests on MR alone.

**Claims affected.** C-07, D-01, D-02.

**What would close it.** dMR/dB figure, table of points, magnetization or torque above 14 T.

## Topic 6: Data availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the main figures in a repository (card C-AVAILABILITY).

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit of the sweeps behind Figs. 3, 4, 6 and 7.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | uncertainties and calibration | departs | Topics 1, 5 |
| P-3 | controls and references | departs | Topic 2; claim D-05 |
| P-4 | processing described, robust | departs | Topics 4, 5 |
| P-5 | evidence in proportion | departs | claims B-12, D-08, D-10 |
| P-6 | internal consistency | departs | claims C-03, C-05, D-01 |
| P-7 | sample count, reproducibility | not enough detail to tell | Topics 1, 4 |
| P-8 | gamma separated from magnetism | departs | claim B-12 |
| P-9 | Maxwell relation validity | not enough detail to tell | Topic 3 |
| P-10 | EDS precision | departs | claim A-02 |
| P-11 | high-field transitions confirmed | departs | claims C-07, D-02 |

## Effect on verdicts

No verdict changed in this phase. Later changes are logged in 07_verification.md.
