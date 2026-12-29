# Phase 5: Methods deep-dive

## Topic 1: Samples and surfaces

**What the paper does.** High-pressure synthesis per [12], scraped surfaces (p.3); sample written "Sr3253".

**What standard practice requires.** Identity and purity of the measured batch, and handling of an air-sensitive material; [12] reports high air sensitivity [C-001].

**Assessment.** gap. Sample form, phases present, composition and exposure history are not given.

**Claims affected.** A-04, D-05.

**What would close it.** Powder diffraction or EDX of the measured batch, Cl/Sr/O core levels showing no carbonate or second phase, and a handling statement.

## Topic 2: Valence-band photoemission at two photon energies

**What the paper does.** 75 eV and 7940 eV spectra (Fig. 1(a)).

**What standard practice requires.** Comparison at matched resolution with all partial weights, including cation semicore weight in HAXPES [C-006].

**Assessment.** Sound for the existence of the features at 75 eV and the low weight at EF; gap for the HAXPES interpretation.

**Claims affected.** A-04, B-06.

**What would close it.** Broadened overlay and a 7940 eV simulation including Sr.

## Topic 3: DFT and DFT+U comparison

**What the paper does.** PBE and Dudarev +U, U = 0, 2, 3, 4 eV; pDOS weighted by 75 eV cross sections; 0.2 eV Gaussian (p.3–4).

**What standard practice requires.** Stated magnetic state, fit criterion and alignment (unverified judgement, P-15).

**Assessment.** Sound as a qualitative comparison, with several U values shown; gap as a measurement of U.

**Claims affected.** B-04, C-01, C-02, C-03.

**What would close it.** Fit with offset and U free; orbital weights integrated per window.

## Topic 4: Temperature dependence and the broadening model

**What the paper does.** 8 meV data at five temperatures plus a return scan; normalisation at 0.17 eV; FD division; Gaussian convolution of a 10 K-based model DOS, then FD at 300 K (Figs. 3, 4).

**What standard practice requires.** EF reference at each T, and separation of rigid shifts from line-shape changes in a poorly conducting sample (unverified judgement, P-3, P-13).

**Assessment.** The return scan is sound and the pseudogap caution is well founded. Gap: the model has no energy-shift or scale freedom.

**Re-analysis done in this review.** Data and model DOS were digitised from the embedded Fig. 4 raster (867×912 pixels; 1134 pixels/eV), model DOS constant above EF and linearly extended below 0.4 eV. Each model is s·[M(E−d) ⊗ G(w)]·f(E, 300 K). With d = 0, s = 1 this reproduces the paper's 50 and 250 meV curves to rms 1.2 and 7 pixels. Intensities are image pixels (EF ≈ 35, 0.17 eV ≈ 210). The fits are unweighted least squares; digitisation error is a few pixels and no statistical uncertainty is available, so they show what is possible, not a measured shift.

| Window (eV) | Model | w (meV) | d (meV) | s | rms | max |
|---|---|---|---|---|---|---|
| −0.1 to 0.33 | width only | 148 | 0 | 1 | 10.6 | 22 |
| −0.1 to 0.33 | width + shift | 191 | 14 | 1 | 6.7 | 17 |
| −0.1 to 0.33 | width + scale | 181 | 0 | 0.95 | 8.5 | 20 |
| −0.1 to 0.33 | width + shift + scale | 187 | 37 | 1.14 | 4.4 | 12.5 |
| −0.1 to 0.15 | width only | 181 | 0 | 1 | 11.9 | 25 |
| −0.1 to 0.15 | width + shift | 125 | 20 | 1 | 4.0 | 7.5 |
| −0.1 to 0.15 | width + scale | 106 | 0 | 0.88 | 6.6 | 17 |

The fitted width and shift change with window and scale, so neither is well determined. At equal intensity (about 50–115 meV) the 300 K points of Fig. 4 lie 20–37 meV deeper than the model DOS, of which the 300 K Fermi factor plus 150 meV broadening give 6–24 meV; about 13–18 meV is left over. Separately, the raw curves of Fig. 3(b) (different normalisation presentation, direct read at three intensity levels) are offset from 10 K by about 5, 12, 20 and 28 meV at 50–300 K.

![Fig. 4 re-fit](figures/fig4_shift_refit.png)

*Data points digitised from Fig. 4 of Goban et al., arXiv:2611.30088v1; redrawn, with this review's re-computed and shifted model curves.*

**Claims affected.** D-01, D-04, D-05, D-06.

**What would close it.** Core-level or peak-B positions against T, flux dependence, and a fit at every temperature.

## Topic 5: Data availability and uncertainties

**What the paper does.** No availability statement; no uncertainties on positions or widths; number of samples not stated.

**What standard practice requires.** Data or enough detail to repeat (unverified judgement, P-1, P-2).

**Assessment.** gap.

**Claims affected.** C-02, D-04, D-05.

**What would close it.** Deposit spectra and simulation inputs; state repeats.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | departs | Topic 5 |
| P-2 | Uncertainties on headline numbers | departs | C-02, Topic 5 |
| P-3 | EF calibration against temperature | not enough detail to tell | D-01, Topic 4 |
| P-4 | Control for non-intrinsic T dependence | departs | A-03, D-05 |
| P-5 | Alternatives tested | departs | B-04, D-05 |
| P-6 | Processing described and robust | departs | Topic 4 |
| P-7 | Evidence in proportion | departs | B-04, D-06 |
| P-8 | Conclusions match results | departs | C-02, C-03 |
| P-9 | Values and names consistent | departs | B-03, C-07, Topic 1 |
| P-10 | Figures show what text says | complies | main features; exceptions in A-04, B-03 |
| P-11 | Sample number and reproducibility | not enough detail to tell | Topic 5 |
| P-12 | Sample identity and air exposure | departs | Topic 1 |
| P-13 | Charging, photovoltage, chemical potential | departs | D-05 |
| P-14 | All cross sections including Sr | departs | B-06 |
| P-15 | Fit metric, alignment, magnetism for U | departs | C-02 |

## Effect on verdicts

No verdict changed in this phase.
