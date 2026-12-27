# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Broadband emitter localization and prefabrication two-photon interference from InAs/InP quantum dots monolithically grown on an InGaAsP/InP distributed Bragg reflector
- **Authors (as printed):** Paweł Mrowiński, Jan Śmigiel, Mikołaj Badura, Beata Ściana, Wojciech Kijaszek, Emilia Zięba-Ostój, Paweł Holewa, Marcin Syperek
- **Server:** arXiv, cond-mat.mes-hall
- **Identifier:** arXiv:2610.30905v1, submitted 22 Oct 2026; 13 pages; publicly available
- **Notices:** abstract page (https://arxiv.org/abs/2610.30905v1) shows no withdrawal, correction or newer version, and no ancillary files.

## 2. Abstract (verbatim, from the PDF)

"We demonstrate a monolithic telecom C-band single-photon platform based on low-density InAs/InP quantum dots grown on an InGaAsP/InP distributed Bragg reflector, with simulated upward light-extraction efficiency exceeding 10% within the 40 nm spectral band. Enhanced light extraction is crucial for wide-field photoluminescence imaging, enabling approximately 3 nm statistical centroid-localization precision of QD emitters due to improved signal-to-noise ratio. The identified charged exciton emitting at 1549.5 nm exhibits single-photon emission purity up to 94.7%, validated by a raw peak-area integration under pulsed quasi-resonant excitation. Under these conditions, photons emitted sequentially from the unprocessed planar structure reveal a raw two-photon interference visibility of 51% of the photon wave packet within the 2 ns time window and 41% over a 4 ns integration window, all without Purcell enhancement typical for cavity-embedded emitters. Combining broadband extraction, high photon coherence, and emitter preselection on a native III-V wafer, this architecture paves the way for marker-based deterministic fabrication of high-quality monolithic nanophotonic devices."

The arXiv listing abstract has the same wording.

## 3. Figures, tables, equations

- **Fig. 1 (p. 4).** (a) Layer schematic and cross-section SEM; (b) AFM of the uncapped surface QD layer and height histogram (about 30 dots, counted from the histogram). Printed: a ≅ c = 71.8 nm, b ≅ d = 85.3 nm, H = 18.2 nm. Text (p. 3-4): 114.3±1.6 / 121.7±1.6 nm (InGaAsP / InP, SEM), density 1.3×10⁸ cm⁻², height 18.2 nm (s.d. 1.0 nm), lateral 85±5 and 72±5 nm.
- **Fig. 2 (p. 5).** (a) Measured room-temperature reflectivity relative to a silver mirror, peak about 99% at about 1.53 µm; stopband about 1.50-1.58 µm. (b) 3D-FDTD reflectivity, plateau about 1.50-1.62 µm. (c) Ensemble PL (peak about 1.572 µm) and one single-dot µPL spectrum at 5 K whose strongest line is at 1.558±0.002 µm (read from the 600 dpi panel). (d) Simulated extraction efficiency: peak 0.127 at 1.574 µm, 0.10 at 1.550 µm; ≥0.10 over about 1.550-1.598 µm (±0.003). (e) Simulated field map. Text p. 4: stopband centre 1542 nm, width about 70 nm, offset from simulation about 15 nm, PEE about 13% at 1573 nm, about four times bulk InP, about 10% at 1549 nm.
- **Fig. 3 (p. 6).** (a) Wide-field PL setup. (b) 80×64 µm² image through a 1550/12 nm filter with a box labelled 10×10 µm². (c) Spot (about 50×50 px) and 2D Gaussian fit, centroid 21.73(2), 25.60(2) px. Text p. 5-6: FWHM 9.9±0.1 and 9.6±0.1 px (about 1.25 µm), 125 nm/px, centroid uncertainty 0.02 px (2.5 nm), quoted "approximately 3 nm"; ±60 nm overall offset accuracy (SI only).
- **Fig. 4 (p. 7).** (a) µPL at 0.1 and 5 µW with polarization insets (X: S = 70 µeV; X-: S ≈ 0); lines at about 1540 (X), 1546.3 (XX), 1549.4 (X-), 1551.2 (XX-) nm. (b) HBT for non-resonant (label 92%), CW (94%) and quasi-resonant (95%) excitation; red traces are long-delay histograms (+125 or +131 ns); in the quasi-resonant panel the centre is magnified ×4, and the adjacent (±13 ns) peaks are several times higher than the +131 ns peaks. (c) top: HOM histogram with fit (V0 = 0.94(8), T1 = 1.3(2) ns, T_HOM = 0.6(2) ns); bottom left: TRPL (X-: τ1 = 1.2, τ2 = 3.6; X: 2.8, 2.8; XX-: 0.9, 2.2); bottom right: integrated visibility against window, 94% (fit) at 0, 51% at 2 ns, 41% at 4 ns, flat about 40% to 10 ns. (d) HOM histograms, parallel and orthogonal, centre magnified ×2, "V_TPI,raw = 51% (Δt: 2 ns)"; the dashed window drawn spans about 3.0±0.2 ns. The caption names a panel (e) TRPL and describes (c) as the fit; the image has no (e) label.
- **Table 1 (p. 9).** C-band TPI visibilities. This work: V2ns = 51(1)%, V4ns = 41(1)%, T1 1300 ps, ΔE 44.2 µeV, Purcell 1, X-. Others: [31] 91.7(2)% (3 ns); [47] 71.9(2)% (3 ns); [46] 35% (4 ns); [50] 34.9% / 10.4% (fit); [43] 19.3% (fit); [51] 8.1% (fit); [52] 14.4% (fit).
- **Equations (p. 8).** C_TPI(τ) = A(exp(−|τ|/T1) − V0 exp(−2|τ|/T_HOM)); V_HOM = 1 − A∥(Δt)/A⊥(Δt). g²(0) = A(0,2ns)/A(10,2ns) = 0.059±0.002 with u = g²(0)(1/A(0) + 1/A(10))^½ (p. 8).

## 4. Methods

- **Sample:** one MOVPE wafer: InP(100); 20.5-pair InGaAsP/InP DBR (nominal 112.9 / 122.3 nm, InGaAsP In0.7Ga0.3As0.64P0.36, n = 3.432, InP n = 3.169); InP spacer 181 nm; buried InAs QDs; InP cap 247 nm; uncapped InAs QD layer on top. Sample lists: abstract "low-density InAs/InP quantum dots grown on an InGaAsP/InP distributed Bragg reflector"; Experimental p. 3 the same single structure; Summary p. 9 the same. One emitter supplies all quantum-optics data (p. 6-8); p. 6 says a similar spectral pattern was found in multiple other QDs (not shown).
- **Reflectivity:** room temperature, silver-mirror reference. **PL:** closed-cycle cryostat about 5 K; in-cryostat 100×, NA 0.7; InGaAs camera 640×512, 15 µm pixels; 800 ms; 640 nm excitation (Fig. 3 caption); 805 nm CW for µPL; fibre-coupled, 0.3 nm tunable filter, two SNSPDs.
- **Excitation for correlations:** (i) 805 nm pulsed 80 MHz; (ii) CW 1536 nm; (iii) pulsed 1460 nm, 76.34 MHz.
- **HOM:** fibre Mach-Zehnder, electronic polarization control on the delayed arm, delay matched to 1/f_rep (about 13.1 ns).
- **Analysis:** raw histograms, no background or response deconvolution; 2 ns windows (bins −1 to +1 ns); HOM fit model above.
- **Left unstated:** histogram bin width, detector and system timing jitter, acquisition times and total counts per histogram, whether parallel and orthogonal histograms have equal acquisition or are normalized, beam-splitter ratios and classical interference visibility, excitation power and pulse width, TRPL excitation and fit function, numerical aperture and solid angle used for the simulated extraction efficiency, FDTD settings, origin of the 44.2 µeV linewidth, number of dots measured.

## 5. Supplementary material

Referred to: Sec. A2 (Fig. S1, design, Purcell factor, bulk comparison), A3 (imaging), A4 (localization, Fig. S3, ±60 nm), A5 (extended µPL, HBT, Fig. S5), A7 (SEM thicknesses, Fig. S7). None supplied: not in the 13-page PDF, no arXiv ancillary files, no published version known. The headline values are printed in the main text; the SI-only items (Purcell factor, bulk-InP comparison, alignment accuracy, power series) cannot be checked.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Monolithic C-band single-photon platform on InGaAsP/InP DBR (Abstract, Summary). Tier 2.
2. Simulated upward extraction above 10% within a 40 nm band, about 13% peak, four times bulk (Abstract, p. 4, Summary). Tier 1.
3. Enhanced extraction is crucial and enables about 3 nm centroid precision (Abstract, p. 5-6, Summary). Tier 2.
4. X- purity up to 94.7%, raw g²(0) = 0.059 (Abstract, p. 8, Summary). Tier 2.
5. Raw HOM visibility 51% (2 ns) and 41% (4 ns) without Purcell enhancement (Abstract, p. 8, Summary). Tier 2.
6. Among the highest raw full-wavepacket visibilities for unprocessed planar InAs/InP C-band dots (p. 3, Summary). Tier 3 (claim of record).
7. Platform paves the way for deterministic monolithic fabrication (Abstract, Summary). Tier 2.

## 8. Open questions

- Q-1 (p. 1, 7, 8): How does "purity up to 94.7%" follow from g²(0) = 0.059, and why does Fig. 4b print 95%?
- Q-2 (p. 8): Are the fitted V0, T1, T_HOM consistent with an integrated visibility of 41%?
- Q-3 (p. 8, Fig. 4b): Are the stated uncertainties on g²(0) and V compatible with the counts in the histograms?
- Q-4 (p. 8, Fig. 4b): Is 131 ns far enough to remove blinking from the g²(0) denominator?
- Q-5 (p. 4-5, Fig. 2c): Why is the single-dot spectrum in Fig. 2c near 1558 nm when the text gives 1549 nm?
- Q-6 (p. 6): Is the X to X- separation 5.5 meV for 1540 and 1549.5 nm?
- Q-7 (p. 8-9): Do the reference numbers in the comparison sentences point to the works described?
- Q-8 (p. 10-13): Why are several references listed twice?
- Q-9 (p. 6): Does a 12 nm band-pass filter centred at 1550 nm pass 1540-1552 nm lines, and where is XX data for the polarization statement?
- Q-10 (p. 5, Fig. 3): 10×10 µm² box against the 50×50 px (6.25 µm) fit region.
- Q-11 (p. 1, 5): Is there any comparison without a DBR that shows the DBR is needed for nm precision?
- Q-12 (p. 4): Is 13% extraction consistent with the layer stack, and into what collection angle?
- Q-13 (p. 9): What measurement gives ΔE = 44.2 µeV?
- Q-14 (Fig. 4d): Is the orthogonal central peak of the size expected for a one-period delay?

No text addressed to a reviewer or AI system was found.
