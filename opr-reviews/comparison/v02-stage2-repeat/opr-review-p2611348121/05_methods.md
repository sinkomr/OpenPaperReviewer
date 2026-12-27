# Phase 5: Methods deep-dive

The paper is a simulation-based re-analysis of data published in [15]; there is no new measurement. Methods topics are therefore the device model, the inputs, the search, the statistical criterion, the error budget, the validation, the trap alternative, plausibility checks, and availability.

## Topic 1: Device model and geometry

**What the paper does.** Self-consistent Schrödinger-Poisson simulation of a Si/SiGe stack (8 nm well, 50 nm SiGe spacer, 2 nm cap, 15 nm ALD oxide) with the plan-view gate layout of the real device, tuned to stated occupations (p.2; Figs. 1, 2(d)).

**What standard practice requires.** The simulated stack and layout should match the device and the source of the geometry should be given. [15] (C-001) gives the same heterostructure and adds four overlapping gate layers with thermal oxide between them.

**Assessment.** Gap. The layer stack and plan-view layout match [15]; the gate heights, thicknesses and inter-gate oxide are not described, and Fig. 1(a) draws a single gate plane. The occupation labels (1 electron under P3, 0 under P4) may be reversed relative to [15] and the sensor-dot count (18) has no stated source. Only the oxide ε_r is given among material parameters.

**Claims affected.** B-01, B-02, D-04, D-05.

**What would close it.** A statement of the gate stack, its source and the material parameters, and a check that the localization does not change when the real multi-layer stack is used.

## Topic 2: Experimental inputs (lever arms, sensor shift, αP, Teff)

**What the paper does.** Takes five detuning lever arms with 95% bounds, one sensor shift (about 200 µV) and αP = 0.053 eV/V from [15] (p.3, p.7).

**What standard practice requires.** Each constraint comes with a value and an uncertainty, and the scale of derived quantities carries the uncertainty of the model that sets it (C-001, P-3, P-4, P-24).

**Assessment.** Mixed. The five lever arms and their bounds match Table I of [15] exactly (a strength: transparent and checkable). The gaps: (a) the lever-arm scale rests on [15]'s TLF-temperature model, whose assumptions [15] itself qualifies, and the paper does not mention it; (b) the sensor shift has no stated value or tolerance in the localization, and [15] gives only "approximately 200 µV", with an apparent amplitude that varies with sensor slope, temperature and sampling; (c) αP has no source or uncertainty; (d) [15]'s own rate fit used S = 1.2 and T1 = −0.8 µeV/mV, outside the Table I bounds the paper uses, and the paper's dipole discrimination rests on S and SS2 (Fig. 8).

**Claims affected.** B-04, B-05, C-01, C-02, D-04, D-07.

**What would close it.** The localization repeated with the lever arms rescaled for Teff, with the sensor tolerance stated and varied by ±30%, and with S and T1 at both sets of values.

## Topic 3: Search design and discretisation

**What the paper does.** A 1 nm xyz grid over x = −200 to −10 nm, y = 160 to 300 nm, z = 0 to 79 nm (excluding the well and the layer interfaces); three axis-aligned orientations; displacements of 1 to 10 Å in 1 Å steps; observables interpolated with higher-order splines (pp.2 to 3, App. C).

**What standard practice requires.** A grid fine compared with the result's size, a justified domain and dipole range, orientations that include the physical possibilities, and a test of the interpolation against direct solutions (P-8, P-10, P-21).

**Assessment.** Gap. The reported 1 nm width in x is two grid points, and the dipole result 3 and 4 eÅ is the set of integer steps that passed. Tilted dipoles were not tested; signs and state labels are not described. The exact interface planes are skipped (points 1 nm either side are searched), though the stated aim includes interface hosts; how an interface host would be told from a nearby bulk position at 1 nm resolution is not shown. The interpolation error is not quantified. The domain choices (box, 1 to 10 Å) are consistent with [16] and [18] in part but unjustified.

**Claims affected.** B-06, D-04, D-05, D-06, D-07, G-01.

**What would close it.** A finer grid and finer dipole steps, a polar-angle orientation scan, a synthetic TLF placed on an interface, and a held-out interpolation test.

## Topic 4: The consistency criterion and its statistics

**What the paper does.** A configuration passes if, for each of six observables, an interval of the simulated value, set by the "estimated numerical uncertainty", overlaps the 95% experimental interval (p.3); the survivors define the region. Results (p.4) describe this as "within 95 % confidence".

**What standard practice requires.** A statement of the joint confidence of the region, and a likelihood or posterior in place of a pass/fail overlap [14] (C-004, P-20, P-22).

**Assessment.** Gap. Each dataset is tested at 95%, but the intersection carries no stated level (if the six tests were independent and the model exact, the truth would fail at least one about 26% of the time; they are correlated, so this is an order of magnitude). Pass/fail overlap does not weight how well each candidate fits. On the other hand the procedure is simple, fully described, and Fig. 8 shows each dataset's contribution, which is a strength for transparency.

**Claims affected.** C-03, D-04.

**What would close it.** A likelihood-based or Monte Carlo treatment that propagates the experimental and numerical errors into a probability region at a stated level.

## Topic 5: Uncertainty budget (Appendix B)

**What the paper does.** Varies ε_r (8 versus 10) and electron number (16, 18, 20) along one linecut through the sensing dot, takes the maximum relative deviation along the linecut as the uncertainty and propagates it to the observables; adds a mesh-refinement error (3% and 0.1%) (p.7, Fig. 6).

**What standard practice requires.** Each source of uncertainty evaluated over the region used and combined by a stated rule (JCGM 100:2008, not opened: unverified judgement; P-4, P-26).

**Assessment.** Gap. The method for combining components is not stated; one linecut is generalised to a volume; geometry, other materials, the Teff scale and the monopole approximation are absent; the Fig. 6 caption does not give the dipole or orientation. In its favour, the sources it does list are reasonable and the sensitivity to ε_r and electron number is shown, not just asserted. The GUM references [35, 36] are listed but never cited in the text.

**Claims affected.** D-04, D-05, D-07.

**What would close it.** The combination rule, the budget over the whole region and the missing sources.

## Topic 6: Synthetic validation

**What the paper does.** Five synthetic fluctuators, one at two error levels, four at the tighter level; the inversion run on observables from the same simulator (pp.3 to 4, App. D).

**What standard practice requires.** Many realisations, experimental error levels, a mismatched-model test and reported coverage; an independent check as in [14] (C-004, P-6, P-19, P-23).

**Assessment.** Gap with a strength. The tests show, usefully, how strongly region size depends on orientation and error level (Fig. 3(b) versus 3(c), Fig. 7), and they honestly show large volumes for horizontal dipoles. They cannot show robustness to model error, and the count and the failures are not reported.

**Claims affected.** E-01, E-04, D-01.

**What would close it.** As above.

## Topic 7: The charge-trap alternative (Appendix A)

**What the paper does.** Three trap depths, a shift of at least 2.4 mV, against 200 µV measured (Fig. 5).

**What standard practice requires.** The alternative's predicted signal checked against an analytic limit and a cited simulation [16] (C-005).

**Assessment.** Gap. The shifts near the gate look about an order of magnitude too large against an image-charge estimate, the paper's own TLF numbers and [16] (see F-01). [15] argues independently that the TLF is not a simple trap (temperature dependence of switching), so the conclusion may stand on that.

**Claims affected.** F-01, D-05.

**What would close it.** The analytic comparison and a finer depth scan.

## Topic 8: Plausibility and cross-checks (what holds up)

**What the paper does.** Nothing explicit.

**What standard practice requires.** Order-of-magnitude checks between observables.

**Assessment.** Sound as a check of scale only. A vertical 3.5 eÅ dipole about 63 nm above the dot gives a sensor shift of about 13 µeV unscreened (1.44 eV·nm × 0.35 nm / (10 × 63² nm²)), against 10.6 µeV measured. The agreement is partly luck: Fig. 6(a) shows the paper's own simulated shift rising only about 1.7 times between shallow depth and 60 nm, where an unscreened 1/r² estimate would rise about 30 times, so screening matters and the unscreened number is not a test of the simulation. A λP of 5.6 µeV/mV for a 0.35 e·nm dipole needs a field of about 16 µV/nm per mV applied, about 13% of the parallel-plate value for 1 mV over 8 nm: plausible for a small gate pad. The 12-fold trap ratio is arithmetically correct. The layer stack agrees with [15]. Figure labels, units and values agree between the abstract, text and captions for the region and the dipole. Cross-references in Appendix D and the Fig. 7 caption to "Fig. 6(a)" and "Fig. 6(b)" are wrong or point to a missing table.

**Claims affected.** D-07, B-04, F-01.

**What would close it.** Not needed beyond fixing the cross-references.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** No data or code statement. The data are in [15].

**What standard practice requires.** A statement of where data and code are, or why not (P-1, P-2).

**Assessment.** Gap. The experimental inputs are available through [15], but the simulation code, the grid of surviving configurations, the geometry files and the numerical settings are not. The method's most novel part is the simulation ("Improvements in simulation methods ... enabled the spatial triangulation scheme").

**Claims affected.** all simulation claims (reproducibility only).

**What would close it.** Releasing the code and the surviving-configuration sets.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Code or analysis detail | departs | Topics 1, 9; B-01, B-06 |
| P-3 | Uncertainty on each quantity | departs | Topic 2; C-02, D-04, B-05 |
| P-4 | Uncertainty carried through | departs | Topics 2, 5; C-01, D-04 |
| P-5 | Calibration described | not enough detail to tell | Topic 2; B-05, C-01 |
| P-6 | Control or null comparison | departs | Topic 6; E-01 |
| P-7 | Alternatives tested | departs | Topic 7; D-05, D-06, F-01 |
| P-8 | Processing steps described | departs | Topic 3; B-06, C-01 |
| P-9 | Unprocessed data available | departs | Topic 2 (inputs only in [15]) |
| P-10 | Robustness to processing choices | departs | Topic 3; D-04 |
| P-11 | Evidence for tier-3 claims | departs | D-04 |
| P-12 | Independent lines of evidence | departs | D-01, D-04 (two observables of one signal, one model) |
| P-13 | Conclusions match results | departs | D-04, E-04, G-01 |
| P-14 | Values beyond established limits | departs | B-07, D-07 |
| P-15 | Same value everywhere | complies | Topic 8 |
| P-16 | Numbers recomputable | departs | E-05, F-01 (trap shift, detectability); other arithmetic checks out (Topic 8) |
| P-17 | Figures show what text says | departs | E-04, Topic 8 (cross-references; Fig. 3 truth not marked; Fig. 6 caption incomplete) |
| P-18 | Separate measurements, separate data | complies | Figs. 3(b), 3(c), 7 show distinct recovered volumes; no repeated panels |
| P-19 | Sample size and unit of replication | departs | E-01, D-04 (one TLF; five synthetic, total not stated) |
| P-20 | Effect sizes, not thresholds | departs | Topic 4; C-03 |
| P-21 | Analysis choices disclosed | departs | Topic 3; E-05 (search box, grid, 20 µV threshold) |
| P-22 | Probabilistic region with joint level | departs | Topic 4; D-04 |
| P-23 | Independent validation | departs | Topic 6; E-01, G-01 |
| P-24 | Lever-arm scale carries the Teff model | departs | Topic 2; C-01 |
| P-25 | Dipole compared with measured alumina dipoles | departs | B-07, D-07 |
| P-26 | Errors propagated over the whole volume | departs | Topics 1, 5; B-06 |
| P-27 | Signs and state labels tied together | not enough detail to tell | D-06 |

## Effect on verdicts

No verdict changed.

| Topic | Claims affected | Verdict before | Verdict after | Changed in Phase 3 file |
|---|---|---|---|---|
