# Phase 0: Extraction

## 1. Bibliographic header

- Title: Precise experimental investigation of the reflection properties caused by s-polarized evanescent waves and the Casimir puzzle
- Authors as printed: M. Dhital, G. L. Klimchitskaya, V. M. Mostepanenko, U. Mohideen
- Venue: arXiv cond-mat.mtrl-sci; listing gives journal reference Phys. Rev. A 114, 062805 (2026), doi:10.1103/3xtg-1bdt (record confirmed by identifier lookup)
- Identifier: arXiv:2611.25856v2 (9 Dec 2026). Publicly available.
- Notices: the arXiv listing shows none. The publisher landing page returned HTTP 403 in this run, so publisher-side notices were not checked there; the record lookup reported no correction or retraction.
- Reviewed version: arXiv v2 (the listing comment says typos were corrected "as in the published version"). The published version was not opened.
- Text addressed to a reviewer or AI system: none found.

## 2. Abstract (verbatim)

"We report a high-precision experiment on measuring the low-frequency magnetic field reflected from a metallic plate. This experiment is designed to give insight into why theoretical predictions of the fundamental Lifshitz theory using the standard response function to the electromagnetic waves are in contradiction with the data of numerous precision measurements of the Casimir force (the Casimir puzzle). To attain these ends, we measured the magnitude and phase of the lateral component of the magnetic field produced by an oscillating magnetic dipole and reflected from a metallic plate. These quantities are completely determined by the evanescent waves with the transverse electric (s) polarization. The obtained measurement data are compared with theoretical predictions using the standard Drude response function of the metal to the low-frequency electromagnetic waves. It is shown that there are both quantitative and qualitative disagreements with these predictions, so that in the region of low-frequency s-polarized evanescent waves the Drude response function is excluded by the data. Keeping in mind that just the s-polarized evanescent waves are responsible for the Casimir puzzle, our results highlight the causes for its emergence. It is emphasized that, in addition to the Casimir effect, searching for the adequate nonlocal response functions of metals to the evanescent waves is of utmost significance for many areas of physics as near-field optical microscopy, nanophotonics, surface plasmon polaritons, radiative heat transfer, and others."

The listing abstract is the same.

## 3. Figures, tables, equations

Page numbers are PDF pages.

- Eq. (5), p. 4: reflected lateral field at z = h, integral from k_d of k^2 J1(kx) R_s exp(-2h sqrt(k^2-k_d^2)).
- Eqs. (7)-(9), pp. 4-5: calibration; m_e,cal = (2.66±0.01)e-4 A m^2 at 190 mA; m_s,cal = (4.731±0.001)e-3; A_eff,e = (1.400±0.005)e-3 m^2; A_eff,s = (2.490±0.001)e-2 m^2; m_e = (2.98±0.02)e-3 A m^2 at I_peak = 2.13 A.
- Fig. 1, p. 3: geometry. Fig. 2, p. 5: setup. Fig. 3, p. 6: coil orientations for phase reference and measurement.
- p. 6 text: emf at h = x = 42 mm: 2173, 945, 707, 487, 381 nV at 50, 25, 20, 15, 12 Hz; after background subtraction 2152, 924, 686, 466, 360 nV.
- Fig. 4, p. 8: |B_x| vs x (42-62 mm) at 12, 15, 20, 25, 50 Hz and h = 42, 46, 50, 56, 62 mm, with Drude bands. Text p. 7: |B_x| = 203 nT at x = h = 42 mm, 12 Hz; 93 nT at x = h = 62 mm, 50 Hz.
- Fig. 5, p. 9: phase phi^(r) vs x for h = 42 and 62 mm (a-e), h = 50 mm (f). Data 12-33 deg; theory lines about 327-347 deg.
- Fig. 6, p. 10: Re B_x with Drude bands. Fig. 7, p. 11: Im B_x; data +19 to +109 nT, theory -20 to -125 nT.
- Eqs. (24)-(27), pp. 11-12: Fresnel and finite-thickness R_s, Drude permittivity; omega_p = 1.12e16 rad/s, gamma = 1.93e13 rad/s, sigma = 5.77e7 S/m.
- Eq. (28), p. 13: relative deviation |(B_th - B_expt)/B_expt|; "vary between 11% and 28%". Eq. (29), p. 14: same for Re, "between 7% and 26%".
- Fig. 8, p. 15: plasma and Drude bands at 50 Hz, h = 42 and 62 mm, with data; plasma deviation "reaches 58%".

Values read for this review: the data points of Figs. 4-7 were taken from the vector drawing commands of the PDF (pdftocairo -svg) and converted with the axis ticks. Check of the method: |Re + i Im| from Figs. 6-7 equals |B| from Fig. 4 within 0.01% at all 150 points, and the points quoted in the text are reproduced (203 and 93 nT).

## 4. Methods

- Emitter: commercial air coil, 85 turns, height 3.3 mm, radii 1.7/2.6 mm, R = 1.6 ohm, L = 24 uH, cooled by nitrogen vapor. Sensor: 500 turns of 40 AWG on a 5 mm ferrite rod, radii 1.6/2.7 mm (p. 4).
- Plate: 30x30x2.5 cm^3 oxygen-free copper on plastic blocks on an optical table (p. 3-4).
- Electronics: SR830 lock-in (reference sine drives a EuroPower EP2000 amplifier), Agilent 34411 ammeter (p. 4).
- Calibration: DC Gaussmeter (Lakeshore 460) fit to the on-axis dipole field; AC solenoid check of effective areas (pp. 4-5).
- Procedure: background 21 nV subtracted; phase zeroed with emitter axis parallel to sensor axis without the plate; emitter rotated 90 deg; sensor zeroed without plate; plate inserted (pp. 5-6). N = 10 readings at 15 s intervals, 1 s time constant (p. 7).
- Ranges: h = 42, 46, 50, 56, 62 mm; x = 42, 46, 50, 54, 58, 62 mm; f = 12, 15, 20, 25, 50 Hz (p. 7). 150 points.
- Errors: Student t at 67% with 10 readings; distances 0.2 mm (p. 7).
- Not stated: whether lock-in R (rms) values were converted to peak; the lock-in phase sign convention relative to exp(-i omega t); the AC calibration numbers; the direct-field reading in the reference configuration; any measurement on a second plate, at high frequency or with any other control of the absolute scale.

## 5. Supplementary material

None referred to; none in the arXiv listing.

## 6. Data and code availability

No statement found.

## 7. Headline claims

1. High-precision measurement of magnitude and phase (abstract). Tier 2.
2. These quantities are completely determined by s-polarized evanescent waves (abstract). Tier 1.
3. Quantitative disagreement with Drude (abstract, conclusions). Tier 3.
4. Deviations of 11-28% in magnitude (conclusions, p. 16). Tier 3.
5. Phase shows qualitative disagreement (conclusions). Tier 3.
6. Re and Im both positive, against the negative Im of Drude (conclusions). Tier 3.
7. Drude response excluded in this region (abstract). Tier 3.
8. This explains the cause of the Casimir puzzle (abstract, conclusions). Tier 3.

## 8. Open questions

- Q-1: Is the lock-in phase (lead positive for a sine reference) the same quantity as the phase of exp(-i omega t + i phi) used by the theory (p. 9)?
- Q-2: Why do the theory phases (327-347 deg) mirror the data (12-33 deg) about 0 deg (p. 9)?
- Q-3: Is a positive Im B_x compatible with a passive plate (p. 16)?
- Q-4: Were the plotted magnitudes background-subtracted, given that 381 nV, not 360 nV, gives 203 nT (pp. 6-7)?
- Q-5: Do the figures show 11-28% and 7-26% (pp. 13-14)?
- Q-6: How was the absolute calibration of the whole chain tested (pp. 4-5)?
- Q-7: Is 0.02% uncertainty on the sensor moment attainable from Gaussmeter readings at measured distances (p. 4)?
- Q-8: Does the plasma-model phase of zero disagree more with the data than Drude does, in the paper's own convention (p. 15)?
- Q-9: Has this wave region really not been probed before (p. 1)?
- Q-10: Can spatial nonlocality matter at wave numbers of order 1/h (p. 16)?
- Q-11: Section IV refers to Eq. (9) for the sensor effective area; it is in Eq. (8). Section VI calls Eq. (28) "(30)".
