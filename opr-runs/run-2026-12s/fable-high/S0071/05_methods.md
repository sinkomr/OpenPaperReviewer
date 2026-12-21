# Phase 5: Methods deep-dive

Seven topics. Each says what is sound as well as what is missing. Estimates made by this review are marked as such, with their assumptions.

## Topic 1: The transient XUV reflection measurement as used

**What the paper does.** A 400 nm pump and a 40–60 eV high-harmonic probe from a <6 fs driver; reflection at 10° grazing incidence; s-polarised probe, p-polarised pump; an Al filter; edge-pixel referencing against signal-free regions (SI Note 2, pp. 16–17). The signal is ΔOD = −log10(I_on/I_off), and a positive value is read as "a transient decrease in XUV reflectivity, which corresponds to an increase in XUV absorption" (p. 5). Static reflectivity at both edges is shown with a calculation (Fig. S3).

**What standard practice requires.** The paper describing this spectrometer states that in reflection "changes in the real and imaginary parts of the refractive index must be considered", relates calculated absorption to measured reflection through the Kramers–Kronig relations, and shows a case where the simple reading by sign gives a contradictory conclusion [C-004]. A time-resolved claim needs the instrument response and the time-zero uncertainty; a spectral claim needs the energy calibration and resolution.

**Assessment.** Gap, with sound parts. Sound: a broadband probe that covers both edges in one shot, a reflection geometry that works on bulk crystals, referencing to suppress source noise, and a static spectrum compared with theory at each edge. Missing: (i) the pump duration at the sample, the pump–probe crossing geometry and the instrument response; the earlier paper gives about 50 fs for the pump [C-004], and at 10° grazing incidence a non-collinear pump adds a spread across the elongated probe footprint that is not discussed; (ii) how time zero was fixed; (iii) the energy calibration and resolution; (iv) whether the calculated transient spectra were converted to reflectivity. The SI says the transient model is "the differential absorption between the calculated ground state and the calculated excited state" (p. 19), while the ground state is compared as reflectivity (Fig. S3).

**Claims affected.** B-03, B-04, B-05, C-03, E-03 (time zero), E-05.

**What would close it.** The measured cross-correlation or a stated response function; time zero from an independent reference; the calibration lines used; and transient spectra computed as reflectivity at 10° from the real and imaginary index.

## Topic 2: Excitation regime, heating and sample integrity

**What the paper does.** States a fluence of "~9 mJ/cm2" and a carrier density of "~4.1 × 1021 cm-3" (p. 4; SI p. 16). One fluence is used. No damage check, fluence series or statement about sample translation is given. The laser runs at 1 kHz.

**What standard practice requires.** An unusually strong excitation is normally placed against the material's known limits and tested with a fluence series (P-15, P-23, P-24).

**Assessment.** Gap. Three comparisons, all from the paper's numbers and from sources it cites:

1. Density per cluster (estimate by this review). With the paper's cell of 16 atoms and a = b = c = 6.67 Å (SI p. 18), the cell volume is at most 297 Å³, so 4.1 × 10²¹ cm⁻³ × 2.97 × 10⁻²² cm³ = 1.2 electron–hole pairs per formula unit. Assumption: the cell volume; a larger true cell gives more pairs per cluster, a smaller one fewer, in proportion. A ground-state band structure with rigid state filling, which is the model used, is a strong assumption at one excitation per cluster.
2. Density against the regime of the cited transport work. The saturation of the exciton-polaron population is reported at (0.45–1.8) × 10¹⁸ cm⁻³ [C-002]; the paper's density is 2,300–9,100 times that. Auger recombination with a rate cubic in density is reported for this compound [C-006].
3. Lattice heating (estimate by this review). Absorbed energy density at the surface: 4.1 × 10²¹ cm⁻³ × 3.1 eV × 1.602 × 10⁻¹⁹ J/eV = 2.0 × 10³ J/cm³. Heat capacity in the classical limit: 16 atoms × 3 k_B / 2.97 × 10⁻²² cm³ = 2.2 J cm⁻³ K⁻¹. Temperature rise if all of it reaches the lattice: 2.0 × 10³ / 2.2 ≈ 900 K; if only the energy above the calculated gap does (1.9/3.1 of it): ≈ 560 K. Assumptions and sensitivity: the stated density (the result is proportional to it); the classical heat capacity (an overestimate of heat capacity at room temperature would make the true rise larger); the cell volume (as above); no heat flow out of the 44 nm absorption depth within 2 ps (a diffusion length of order 1 nm for a diffusivity of 10⁻⁶ m²/s). The estimate is good to a factor of about two. For comparison, surface chlorine leaves this compound from about 385 °C and bulk chlorine from about 763 °C, and chlorine loss dopes it towards a metal [C-003]. A rise of 560–900 K from room temperature reaches roughly 580–930 °C at the surface during each pulse.

So the carriers relax in a lattice that is being heated by several hundred kelvin on the same picosecond timescale, in a surface layer whose composition is at risk over many pulses. Heating shifts and broadens core-level edges; the non-zero plateaus in Figs. 2d and 3d and the negative pre-zero baseline in Fig. 2d (about −1 × 10⁻⁴) are what a thermal contribution and a between-pulse residue would look like. The paper does not discuss either.

**Claims affected.** A-04, B-03, B-05, C-04, D-01, D-02, F-03; in general every interpretive claim, as an untested alternative.

**What would close it.** A fluence series over at least a decade; static XUV or optical spectra of the same spot before and after exposure; a statement of whether the sample was rastered; and a calculated thermal difference spectrum (the modelling approach has been used for thermally expanded states [C-013]).

## Topic 3: The state-filling BSE model and its comparison with data

**What the paper does.** DFT (PBE) and a modified OCEAN BSE calculation in which electrons and holes are placed up to cutoff energies Ee and Eh, at four values each (3.1, 2.5, 2.0, 1.5 eV). Modelled difference spectra are compared by eye with two lineouts per edge (Figs. 2b, 3b; S4, S5). The paper says the cutoffs are "phenomenological" and that the model "does not consider carrier density" (p. 6; SI p. 19).

**What standard practice requires.** The method's own description compared the data with 560 occupations, included screening of the core–valence exciton, and converted to reflectivity [C-004]. A study the paper cites finds density-dependent screening dominant and Pauli blocking negligible in ZnO [C-009]. A comparison of model and data needs a stated energy alignment and a measure of fit (P-21, P-26, P-27).

**Assessment.** Gap, with sound parts. Sound: an ab initio core-level calculation for both edges with spin–orbit splitting, validated against static spectra, is the right kind of tool, and the paper is candid that the cutoffs are phenomenological. Gaps:

1. Resolution of the model. Four cutoffs, 0.5–0.6 eV apart, selected by eye. The headline differences (0.6 eV between Re and Se hole cutoffs; "no change" in the electron cutoff) are one grid step or zero grid steps.
2. Consistency between edges. At the same delay the two edges are fitted with different carrier distributions: Ee = 2.0 eV (Re) and 3.1 eV (Se); Eh = 3.1 and 2.5 eV early, 2.0 and 1.5 eV late. Both edges probe the same carriers. The explanation given, element-specific sensitivity, is not borne out by the Re-edge calculation, which changes strongly between Ee = 2.0 and 3.1 eV (Fig. S4b).
3. Internal disagreement. The Fig. 2 caption gives the 1.7 ps hole cutoff as 1.5 eV; the text gives 2.0 eV.
4. Quality of the match. At the Re edge the modelled lower peak is 1.0 eV from the measured one (B-04).
5. Physics left out at this density: screening, band-gap change within the model, lattice heating, and any conversion to reflectivity for the transients.
6. Inputs. The DFT cell is given as a = b = c = 6.67 Å with no angles; the gap is 0.4 eV below the measured one (A-01) and the cutoffs are measured across the gap; energy shifts applied to the spectra are not stated; the SI defines "Ee" twice where one should be Eh.

**Claims affected.** B-03, B-04, B-05, C-03, C-04, C-07, D-01, D-02, D-05.

**What would close it.** A joint fit of both edges at each delay to one carrier distribution on a fine grid, with residuals and uncertainties on the fitted quantities, and with screening and the reflectivity conversion included.

## Topic 4: Singular value decomposition

**What the paper does.** SVD of the Re-edge map; three components kept; component 1 ascribed to holes, 2 to electrons, 3 to band-gap renormalisation; components 2 and 3 shown only as a weighted average (SI Note 3, Fig. S2).

**What standard practice requires.** No benchmark source was opened for this topic; the following is judgement (P-28). SVD gives orthogonal spectra and orthogonal time traces, which are mathematical objects. Physical spectra are generally not orthogonal, so each physical process is spread over several components; physical assignment normally follows a model-based global or target fit, and the singular values are shown to justify the truncation.

**Assessment.** Gap. Sound: three components reconstruct the map (Fig. S2c), which is a fair statement of its rank at this noise level. Not sound: the one-to-one physical labels (B-07, B-08); the absence of singular values; the unstated weights; no SVD at the Se edge although the abstract speaks of both edges (F-02).

**Claims affected.** B-07, B-08, F-02.

**What would close it.** Singular values; the three spectra and three time traces separately; a global fit with physically constrained component spectra.

## Topic 5: Kinetic fits and their uncertainties

**What the paper does.** Fits four fixed-window traces and quotes 0.8 ± 0.2 ps (Re, 44–45 eV), 0.9 ± 0.2 and 0.7 ± 0.3 ps (Se hole features) and 0.8 ± 0.4 (Se electron feature) (Figs. 2d, 3d).

**What standard practice requires.** The fit function (including response and offset), the fitted parameters, and how the uncertainties were obtained (P-3, P-9, P-11).

**Assessment.** Gap, mostly of reporting. Sound: the raw points are plotted with the fits, the quoted constants agree with the traces on inspection (B-06, C-05), and uncertainties are given and are of sensible size for the scatter. Missing: the fit model and the meaning of ±. One consequence matters for the interpretation: all four constants agree within their uncertainties. Four features assigned to different carriers on different atoms changing at one rate is what a single underlying process gives. The paper reads the hole constants as thermalisation and transfer and the electron constant as nothing; the data do not separate these.

**Claims affected.** B-06, C-04, C-05, C-06, D-02.

**What would close it.** A global fit of both maps with shared time constants, reported with confidence intervals, at more than one fluence.

## Topic 6: Analysis of the oscillation

**What the paper does.** Shows one trace (45.9–46.3 eV) with a sine fit and its Fourier transform (Fig. 4a, 4b), and states a period of 270 fs (3.6 THz) and a cosine phase.

**What standard practice requires.** A frequency with an uncertainty, agreement between time-domain fit and transform, a record long enough to resolve the frequency, a noise floor, a fitted phase with a time-zero uncertainty, and the modulation's dependence on probe energy (P-25, P-29, P-30). An XUV study the paper cites reports its phase as −0.05(2)π rad from Fourier analysis [C-007]. Whether phase alone separates displacive from impulsive Raman generation in an absorbing crystal could not be checked against the two theory references [C-010, C-011]; that point is unverified judgement (P-31).

**Assessment.** Gap. Sampling is every 70 fs and the post-zero record is about 1.9 ps, so the transform has a resolution of about 0.5 THz and at most four samples per cycle at 3.6 THz. The drawn fit has a period of 0.56 ps, not 270 fs (E-01). The marked Fourier maximum is one vertex with neighbours at 63–86% of its height. The swing of the fitted modulation is 1.6 times the spread of the pre-zero points. No phase, damping or uncertainty is reported; only one energy window is analysed.

**Claims affected.** E-01, E-02, E-03, E-04, E-05, F-01, F-07.

**What would close it.** Longer scans with finer steps, repeated; fitted frequency, phase and damping with uncertainties; Fourier amplitude and phase against probe energy at both edges; the same analysis on pre-zero data.

## Topic 7: Samples, replication and availability

**What the paper does.** Describes growth by chemical vapour transport and shows a photograph of "a typical sample piece" (SI Note 1, Fig. S1). Gives no characterisation of the measured crystals, no number of crystals or scans, and no data or code statement. The modified OCEAN code is referred to an earlier paper.

**What standard practice requires.** Identity and quality of the measured sample (diffraction or Raman, composition), the number of independent samples and scans behind each figure, and access to data and analysis code (P-1, P-2, P-10, P-20).

**Assessment.** Gap. Sound: the growth recipe is given in enough detail to repeat, and the compound's structure is known from earlier work. Missing: everything that would let a reader judge reproducibility. This matters more than usual here because the surface is probed after strong excitation (Topic 2) and because one headline feature is a modulation close to the noise (Topic 6).

**Claims affected.** A-08, E-05.

**What would close it.** A diffraction pattern or Raman spectrum of a measured crystal; the number of crystals, spots and scans per figure; the scan-to-scan spread; deposited data for Figs. 2–4 and the analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | A-08; Topic 7 |
| P-2 | Code and analysis detail | departs | A-08; Topics 4, 5, 6, 7 |
| P-3 | Uncertainty on each quantity | departs | A-04, B-06, C-06, E-01; Topic 5 |
| P-4 | Uncertainty carried through | departs | A-04; E-01 |
| P-5 | Calibration, time zero, response | not enough detail to tell | A-05; Topic 1 |
| P-6 | Control where effect is absent | departs | E-04, E-05; Topic 6 |
| P-7 | Scan order and repeats against drift | not enough detail to tell | E-05; Topic 7 |
| P-8 | Alternatives tested by measurement | departs | B-03, B-05, D-01, D-02, F-01; Topic 2 |
| P-9 | Processing steps described | departs | B-06, B-07; Topics 4, 5 |
| P-10 | Unprocessed data shown | complies | Figs. 2a, 3a show the maps; raw traces plotted in Figs. 2d, 3d, 4a |
| P-11 | Robustness to processing choices | not enough detail to tell | B-07; Topics 4, 5 |
| P-12 | Evidence for exceptional claims | not applicable | no tier-3 claim registered |
| P-13 | Independent lines of evidence | departs | D-01, D-02, D-05, E-05, F-01 |
| P-14 | Conclusions matched to results | departs | D-01, D-02, D-05, F-01, F-02, F-03, F-04 |
| P-15 | Values beyond usual limits addressed | departs | A-04; Topic 2 |
| P-16 | Same values and labels everywhere | departs | A-03, B-05 (caption against text), C-04 against C-06, D-03 |
| P-17 | Numbers can be recomputed | departs | E-01 (period against fit); A-04 (inputs missing); C-07 (recomputes) |
| P-18 | Figures show what the text says | departs | B-01, B-02, B-06, E-01 |
| P-19 | Separate panels, separate data | complies | Figs. 2d and 4a are different windows of one map, as stated |
| P-20 | Number of samples and scans | departs | A-08, E-05; Topic 7 |
| P-21 | Analysis choices disclosed; scatter plausible | departs | B-04, B-05, C-07; Topic 3 (scatter in traces is plausible) |
| P-22 | Real and imaginary index in reflection | departs | B-03, C-03; Topic 1 |
| P-23 | Density against known regimes | departs | F-03; Topic 2 |
| P-24 | Heating, stability, fluence dependence | departs | Topic 2 |
| P-25 | Time resolution stated | departs | B-05, E-03; Topic 1 |
| P-26 | Model grid and quantified fit | departs | B-04, B-05, C-07; Topic 3 |
| P-27 | Density-dependent screening in model | departs | B-03, B-08; Topic 3 |
| P-28 | SVD justified | departs | B-07, B-08, F-02; Topic 4 |
| P-29 | Oscillation frequency resolved and consistent | departs | E-01, E-05; Topic 6 |
| P-30 | Phase quantified with time-zero uncertainty | departs | E-03; Topic 6 |
| P-31 | DECP against ISRS from phase alone | not enough detail to tell | E-03; Topic 6 (sources not reached) |

## Effect on verdicts

No verdict changed. The methods review supplies the untested alternatives (heating, population decay, reflectivity mixing) already named in the blocks of B-03, B-05, C-04, D-01, D-02 and F-01, and adds the heating estimate of Topic 2, on which no verdict rests.
