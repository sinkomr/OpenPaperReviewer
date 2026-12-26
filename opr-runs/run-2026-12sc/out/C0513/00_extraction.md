# Phase 0: Extraction

## 1. Bibliographic header

- Title: "Self-resonance effects for intrinsic Josephson junctions in Nd2-xCexCuO4 films"
- Authors as printed: T. B. Charikova, V. N. Neverov, M. R. Popov, S. D. Popov, N. G. Shelushinina
- Server: arXiv:2606.29364v1 (listing comment: "17 pages, 5 figures, 5 tables"; the PDF has 21 pages). Publicly available.
- Notices: none found on the arXiv abstract page (read 2026-12-26). No ancillary files listed.

## 2. Abstract (verbatim)

"To detect Josephson self-resonances, we used an original method, namely, studying the voltage Uy at the Hall contacts in the Nd2-xCexCuO4/SrTiO3 film, where the CuO2 planes are aligned along the longest side of the sample, perpendicular to the substrate. It is argued that the observed Uy(j) oscillations are a set of Fiske steps in a layered superconductor system, indicating the manifestation of the ac-Josephson effect in a multilayer superconductor Nd2-xCexCuO4 with a significant number of intrinsic Josephson junctions."

The listing abstract matches.

## 3. Figures, tables, equations

- Fig. 1 (p.2): schematic single SIS junction.
- Fig. 2 (p.7): Hall-bar geometry, vortex sketch. j along x (ab), B along z (normal to substrate), c along y.
- Table 1 (p.7): x=0.145, L=4300 um, w=800 um, s=0.6 nm, lambda_c=450 nm, lambda_ab=25 nm, gamma=18, d=50.6 nm, lambda_J=100±5 um. Tc=15.7 K (text p.6).
- Fig. 3 (p.8): Uy(j), j from -0.59 to +0.59 mA, B = -3, -3.5, -4, -4.5, -5, -9 T, 4.2 K. Read from the 350 dpi crop, at |j|≈0.59 mA (±1 mV): +j: -3T ≈0.6, -3.5T ≈4, -4T ≈12, -4.5T ≈22, -5T ≈36, -9T ≈41 mV. Jumps at -5 T (negative j) up to ≈12 mV; at -9 T ≈2-4 mV.
- Fig. 4a (p.9): B = 3, 3.5, 4 T (no sign in legend), j+ and j- against |j|. At 0.587 mA (±0.1 mV): 3T j+ 0.25, j- 0.40; 3.5T j+ 2.8, j- 0.1; 4T j+ 9.0, j- 2.5.
- Fig. 4b (p.9): B = -3 T, j+ and j-, 31 points at 0.0196 mA spacing. j+ maximum 0.91 mV, j- maximum 0.43 mV (±0.01).
- Table 2 (p.9): five periods 4.25, 5.1, 6.4, 8.5, 12.7 ×10^-5 A with assignments (N,1), SL, (0,1), (N,2), (0,2)/(N,3).
- Table 3 (p.10-11): assignments per field and current direction. Fig. 5 (p.11) plots the same.
- Table 4 (p.12): periods in volts, 6.4, 7.7, 9.6, 13, 19 ×10^-4 V, from dU = Ryx dj with Ryx = (15.0±2.5) ohm.
- Table 5 (p.14): published Fiske-step works with junction numbers.
- Eqs. (1)-(10) theory; (11) UH = [Uy(B)-Uy(-B)]/2; (12) dUH = Neff cbar Phi0 / 2L.
- p.10: c0=5.4e-3 c = 1.62e6 m/s, cN = 1.14e6 m/s from t=s=6 Å, lambda_ab=250 Å, eps=10. Bi-2212 comparison cN=0.83e-3 c.
- p.12: Neff ~10^4. p.14: N (>10^4).
- Appendix 1 (p.17-19), Fig. A1, Eqs. (A1)-(A3): Uy = Ryx jx + Ryy jy; misorientation ≤0.6 degrees; rho_c/rho_ab = 400; UR ≈60% of Uy.
- Appendix 2 (p.20-21): Figs. A2-A4, processing at -3 T: spline, subtraction of a "monotonous part", FFT, IFFT. Fig. A4 insets (|FFT| against 1/dj in mA^-1), marker spacing measured at 2.04±0.02 mA^-1 in both insets. j+ local maxima ≈4, 16, 24 mA^-1; j- ≈4, 8, 12, 20, 27 mA^-1 (±1).

## 4. Methods

- One sample: epitaxial Nd2-xCexCuO4/SrTiO3 (110), x=0.145, c axis in the substrate plane along the short side, Hall bridge. Growth by reference [30].
- Sample lists: Sec. 3 "The sample is an epitaxial Nd2-xCexCuO4/SrTiO3 film"; the abstract and Conclusions speak of one film. Sec. 3 also says "manufactured epitaxial films". All data are for one film.
- Oxford Instruments solenoid to 9 T; T = 1.7 and 4.2 K stated (only 4.2 K data shown). Voltage read "at a constant current by reversing its sign and at the two orientations" of B.
- Analysis: interpolation by a continuous curve, subtraction of a monotonic part, FFT per field and current sign.
- Not stated: film thickness, contact spacing, voltage noise, settling time, number of repeats, temperature stability, form of the monotonic background, fit range, window, zero padding, peak-selection rule, significance threshold, frequency resolution, any data for B+ (needed for UH), c-axis XRD for this film, R(T).

## 5. Supplementary material

None referred to. References [31], [32] (Russian, one in press) carry details of jc(B), Ryx and UR; not available to this review.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Uy(j) oscillations are Fiske steps (abstract; Concl.). Tier 3.
2. They indicate the ac Josephson effect in multilayer NCCO (abstract; Concl.). Tier 3.
3. Uy(j) shows clearly defined oscillations (Concl.). Tier 2.
4. A very limited set of five periods (p.9). Tier 2.
5. Periods independent of magnetic field (Concl.). Tier 2.
6. A very limited number of resonant modes, c0, cN, cSL (Concl.). Tier 3.
7. Phase-locked state across a large stack (Concl.; p.14). Tier 3.

## 8. Open questions

- Q-1: Do the five periods come from the plotted spectra, or from the FFT grid? (p.9, p.21)
- Q-2: Do the Fig. A4 maxima at -3 T match Table 3 at 3 T? (p.10, p.21)
- Q-3: Is any periodicity in Fig. 4b distinguishable from noise? (p.9)
- Q-4: Is Ryx = 15 ohm compatible with the Fig. 3 and 4 voltages? (p.12)
- Q-5: Why is dc junction voltage taken as UH and not the measured Uy? (p.13)
- Q-6: Does Eq. (12) with the stated inputs give Neff ~10^4? (p.12)
- Q-7: Is lambda_ab = 25 nm right for NCCO? (p.7, p.10)
- Q-8: Is lambda_J = 100 um consistent with gamma*s? (p.7)
- Q-9: Does vortex motion along c give a voltage along y? (p.7)
- Q-10: Do Fig. 5 and Table 3 agree? (p.10-11)
- Q-11: Does the jump amplitude grow with B? (p.8)
- Q-12: Why is there no B+ data, although Eq. (11) needs it? (p.10)
- Q-13: Table 5 cites reference numbers that are offset, and a [34] that is not in the list. (p.14)

No text addressed to a reviewer or AI system was found.
