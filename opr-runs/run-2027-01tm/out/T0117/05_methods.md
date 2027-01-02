# Methods deep-dive

## Topic 1: Sample and control

**What the paper does.** One 1.2 x 1.2 x 0.5 mm Cu2OSeO3 platelet with 10 QL Bi2Se3 and a Se/AlOx/Al cap (p. 4). Every comparison with bare Cu2OSeO3 is with other publications.

**What standard practice requires.** The same or a twin crystal measured without the overlayer under the same protocols; bare crystals of other shapes show different fields and temperature ranges [C-002].

**Assessment.** Gap. This is the gap that decides the headline. No film characterization is shown either.

**Claims affected.** B-02, B-03, C-04, D-05, D-07, E-01, F-01, F-02, F-03.

**What would close it.** Bare-versus-covered measurements on one crystal, a thickness series, and film diffraction or transport.

## Topic 2: Broadband resonance and processing

**What the paper does.** CPW S21, derivative divide, fits with a susceptibility model (S5) [C-006]. Raw line cuts are shown with fits (Figs. 3b, S10).

**What standard practice requires.** Fit parameters and uncertainties; the simple field dependence of the model holds without anisotropy [C-006].

**Assessment.** Sound in showing traces and fits together. Gap: no linewidths, amplitudes or uncertainties, so the weak second component cannot be weighed.

**Claims affected.** C-02, C-03, C-06, C-07.

**What would close it.** Tables of fitted parameters per field.

## Topic 3: Scan bookkeeping

**What the paper does.** Identifies traces by scan number (Figs. 2, 3, S10).

**What standard practice requires.** One consistent labelling of which data are cycled.

**Assessment.** Gap. Fig. 2 and the text put the 40 cycles at scan 20 of the first down sweep, so scan 51 is cycled and scan 181 is not. The Fig. 3 caption says the reverse ("51: without cycling and 181: with field cycling"). The Fig. 3b legend (scan 181 with the 2.31 GHz uncycled line, scan 51 with the two cycled frequencies) agrees with the text, so the caption is the error. Fig. S10 gives scans 60-66 fields of 62-50 mT, while Fig. 3b gives scan 51 as 38 mT, although field falls with scan number on that sweep; S10's uncycled scans 190-196 have the same problem against scan 181.

**Claims affected.** C-02, C-03, C-04 (which trace is which), without changing a verdict: colours and the text agree on which spectrum is cycled.

**What would close it.** Corrected caption and scan-to-field table.

## Topic 4: Resonant x-ray scattering

**What the paper does.** Cu L3 REXS at 2θ about 96.5 degrees, CCD images, rocking scans (p. 5, 9-10). Recomputed: λ = 1.330 nm and a = 0.8925 nm [C-003] give 2θ = 96.4 degrees, so the geometry is consistent.

**What standard practice requires.** Stated field alignment and tilt, histories, integration method and error bars; a sixfold orientation depends on field tilt [C-004].

**Assessment.** Gap in alignment, protocol and uncertainty. The intensity-versus-cycle curve is a clear and well-sampled trend.

**Claims affected.** D-03 to D-09, E-01.

**What would close it.** Tilt scan through alignment; linewidth fits; bare reference [C-003].

## Topic 5: Consistency between techniques

**What the paper does.** Compares a REXS diagram with an AC-susceptibility diagram (Fig. S9), and resonance with both.

**What standard practice requires.** The same histories, and stated boundary criteria.

**Assessment.** Gap. Histories differ; susceptibility boundaries are drawn without data points and the measurement is not in the methods section. Upper field near 155-160 mT agrees between the two.

**Claims affected.** E-01, E-02.

**What would close it.** Identical protocols and plotted boundary points.

## Topic 6: Availability and statistics

**What the paper does.** No data or code statement; one sample; no repeats stated.

**What standard practice requires.** Deposited data and a statement of repetition [core cards C-AVAILABILITY, C-STATISTICS].

**Assessment.** Gap.

**Claims affected.** All quantitative claims.

**What would close it.** A data deposit with raw S21 and CCD images.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | claim D-04; Topic 4 |
| P-3 | Uncertainties stated | departs | claim C-03; Topic 2 |
| P-4 | Uncertainties propagated | departs | claim C-07 |
| P-5 | Field and alignment calibration | departs | Topic 4 |
| P-6 | Bare control | departs | Topic 1 |
| P-7 | Alternatives measured | departs | claim C-04 |
| P-8 | Processing described, raw shown | complies | claim A-03; Topic 2 |
| P-9 | Robust to fit choices | not enough detail to tell | claim C-02 |
| P-10 | Tier-3 evidence strength | departs | claims C-04, F-02 |
| P-11 | Two methods per headline | departs | Topic 5 |
| P-12 | Conclusions match results | departs | claim F-02 |
| P-13 | Consistent values | departs | Topic 3; claim C-03 |
| P-14 | Numbers recompute | complies | claim C-06; claim C-07 assumption noted |
| P-15 | Figures match text | departs | claim C-08; Topic 3 |
| P-16 | Repeated panels declared | complies | no duplication seen in Figs. 2, S1 |
| P-17 | Samples and repeats | departs | Topic 6 |
| P-18 | Fit model assumptions | not enough detail to tell | Topic 2 |
| P-19 | Modes against bare behaviour | departs | claims B-02, C-04 |
| P-20 | Volume or thickness test | departs | claim C-04 |
| P-21 | Tilt control | departs | claim D-07 |
| P-22 | Probing depth | departs | claim E-01 |

## Effect on verdicts

No verdict changed.
