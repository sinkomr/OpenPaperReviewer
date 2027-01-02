# Extraction

## 1. Bibliographic header

- Title: Coupling of two individual magnon resonators via a superconducting microwave resonator operating in the strong coupling regime
- Authors as printed: Anoop Kamalasanan, Georg Schmidt, Seth W. Kurfman
- Venue: arXiv preprint (cond-mat.mtrl-sci), arXiv:2608.30454v1, submitted 31 Aug 2026; 6 pages, 4 figures. Publicly available.
- Notices: none found on the arXiv abstract page (opened 2026-12-26). No ancillary files listed.

## 2. Abstract (verbatim, from the PDF)

"We demonstrate coherent coupling of ferromagnetic resonance in two individual permalloy stripes via a superconducting coplanar waveguide resonator. The two stripes are placed on top of the resonator with an angle of 50◦ between their respective long axes. This alignment enables us to separately tune their ferromagnetic resonance frequency by exploiting their shape anisotropy by simply rotating the external bias magnetic field in the sample plane. Both individual ferromagnets exhibit strong coupling with the microwave resonator. This method avoids the use of local individual bias coils and facilitates the integration of similar experiments into planar device infrastructures."

The arXiv listing abstract has the same wording.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): mumax3 simulation of one Py stripe at 30 mT, phi = 0, 25, 50 deg. FFT peaks 5.638, 5.418, 5.258 GHz. Simulated 100 um x 14 um x 30 nm.
- Fig. 2 (p. 3): (a) microscope image; (b-d) S21 with fits: bare fr = 5.52 GHz, Q = 8134; one Py 5.518 GHz, Q = 1029; two Py 5.385 GHz, Q = 715.
- Fig. 3 (p. 4): one-stripe S21 maps, phi = 60, 25, 0, -25, -60 deg. Arrows labelled 2g_eff on the +/-25 deg panels: about 208 and 192 MHz (measured on a 300 dpi crop, +/- 10 MHz). Text values: g/2pi = 145 and 127.25 MHz; resonance fields 24.25 and 21.5 mT; phi = 0: gap about 280 MHz, g/2pi about 140 MHz.
- Fig. 4 (p. 4): two-stripe maps at (phi1, phi2) = (60,10), (45,-5), (25,-25), (5,-45), (-10,-60), (65,15), and a wide span at (25,-25). The image shows maps as panel (a) and the microscope image as (b); the caption says the reverse. Arrow on panel (d): about 300 MHz (+/- 10). Text value: g/2pi about 171.5 MHz.
- Eq. (1) (p. 2): C = 4 g_eff^2/(kappa gamma), about 97.

## 4. Methods

- Samples: the text lists three: a bare resonator, "one or two Permalloy stripes" on two further resonators (pp. 1-2). Data shown for all three (Fig. 2); Fig. 3 one stripe; Fig. 4 two stripes. Abstract and conclusion mention only the two-stripe arrangement and "both individual ferromagnets".
- Resonator: Nb(5 nm)/NbN(200 nm)/Nb(7 nm) on sapphire, lambda/2 CPW, zigzag; MgO (20 nm) spacer; Py stripes about 12 um (one-stripe) or 13 um (two-stripe) x 900 um x 30 nm; long axes at 50 deg.
- Measurement: VNA (Tektronix TTR506A), about 1.6 K, 0 dBm output, 20 dB attenuators before and after the device, about 2.5 dB cable loss; field from a vector magnet.
- Fits: "asymmetric complex resonator line-shape model" for Fig. 2 (p. 2).
- Magnon linewidth: 150 MHz FWHM "as determined from a control sample" (p. 2).
- Unstated: how g_eff was extracted from the maps; the control sample and its measurement; uncertainties; the field-sweep direction and history; demagnetization of the field between sweeps; number of devices per type.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

"openly available in Zenodo" at doi:10.5281/zenodo.22125983 (p. 5). The record was opened in this run: raw S21 text files for Figs. 2-4, mumax3 scripts and outputs for Fig. 1, plotting notebooks; CC BY 4.0. No data for the control sample were found in it.

## 7. Headline claims

1. Coherent coupling of FMR in two Py stripes through the SC CPW resonator (abstract), tier 2.
2. Field rotation tunes the two FMR frequencies differently/separately (abstract, conclusion), tier 1.
3. Both individual ferromagnets exhibit strong coupling (abstract, title), tier 2.
4. Both stripes can be tuned to one or to two resonance frequencies (conclusion), tier 1.
5. The method avoids local bias coils and facilitates planar integration (abstract), tier 1.

## 8. Open questions

- Q-1 (p. 2): Where is the control-sample measurement behind gamma/2pi = 150 MHz, and at what temperature, frequency and geometry?
- Q-2 (pp. 2-3): How were the g_eff values extracted, and with what uncertainty?
- Q-3 (p. 3): Why is g at phi = +25 deg (145 MHz) larger than the value at 0 deg (140 MHz) if coupling is largest at 0 deg?
- Q-4 (p. 4): Do the drawn 2g arrows match the quoted values?
- Q-5 (p. 3): Is the +/-25 deg difference due to the resonator layout or to a field-angle offset?
- Q-6 (p. 4): What is the second, small feature near 13 mT in the two-stripe maps?
- Q-7 (p. 4): Are there data at |phi1| = 50 and 55 deg?
- Q-8 (p. 3): Is sqrt(2) collective enhancement expected, and do the numbers show it?
- Q-9 (p. 2): Text cites Fig. 2(a) for the bare resonance, which is panel (b); caption of Fig. 4 swaps panels (a) and (b).

No text addressed to a reviewer or an AI system was found.
