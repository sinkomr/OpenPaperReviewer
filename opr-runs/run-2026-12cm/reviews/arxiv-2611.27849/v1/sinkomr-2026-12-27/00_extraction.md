# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Interaction and confinement effects for a 6Li2 condensate in a shaken lattice
- **Authors (as printed):** Yang-Hao Lee, Duc Trong Le, John Karnosh, and Colin V. Parker (Georgia Institute of Technology)
- **Venue / identifier:** arXiv:2611.27849v1 [cond-mat.quant-gas], submitted 20 November 2026; 21 pages. Publicly available.
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2611.27849v1), fetched in this run, lists v1 only and shows no withdrawal or other notice. No ancillary files are listed.

## 2. Abstract (verbatim, from the PDF text)

> A shaken optical lattice can form Floquet-engineered band structures. For a one-dimensional lattice, this method can hybridize the ground and first excited bands into a double-well dispersion. A molecular Bose-Einstein condensate (mBEC) loaded into this band bifurcates into two clusters at opposite quasimomenta, but short cluster lifetimes (2 ms to 3 ms) have limited earlier work. We improve our 6 Li mBEC experiment by aligning the lattice axis with the trap and using a multifrequency shaking sequence to counterdiabatically load into the double-well minima. Together, these improvements allow us to extend the experiment timescale beyond 10 ms. At these longer times the momentum distribution depends qualitatively on the confinement. With stronger confinement in the lattice direction, there is a peak in the momentum distribution at the Brillouin zone edge. Shaking-frequency spectroscopy confirms this zone edge population and shows it splits roughly equally between the ground and first excited bands. The longer lifetime also lets us ramp the magnetic field from 650 G, where molecules interact weakly, to 800 G, near the Feshbach resonance. As the interaction strengthens, the bifurcation weakens and disappears. We suggest that the increased molecular size causes this change.

The arXiv listing's abstract has the same content.

## 3. Figures and tables

No tables and no numbered equations. "Read" values are from the embedded panels or 300 dpi-class renders.

| Item | Page | Shows | Values that matter |
|---|---|---|---|
| Fig. 1 | 6 | Schematic of two-frequency loading with calculated dressed bands | Minima near ±0.135 hbar kL at 60 kHz and ±0.205 at 54 kHz (read, ±0.01) |
| Fig. 2 | 7 | TOF images (7 ms) vs t_shk = 1,2,3,4,6,8,10 ms; (a) 102 Hz, (b) 203 Hz | Scale 2 hbar kL = 344 um. Row-averaged profiles (this review) in figures/fig2_profiles.png: central peaks at abs(p) about 0.3–0.4; at abs(p) = 1 a falling curve (102 Hz) or shoulder/plateau (203 Hz, 6–10 ms) |
| Fig. 3 | 16 | Spectroscopy procedure: band schematic, baseline 5 ms, 4.9 ms + 0.1 ms at 88 kHz, difference | Boxes at abs(p) = 2–4 hbar kL |
| Fig. 4 | 17 | Spectroscopy maps, 84–144 kHz, two trap frequencies, calculated crossings | At 203 Hz the ridge runs from q about 0.43 (87 kHz) to about 1.16 (141 kHz), read to ±0.05 |
| Fig. 5 | 18 | Example Bragg differential image | 100 um scale bar |
| Fig. 6 | 19 | Trajectory fits for three sequences; in-situ images | d = −7.77±0.43, 10.01±2.11, 7.36±1.02 um; p0 = 0.386±0.012, 0.336±0.022, 0.214±0.012 hbar kL (printed in panels d–f) |
| Fig. 7 | 20 | Field sequence; TOF images for B = 650–800 G, t_shk = 6, 8, 10 ms | Ramp times 1.0, 3.2, 5.3 ms. Profiles (this review) in figures/fig7_profiles.png: a central dip is visible at 650, 700 and 750 G (6 and 8 ms), not at 800 G (6, 8 ms) |
| Fig. 8 | 21 | Two sequences after 800 G shaking: held at 800 G, or 800→650→800 G | rms y widths 149 and 166 um (text p. 10); hbar kL = 172 um |

## 4. Methods (as stated)

- **Sample:** 6Li2 mBEC, lattice holds "about 22 000 molecules with a condensate fraction of 0.41"; T "about 160 nK" (p. 3). One sample type throughout.
- **Traps:** 1070 nm crossed dipole trap for evaporation, transfer to 1064 nm single-frequency perpendicular trap; frequencies (x, y, z) = (204, 47, 203) Hz; weaker setting z = 102 Hz, x reduced proportionally (p. 5).
- **Lattice:** V0 about 1.9 ER, a = 532 nm; returning beam phase modulated by IQ modulator; in-phase 0.3 V, quadrature 0.330 V peak-to-peak; theta_max/2pi about 0.16 (p. 3).
- **Loading:** f_shk = 60 kHz for 0.2 ms, ramp to 54 kHz in 0.2 ms (p. 5).
- **Imaging:** absorption after TOF (7 ms; up to 3 ms for Bragg), field ramped to 800 G about 3 ms into the 7 ms TOF (Fig. 7 sequences).
- **Spectroscopy:** 4.9 ms shaking, then 0.1 ms at a new frequency (84–144 kHz); difference from a 5 ms baseline.
- **Bragg:** fits to TOF >= 1 ms; jackknife errors (Fig. 6).
- **Field sequences:** 650 G start; ramp to 700/750/800 G in 1.0/3.2/5.3 ms; z and x trap ramped 203→181 Hz during the second shaking stage (pp. 9–10).
- **Left unstated:** number of repeats per image or profile; frequency step and repeats in Fig. 4; lattice-depth calibration; Bragg pulse duration and depth; fit model behind d and p0; hold time at 800 G before release in Fig. 8(a) and total times in Fig. 8(b); shaking during the Fig. 8 ramps; whether the returning-beam power is stabilised against the IQ amplitude change; any potential acting during TOF.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Multifrequency sequence counterdiabatically loads the double-well minima | Abstract, Sec. I, II | 2 |
| 2 | Lifetime extended beyond 10 ms | Abstract, Conclusion | 2 |
| 3 | Trap alignment and two-stage shaking made this possible | Abstract, Conclusion | 2 |
| 4 | Momentum distribution depends on confinement | Abstract | 2 |
| 5 | Stronger confinement gives a peak at the zone edge | Abstract | 2 |
| 6 | Spectroscopy confirms zone-edge population | Abstract | 2 |
| 7 | It splits roughly equally between bands 0 and 1 | Abstract | 2 |
| 8 | Bifurcation weakens and disappears with interaction strength | Abstract | 2 |
| 9 | Heating cannot account for the fading | Sec. III, Conclusion | 2 |
| 10 | Interaction strength before release decides survival | Conclusion | 2 |
| 11 | Increased molecular size causes the change | Abstract | 2 |

## 8. Open questions

- Q-1 (p. 7): Is there a local maximum at abs(p) = hbar kL in a line profile, or a shoulder?
- Q-2 (p. 9, Fig. 7): Is the 750 G split at 6 ms faint compared with 650 G?
- Q-3 (p. 10): Can collisions during expansion at the release field explain the field dependence?
- Q-4 (p. 8): Is the "roughly equal" band split measured anywhere?
- Q-5 (p. 7, Fig. 6): Does 3k* match the zone edge where the edge feature is seen?
- Q-6 (p. 9, Fig. 6): Do the three |d| values differ beyond their errors?
- Q-7 (p. 5): What data show reduced oscillation or loss from the second shaking stage, and survival to 12 ms?
- Q-8 (Figs. 2, 8): Why is hbar kL = 172 um when free flight for 7 ms gives 218 um?
- Q-9 (p. 10): How long was the Fig. 8(a) cloud held before release?
- Q-10 (Fig. 8 caption): Profiles "averaged along the x axis" — x is the imaging direction.
- No text addressed to a reviewer or an AI system was found.
