# Phase 5: Methods deep-dive

Seven topics. The paper rests on one technique (31P NMR on one polycrystalline sample), so topics 1–4 are the four uses of that technique: spectra as an order parameter, 1/T1 as a probe of excitations, the shift as a proxy for magnetization, and the paramagnetic Knight-shift analysis. Topics 5–7 are cross-cutting.

## Topic 1: Spectra as evidence of static order

**What the paper does.** Spectra are frequency-swept spin-echo sums in a dilution refrigerator (to 9 T) and field-swept or frequency-swept at the Steady High Magnetic Field Facility (15.5–26 T), field calibrated by the 27Al resonance of an aluminium foil (Sec. II, p. 2). Order is read from line splitting at 8 and 15.5 T (Fig. 4) and from the change of the high-field double peak (Fig. 6). At 0.5 T, Fig. 2(a) shows the spectrum down to 0.06 K, but the FWHM in Fig. 2(c) is plotted only down to 2 K; no line shape is analysed below TN at 0.5–4 T. Spectra at 4 and 6 T in Fig. 6(a) are single lines at 1.6 K.

**What standard practice requires.** In NMR studies of field-induced phases in Co-based triangular antiferromagnets, each ordered phase is identified by its static line shape (splitting or broadening from internal fields), and the onset temperature of that signature is quoted [C-001]. A 1/T1 peak alone is a dynamic signature that does not distinguish long-range order from freezing or a crossover.

**Assessment.** Gap. Above 6 T the practice is sound at the two fields actually studied in temperature (8 and 15.5 T): the splitting appears below a well-defined temperature and is the paper's strongest evidence. Below 4 T there is no spectral evidence quantified: by our trace of Fig. 2(a), the 0.5 T FWHM grows by ≈ 20–40 % between 2 K and 0.06 K, which neither the paper nor its Fig. 2(c) shows. The field range of AFM2 ("6 to 18 T") is asserted from two fields, and no spectrum at 6 T shows splitting; the single 6 T line in Fig. 6(a) does not demonstrate absence, since the 8 T line is not resolved on that scale either.

**Claims affected.** C-01, C-04, C-05, C-07, D-01, D-02, D-03, D-05, D-12, F-01.

**What would close it.** FWHM (or second moment) versus T at 0.5, 1, 2 and 4 T down to 0.06 K; temperature series of spectra at 6, 10, 12 and 18 T; the splitting (in kHz, or internal field in mT) as a function of T at each field.

## Topic 2: 1/T1 measurement and gap fitting

**What the paper does.** 1/T1 from inversion recovery fitted by a stretched exponential, with β ≈ 1 stated for the paramagnetic phase only (p. 2). Low-field 1/T1 is described as linear in T below TN (Fig. 3); high-field 1/T1 is fitted by an activated law to give Δ ≈ 7.73 K at 11.5 T and Δ(H) in Fig. 7(b) inset. No fit window, no uncertainty on Δ, and no β below TN are given.

**What standard practice requires.** Activated fits are made well below TN, over at least a decade in 1/T1, with the window and the uncertainty stated, and checked against the lowest-temperature points [C-001]. A gapless law is tested over at least a decade in T and the exponent compared with predictions for one- and two-magnon processes (Beeman and Pincus [C-008], unverified judgement). The β of the stretched exponential below TN is reported, since a distribution of T1 shifts the fitted value.

**Assessment.** Gap. Our recomputation at 11.5 T gives Δ ≈ 7.9 ± 0.4 K from the 1–2.5 K points, so the quoted number is reproducible from the plot. But the fits begin just below TN ≈ 2.3–3 K, and the lowest-temperature data do not follow the activated law: at 8 T, 1/T1 falls by a factor ≈ 15 between 1.0 and 0.3 K, where exp(Δ/T) with Δ ≈ 7.5 K predicts ≈ 4 × 10^7. In log–log form the same data give α ≈ 2.2 at 8 T and 1.6 at 6 T, i.e. a power law no steeper than expected from two-magnon or three-magnon processes in a gapless ordered magnet. The contrast the paper draws between a gapless AFM1 and a gapped AFM2 therefore rests on a fitting choice. At low field, "linear in T" covers less than a decade (≈ 0.3–1.5 K) and the data stop at 0.3–0.4 K although the cryostat reaches 0.06 K.

**Claims affected.** C-03, C-04, C-05, D-07, D-08, D-09, D-10, E-09.

**What would close it.** Fit windows and uncertainties for every Δ; 1/T1 at 6–12 T down to 0.06 K; a joint fit with a gapped and a power-law model, reporting which the lowest-T points prefer; β(T) below TN; the 1/T1 recovery curves at the lowest temperatures.

## Topic 3: Line shift as a proxy for magnetization, and its derivative

**What the paper does.** Δf(H), the shift of the average resonance frequency, is normalised to its 26 T value and treated as M(H)/Ms; dM/dH is computed by differentiation of interpolated Δf (Fig. 8, Sec. VI). No T-independent shift is subtracted, the averaging (first moment or peak average) is not stated, and the temperature of the ≤ 12 T points is not given. Plateaus are then assigned at 1/3 and 2/3 of Δf(26 T).

**What standard practice requires.** Using a shift as M requires a hyperfine coupling shown to be constant (K–χ linearity) and subtraction of the orbital or chemical shift (Clogston and Jaccarino [C-009], unverified judgement); in Co2+ compounds a Van Vleck contribution to M must also be removed before quoting fractions of Ms [C-004]. A plateau is a field interval of reduced dM/dH, i.e. a minimum of the derivative, preferably confirmed by bulk magnetization [C-002, C-003].

**Assessment.** Gap. The orbital-shift omission is small: our estimate bounds its effect on the fractions at ≤ 0.03 in M/Ms. The derivative is the larger problem. The derivative is that of an interpolation through 15 points. Finite differences resolve only the broad slope maximum near 9–10 T and the steep step at 18–20 T; the 15.5 T dip is within the plotted bars. At 10 T, where a 1/3 plateau is placed, the derivative is at its maximum, which is the opposite of a plateau. The error bars on Δf appear to be linewidths, not uncertainties of the mean frequency, so the significance of the 15.5 T dip cannot be judged. No bulk M(H) is shown, although the authors' Fig. 8 relies on the same comparison with the plateau sequence of the sister compounds [C-002, C-004].

**Claims affected.** E-01, E-02, E-03, E-04, E-05, E-06, E-07, E-08.

**What would close it.** Pulsed-field magnetization of the powder to above 26 T; Δf with uncertainties of the first moment; the hyperfine coupling from a K–χ plot; denser field points at 8–20 T; dM/dH without interpolation.

## Topic 4: Paramagnetic analysis: Knight shift and Curie-Weiss fit

**What the paper does.** Kn(T) at 0.5 T is fitted by a Curie-Weiss law over 15–50 K to give θCW ≈ 52.3 K (Fig. 2b), and θCW/TN is quoted as ≈ 20 (p. 3).

**What standard practice requires.** For effective-spin-1/2 Co2+ the fit is made in a window where only the Kramers doublet is populated and well above |θ|, with a T-independent term, and θ is given with its sensitivity to the window [C-002].

**Assessment.** Gap. The window 15–50 K starts at the Kn maximum and ends below θCW, where Curie-Weiss behaviour is not expected; our two-point estimates from the plotted data give 32–48 K depending on the pair of temperatures chosen, so the uncertainty on θCW is at least ± 10 K. The ratio 52.3/1.8 = 29, not ≈ 20, so the quoted frustration factor is inconsistent with the paper's own numbers whichever θ is taken.

**Claims affected.** B-01, B-03, B-04.

**What would close it.** Bulk χ(T) to 300 K on the same sample, fitted at several windows with χ0; θCW quoted with a window-sensitivity range; the frustration factor recomputed.

## Topic 5: Processing of the 0.5 T linewidth (fit-model change)

**What the paper does.** The FWHM of Fig. 2(c) is taken from a double-Lorentzian fit above 5 K and a single Lorentzian below (p. 2), and the increase below ≈ 5 K is read as coinciding with the Kn maximum and Tx.

**What standard practice requires.** A feature that sits where the fit model changes must be shown to survive a single, consistent model, or the width defined model-free (second moment) [C-001].

**Assessment.** Gap. The step in FWHM is at the temperature where the model changes, so part of it may be an artefact: a single Lorentzian fitted to two partly resolved lines returns a larger width than either component.

**Claims affected.** B-02, B-03, D-06.

**What would close it.** The second moment of the full spectrum versus T; or the two-Lorentzian fit continued below 5 K with the P1:P2 weight fixed.

## Topic 6: Consistency of transition temperatures and fields across methods

**What the paper does.** TN at 8 and 15.5 T is quoted from spectra (2.0 ± 0.2 and 4.0 ± 0.2 K), from 1/T1 peaks (Fig. 5, Fig. 7a), and placed in the phase diagram (Fig. 9); HC1 ≈ 4 T and HC2 ≈ 18 T are quoted without uncertainties; the text says the TN values from different methods "agree well".

**What standard practice requires.** A transition temperature determined two ways should agree within the stated uncertainties, or the difference should be explained (e.g. field dependence of the 1/T1 peak or of the spectral onset).

**Assessment.** Gap. At 8 T the values are 1.6–1.85 K (Fig. 4c, Fig. 9) and ≈ 2.5 K (1/T1); at 15.5 T, 4.0 K (spectra) and ≈ 3.0 K (1/T1). The disagreements (≈ 0.9–1 K) exceed the stated ± 0.2 K. HC2 = 18 T is not fixed by any measurement: a least-squares line through the gaps at 20–26 T gives Δ = 0 at ≈ 14.7 T (g ≈ 3.6), and the derivative feature at 18 T is a single point. Where the field calibration (27Al foil) is described, the method is sound.

**Claims affected.** C-07, D-03, D-04, D-05, D-12, E-08, E-09, F-01.

**What would close it.** A single table of TN, HC1 and HC2 with uncertainties and the method for each; heat capacity or ac susceptibility on the same sample; Δ(H) above 18 T with error bars and a fit of Δ = gμB(H − HC2)/kB with g as a free parameter.

## Topic 7: Sample, structure and availability

**What the paper does.** One polycrystalline sample from hydrothermal synthesis; the structure is taken from an unpublished reference [C-011]; no diffraction, magnetization or heat capacity is shown; no supplementary material; no data statement. The text speaks of a "most probable orientation of the sample" with field along ab (p. 4).

**What standard practice requires.** Phase purity (powder diffraction), the number of samples, and, for a powder, the effect of anisotropic g on field scales; data deposited or available on request with a statement [C-001, C-002].

**Assessment.** Gap. Without the structure paper or diffraction, A-01 and the three-site assignment (A-03, D-13) rest on an unpublished source. For a random powder of an anisotropic Co2+ system, each "critical field" is an average over orientations, and the paper's statement about orientation implies either grain alignment (not described) or a misunderstanding of the powder average; this affects D-10 and every comparison with single-crystal H ∥ c results [C-001, C-002, C-004].

**Claims affected.** A-01, A-02, A-03, D-10, D-13, F-05.

**What would close it.** Powder X-ray diffraction with refinement; the structure paper or a CIF; a statement on grain alignment; a second sample; a data availability statement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability statement | departs | Topic 7 |
| P-2 | Analysis reproducible | departs | Topics 2, 3 |
| P-3 | Uncertainties on reported quantities | departs | Topics 2, 4, 6; B-01, D-07, E-09 |
| P-4 | Uncertainties carried into derived quantities | departs | Topic 3; B-04, E-04 |
| P-5 | Field calibration described | complies | Topic 6 |
| P-6 | Null comparison where effect absent | complies | 26 T and 30 K spectra (D-13); Topic 1 |
| P-7 | Ordinary alternatives tested | departs | Topics 1, 2; C-05, D-08, E-05 |
| P-8 | Processing steps described | departs | Topics 3, 5 |
| P-9 | Unprocessed data alongside processed | complies | Fig. 8 shows points with the derivative; A-02 for β |
| P-10 | Features robust to processing changes | departs | Topics 2, 3, 5 |
| P-11 | Tier-3 claims exclude ordinary explanations | departs | C-05; Topic 2 |
| P-12 | Independent technique for headlines | departs | Topics 3, 6, 7 |
| P-13 | Abstract matches body in scope | departs | C-01, D-01, E-08 |
| P-14 | Values beyond established limits | complies | no value beyond a physical limit found (Topic 4) |
| P-15 | Same values everywhere | departs | Topic 6; D-03, D-04, D-12, F-01 |
| P-16 | Derived numbers recomputable | departs | B-04 (52.3/1.8 = 29); Topic 4 |
| P-17 | Figures match text and labels | departs | F-01 (Fig. 3 caption, Fig. 6 citation, Fig. 7b and Fig. 8 axis labels) |
| P-18 | Separate panels show different data | complies | the 4 T, P2 curve appears in both Fig. 3 and Fig. 5 with the same label, as a shared reference; no panel presents re-used data as a new measurement |
| P-19 | Number of samples stated | departs | Topic 7 (one sample implied, not stated) |
| P-20 | Effect sizes with uncertainties | departs | Topic 3; E-03 |
| P-21 | Analysis choices disclosed | departs | Topic 2 (fit windows; which P line above 4 T) |
| P-22 | Scatter consistent with error bars | not enough detail to tell | Topic 3 (error bars appear to be linewidths) |
| P-23 | Static spectral signature of order | departs | Topic 1; C-01 |
| P-24 | Gap fits: windows, uncertainty, low-T check | departs | Topic 2; D-07, D-08 |
| P-25 | Power law over a decade, exponent compared | departs | Topic 2; C-03 |
| P-26 | Orbital shift subtracted, K–χ linearity | departs | Topic 3; E-01 |
| P-27 | Plateau as dM/dH minimum, bulk M confirmed | departs | Topic 3; E-05, E-07 |
| P-28 | Curie-Weiss window and χ0 | departs | Topic 4; B-01 |

## Effect on verdicts

No verdict changed.
