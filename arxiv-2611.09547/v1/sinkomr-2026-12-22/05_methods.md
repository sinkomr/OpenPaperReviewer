# Methods deep-dive

## Topic 1: Sample preparation and characterisation

**What the paper does.** Levitation melting, quench, cleaved flakes, EDX and powder XRD (p.2). The XRD reaches 120 deg with no visible impurity lines.

**What standard practice requires.** Site order in a Heusler compound is shown by superlattice reflections and refinement.

**Assessment.** gap: 111 and 200 not resolved; no EDX numbers; no ordering temperature; no resistivity of these crystals.

**Claims affected.** A-01, A-05, B-07

**What would close it.** Refinement of a long-count scan; EDX composition table; rho(T) and Hall data.

## Topic 2: Magnetometry

**What the paper does.** VSM loops at two angles on two flakes, holder checked for linear diamagnetism (p.2). Two flakes and a null at one angle are good practice.

**What standard practice requires.** Identifying a compensated state and walls needs more than a small moment [C-007 used protocol-dependent remanence].

**Assessment.** gap: milligram pieces at 80-150 K stand in for micrometre device flakes at about 1 K; no reference loop at the µemu scale.

**Claims affected.** A-03, A-05, A-06

**What would close it.** Holder and reference loops, low-temperature loops, domain imaging.

## Topic 3: Junction fabrication and geometry

**What the paper does.** Flakes pressed onto pre-patterned Nb strips 2 µm apart; a simple route that avoids lithography on the crystal (p.3).

**What standard practice requires.** Interface and link geometry need checking when the junction is not lithographically defined on the crystal; wide junctions give flux-set periods [C-013].

**Assessment.** gap: overlap width, flake thickness, number of devices and interface quality are not reported.

**Claims affected.** B-01, B-06, C-02, D-02, D-03

**What would close it.** Device photographs, a length series, Rn per gap.

## Topic 4: Transport measurement

**What the paper does.** Four-point lock-in with wire resistance excluded, frequency independence checked, temperatures to 30 mK (p.3). The dV/dI curves themselves are clear.

**What standard practice requires.** Comparisons between figures need the same device state.

**Assessment.** gap: Fig. 3a and Figs. 3b-5 disagree by a factor of about 2 in Ic and resistance, unexplained.

**Claims affected.** B-03, B-04, C-05, C-06

**What would close it.** Device and cooldown labels and repeated zero-field references.

## Topic 5: Ic(B) extraction and processing

**What the paper does.** Ic as the mean of 10 up-sweeps; raw points shown beside smoothed curves (Fig. 5), which lets a reader see the scatter.

**What standard practice requires.** State smoothing and show repeatability across field sweeps before reading periods.

**Assessment.** gap: smoothing not described; no error bars; no repeat field sweep; periods taken from hand-picked minima; Fig. 6 normalisation hides a 52 vs 80 µA zero-field difference.

**Claims affected.** C-03, C-04, C-07, C-08, C-09

**What would close it.** Periodogram of raw data, two or more sweeps, stated smoothing.

## Topic 6: Interferometric interpretation

**What the paper does.** Periods converted to areas by S = Φ0/ΔB (p.5).

**What standard practice requires.** Include penetration depth, flux focusing, field direction and junction width; reconstruct current density where possible [C-013, C-017].

**Assessment.** gap: arithmetic matches h/4e; width of tens of µm not considered; in-plane field azimuth not stated.

**Claims affected.** C-07 to C-10, D-02, D-03, D-06

**What would close it.** Quantitative model of Ic(B) for the proposed geometry.

## Topic 7: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Raw data for headline results available.

**Assessment.** gap: none offered.

**Claims affected.** all Ic(B) claims

**What would close it.** Deposit raw dV/dI and Ic(B) sweeps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Availability topic |
| P-2 | same values everywhere | departs | B-04, C-06 |
| P-3 | derived numbers recompute | departs | C-08 |
| P-4 | figures match text | departs | C-07, D-08 |
| P-5 | separate data for separate measurements | complies | no duplicated traces seen; Fig. 4(a,b) zero-field curves are similar, not identical |
| P-6 | control with effect absent | departs | C-02; no control junction |
| P-7 | alternatives tested | departs | D-03 |
| P-8 | evidence matches claim size | departs | D-03, A-05 |
| P-9 | conclusions match results | departs | D-03, C-07 |
| P-10 | values beyond limits | departs | B-05, B-06 |
| P-11 | processing described, robust | departs | Topic 5 |
| P-12 | device count and repeats | departs | B-01 |
| P-13 | uncertainties carried | departs | C-03, C-09 |
| P-14 | IcRn against gap, Thouless | departs | B-06 |
| P-15 | period against geometry | departs | D-02 |
| P-16 | channel reconstruction | departs | D-02, D-03 |
| P-17 | hysteresis versus field offset | not enough detail to tell | A-03 |

## Effect on verdicts

No verdict changed.
