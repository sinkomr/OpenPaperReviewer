# Phase 5: Methods deep-dive

Values "read from a figure" are this review's readings of the plotted points or curves in arXiv v1. They are calculations from the paper's own graphics, not the authors' fit results.

## Topic 1: Are the two-component fits determined by the data?

**What the paper does.** Ho spectra are fitted with A1 exp(-λ1 t) + A2 exp(-λ2 t) + Abg (Eq. 2) with all four of A1, A2, λ1, λ2 apparently free at each temperature and field (Figs. 3, 6, 7, 8). Conclusions are drawn from the ratio A1/A2 (Fig. 4) and from λ2 (Table I).

**What standard practice requires.** Show parameter correlation or profile likelihoods, constrain what is physically fixed (total asymmetry, site fractions), and fit related datasets jointly. No source was opened that prescribes this for this case; it is this review's judgement.

**Assessment.** Gap. The same temperatures were measured in zero field and in 25 G, which is a small perturbation on the fitted rates. Model curves built from the plotted parameters (t = 0.16 to 8 µs):

| T (K) | ZF: A1 (%), λ1 (µs⁻¹), A2 (%), λ2 (µs⁻¹), Abg (%) | 25 G: same | Largest curve difference (% asymmetry) | A1/A2, ZF and 25 G |
|---|---|---|---|---|
| 30 | 5.4, 0.97, 15.3, 0.33, 0.907 | 2.7, 1.80, 17.8, 0.394, 1.5 | 0.26 | 0.35, 0.15 |
| 50 | 10.5, 0.57, 10.5, 0.225, 0.907 | 2.35, 1.68, 18.4, 0.331, 1.5 | 0.18 | 1.00, 0.13 |
| 60 | 13.6, 0.50, 8.0, 0.185, 0.907 | 3.0, 1.06, 18.1, 0.314, 1.5 | 0.15 | 1.70, 0.17 |

Differences of 0.15 to 0.26 % asymmetry are at the level of the point-to-point error, so very different parameter sets describe nearly the same spectrum. Reading uncertainty on the parameters is a few per cent, far smaller than the differences between the two columns. The plotted error bars in Fig. 3a (about ±1 to ±2 %) do not span the ZF to 25 G differences (up to 11 % in A1 at 60 K).

**Claims affected.** B-03, B-10, B-11, C-07, E-05, G-04, G-05.

**What would close it.** A global fit in field and temperature with one background and shared amplitudes, with the confidence region of (A1, A2, λ1, λ2) shown.

## Topic 2: Backgrounds, calibration and agreement between datasets

**What the paper does.** α from 20 G transverse-field runs (p. 3). Abg = 0.907 % (Ho ZF), 1.5 % (Ho field scans), about 2.4 % (Ho 2000 G temperature scan), 11 % (Gd).

**What standard practice requires.** State whether each background was fitted or fixed and from what calibration, and check that datasets that overlap agree.

**Assessment.** The α calibration is sound as described. Gap: the backgrounds differ without explanation, and overlapping datasets disagree. λ2 under 2000 G (Fig. 8c) against the field-scan Redfield curves at 2000 G (Fig. 7): 0.87 to 0.96 against 0.10 µs⁻¹ near 5 K (factor about 9); 0.98 against 0.19 at 10 K (about 5); 0.38 against 0.23 at 30 K (1.6). Those 2000 G rates also exceed the zero-field λ2 of Fig. 3b (0.43 at 5 K, 0.65 at 10 K). Speculation: the different fixed background (2.4 % against 1.5 %, on a sample signal of only 6 to 10 % at low T) together with the parameter correlation of Topic 1 could account for much of this. Assumption: the two sets used the same mounting. Refitting both with one background would test it.

**Claims affected.** A-02, E-03.

**What would close it.** One background, one fit procedure, and the field scan and temperature scan overlaid at 2000 G.

## Topic 3: Time resolution, lost asymmetry and line shapes

**What the paper does.** No precession is seen at ISIS; this is taken to indicate broad field distributions (pp. 3, 11). Gd is fitted with an exponential plus a Gaussian with σ = 0.11 to 0.26 µs⁻¹ (Eq. 3, Fig. 3d).

**What standard practice requires.** A pulsed source has an upper frequency limit set by the pulse width [C-009]; fields above it remove initial asymmetry whether they are sharp or broad. In a statically ordered powder one third of the sample polarisation remains as a slowly relaxing tail [C-009].

**Assessment.** Gap. Calculation: f = 135.5 MHz/T × B gives 10.5 to 22.7 MHz for the paper's calculated Ho fields (777 to 1678 G) and 44 and 69 MHz for Gd (3248 and 5095 G). None would be resolved, so missing oscillations do not constrain the width. Conversely σ = 0.133 µs⁻¹ equals 0.133 / 0.0851 = 1.6 G (range 1.25 to 3.1 G over all σ), three orders of magnitude below the calculated Gd fields: the Gaussian term cannot be the ordered field and is most simply the tail. The paper mentions the resolution limit on p. 3 and then drops it in the conclusion. HoMnO3 gives an example of a compound whose oscillations, seen with a continuous source, appear as exponential relaxation at a pulsed source [C-011].

**Claims affected.** B-07, C-03, C-08, F-04, G-03, G-08, G-09.

**What would close it.** Zero-field data at a continuous muon source (PSI, TRIUMF) on both compounds.

## Topic 4: Longitudinal-field decoupling against dynamics

**What the paper does.** Field scans to 3000 G on Ho only; recovery of asymmetry is read as static fields, residual relaxation as dynamics, and the fall of λ2 with field is fitted with Redfield theory.

**What standard practice requires.** Static and fluctuating fields respond differently to a longitudinal field, which is how they are separated [C-009].

**Assessment.** Partly sound: the qualitative conclusion that both static fields and fluctuations are present at low temperature is supported. Gap: no quantitative static analysis. For a static internal field B_i of random direction plus applied B_L, the time-averaged polarisation is the average over μ = cos θ (uniform on -1 to 1) of (B_L + B_i μ)² / (B_L² + 2 B_L B_i μ + B_i²). Calculation:

| B_L / B_i | 0.5 | 1 | 1.8 | 2 | 3 |
|---|---|---|---|---|---|
| time-averaged polarisation | 0.37 | 0.50 | 0.81 | 0.84 | 0.93 |

At 5 K and 3000 G the initial sample asymmetry is about 9.8 % of about 21 % (Fig. 6a against the 60 K value), a polarisation near 0.46. Under the stated assumptions (one static field magnitude, no signal lost before the first time bin from other causes, full asymmetry 21 %) this corresponds to B_i of roughly 3 to 4 kG. It is very sensitive to the last two assumptions: fast relaxation in the first 0.1 to 0.2 µs would lower the estimate. It is indicative only, and would be falsified by recovery curves measured at higher fields. No LF data are reported for Gd.

**Claims affected.** D-02, D-03, D-04, F-06, G-02, G-09.

**What would close it.** Decoupling of the total asymmetry against field, to fields several times the internal field, on both compounds.

## Topic 5: The Redfield analysis and Table I

**What the paper does.** λ2(H) is fitted with λ(H) = 2 γµ² Hloc² τc / (1 + (γµ H τc)²) (Eq. 4) and Table I lists Hloc, τc and ν at 5, 10, 30, 50 and 60 K.

**What standard practice requires.** Parameters must reproduce the plotted fit and carry uncertainties.

**Assessment.** Gap, and the most consequential one found. Units: γµ = 2π × 135.5 MHz/T = 0.085137 rad µs⁻¹ G⁻¹; γµ Hloc is in µs⁻¹, so λ(0) = 2 (γµ Hloc)² τc is (µs⁻¹)² × µs = µs⁻¹. Inverting, Hloc = sqrt(λ(0) / (2 τc)) / γµ and τc = 1 / (γµ H_half), where H_half is the field at which λ falls to half of λ(0).

The blue curves of Fig. 7 were digitised from the embedded image (88 points each) and fitted with λ0 / (1 + (γµ H τc)²). The fit residual (rms) is below 0.001 µs⁻¹, so the curves have exactly the form of Eq. 4 with no constant offset.

| T (K) | λ0 (µs⁻¹) | τc (µs), curve | Hloc (G), curve | τc (µs), Table I | Hloc (G), Table I | λ(0) implied by Table I (µs⁻¹) |
|---|---|---|---|---|---|---|
| 5 | 0.608 | 0.0129 | 57 | 0.0215 | 1488 | 690 |
| 10 | 0.835 | 0.0109 | 73 | 0.0125 | 1412 | 362 |
| 30 | 0.387 | 0.0048 | 75 | 0.0061 | 1102 | 107 |
| 50 | 0.313 | 0.0049 | 66 | 0.0055 | 842 | 57 |
| 60 | 0.276 | 0.0063 | 55 | 0.0053 | 781 | 47 |

Hand check at 5 K: sqrt(0.608 / (2 × 0.0129)) = 4.85 µs⁻¹; divided by 0.085137 gives 57 G. A second fit to the plotted points instead of the curves gives τc = 0.0142, 0.0087, 0.0050, 0.0051, 0.0066 µs and Hloc = 57, 82, 74, 66, 54 G. The ratio of tabulated to plotted Hloc runs from 13 to 26, so no single change of units or of γ explains it. The tabulated ν equals 1/τc, so the table is self-consistent but does not follow from the figure. Falsifier: fit output showing that Fig. 7 was drawn with different parameters, or that Table I belongs to a different dataset.

**Claims affected.** D-08, D-09, D-10, D-11, D-12, F-06, G-06.

**What would close it.** Publish the λ(H) values with errors, the fit code, and a corrected table.

## Topic 6: Muon sites and dipolar fields

**What the paper does.** Uses MEOWN [35] with neutron structures as input; reports two sites and one field per site and structure (p. 9, Fig. 9).

**What standard practice requires.** State lattice and magnetic structure, site energies, the treatment of symmetry-equivalent positions that see different fields, and validate the method on independent data.

**Assessment.** Gap. No energies, structure files or code are supplied; the code is stated to be under copyright agreement (ref. [35] entry). The method preprint's comparison for these two compounds, added in its version 2, is the present paper; version 1 does not treat them [C-002]. The Ho and Ru moments are the 8.1 K values, and the source tables about 18 % larger Ho values at 1.5 K [C-001]; the Gd input is an effective moment and an unstated structure. Calculation with assumed lattice constants a = 5.87 Å and c = 14.5 Å (the paper gives none): the two listed Ho positions are 1.0 Å apart, the nearest symmetry equivalents of the two sites about 0.37 Å apart, and site 1 lies about 0.73 Å from its own symmetry image; Gd site 1 lies 0.29 Å from its image. Speculation: at such separations the positions may belong to one delocalised muon state. This depends on the true barriers, which were not computed here.

**Claims affected.** F-01 to F-08, G-07.

**What would close it.** Site energies and structure files, a DFT+µ cross-check, and a simulated spectrum compared with data.

## Topic 7: Samples, data availability and reporting

**What the paper does.** Gives the synthesis route (p. 2). No diffraction pattern, phase fraction, susceptibility or sample mass; no data or code statement.

**What standard practice requires.** Show that the measured batch is the intended phase, particularly when the claim is inhomogeneity.

**Assessment.** Gap. A secondary magnetic phase is one ordinary source of a multi-component signal, and nothing in the paper excludes it. The earlier neutron study found no impurity above about 2 % in its own sample [C-001], which is not this sample. Figure citations in the text are repeatedly off by one (Fig. 6 for Fig. 7, Fig. 7 for Fig. 8).

**Claims affected.** B-02, G-04.

**What would close it.** Refined XRD and susceptibility of the measured powder, and deposited raw data and fit files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties on derived values | departs | D-08, D-09; Topics 5, 6 |
| P-3 | α, background, instruments described | departs | A-01 (α complies), A-02; Topic 2 |
| P-4 | Matched comparison without inhomogeneity | departs | G-02, G-09 |
| P-5 | Ordinary alternatives tested | departs | B-03, B-07, D-04 |
| P-6 | Fitting steps and fixed values stated | not enough detail to tell | Topic 2 |
| P-7 | Robustness to model and fixed values | departs | E-05; Topic 1 |
| P-8 | Independent evidence per headline claim | departs | G-07, G-09 |
| P-9 | Conclusions no stronger than results | departs | G-06 to G-12, G-15 |
| P-10 | Same quantities the same everywhere | departs | C-05, F-02, F-03, E-02 |
| P-11 | Derived numbers follow from data | departs | D-08; Topic 5 |
| P-12 | Figures show what text says | departs | D-01, E-02, F-08 |
| P-13 | Samples counted and characterised | departs | Topic 7 |
| P-14 | Scatter against error bars, data shown | not enough detail to tell (error bars are shown in Figs. 3, 6 to 8; only selected spectra are shown) | Topics 1, 2 |
| P-15 | Frequency limit and missing precession | departs | B-07; Topic 3 |
| P-16 | LF decoupling against dynamics | departs | D-02; Topic 4 |
| P-17 | Fit identifiability and consistency | departs | Topic 1 |
| P-18 | Redfield parameters reproduce λ(H) | departs | Topic 5 |
| P-19 | Calculation inputs and validation | departs | F-01; Topic 6 |

## Effect on verdicts

No verdict changed.
