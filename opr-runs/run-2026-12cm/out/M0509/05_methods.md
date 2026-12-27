# Methods deep-dive

## Topic 1: ARPES acquisition and description

**What the paper does.** SSRL 5-2 spectra at 35 and 70 eV; maps with ±10 meV integration (p. 2, captions). There is no methods section.

**What standard practice requires.** Energy and momentum resolution, spot size, polarisation, pressure, temperature, sample growth and count; resolution and background enter the measured lineshape [C-016].

**Assessment.** Sound data quality at low temperature (contours 0.08 Å^-1 apart cleanly resolved). Gap: none of the parameters above is given.

**Claims affected.** B-01, C-02, D-03.

**What would close it.** A methods section.

## Topic 2: MDC fitting across temperature

**What the paper does.** Two Lorentzians up to 80 K, one from 90 K, Δk set to zero there, error bars from a forced two-peak fit (Fig. 3d).

**What standard practice requires.** A model applied continuously across the range, or a demonstration that the data can tell the two models apart [C-016].

**Assessment.** Gap. Reviewer's test: curves traced from Fig3_temp-01.png of the arXiv source (the plotted fits, by pixel colour; axis -0.4 to 0 Å^-1), refitted by least squares with a linear background. 80 K: two Lorentzians, separation 0.065, FWHM 0.102, weights 1 : 0.60, r.m.s. 0.2 % of peak; one Lorentzian leaves 3.1 %. 90, 100, 110, 120 K: one Lorentzian FWHM 0.169, 0.173, 0.166, 0.170; r.m.s. 1.3, 0.6, 1.1, 0.2 %. Synthetic pairs (weights 1 : 0.59) over -0.4 to 0, fitted with one Lorentzian plus linear background:

| Separation (Å^-1) | FWHM of each | FWHM of single fit | r.m.s. residual, % of peak |
|---|---|---|---|
| 0.045 | 0.145 | about 0.170 | about 0.6 |
| 0.055 | 0.130 | 0.169 | 1.3 |
| 0.065 | 0.110 | 0.169 | 2.6 |

The verification pass repeated the tracing and fits independently and reproduced these values. The traced curves are fits, not raw data, so the residuals are indicative; the conclusion rests on the curves' widths, which are those of the data. Δk = 0.055 Å^-1 is within the paper's own 90 K error bar. The plotted 110 K and 120 K single-Lorentzian curves have small shoulders that one Lorentzian cannot have; the legend or the plotted curve should be checked. The continuity of the fitted width from 90 to 120 K (no further growth) is also unexplained.

**Claims affected.** C-02, C-03, C-04, E-01.

**What would close it.** Raw MDCs, resolution-convolved two-peak fits with constrained widths at all temperatures, and upper limits on Δk.

## Topic 3: Temperature and doping as tests of origin

**What the paper does.** Warm-then-cool series on one sample; one Te-doped sample, one cut.

**What standard practice requires.** A control in which the proposed cause is absent and the others unchanged; replication.

**Assessment.** The warm-then-cool protocol with a spectrum before warming is sound and excludes irreversible surface degradation. Gap: temperature also broadens and shifts the bands [C-002]; doping changes composition, carrier density, disorder and bulk magnetic order [C-004]. Neither isolates magnetism.

**Claims affected.** C-05, D-03, E-01, E-04.

**What would close it.** Spin-resolved ARPES; surface dosing; a surface magnetic probe.

## Topic 4: Geometry of the momentum cuts

**What the paper does.** Cuts drawn on the 70 eV map (Fig. 2a); MDCs from another sample at 35 eV; off-centre cut in Fig. 2g.

**What standard practice requires.** Cuts located on a map from the same sample, and dispersions compared along equivalent directions.

**Assessment.** Gap. The thick near-horizontal line, which should mark the cut shown in Fig. 2f, sits at the position of cut 15 and not cut 16. Cuts 12 to 15 show a shrinking splitting and cuts 16 to 19 single peaks; by the overlay the cuts reach only a little way past kz = 0, so symmetry about that line is hardly tested. On the off-centre cut of Fig. 2g the inner band lies at or near the Fermi cutoff, so its dispersion cannot be compared with that of the outer band.

**Claims affected.** B-01, B-04, E-07.

**What would close it.** A Fermi map of the sample used for the cuts, with the cuts overlaid, and radial dispersions.

## Topic 5: Symmetry analysis

**What the paper does.** Applies an operation exchanging Fe sublattices to the (010) surface state (p. 5).

**What standard practice requires.** Use of the symmetry group of the surface actually measured; for altermagnets, an operation connecting the sublattices [C-006].

**Assessment.** Gap. No such operation survives at (010) (F-01). The same analysis shows spin-orbit coupling can give the observed anisotropy (E-03).

**Claims affected.** E-03, F-01, F-02, F-03, F-04.

**What would close it.** A slab calculation with spin-orbit coupling, with and without each order.

## Topic 6: Data, code and supplement

**What the paper does.** No availability statement; supplement cited with a placeholder link.

**What standard practice requires.** Deposited data and a supplement readers can open.

**Assessment.** Gap.

**Claims affected.** B-05, B-06, B-07.

**What would close it.** Posting the supplement and the MDC data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 1, 2 |
| P-3 | Uncertainties on values | departs | B-08, C-03 |
| P-4 | Calibration and resolution stated | departs | Topic 1 |
| P-5 | Control for effect | complies | C-05, D-03 |
| P-6 | Alternatives tested by measurement | departs | E-03, E-04, E-05 |
| P-7 | Robust to processing choices | not enough detail to tell | Topic 2 |
| P-8 | Samples and values consistent | departs | B-08, D-01 |
| P-9 | Figures show what text says | departs | B-04, Topic 4 |
| P-10 | Evidence proportionate | departs | E-01, E-02 |
| P-11 | Independent lines of evidence | departs | E-02 |
| P-12 | Independent sample numbers | departs | Topic 1 |
| P-13 | Splitting resolvable when broad | departs | C-02, D-03 |
| P-14 | Matrix-element effects | not enough detail to tell | B-01 |
| P-15 | Symmetry of measured surface | departs | F-01, F-02 |

## Effect on verdicts

No verdict changed.
