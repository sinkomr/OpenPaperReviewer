# Methods review

## Topic 1: Film identity and registry

**What the paper does.** Growth times, anneals and Nb doping are specified on p.15. The simultaneous images on p.12 constrain the Se reference and the observed periodicity agrees with individual atomic sites.

**What standard practice requires.** Separate a characteristic surface motif from chemical registry. [C-041, C-045] illustrate sublattice and defect distinctions. [C-027] independently characterizes a single layer.

**Assessment.** Gap. The Fe–Se directions can be assigned from repeated rows. The centroid error and areal coverage of a single layer are missing. No identifiable film-by-film pairing of gap and pair maps is given. The abstract names FeSe alone as the target and the Methods leave the distinct NbSe2 preparation implicit.

**Claims affected.** A-06, A-07, C-02, C-06

**What would close it.** Publish the unmarked fields and fitted lattice transforms, step or defect anchors, and a film-to-map key. Give growth, surface exposure and layer information for the reference.

## Topic 2: Junction calibration and spectroscopy

**What the paper does.** The Nb conditioning protocol includes an independent superconducting check. The apparatus reaches a nominal 30 mK. The 973 Hz lock-in measures the derivative after opening feedback. Fig.1 shows a resistance series at one point.

**What standard practice requires.** A sum-gap junction needs a sample-gap estimate to yield the tip gap. [C-019] reports effective resolution and [C-021] gives excitation amplitude and separate near-zero acquisition. A lock-in averages over an excitation window comparable to its modulation.

**Assessment.** Gap. The reported base temperature sets a plausible thermal lower scale, 3.5 kBT≈9 µeV. Actual broadening depends on voltage noise and unspecified modulation. A 0.1 mV excursion would already span an appreciable fraction of a dip offset. There is no measured floor for the near-zero line. The two film gaps lie well outside all displayed low-bias sweeps. The film-specific full-gap claim requires the missing wider spectra. [C-030] resolves anisotropic gaps in another specimen.

**Claims affected.** A-08, A-09, A-10, B-02, C-04

**What would close it.** Show calibration spectra bracketing each map, AC amplitude and convention, transfer gain, electron temperature, voltage-zero distribution and site-resolved normal-tip subgap bounds.

## Topic 3: Junction diagnostics and units

**What the paper does.** Fig.1c,d vary approach, show both polarities, and plot two peak series with fits against squared conductance. Fig.2 specifies the junction conditions.

**What standard practice requires.** [C-013] Eq.2 separates amplitude and width. [C-044] Eq.29 treats steps in the low-transparency limit. [C-042] only partly addresses the unequal-gap case. Test the trends against these limited predictions.

**Assessment.** Sound. The consistency test is appropriately limited. Both power trends and the signed line shape support a pair channel. At 7.33 µS the setpoint resistance is 136 kΩ. A peak height ~1 µS and width scale ~0.2 mV imply ~0.1 nA from I(Vp)=g0 Vp/2. This is small compared with 1.4 mV/136 kΩ≈10 nA. A 1.4 mV feature cannot be equated with an ordinary sum edge of order 11–16 mV. Energy eV in meV equals voltage in mV for one electron. Both processes scale quadratically so the power cannot label them. The I–V check cannot be seen.

**Claims affected.** B-01, B-03, B-04, B-05, B-06, B-07, B-08

**What would close it.** For a channel decomposition give raw I–V and derivative, show how background enters and fit broadened Josephson and finite-bias contributions together.

## Topic 4: Spatial transmission and control

**What the paper does.** Fig.2 measures four channels together after current feedback. Negative flanks weaken where the central peak falls. NbSe2 shows atomic topography with finite g0 along two paths. This checks for a compulsory imaging artefact.

**What standard practice requires.** [C-019] compares parking conditions within a material. [C-021] varies distance and estimates junction resistance outside the gaps. [C-015] projects through the actual surface. At fixed parking voltage, current fixes an energy integral, allowing energy-dependent and orbital-selective transfer to vary.

**Assessment.** Gap. −30 mV and 80 nA give ~375 kΩ. The NbSe2 settings give 500 kΩ. Dividing by an integrated current alone does not correct the ratio of near-gap to high-bias weights. As a scale test, if a common effective conductance G controls both channels, a drop from 70 to 5 nS needs Gmin/Gmax≈0.27. Squaring this same factor takes a 130 nS side peak to ~9 nS. Using the ~60 nS central maximum within Fig.2e gives 130×5/60≈11 nS. One Se site is near that level and two other weak-centre positions retain ~35–40 nS. This challenges a universal scalar for all positions. The finite-bias proxy itself can depend on the anomalous propagator. Its contrast alone proves neither mechanism. NbSe2 changes orbital structure and setpoint along with gap symmetry.

**Claims affected.** C-01, C-08, C-09, C-10, C-11, C-12, E-01, E-02

**What would close it.** Acquire a fixed-height series over a flat field, both bias polarities and several setpoints. Fit individual spectra at heights referenced to the same topography. Estimate the effective transfer from an independent ordinary conductance channel. Withhold g0 until both gA and high-energy contrast have been predicted.

## Topic 5: Registration, filtering and replication

**What the paper does.** Fig.2e gives six locations, f two chosen lines. Fig.3a is a rotated detail with the same colour limits as Fig.2b. I count it as an illustration of the same observation. No separate replication claim is attached to that panel. The three maps in Fig.2b–d share local features but differ visibly in relative intensity, background and fine structure as expected for concurrent channels. NbSe2 cuts and maps are distinct. Multiple traces in Fig.1c can be distinguished.

**What standard practice requires.** [C-019] reports impurity and tip replication. For the claimed line symmetry one needs per-field positions, a baseline independent of the selected minima and independent tip counts. Processing that aligns a lattice then folds cells can hide displaced or inequivalent minima.

**Assessment.** Gap. No symmetry averaging is established by the supplied text. Its use, any filtering, pixel interpolation and rules for choosing the illustrated field remain unknown. The colour floor reaches −2.2 nS. Fig.2f comes within a few nS of zero. The plotted span establishes deep suppression but carries no residual confidence limit. The negative colour range may include noise. There are no error bars, fit degrees of freedom, stopping rules or independent tip and film counts. The smooth fits and profiles alone cannot establish a noise inconsistency. Bias modulation, alignment and interpolation can jointly shift a trough. Tip-dependent asymmetry is acknowledged. Multiple cells test within-field periodicity, with common apex and drift.

**Claims affected.** B-05, C-02, C-03, C-04, C-05, C-06, C-07

**What would close it.** Provide unaveraged traces and forward and reverse acquisition order. Estimate offsets from repeat differences. Fit both line families without forcing fourfold equivalence. Bootstrap by film then tip, reporting residual-to-crest bounds and angular error separately. A second phase measurement is needed only for the stronger inference.

## Topic 6: Symmetry and identifiability

**What the paper does.** The one-Fe form factor is mirror odd. The equal-weight cartoon in Fig.4 and coherent projection on p.16 give a sharp prediction with a symmetric apex. No experimentally calibrated weights are given.

**What standard practice requires.** [C-015] retains signed current before taking an observable. [C-040] compares spin splitting and pairing. For identifiability one needs either a signed reference or independently constrained alternatives with resolvably different predictions.

**Assessment.** Gap. With even tunnelling and a singlet tip the first harmonic must vanish where a mirror fixes r and reverses the projected gap. For a trivial gap the same proof gives J=J. It supplies no lower bound on J. As a mathematical control let x and y count Fe spacings from an Fe site and u=cos(2πx)−cos(2πy). The signed amplitude u and a nonnegative amplitude u²/2 both peak in magnitude at (½,0) and (0,½), vanish at integer and half-integer diagonal sites and have dark lines x=±y modulo 1. Their squared profiles rise with powers two and four transverse to a generic line. This second function is a symmetry-allowed test profile, with no microscopic fit implied. A fourfold pattern in a scalar image does not preserve the sign under a quarter turn. The square also masks differences between a small imaginary admixture and a positive floor. The exact cancellation pertains to the first harmonic. Under mirror exchange a second harmonic is even.

**Claims affected.** D-01, D-09, D-10, D-11, D-12, E-01, E-02, E-03, E-04, E-05

**What would close it.** Estimate transverse powers after applying the same instrumental kernel. Interfere the local junction with a common phase reference to check for odd mirror parity and bound higher harmonics. Benchmark possible alternative gaps under the same apex constraints.

## Topic 7: Forward prediction in measured units

**What the paper does.** pp.15–16 give dispersion, gap, anomalous projection and tip contraction. The last Methods paragraph gives the measured scaling. Fig.3 shows normalized absolute current. The missing tables describe model inputs.

**What standard practice requires.** [C-015] separates lattice and continuum amplitudes. [C-013] gives the fluctuating response. [C-040, C-050] retain multiple components near folded M. [C-051, C-052, C-053] constrain reference bands.

**Assessment.** Gap. A proper comparison predicts gpred(r)=b(r)+K(r)×abs(IJ(r,z(r)))² for background b and environment factor K in the stated limit. For constant K and zero b, a cut resembling abs(cos(2πx/a)) in Fig.3d becomes cos²(2πx/a). The half-height width in x changes from a/3 to a/4. A signed linear crossing becomes a quadratic touch. Conversely the position of its ideal zero survives squaring. The explicit quadratic rule is internally consistent across Figs.1 and Methods. The p.6 comparison uses different ordinates. Separate normalization removes the absolute scale test. The FeSe single band can illustrate ideal symmetry. The two orbitals implicit in a folded description, spin mixing, broken interface symmetry and surface filtering can change the practical inference.

**Claims affected.** D-02, D-03, D-04, D-05, D-06, D-07, D-08, D-13, E-03

**What would close it.** Specify real-space weights and height law, tip bandwidth, dispersions, temperature, numerical cutoffs and convergence. Compute the feedback surface and broaden spectra prior to extracting peaks. Fit one geometry across all states and report residual and held-out contrast. Check stability to measured splitting and realistic folded bands.

## Topic 8: Reanalysis and access

**What the paper does.** p.17 offers data on request. pp.3–7 and 16 point to five supplementary figures and four sections with two tables. The v1 archive supplied no separate file.

**What standard practice requires.** For a reproducible numerical test the fit targets, inputs and processing chain must be available. The detailed band tables in [C-053] illustrate a checkable input.

**Assessment.** Gap. The paper gives spectral examples and equations. The spectra beyond the small scan, I–V, repeat maps, competing FeSe projections, parameters, raw grids and code were unavailable. Request-based access was not tested in this automated run. The calculation and a second junction complement the experiment. They are not independent measurements of phase on the film.

**Claims affected.** A-08, A-09, A-10, B-03, C-06, D-07, D-13, E-03

**What would close it.** Provide the versioned SI, raw co-registered bias grids, height and calibration records, and an executable workflow or equivalent full parameter files and pseudocode.

## Checklist close-out

|Item|What it checks|Answer|Where addressed|
|---|---|---|---|
|P-1|Availability of primary data|departs|Topic 8|
|P-2|Reproduction of numerical methods|departs|Topic 7–8|
|P-3|Uncertainty on residual response|departs|Topic 5|
|P-4|Errors in derived quantities|departs|Topic 3,5|
|P-5|Calibration of tips and voltage|not enough detail to tell|Topic 2|
|P-6|Negative control on reference|complies|Topic 4|
|P-7|Protection against field selection|not enough detail to tell|Topic 5|
|P-8|Discrimination of transmission effects|departs|Topic 4,6|
|P-9|Image processing and normalization|not enough detail to tell|Topic 5,7|
|P-10|Access to unprocessed spectra|departs|Topic 8|
|P-11|Sensitivity to processing choices|not enough detail to tell|Topic 5|
|P-12|Ruling out alternative mechanisms|departs|Topic 6|
|P-13|Independent experimental phase evidence|departs|Topic 8|
|P-14|Scope of final claims|departs|Topic 6,7|
|P-15|Plausibility of current scale|complies|Topic 3, B-08|
|P-16|Sample and setpoint consistency|complies|Topic 1,3, C-01|
|P-17|Recalculation of measured scales|complies|Topic 3,4|
|P-18|Plot labels versus text|departs|Topic 3,7, B-02|
|P-19|Distinction between different acquisitions|complies|Topic 5|
|P-20|Independent units of replication|departs|Topic 5|
|P-21|Contrast intervals and errors|departs|Topic 5|
|P-22|Selection and stopping rules|not enough detail to tell|Topic 5|
|P-23|Noise and observed scatter|not enough detail to tell|Topic 5|
|P-24|Common scale for spectra|not enough detail to tell|Topic 3, B-06|
|P-25|Channel specificity of scaling|departs|Topic 3|
|P-26|Height and normalization dependence|not enough detail to tell|Topic 4|
|P-27|Apex symmetry versus sample|not enough detail to tell|Topic 4,6|
|P-28|Conversion to measured quantity|departs|Topic 7|
|P-29|Robustness to spin mixing|departs|Topic 7|
|P-30|Common weights for alternatives|not enough detail to tell|Topic 7, D-13|

P-16 covers the listed materials and numerical settings wherever repeated. It does not establish that the same individual tip remained stable. P-18 flags scale and observable ambiguities. P-25 concerns discrimination, while B-06 and B-07 assess consistency.

## Effect on verdicts

No verdict changed.
