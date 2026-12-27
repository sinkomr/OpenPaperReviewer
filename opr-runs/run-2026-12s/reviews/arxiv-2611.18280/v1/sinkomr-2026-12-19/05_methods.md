# Phase 5: Methods deep-dive

## Topic 1: Growth by digital alloying through stencil masks

**What the paper does.** Sequential Bi, Cr, Sb deposition from one azimuth at 100–110 °C, Te during an anneal at 175 °C, repeated in cycles of 1–1.25 QL, on Si(111) with SiO2/Si3N4 stencil masks and a 5 nm in-situ Al2O3 cap (Secs. II A–B, Figs. 1, 2).

**What standard practice requires.** A growth paper reports fluxes or rates, thicknesses, and a crystal-quality measure (XRD rocking curve, RHEED), and benchmarks the film against an established recipe; the same group's co-evaporation paper [15] does this (C-001).

**Assessment.** Gap. Devices were made and show 1/W scaling down to 100 nm, a real demonstration (A-01). The growth is not characterised: no flux values, no per-sample thickness, no XRD or RHEED, and the optimisation statements (A-04) are asserted. The device transport is much weaker than the same group's co-evaporated films at similar nominal Cr (A-03, C-001), and the paper does not compare.

**Claims affected.** A-01 (Supported), A-03, A-04 (Unsupported, Minor).

**What would close it.** Growth parameters per sample, XRD or RHEED of the Hall-bar material, and a co-evaporated reference grown with the same cells.

## Topic 2: Sample sets, compositions and which device is which

**What the paper does.** Set A: four 3 µm bars, x = 0.019–0.06. Set B: x = 0.051, W = 3 µm to 100 nm. RBS gives x; the Bi:Sb ratio is "roughly 1:1" (Sec. II B, p. 4).

**What standard practice requires.** One list of samples and one value per quantity (P-16), compositions with uncertainties and the region measured.

**Assessment.** Gap. The Fig. 5 device (x = 0.032, W = 1 µm) is called "from set B", which is defined as x = 0.051; the 500 nm device has no temperature series although the text says all bars were measured vs T; the TEM sample (x = 0.03) is none of the measured compositions. The RBS data are in a deposit that has no printed identifier. The Rxx(0) of equal-geometry bars varies non-monotonically with x (≈ 20.2, 30.6, 19.7, 32.5 kΩ at B = 0, 1.5 K), a measure of sample-to-sample variation that the paper does not discuss.

**Claims affected.** A-05 (Cannot Evaluate), B-05, E-04, E-05, F-05.

**What would close it.** A table of all devices (growth run, x with uncertainty, Bi:Sb, thickness, W, L, measurements made).

## Topic 3: TEM and EDX

**What the paper does.** TEM and EDX on lamellae from a 1 µm and a 5 µm bar, "comparable samples" at x = 0.03; Cr-Kα overlay (Fig. 3b); thicknesses from cross-sectional TEM (Sec. II C).

**What standard practice requires.** Quantified EDX with a stated detection limit, matched lamella thickness and acquisition, and coverage of the cases that matter (P-28, Williams and Carter, C-011, not opened).

**Assessment.** Gap. The comparison is by eye on ≈ 50-count peaks (single-channel Poisson ≈ ±14 %; peak area ≈ ±3–4 %), raw counts without normalisation, at two widths ≥ 1 µm; the narrowest devices, where mask shadowing matters, were not analysed (B-02, B-03). The lattice image supports the layered structure of the lamella (B-01).

**Claims affected.** B-01 (Supported), B-02, B-03 (Partially Supported, Minor after the Phase 7 defence pass), B-04, B-05.

**What would close it.** Quantified Cr/(Bi+Sb) from the 500, 300 and 100 nm bars in the measured composition.

## Topic 4: Magnetotransport measurement and the extraction of Bc, Rxx(0), n2d

**What the paper does.** VTI cryostat, 1.5 K to 14 K and beyond, ±10 T; Bc from Rxy = 0 averaged over sweep directions and signs; n2d from the high-field slope (≥ 3 T for set B); Rxx(0) from the curves (Secs. III A–D, Supp.).

**What standard practice requires.** Probe spacing, current, frequency, sweep rate; symmetrisation of Rxx and antisymmetrisation of Rxy; fit windows and uncertainties for n2d, especially when the slope is small against the AHE (P-5, P-9, P-11, P-27; [15] gives a fit procedure, C-001).

**Assessment.** Gap. None of the instrument settings or geometry (L/W) is stated, so Rxx cannot be given as a sheet resistance and the 1/W test cannot be confirmed to be at fixed L. n2d has no uncertainty or window; the slope is 1.3–11 Ω/T (≈ 12–100 Ω change across the fit window) against an AHE of 60–245 Ω, so a few percent of AHE variation shifts n2d by tens of percent (E-04, F-05). Raw curves are shown for every device in Figs. S2, S3, which helps. The 100 nm Rxx(0) differs by ≈ 10 % between Fig. 7b and Fig. S3d.

**Claims affected.** C-03, E-04, F-04, F-05, G-01.

**What would close it.** A methods table (L, W, t, I, f, sweep rate), a stated symmetrisation and fit windows with uncertainties, and the same Rxx(0) in Fig. 7b and S3d.

## Topic 5: From transport to the Fermi-level position and to puddles

**What the paper does.** Reads dRxx/dT < 0 (Fig. 4d), a monotonic gate response (Fig. 5d), a small Rxy and Rxy "modulations" as evidence for EF in the gap and for puddles (Secs. III A–C).

**What standard practice requires.** A gate sweep through neutrality (Hall sign change, Rxx peak), analysis of Rxx(T) against ln T and activated forms, and magnetoconductance fits for weak localisation (P-24, P-25; Chang 2013, Lee and Ramakrishnan, C-008, C-009, not opened and unverified).

**Assessment.** Gap. The fit of Fig. 4d to ln T (R² = 0.9994) against an activation energy of ≈ 0.2 K is the quantitative check that the paper lacks; the quantity that bears most directly on EF, the Hall n2d, points to a bulk-band density unless discounted, and is discounted only by a hypothesis (E-05). The paper is candid about the limitation of its Hall analysis (p. 6), which is good practice; its conclusions then go on to use the same quantity (F-05).

**Claims affected.** C-02, C-07, G-01, G-02, G-04, D-01.

**What would close it.** Gate sweeps through neutrality, Rxx(T, B) fits to weak-localisation theory, and a film with the Fermi level independently located.

## Topic 6: Magnetic order from transport alone

**What the paper does.** Uses the Rxy hysteresis, Bc and its vanishing temperature as the magnetic signature, with a clear caveat that coercivity is not order (p. 5).

**What standard practice requires.** Tc by magnetisation (SQUID, Arrott plots) or AHE extrapolation (P-26; Arrott 1957, C-010, not opened and unverified).

**Assessment.** Sound for what it claims (C-05, E-06): the caveat is stated, and the claims are worded for "transport signatures". Gap for any statement about order or mechanism: "paramagnetic" (C-06) and the Van Vleck hint (D-03) go beyond it.

**Claims affected.** C-04, C-05, C-06, D-03, E-06.

**What would close it.** SQUID or magneto-optic magnetisation vs T and the AHE amplitude vs T.

## Topic 7: Statistics, replication and uncertainties

**What the paper does.** One device per composition and per width; Bc error bars from the two sweep directions (Figs. 5e, 6, 7a); no error bars on Rxx, n2d or Bc(T) in Fig. 4e.

**What standard practice requires.** Replicates or a stated device-to-device scatter before reading trends of order 10 % (P-3, P-20, P-21, P-23).

**Assessment.** Gap, largely bounded by the paper's own wording. The strong trends (Bc over a factor 13 with x, R·W constant within ±20 %) are far beyond the scatter. The weaker ones (Bc vs W within 15 %, n2d vs W within a factor of 5) are in the range where replicates would decide. F-03 is worded as "no significant width dependence of the coercive field is found", which matches the evidence.

**Claims affected.** E-01, E-04, F-01, F-03, F-05.

**What would close it.** Two devices per condition from separate runs.

## Topic 8: Availability of data and supplementary material

**What the paper does.** "openly available [27]" (JülichDATA 2026); the Supplement contains raw curves of all measured set A and B devices (Figs. S2, S3) and SEM (Fig. S1).

**What standard practice requires.** An identifier or URL and a description of the files (P-1, P-2; Wilkinson et al.; Munafò et al.).

**Assessment.** Partly sound: raw curves in the Supplement are a useful strength. Gap: [27] has no printed DOI or URL, so this review could not check the deposit; no analysis code or fit description.

**Claims affected.** A-05.

**What would close it.** The DOI of the deposit and the extraction script for Bc and n2d.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data location stated | not enough detail to tell | Topic 8; A-05 |
| P-2 | Analysis repeatable | departs | Topic 4; E-04 |
| P-3 | Uncertainty on headline quantities | departs | Topic 7; E-04, F-05 |
| P-4 | Uncertainty carried through | departs | Topic 4; F-05 |
| P-5 | Instrument settings and calibration | departs | Topic 4 |
| P-6 | Control or reference comparison | departs | Topic 1; A-01, A-03, G-06 |
| P-8 | Alternatives tested by measurement | departs | Topic 5; E-05, G-01, G-02 |
| P-9 | Processing steps described | departs | Topic 4; C-03 |
| P-10 | Raw data shown or available | complies | Topic 8; Figs. S2, S3 |
| P-11 | Robustness to processing choices | departs | Topic 4; C-03, E-04 |
| P-12 | Evidence scaled to claim size | departs | Topic 5; G-01, G-02 |
| P-13 | Independent lines of evidence | departs | Topic 5; G-01, D-03 |
| P-14 | Conclusions match results | departs | B-03, G-01, A-02 |
| P-15 | Values beyond limits or benchmarks | departs | A-03, G-01, G-03 |
| P-16 | Same samples and values everywhere | departs | Topic 2; B-05, F-05 |
| P-17 | Numbers recomputable | complies | E-01, F-04 |
| P-18 | Figures show what the text says | complies | all figure-based claims; 3 minor label issues (Cosmetic) |
| P-19 | Separate panels show different data | complies | Figs. 4–7, S2, S3 compared; no duplication seen |
| P-20 | Number of independent samples | departs | Topic 7 |
| P-21 | Effect sizes and uncertainties | departs | E-01, F-03 |
| P-22 | Analysis choices disclosed | not enough detail to tell | Topics 2, 4 |
| P-23 | Scatter fits the measurement | departs | F-01, F-05 |
| P-24 | EF position by a discriminating measurement | departs | G-01, G-02, E-05 |
| P-25 | R(T) separated from WL and interaction | departs | C-02, G-01 |
| P-26 | Tc from magnetisation, not coercivity | departs | C-04, C-06, D-03 |
| P-27 | Hall slope with window and uncertainty | departs | E-04, F-05 |
| P-28 | Quantitative EDX across widths | departs | B-02, B-03 |
| P-29 | Crystal quality by diffraction | departs | A-03, A-04 |

## Effect on verdicts

No verdict changed.
