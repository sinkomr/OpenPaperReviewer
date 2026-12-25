# Review of "ToF-PAX-RIXS: A Time-of-Flight Spectrometer for combined ARPES and RIXS"

| | |
|---|---|
| Paper | arXiv:2610.03993v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents an instrument that measures ARPES and, through a photon-to-electron converter, RIXS-like spectra with one time-of-flight electron column. The central demonstrations hold: both kinds of data are taken on one mounted crystal (A-01), and raw converter spectra from CaCuO2 match published grating data convolved with the measured converter response (D-01). The quantitative performance statements are weaker than written. The "better than 120 meV" resolution is the fitted width of one reconstructed peak at one set of deconvolution settings (D-05), momentum resolution is designed and simulated but not calibrated or convincingly demonstrated (B-01, D-09), and the Ca-YBCO example makes no correlation and does not address the self-doping of the cleaved surface (E-08). The main reason for caution is that the numbers depend on processing and calibration whose robustness is not tested.

**In plain language.** The authors built one machine that can look at both the electrons in a material and the X-rays it scatters. It works: it produces both kinds of data. How sharp the X-ray measurement really is, and how well it separates different scattering directions, are not yet shown.

## 2. What the paper establishes

- One column, two modes, one mounted sample, no transfer (A-01); a compact installed endstation (A-03).
- The raw PAX spectra of CaCuO2 agree with published grating data after forward convolution (D-01). This is a sound test because it needs no inversion. Reconstructed dd and magnon positions agree with the grating data (D-02), and elastic and magnetic peaks are separated (D-08).
- A loss feature near 0.2 eV is visible in the raw Ca-YBCO spectrum (E-06).
- Ag is a good converter choice under the present conditions (C-07, C-03, C-05); the cooled-Pt thermal estimate is correct (C-06).
- ARPES maps of Ca-YBCO show chain and bilayer sheets and predominantly one domain (E-01, E-02, E-04); the PAX spectrum shows excess loss weight (E-05).
- The geometry numbers recompute (B-02); simulated spatial resolution is reported as such (B-03).
- As a feasibility statement, the approach is established (F-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The resolution figure and the weak features rest on untested deconvolution (D-05, D-11)
The 90–120 meV width comes from one dataset with 500 iterations and λ = 1e-2. An earlier dataset with fewer counts, coarser instrumental resolution and other settings gave about 220 meV. The 90 meV value requires a phonon component about 50 meV from the elastic peak. Phonon and multimagnon appear only as fit components under the tails of larger peaks; the paper reports a poorer fit without the phonon but does not show it. No setting scan, known-input test or uncertainty is shown. The cited algorithm paper tests with known input [C-003] and earlier PAX work warns of unphysically sharp features [C-002]. What stands: elastic, magnetic and dd features are recovered, and features 0.4 eV apart are separated (D-06, D-08).

#### I-2: Momentum dependence not yet demonstrated (B-01, D-09)
No measured converter image or position-to-angle calibration is shown. The roughly 0.08 eV marker shift in Fig. 10 is drawn by eye on raw peaks several times wider; grating data imply about 0.03 eV over 0.388–0.444 r.l.u. [C-001].

#### I-3: Ca-YBCO demonstration does not yet correlate the two (E-08)
No ARPES quantity is related to the RIXS result. Cleaved YBCO surfaces are self-doped, heavily overdoped for YBCO6.5 [C-007]; ARPES sees that surface and RIXS probes much deeper. Whether this Ca-doped crystal behaves so could be read from its Fermi-surface areas, which are not analysed. What stands: both kinds of data are taken on one mounted crystal.

## 4. Minor and cosmetic points

- Earlier PAX work by Schunck et al. did resolve scattering angles (122°–160°) from an imaged converter, so "non-imaging" is wrong; the real difference is two-dimensional imaging with time-of-flight analysis (B-04).
- A "substantial improvement" over that work is not shown: it reports a 130 meV deconvolved elastic width with Ag [C-002], against 90–120 meV here, on different samples and settings (D-07).
- The Ca-YBCO loss feature near 0.2 eV is visible in the raw spectrum; state the deconvolution settings and a fit for Fig. 11(f), and note that the magnetic assignment rests on literature (E-06).
- Pt efficiency is quoted as two orders below the core levels; the cited source says three (C-02).
- Fig. 8(c) shows a Pt edge about 0.28 eV wide (10–90 %), not the 100 meV stated (C-04).
- k_z at 270 and 305 eV is about 16.0 and 16.9 × 2π/c, not 8.0 and 8.5; the Γ and Z labels of Fig. 11(c,d) need checking (E-03).
- "−0.1 < L < 0.1" should probably be K; the geometry gives L ≈ 0.23–0.29 (D-10).
- Cava et al. 1987 is a synthesis paper, not RIXS (E-07).
- "Identical experimental conditions" and "only the insertion of the converter" need the sample pose in each mode (A-02, A-04).
- The 10 % efficiency is a calculated value for thick converters (C-01); the 220 meV fits are not shown (D-04); the dd intensity difference may be resolution (D-03).
- The beamline figures could not be checked (A-06).
- Fig. 9(c) cites "Braicovich et al. 2010", absent from the reference list, and dates Martinelli et al. 2022 as 2024.
- The Fig. 11(e) reference curve is smooth and looks like a fit; say so. Curves in Fig. 11(b) are unidentified.

## 6. References

Martinelli et al. supports its use as benchmark (temperature and polarization differ). Higley et al. supports the algorithm but not the Pt factor. Schunck et al. does not support the description of earlier work as non-imaging. Cava et al. does not support the magnon comparison; Minola et al. supports it in part; Magnuson et al. could not be judged from its abstract. Viefhaus et al. was not read.

## 7. Methods

Sound: forward-convolution benchmark, reference measurements, comparison of measured and fitted kernels, raw data shown. Gaps: no stability or known-input test of deconvolution; no momentum calibration shown; no uncertainties; surface doping and inner potential not given; data on request only and no code.

## 8. What would settle the open questions

1. Deconvolve simulated and elastic-only spectra with matched counts across iterations and λ (resolves I-1). Smallest set for the Major findings: items 1–3.
2. Image a grid on the converter and fit peak positions in several regions for CaCuO2 and an elastic scatterer (I-2).
3. Extract the surface doping from Fig. 11(a) and relate it to the RIXS result (I-3).
4. State the deconvolution settings for Fig. 11(f), and compare with Schunck et al. on one metric with counts and time.
5. Deposit raw spectra, kernels and code.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: one column, sequential on one sample | established |
| B-01: simultaneous finite momentum interval | established in part |
| C-07: Ag the best compromise | established |
| D-01: grating features reproduced | established |
| D-05: resolution better than 120 meV | established in part |
| E-08: correlate electronic structure and excitations | established in part |
| F-01: new compact multimodal approach | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | One column, sequential measurements | 2 | Supported | none | High |
| A-02 | Identical experimental conditions | 1 | Partially Supported | Minor | High |
| A-03 | Compact permanent endstation | 1 | Supported | none | Medium |
| A-04 | Mode switching | 1 | Partially Supported | Minor | Medium |
| A-05 | Cryogenic temperatures | 1 | Supported | none | Medium |
| A-06 | Beamline performance | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Finite momentum interval from converter position | 2 | Partially Supported | Major | Medium |
| B-02 | Coverage of the example geometry | 1 | Supported | none | High |
| B-03 | Simulated spatial resolution | 2 | Supported | none | Medium |
| B-04 | Distinction from earlier PAX | 2 | Contradicted | Minor | High |
| C-01 | Ag conversion efficiency | 1 | Partially Supported | Minor | Medium |
| C-02 | Pt efficiency two orders lower | 1 | Contradicted | Minor | High |
| C-03 | Measured converter linewidths | 1 | Supported | none | High |
| C-04 | Pt Fermi edge 100 meV wide | 1 | Contradicted | Minor | High |
| C-05 | Pt count rate | 1 | Supported | none | Medium |
| C-06 | Cooled Pt thermal width | 1 | Supported | none | High |
| C-07 | Ag is the best compromise | 1 | Supported | none | High |
| D-01 | PAX spectra reproduce grating RIXS | 2 | Supported | none | High |
| D-02 | Deconvolved peak energies | 2 | Supported | none | Medium |
| D-03 | dd intensity deficit from polarization | 2 | Unsupported | Minor | Medium |
| D-04 | 220 meV effective resolution | 2 | Partially Supported | Minor | Medium |
| D-05 | Resolution better than 120 meV | 2 | Partially Supported | Major | Medium |
| D-06 | Elastic, magnetic and dd recovered | 2 | Supported | none | High |
| D-07 | Improvement over earlier PAX | 2 | Unsupported | Minor | High |
| D-08 | Elastic and magnetic separated | 1 | Supported | none | High |
| D-09 | Magnon dispersion observed | 2 | Unsupported | Major | Medium |
| D-10 | Integration window on CaCuO2 | 1 | Contradicted | Minor | High |
| D-11 | Phonon and multimagnon recovered | 2 | Unsupported | Major | Medium |
| E-01 | Chains and bonding bands seen | 1 | Supported | none | Medium |
| E-02 | Single structural domain | 1 | Supported | none | Medium |
| E-03 | k_z values of the photon energies | 1 | Contradicted | Minor | High |
| E-04 | Weak k_z dependence at E_F | 1 | Supported | none | Medium |
| E-05 | Loss features above the elastic reference | 2 | Supported | none | High |
| E-06 | Magnon at 200–300 meV | 2 | Partially Supported | Minor | Medium |
| E-07 | Agreement with earlier YBCO RIXS | 1 | Partially Supported | Minor | Medium |
| E-08 | Correlating electronic structure and excitations | 2 | Partially Supported | Major | Medium |
| F-01 | New compact multimodal approach | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Martinelli et al. 2022 | full_text | confirmed |
| C-002 | Schunck et al. 2024 | full_text | confirmed |
| C-003 | Higley et al. 2022 | full_text | confirmed |
| C-004 | Cava et al. 1987 | abstract | confirmed |
| C-005 | Magnuson et al. 2014 | abstract | confirmed |
| C-006 | Minola et al. 2015 | abstract | confirmed |
| C-007 | Hossain et al. 2008 | full_text | confirmed |
| C-009 | Viefhaus et al. 2013 | metadata | unverified |

## Appendix C: Limits of this review

No supplementary material exists. Viefhaus et al., Takata et al., Tkach & Schönhense and the method papers were not read; the Cava, Magnuson and Minola checks use abstracts. No raw data or code were available, so no deconvolution was rerun. Values read from figures carry the stated reading uncertainties.
