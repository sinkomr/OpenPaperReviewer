# Review of "Room Temperature Multiphoton Optically Detected Magnetic Resonance and Double Quantum Enhanced Sensing with V2 Silicon Vacancies in Isotopically Purified 4H-SiC"

| | |
|---|---|
| Paper | arXiv:2612.40019v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports room-temperature cw optically detected magnetic resonance of V2 silicon vacancies in natural and isotopically purified 4H-SiC, models the multiphoton lines with Floquet and Schrieffer-Wolff theory and a Lindblad simulation, and reports a double-quantum (DQ) line with at least 32 % enhanced sensitivity. The line positions and the crossings are well supported. The sensing claim is narrower than stated: what was measured is a 32 % larger maximum slope for one of three DQ lines at one of two drive frequencies, with no noise measurement, and the 8 % at the other frequency is small. The attribution to a nearby anticrossing is not supported by the paper's own frequency comparison, and the conclusion that magnetic noise dominates the decoherence comes from a model whose noise is far below the measured linewidths.

**In plain language.** The authors use defects in a silicon carbide crystal as tiny magnetic field sensors and drive them with radio waves. They explain where the many signal lines appear, and that part holds up. They say one special line gives a better sensor, but they measured how steep the signal is, not how noisy it is, so the gain in sensitivity is not yet shown. Their explanation of why it happens also needs more tests.

## 2. What the paper establishes

- A rich set of multiphoton and multiple-quantum lines, including frequency-independent features and avoided crossings, appears in the purified sample where the model puts them (B-03, B-09, B-11), and the main lines match in the natural sample (B-01).
- The resonance conditions, crossing fields, nuclear-configuration probabilities and drive-modified susceptibility expressions recompute (A-06, A-07, B-09, B-11, C-03).
- In the reported scans the maximum slope of f2,2 exceeds that of f1,1 by about 32 % at 15 MHz and 8 % at 17.2 MHz; f2,1 is lower and B2,0 is indistinguishable (D-01, D-03, D-04).
- In the model, DQ lines give about twice the responsivity at zero noise and magnetic noise erodes that advantage much faster than longitudinal electric noise (E-01, E-03).
- Methods done well: fit parameters with errors and residuals are tabulated for the fitted spectra; the maximum-slope formula (Eq. B17) is correct and Table IV reproduces; a reviewer estimate finds the power-dependent shift of f2,2 at 15 MHz consistent with the two-level effective Hamiltonian using one drive parameter.

## 3. Main problems

No claim is rated Critical.

### 3.2 Major

#### I-1: The enhancement is a slope ratio, not a measured sensitivity (D-02)

The headline number is the ratio of maximum slopes dC/dB0 (Table I). The paper converts it to sensitivity assuming similar count rates (Eq. 106). That is reasonable at these contrasts, so a shot-noise-limited ratio of this size would follow. Nothing shows that either line is shot-noise limited: the two lines were driven at 30 and 5 dBm (about a factor 316 in power) and no noise level or field per root hertz is reported [C-008] [C-009]. The f2,2 resonance moves with RF power (0.7063 to 0.6883 mT from 25 to 30 dBm, Table II) while f1,1 does not, so RF amplitude noise would add field noise only to the DQ sensor; a 1 % power fluctuation reads as about 0.26 µT. Only one of three DQ lines gains. The priority statement ("to our knowledge", D-11, Minor) should be worded as a slope comparison; room-temperature cw magnetometry using the double-slope outer resonances of V2, without such a comparison, was reported in 2015 [C-003], which the paper does not cite. A slope comparison of this kind was not found in earlier work by this review's searches.

*Would resolve it:* noise spectra or Allan deviations at both operating points, giving nT per root hertz with the same integration time, and interleaved repeats.

#### I-2: The anticrossing explanation and the advantage of purified material (E-06, F-04)

The A1 crossing is at 17.5 MHz. The responsivity of f2,2 is lower at 17.2 MHz, close to it, than at 15 MHz (6.94 against 8.26 %/mT at 30 dBm; 6.25 against 7.50 at 25 dBm; Tables II and III), and the simulation at 15 MHz gives all three DQ lines nearly equal responsivity (Fig. 9a,b). The paper notes the trend and offers untested reasons, among them that the 30 dBm values are lower bounds; bounds that cannot order the two frequencies cannot support the attribution either. The closing statement of an intrinsic advantage of purified material for DQ sensing is what the noise model would lead one to expect (Fig. 9), but has no natural-abundance DQ measurement behind it, and its anticrossing part is not shown. The cited purification gain is for coherence time and magnetometry [C-005] [C-006].

*Would resolve it:* a frequency series across A1 at matched Rabi frequency with the RF amplitude measured at the coil, and the same responsivity and noise measurement in a matched natural-abundance sample.

#### I-3: The dominant noise source is inferred from a model outside the measured regime (E-07)

The simulation sweeps slow magnetic and electric noise over 0-50 kHz. Measured widths are far larger (the narrowest f1,1 fit, half width 19 µT, is a full width of about 1.1 MHz), and measured and simulated responsivities differ about tenfold, as the paper states. Attributing decoherence to magnetic noise rests on qualitative agreement; no T2* or noise measurement is given, and RF and optical power broadening [C-009], strain and field inhomogeneity are not excluded; the model includes power broadening and still misses the measured values. That magnetic noise degrades the DQ advantage more than electric noise holds inside the model, which is how the paper words it in Sec. V (E-08, Minor).

*Would resolve it:* Ramsey T2* for single- and double-quantum coherences, linewidth against RF power and static field, and a simulation fitted to the measured spectra.

#### I-4: The theory is derived but not tested quantitatively (C-01, F-01)

Effective Hamiltonians are derived for many lines and crossings, but no figure compares their shifts or couplings with the numerics or the data. Intensities and line shapes are compared by eye, the RF-polarization selection rules were never measured (one linear drive per sample), and some lines are unassigned. A reviewer check of one line at 15 MHz agrees well, so this is a gap in demonstration, not evidence of error.

*Would resolve it:* analytic positions and Rabi frequencies plotted over Floquet numerics and measured positions against power; a two-coil polarization measurement.

## 4. Minor and cosmetic points

- The priority statement holds at most for a slope comparison, not a measured sensitivity (D-11). The statement that magnetic noise limits the DQ gain is established for the two modelled slow-noise sources only (E-08).
- Eq. (112) text: 1 kHz divided by 100 Hz cm/V is 10 V/cm, not 1 kV/cm; and Falk et al. give 1.0 to 2.7 Hz cm/V for c-axis divacancies, not about 100 [C-001] (E-05, preprint version read).
- The narrow negative feature at 1.257 mT appears at the same field at 15 and 17.2 MHz, so it is neither the f1,2 line of a D ≃ 33 MHz ensemble nor a six-photon line, whose nearest position is 1.19 mT (D-05, D-06).
- The 20 dBm, 17.2 MHz rows of Table III for f2,1 and B2,0 do not match the curves of Fig. 12b (D-07).
- Plotted field spacing is about 2.7 and 5.5 µT, twice the stated steps (D-09).
- The labels B1,0 and B2,0 are swapped in the Fig. 4 text on which state crosses |−3/2⟩ (B-10). Eq. (B16) lacks 1/π (D-12).
- RF calibration rests on an expected Rabi frequency; a reviewer estimate gives a drive about 40 % lower than assumed (A-03). The filter, called "long pass", attenuates harmonics and so must pass low frequencies (its datasheet was not verified, [C-010]); its loss at 17.2 MHz is not stated (A-04).
- No data shown for equivalence of the two lasers or absence of substrate emission (A-01, A-02).
- Isotope effect confounded with dose, anneal and geometry (B-04); harmonic origin of spurious lines not tested (B-06); origin of the D ≃ 33 MHz lines not tested (B-07); priority of the anticrossings not assessable (B-08).
- Fit errors omit repeatability and correlated derivative noise; the RL check uses the same fitted parameters (D-08, D-10).
- Mechanism of the f2,2 noise resilience argued without the mixing angle (E-02); g-factor trends match F* at 17.2 MHz but not in ordering at 15 MHz (E-04); tenfold responsivity gap and the Lindblad-failure remark are untested suggestions (E-09, E-10).
- The cited coherence result states T2*, not T2, in its abstract (F-02).

## 6. References

Full text of the preprint versions: [31] contradicts the value quoted for d∥; [67], [51], [68] and [8] support their use; [58] supports the optimization but not a sensitivity statement without noise and count rate. [60] was read as an abstract only and supports the T2* gain, not T2. [24] (abstract only) carries a correction notice that could not be opened. Uncited but relevant: Simin et al., arXiv:1505.00176 (2015). The remaining background references were not checked. A search listing for the filter datasheet was not verified.

## 7. Methods

The fitting procedure and its closed-form maximum slope are sound, as are the recomputable parts of the theory. The gaps are: no noise measurement; no measured RF amplitude; samples that differ in more than isotopes; no repeated scans; a simulation far from the measured linewidths; raw data and code not deposited (see 05_methods.md).

## 8. What would settle the open questions

1. Noise spectra at the f1,1 and f2,2 operating points (nT per root hertz), repeated and interleaved. (Smallest set for I-1.)
2. RF amplitude measured at the sample and a frequency series through A1 (I-2).
3. Ramsey T2* and linewidth against power and field (I-3).
4. A matched natural-abundance control (I-2).
5. Analytic-numeric-data overlays and a polarization test (I-4).
6. Regenerated Table III and Fig. 12; corrected d∥ and conversion.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: predicted spectral features are seen in the purified sample | established |
| C-01: Floquet-Schrieffer-Wolff characterization | established in part |
| D-02: ≥ 32 % DQ sensitivity enhancement | established in part |
| F-01: identify and explain the spectrum | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two lasers give the same result | 1 | Cannot Evaluate | Minor | High |
| A-02 | Substrate does not emit | 1 | Cannot Evaluate | Minor | High |
| A-03 | RF field calibration | 2 | Unsupported | Minor | Medium |
| A-04 | Low-pass filter and the 17.2 MHz drive | 1 | Partially Supported | Minor | Medium |
| A-05 | Choice of g3⊥ | 1 | Supported | none | High |
| A-06 | Coherence-time bound | 1 | Supported | none | High |
| A-07 | Nuclear configuration probabilities | 1 | Supported | none | High |
| B-01 | Natural-abundance agreement | 1 | Supported | none | Medium |
| B-02 | Cause of broadening | 1 | Supported | none | Medium |
| B-03 | New features are seen in the data | 2 | Supported | none | High |
| B-04 | Isotopic purification as the cause | 2 | Partially Supported | Minor | High |
| B-05 | Explanation of the dips | 1 | Supported | none | Medium |
| B-06 | Harmonics enhance lines and add spurious ones | 2 | Unsupported | Minor | Medium |
| B-07 | Second ensemble with D ≃ 33 MHz | 2 | Unsupported | Minor | Medium |
| B-08 | Anticrossings not reported before | 2 | Cannot Evaluate | Minor | Low |
| B-09 | Crossings lie on the dark-transition line | 1 | Supported | none | High |
| B-10 | Which state crosses for B1,0 and B2,0 | 1 | Contradicted | Cosmetic | High |
| B-11 | Intercepts of the line families | 1 | Supported | none | High |
| C-01 | Floquet-Schrieffer-Wolff characterization | 2 | Partially Supported | Major | Medium |
| C-02 | Vanishing under circular polarization | 2 | Supported | none | Medium |
| C-03 | Drive-modified susceptibilities | 1 | Supported | none | Medium |
| D-01 | f2,2 responsivity against f1,1 | 2 | Supported | none | Medium |
| D-02 | 32 % DQ sensitivity enhancement | 2 | Partially Supported | Major | High |
| D-03 | f2,1 against f1,1 | 1 | Supported | none | High |
| D-04 | B2,0 against f1,1 | 1 | Supported | none | High |
| D-05 | Identification of the intruding line at 15 MHz | 2 | Contradicted | Minor | Medium |
| D-06 | Identification of fN | 2 | Contradicted | Minor | High |
| D-07 | Table III against the plotted fits | 1 | Contradicted | Minor | High |
| D-08 | Check of the fitting method | 1 | Partially Supported | Minor | High |
| D-09 | Field step size | 1 | Contradicted | Minor | Medium |
| D-10 | Accuracy of responsivities and errors | 2 | Partially Supported | Minor | Medium |
| D-11 | First cw demonstration of DQ-enhanced sensing | 2 | Partially Supported | Minor | Medium |
| D-12 | Lorentzian limit | 1 | Contradicted | Cosmetic | High |
| E-01 | Twofold at zero noise | 1 | Supported | none | High |
| E-02 | Noise resilience of f2,2 near A1 | 2 | Partially Supported | Minor | Medium |
| E-03 | F* under electric noise at 15 MHz | 1 | Supported | none | High |
| E-04 | g-factor trends against F* trends | 2 | Partially Supported | Minor | High |
| E-05 | Electric-field equivalent of 1 kHz | 1 | Contradicted | Minor | High |
| E-06 | Enhancement attributed to the A1 anticrossing | 2 | Unsupported | Major | High |
| E-07 | Decoherence dominated by magnetic noise | 2 | Unsupported | Major | High |
| E-08 | Magnetic noise limits DQ enhancement | 2 | Partially Supported | Minor | High |
| E-09 | Why measured responsivity is tenfold lower | 2 | Unsupported | Minor | High |
| E-10 | Lindblad treatment may be incomplete | 2 | Unsupported | Minor | Medium |
| F-01 | Identify and explain the whole spectrum | 2 | Partially Supported | Major | High |
| F-02 | Coherence gain from isotopes | 1 | Cannot Evaluate | Minor | Medium |
| F-03 | Twofold expectation for DQ | 1 | Supported | none | High |
| F-04 | Intrinsic advantage of purified material for DQ sensing | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Falk et al. 2014, arXiv:1311.6832v1 | full text | confirmed |
| C-002 | Simin et al. 2016, arXiv:1511.04663v2 | full text | confirmed |
| C-003 | Simin et al. 2015, arXiv:1505.00176v1 | full text | confirmed |
| C-004 | Singh et al. 2022, arXiv:2112.10211v1 | full text | confirmed |
| C-005 | Lekavicius et al. 2022, PRX Quantum 3, 010343 | abstract | confirmed |
| C-006 | Lekavicius et al. 2023, Phys. Rev. Applied 19, 044086 | abstract | confirmed |
| C-007 | Sosnovsky and Ivanov 2021, arXiv:2006.15542v1 | full text | confirmed |
| C-008 | Dréau et al. 2011, arXiv:1108.0178v2 | full text | confirmed |
| C-009 | Barry et al. 2020, arXiv:1903.08176v2 | full text | confirmed |
| C-010 | Mini-Circuits SLP-15+ datasheet | none | unverified |
| C-011 | Kraus et al. 2014, arXiv:1403.7741v1 (background) | abstract | confirmed |
| C-012 | Abraham et al. 2021, arXiv:2011.01137v2 (background) | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material or raw data exists for this version on arXiv; figure values were read from rendered pages.
- Published versions of the references were not opened; preprints were read, and [60] and [24] only as abstracts (publisher refused access; no arXiv copy found for [60]).
- The filter datasheet could not be opened.
- The Floquet and Schrieffer-Wolff derivations were spot-checked, not rederived in full.
- Searches for earlier DQ slope comparisons were not exhaustive; the related study [95] is unpublished and was not opened.
- The reviewer estimate of the RF amplitude assumes Eq. (54) and a linear coil response.
