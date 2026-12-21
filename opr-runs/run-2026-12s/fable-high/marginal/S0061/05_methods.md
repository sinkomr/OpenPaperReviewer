# Phase 5: Methods deep-dive

## Topic 1: Crystals, characterization and replication

**What the paper does.** Al-flux growth with a stated temperature programme (p. 2). Phase and orientation are checked by θ–2θ scans on two faces and a Laue pattern with a simulation (Fig. 1). Composition by EDS is stated in words only. Lattice parameters are given without uncertainties. The structure is taken from the literature; atomic positions are not refined. Nowhere does the paper say how many crystals were measured or which crystal gave which data set.

**What standard practice requires.** The number of independent samples behind each result and the unit of replication (P-19); measured compositions (P-3); for a paper framed around a lattice geometry, the atomic positions and nearest-neighbour distances.

**Assessment.** Gap, mostly of reporting. The diffraction data are consistent with the stated cell and space group (A-02, A-03), and the main magnetic result is seen both in magnetization and in transport, measured in different instruments (D-01), which replicates the phenomenon if not the sample. The missing sample count matters where two data sets are compared quantitatively: ρzz against ρxx (F-05), M(H) against Hall (G-03), and ac against dc susceptibility (Topic 4). The missing structural detail matters for the frustration claim (A-06): the structure type puts the nearest Tb neighbour at about 3.5–3.6 Å between layers, against 5.5 Å within the kagome layer (reviewer's calculation from the 12k site in [C-007]).

**Claims affected.** A-01, A-05, A-06, F-05.

**What would close it.** A table of samples (identifier, dimensions, mass, which figures), EDS numbers, and a structure refinement or a table of Tb–Tb distances.

## Topic 2: dc magnetometry and the demagnetizing field

**What the paper does.** MPMS-3 measurements on a quartz holder (H ∥ c) and a brass holder with the crystal clamped between quartz rods (H ⊥ c) (p. 2, 5). All fields are applied fields. No sample dimensions, mass or demagnetizing factor are given.

**What standard practice requires.** The internal field is H = H0 − NM, and N for a brick-shaped crystal follows from its aspect ratios [C-005]. When N μ0M_s is comparable to the fields of interest, the shape must be stated and the correction made or bounded (P-22).

**Assessment.** Gap. Reviewer's calculation: Z = 2 (the cell gives 4.11 g cm⁻³, matching the 4.08–4.12 g cm⁻³ of the isotypic compounds in [C-007]), so 54 μB/f.u. is μ0M_s = 0.675 T. For N between 0.40 (cube) and 0.73 (plate four times wider than thick, field along the thin direction; values from the cuboid formula of [C-005], which was derived for perfectly diamagnetic samples and is used here only to bracket N), N μ0M_s is 0.27–0.49 T. This is the size of the width of the 2 K transition (≈ 0.55 T), half the switching field (≈ 1 T), and more than twice the applied "small reverse field" (0.2 T). It also matters at low field: the peak magnetization at T_N is proportional to field from 0.05 to 0.5 T at 72 μB/f.u. per tesla (Figs. 2(a), 5(a)), an external volume susceptibility of 0.90 in SI units, so the intrinsic susceptibility χ/(1 − Nχ) is 1.4 to 2.6 times larger for the same range of N. What is unaffected: the existence of the transitions, the saturation moment, the remanence and the anisotropy. What is affected: every quoted field value, the shapes of M(T) near T_N at 0.1–0.5 T, and the comparison of switching fields between samples of different shape.

On the H ⊥ c mounting: the paper is candid that the crystal rotates when glued (Fig. S1) and describes the remedy. It does not report a check of the orientation after the clamped runs, and "highly difficult" is not "impossible" (D-05).

**Claims affected.** D-02, D-03, D-05, D-10, E-01, F-05, H-03.

**What would close it.** Sample dimensions for each measurement; M(H) and the H–T diagram replotted against internal field; an angular scan or post-run orientation check for H ⊥ c.

## Topic 3: Specific heat and the magnetic entropy

**What the paper does.** Cp(T) from 2 to 250 K in a PPMS; a fit of γT plus weighted Debye and Einstein terms to the data above 80 K (Eq. (1)), extrapolated to low temperature and subtracted; Smag by integration from the lowest measured temperature (p. 4, Fig. 3).

**What standard practice requires.** A lattice estimate that does not depend on the magnetic contribution it is meant to isolate: a non-magnetic isostructural compound (Y, Lu or La analogue), mass-corrected. This is the reviewer's judgement; no benchmark source was opened (P-27).

**Assessment.** Gap, with a sound core. The fit parameters reproduce the plotted curve (C-03) and the entropy integral matches the plotted Cmag/T (C-04). The entropy at T_N, 50–56 J mol⁻¹ K⁻¹, is robust to a few percent because the magnetic term is ten times the lattice term at the peak. The method cannot say anything about magnetic contributions above about 50 K, because the lattice curve is fitted to the total there; the slight fall of Smag above 45 K shows the over-subtraction directly. γ from this fit is not a measured quantity.

**Claims affected.** C-03, C-05.

**What would close it.** Cp of Y6Ti4Al43 or Lu6Ti4Al43.

## Topic 4: ac susceptibility and its consistency with the dc data

**What the paper does.** ac field 9 Oe at 93 Hz on dc fields of 1000–10000 Oe; at 3000 Oe a frequency series; a critical-slowing-down fit in two steps, first Tg from τ against Tf, then zν and τ0 from a log–log line (p. 7, Fig. 6). The field direction is not stated.

**What standard practice requires.** The same absolute scale for ac and dc susceptibility where no dynamics intervene; a fit with all parameters free and their joint uncertainty; all measured frequencies used or the exclusions stated; comparison of the peak shift and fit values with reference ranges [C-004] (P-26, P-20).

**Assessment.** Gap. (1) Scale. In the paramagnetic state at 25 K and 1000 Oe, χ′ac reads ≈ 0.5 emu Oe⁻¹ mol⁻¹ (Fig. 6(a)); the dc M/H at 0.1 T and 25 K is ≈ 2.7 μB/f.u. per 0.1 T, that is ≈ 15 emu Oe⁻¹ mol⁻¹ (Fig. 5(a)). At T_N the pair is ≈ 1.2 against ≈ 40. The ac values are lower by a factor of about 30. Above 18.7 K the ac response is frequency-independent (Fig. 6(e)), so dynamics do not explain it; a per-Tb normalization would give a factor of 6; an H ⊥ c orientation would give the wrong temperature dependence. χ′ac at 25 K is also below the dc χ at 100 K (≈ 1.1, Fig. 2(b)), which a paramagnet cannot do. The dc scale is self-consistent (M_s = 9 μB/Tb; χ(100 K) matches M(100 K)/H), so the ac scale is the one in doubt. This does not move any peak temperature. (2) Fit. See E-04: the five fitted points do not match the six frequencies of the legend, and they do not constrain τ0 to within six orders of magnitude. (3) Interpretation. The ac features lie on the metamagnetic boundary known from the dc data (E-01), which is not considered.

**Claims affected.** E-01, E-03, E-04, E-05.

**What would close it.** The ac calibration and normalization; the orientation; Tf at every frequency; a joint fit with confidence intervals; ac scans at zero dc field.

## Topic 5: Magnetoresistance: geometry and magnetic history

**What the paper does.** Four-probe ρzz (I ∥ c) and ρxx (I ∥ x) with H ∥ c to ±9 T at 2–30 K, with the sweep segments numbered (Fig. 7). Contacts are Pt wire with silver paint. The paper reports openly that H ⊥ c runs failed because the sample rotated (p. 8, Fig. S1(b)).

**What standard practice requires.** A stated starting state for each isotherm of a hysteretic system (warming above T_N and zero-field cooling before each "virgin" curve), sample dimensions, and the geometric uncertainty of the absolute resistivity (P-5, P-8).

**Assessment.** Sound for what the headline needs: the numbered sweeps make the hysteresis legible, both geometries show the anomalies, and the zero-field ρzz(T) of Fig. 2(d) agrees with the virgin value in Fig. 7(a) (≈ 35 μΩ cm at 2 K). Gap in the history: the virgin ρxx at H ≈ 0 is ≈ 33.8 μΩ cm at 2 K and ≈ 37.1 at 3 K, while the M ≈ 0 state reached later is ≈ 38.6 at both, so the 2 K run began in a partly polarized state. The interpretations of peak heights (F-03, F-04, F-05) depend on this.

**Claims affected.** F-03, F-04, F-05.

**What would close it.** The cooling and field protocol before each isotherm; sample dimensions.

## Topic 6: Hall measurement and processing

**What the paper does.** Shows as-measured ρyx at 2 and 3 K (Fig. 8(a), (b)); antisymmetrizes by Eq. (5) at 7–25 K, and at 2–5 K only above 2 T; computes σyx = −ρyx/(ρ²yx + ρ²xx); takes the ordinary part from a linear fit to σyx(H) at high field; fits ρyx = R0μ0H + RsM at 7 K (p. 8–10).

**What standard practice requires.** Removal of longitudinal pickup at all fields, in a hysteretic loop by pairing opposite sweep directions (P-28, reviewer's judgement); each processing step described so it can be repeated (P-8); raw data alongside processed (P-9).

**Assessment.** Mixed. Showing the raw traces is good practice and made the checks in G-01 and G-04 possible. The pickup is large (offset ≈ −6.1 μΩ cm, about 18 % of ρxx), so in the hysteretic range the raw traces are not Hall data except at H = 0. Two steps are not described well enough to repeat: how ρAyx for Fig. 8(h) was obtained, and at what field ρxx was taken. A linear fit to σyx(H) is not the same as a linear ordinary Hall resistivity when ρxx changes by 8 % over the fit range; this is the likely reason panels (g) and (h) disagree, but the paper does not allow it to be confirmed. The Hall and ρxx data must come from the same sample for σyx to be meaningful; this is not stated.

**Claims affected.** G-01, G-04, G-05, G-07.

**What would close it.** Branch-paired antisymmetrization at 2–5 K; a stated, single extraction of the anomalous part with its uncertainty.

## Topic 7: The anomalous-Hall scaling analysis

**What the paper does.** Fits ρAyx/ρxx = A + Bρxx to seven or eight points taken at 2–25 K (Fig. 8(h)), assigns −A/ρxx to skew scattering and −B to intrinsic plus side jump, and argues the side jump is small (p. 10).

**What standard practice requires.** A separation at constant magnetization: well below the ordering temperature or normalized by M(T) [C-002]; residual and temperature-dependent scattering treated separately, because the plain plot against ρxx is flawed [C-003]; fitted terms that make sense for the conductivity regime [C-001], [C-002] (P-23, P-24, P-25).

**Assessment.** Gap, and the one that carries the headline. The temperature range crosses T_N ≈ 19 K; ρxx varies by 10 %; the slope is set by the highest-temperature points and ranges from 1230 to 2040 S cm⁻¹ with the choice of points (reviewer's refits of the read values); the inputs disagree with Fig. 8(g); the resulting skew term is a Hall angle of 8 % at a resistivity where the cited theory expects skew scattering to be negligible. The printed uncertainties are those of the line fit alone. See G-05, G-07, G-08.

**Claims affected.** G-05, G-07, G-08, G-09.

**What would close it.** AHC against residual resistivity at fixed low temperature on crystals of different purity; or a first-principles AHC for the polarized state.

## Topic 8: Uncertainties and availability

**What the paper does.** Gives no uncertainty for any quantity except Tg, A and B, where the figures print fit errors. There is no data or code availability statement. The supplement documents a failure mode (crystal rotation) that many papers would omit.

**What standard practice requires.** An uncertainty on each headline quantity with its origin (P-3, P-4); data for the main results available (P-1).

**Assessment.** Gap. Most quoted values are routine and their missing uncertainties are Minor. Where a conclusion depends on precision (τ0, B), the printed fit errors understate the uncertainty by a wide margin.

**Claims affected.** B-03, C-03, E-04, G-04, G-05.

**What would close it.** Uncertainties that include fit-range and model dependence; deposited data for Figs. 4–8.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 4, 6, 7; E-04, G-04 |
| P-3 | Uncertainties stated | departs | Topic 8; A-03, A-05, B-03, C-03, E-04, G-04 |
| P-4 | Uncertainties propagated | departs | Topic 8; C-04, E-04, G-05 |
| P-5 | Calibration described | not enough detail to tell | Topics 2, 4, 5 |
| P-6 | Control comparison | complies in part: both field directions measured; no non-magnetic reference | B-02; Topic 3; C-05 |
| P-7 | Alternatives tested by measurement | departs | A-06, B-05, B-07, D-05, D-10, E-01, E-03, F-03, G-08, G-09 |
| P-8 | Processing steps described | departs | Topics 3, 6; G-01, G-04 |
| P-9 | Unprocessed data shown | complies for Hall at 2 and 3 K; departs for EDS | Topic 6; A-05 |
| P-10 | Robust to processing choices | departs | B-03, C-03, E-04, G-05 |
| P-11 | Tier-3 evidence excludes ordinary explanations | departs | G-05, G-07, G-08, G-09 |
| P-12 | Independent lines of evidence | complies for B-01, B-02, D-01, F-01; departs for D-05, G-08, G-09 | groups B, D, F, G |
| P-13 | Conclusions matched to results | departs | A-06, B-07, H-01, H-02 |
| P-14 | Values beyond established limits | departs | G-07 (skew term); B-04 complies |
| P-15 | Same samples and values everywhere | departs | G-04 (Fig. 8(g) against (h), (i)); E-04 (frequencies); Topic 1 |
| P-16 | Numbers recomputable | complies for μeff, 3NR, entropy, side-jump estimate, lattice peaks; departs for the net AHC | B-04, C-01, C-04, G-06, A-03, G-07 |
| P-17 | Figures show what the text says | complies in general; Fig. 3(b) plots Cmag/T where the caption says Cmag; D-04 curve label | Section 4 of the synthesis |
| P-18 | Separate measurements, separate data | complies | Panels that show the same quantity agree (Fig. 2(a) with 2(c); Fig. 6(b) with the 93 Hz curves of 6(e), (f); Fig. 8(c) with 8(f)); no trace repeated under a different label was noticed at the resolution examined |
| P-19 | Number of independent samples | departs | Topic 1 |
| P-20 | Analysis choices disclosed | departs | E-04 (frequencies omitted); G-05 (points in Fig. 8(h)) |
| P-21 | Scatter fits the measurement | complies | The scatter in Fig. 6(h) and Fig. 8(h) is ordinary; nothing found |
| P-22 | Demagnetization and sample shape | departs | Topic 2; D-02, D-03, H-03 |
| P-23 | AHE separation at fixed magnetization | departs | Topic 7; G-05 |
| P-24 | Residual against thermal resistivity | departs | Topic 7; G-05 |
| P-25 | Fitted terms fit the conductivity regime | departs | Topic 7; G-07 |
| P-26 | Frequency shift quantified and compared | departs | Topic 4; E-03, E-04 |
| P-27 | Independent lattice specific heat | departs (unverified judgement: no benchmark source opened) | Topic 3; C-03, C-05 |
| P-28 | Hall separated from pickup in hysteretic range | departs (unverified judgement: no benchmark source opened) | Topic 6; G-01 |

## Effect on verdicts

No verdict changed. The topics above were worked out while the claim blocks were written, and the blocks already reflect them.
