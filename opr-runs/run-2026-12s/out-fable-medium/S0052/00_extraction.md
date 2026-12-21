# Phase 0: Extraction

Review mode: standard. The intake question was not asked because the run is automated (see `prompt.md`).

## 1. Bibliographic header

- **Title:** Resonantly Enhanced Phonon Transport by Magnon Pumping in a Ferromagnetic/Piezoelectric Bilayer
- **Authors as printed:** André José, Carlos Eduardo, Adrielson Dias, José Araújo, and José Holanda
- **Venue:** arXiv preprint, cond-mat.mes-hall (cross-lists cond-mat.mtrl-sci, physics.app-ph, quant-ph)
- **Identifier:** arXiv:2609.27101
- **Version reviewed:** v1, submitted 22 Sep 2026 (PDF of 13 pages, downloaded 2026-12-21 from https://arxiv.org/pdf/2609.27101v1)
- **Publicly available:** yes
- **Notices on the landing page** (https://arxiv.org/abs/2609.27101v1, opened in this run): no withdrawal, correction or retraction notice; no comments field, journal reference or DOI; no ancillary files.

## 2. Abstract (verbatim, from the PDF)

> We report the first experimental observation of resonantly enhanced propagating phonon transport induced by magnon pumping in a ferromagnetic/piezoelectric bilayer. Surface acoustic waves (SAWs) generated in a 128° Y-cut LiNbO3 delay-line device resonantly excite magnetization dynamics in an adjacent Co film through magnetoelastic coupling. The enhancement of the transmitted acoustic signal occurs exclusively when the SAW frequency satisfies the ferromagnetic resonance (FMR) condition predicted by the Kittel dispersion, providing a direct experimental fingerprint of resonant magnon–phonon coupling. A systematic comparison between the Co/LiNbO3 bilayer and the bare LiNbO3 substrate demonstrates that the observed transmission enhancement originates solely from the dynamic interaction between propagating phonons and coherent magnetization precession. Furthermore, measurements performed at different SAW harmonics reveal that only the harmonic satisfying the FMR condition produces a measurable enhancement, confirming the frequency-selective nature of the phenomenon. These findings establish an efficient mechanism for transferring energy from magnons to propagating phonons and provide a new strategy for actively controlling coherent acoustic transport in hybrid spintronic, straintronic, and quantum phononic platforms.

The abstract on the arXiv listing is the same text (with TeX markup for 128°, LiNbO3; "ferromagnetic resonance condition" without the "(FMR)" abbreviation; "magnon-phonon" with a hyphen).

## 3. Figures, tables and equations

The paper has four figures, no tables and no numbered equations. Two relations appear inline. Plot values below were read from the embedded figure images extracted at native resolution and enlarged, and from pages rendered at 300 dpi.

- **Fig. 1(a), p. 4.** Optical micrograph and schematic of the device. The micrograph labels the gap between the two IDTs "4.2 mm"; the Co film fills almost all of that gap. The field H is drawn at an angle θ to k_SAW; no value of θ is printed in the figure, caption or text.
- **Fig. 1(b), p. 4.** "Transmission S21 (dB)" against frequency, 0 to 4 GHz, vertical axis 0 to 24 dB. Six peaks labelled 1st, 3th, 5th, 7th, 9th, 11th at 0.32, 0.96, 1.61, 2.24, 2.88 and 3.52 GHz (each ± 0.03 GHz), i.e. odd multiples of 0.32 GHz. Peak heights about 16.2, 13.2, 11.2, 10.5, 9.2 and 7.7 dB (± 0.4 dB) above a baseline drawn at 0 dB. All values on the axis are positive.
- **Text, p. 3:** IDT finger width w and spacing g of 4 μm, λSAW = 2(w+g) = 16 μm; delay line length 4.2 mm; Co film 4 × 4 mm², "separated from the nearest IDTs by approximately 1 mm"; time gate "centered at 145 ns with a width of 45 ns".
- **Fig. 2(a), p. 5.** "FMR Signal (a. u.)" against field, about −50 to 540 Oe, annotated "3.52 GHz". One dip with its minimum at 218 ± 5 Oe. Full width at half depth read as 130 ± 20 Oe (half-depth crossings near 146 and 279 Oe). The dip is asymmetric and there is a smaller feature near 375 Oe. Only data points are drawn; no fit curve is visible although the caption says "The solid curve corresponds to a Lorentzian fit". No vertical scale.
- **Fig. 2(b), p. 5.** Five points and a curve. The vertical axis is labelled "FMR Signal (a. u.)" with ticks 0 to 9; from the text it is the frequency in GHz. Points at (220, 3.5), (450, 5.0), (630, 6.0), (815, 7.0), (1040, 8.0) (Oe ± 10, GHz ± 0.1). The first point is boxed and annotated "220 Oe". The curve runs from the origin to about 8.7 GHz at 1200 Oe. No error bars.
- **Inline relation, p. 5:** Kittel equation f = γ√(H(H + 4πMeff)), γ fixed at 2.8 GHz/kOe, 4πMeff = 6900 G.
- **Inline relation, p. 5:** ΔH = ΔH0 + (α/γ)f, stated as what a damping analysis would use; no such analysis is done.
- **Inline relation, p. 6:** P = 10^(Transmission in dB/10).
- **Fig. 3(a), p. 7.** 3D surface: "Transmission S21 (dB)" (0 to 16) against frequency (3.4 to 3.7 GHz) and field (ticks 160, 240, 320 Oe) for Co/LiNbO3. A ridge along the field axis centred near 3.5 GHz, about 10 dB high at the ends of the field range, rising in a broad hump to about 12.5 dB (± 1 dB) near the middle of the field range. The hump extends over several tens of Oe. A blue line with markers runs from the top of the hump down the high-frequency flank to the 3.7 GHz edge; its field coordinate cannot be read from the perspective plot.
- **Fig. 3(b), p. 7.** Same axes for bare LiNbO3: a ridge of constant height, about 10 dB (± 1 dB), with no visible field dependence.
- **Fig. 3(c), p. 7.** "Transmission ΔS21 (dB)" on the same axes: a floor at 0 dB, a wide low plateau and a small raised region of about 2 to 3 dB near the centre.
- **Fig. 4, p. 9.** "Transmission ΔS21 (dB)" (0 to 8) against field (about 10 to 300 Oe). Three traces: 7th harmonic (orange) from 30 to 121 Oe, 9th (blue) from 121 to 201 Oe, 11th (red) from 170 to 290 Oe. The 7th and 9th traces stay within about ± 0.1 dB of 0 dB. The 11th has one peak of 3.8 ± 0.1 dB at 221 ± 2 Oe, with feet at 212 and 228 Oe and a full width at half maximum of about 10 ± 3 Oe; outside the peak it lies at 0 dB within about ± 0.05 dB. Dashed arrows labelled "7th", "9th" and "11th" stand at 92 ± 3, 150 ± 3 and 221 ± 2 Oe. A vertical label reads "Phononic Pumping".

## 4. Methods (as stated)

- **Substrate:** "128° Y-cut, X-propagating LiNbO3" (p. 2).
- **Film:** Co, 60 nm, 4 × 4 mm², DC magnetron sputtering, substrate temperature 600 K, base pressure 3 × 10⁻⁷ Torr (p. 3).
- **IDTs:** aluminium, 60 nm, finger width and spacing 4 μm, λSAW = 16 μm (p. 3).
- **Delay line:** 4.2 mm; Co film at the centre, about 1 mm from the nearest IDTs (p. 3).
- **SAW measurement:** vector network analyzer, S21, time gate centred at 145 ns, width 45 ns (p. 3); field in the film plane at angle θ to k_SAW (p. 3); field swept "around the resonance condition" (p. 6).
- **FMR:** "conventional broadband microwave ferromagnetic resonance measurements" at several frequencies; resonance field from a Lorentzian fit; Kittel fit with γ fixed (p. 4 to 5).
- **Reference:** "a reference LiNbO3 substrate without the ferromagnetic layer under identical experimental conditions" (p. 6).
- **Processing:** dB converted to linear, reference subtracted from bilayer, difference "represented in logarithmic units exclusively for visualization purposes" (p. 6).

Lists of samples, each time one is given:

- Abstract: "an adjacent Co film", "the Co/LiNbO3 bilayer and the bare LiNbO3 substrate".
- Methods (p. 2 to 3): one "Co/LiNbO3 hybrid structure"; "The Co film, with a thickness of 60 nm".
- Results (p. 6): "the Co/LiNbO₃ bilayer and a reference LiNbO3 substrate without the ferromagnetic layer".
- Conclusion (p. 10): "a hybrid Co/LiNbO₃ ferromagnetic/piezoelectric bilayer" and "the reference LiNbO3 substrate".

Data are shown for one Co/LiNbO3 device (Figs. 1b, 3a, 3c, 4, by implication), one bare LiNbO3 delay line (Fig. 3b) and one Co film in FMR (Fig. 2). Whether the film in Fig. 2 is the film on the device is not stated.

Left unstated:

- the value of θ;
- which device Fig. 1(b) belongs to (bilayer or bare);
- the number of devices, films and repeat sweeps;
- the number of IDT finger pairs, the aperture, and the input power;
- the SAW velocity and the measured fundamental frequency as numbers;
- the reference level of the dB axes (all plotted S21 values are positive);
- the FMR linewidth as a number, and the FMR setup (waveguide, field orientation, detection);
- the field range and step of each harmonic's sweep, and why the three harmonics are plotted over different field ranges;
- the noise level and any uncertainty on any quantity;
- how the bare-substrate device was matched to the bilayer device;
- the exact formula for ΔS21 in dB;
- whether the field sweeps were repeated in both sweep directions.

## 5. Supplementary material

None supplied, none on the arXiv listing, and the main text refers to none.

## 6. Data and code availability

"Data will be made available on reasonable request." (p. 10). No repository, no code.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Resonantly enhanced propagating phonon transport in Co/LiNbO3, driven by SAW-induced FMR, has been demonstrated | Abstract 1; conclusion, p. 9 | 3 |
| H2 | SAWs resonantly excite magnetization dynamics in the Co film through magnetoelastic coupling | Abstract 2 | 2 |
| H3 | The enhancement occurs exclusively when the SAW frequency satisfies the Kittel FMR condition, a fingerprint of magnon–phonon coupling | Abstract 3 | 3 |
| H4 | The bilayer/bare-substrate comparison shows the enhancement originates solely from phonon–magnetization interaction | Abstract 4 | 3 |
| H5 | Only the harmonic satisfying the FMR condition produces an enhancement | Abstract 5; Fig. 4 | 2 |
| H6 | An efficient mechanism for transferring energy from magnons to propagating phonons is established | Abstract 6 | 3 |

## 8. Open questions

- Q-1 (p. 3): The gate is centred at 145 ns with a width of 45 ns, and the delay line is 4.2 mm long. Does a surface wave cross 4.2 mm in that time?
- Q-2 (p. 3, Fig. 1b): λSAW is given as 16 μm and the fundamental sits at 0.32 GHz. What velocity does that imply, and is it the Rayleigh velocity of this cut?
- Q-3 (p. 3): A 4 × 4 mm² film with about 1 mm to each IDT needs about 6 mm. How does that fit a 4.2 mm delay line?
- Q-4 (p. 3, Fig. 1a): What is θ? The text says the geometry "maximizes" the interaction without giving it.
- Q-5 (Fig. 1b, 3): Why are all S21 values positive in dB for a passive device, and what is the reference level?
- Q-6 (Fig. 1b vs Fig. 3): Is the 11th-harmonic peak height the same in Fig. 1(b) (about 7.7 dB) and in Fig. 3 (about 10 dB)?
- Q-7 (p. 5): 4πMeff = 6900 G is given without uncertainty. How does it compare with the magnetization of Co, and do refs [27-30] supply it?
- Q-8 (Fig. 2a caption): The caption mentions a solid Lorentzian fit curve. Is one shown? What is the linewidth?
- Q-9 (Fig. 2b): The vertical axis is labelled "FMR Signal (a. u.)". Is it the frequency?
- Q-10 (Fig. 4, p. 8 to 9): With the paper's own Kittel parameters, at what fields would the 7th and 9th harmonics be resonant, and do those fields lie inside the ranges plotted for them?
- Q-11 (Fig. 4 vs Fig. 2a): Is the width of the transmission peak comparable with the FMR linewidth?
- Q-12 (Fig. 4 vs Fig. 3a): Does the field width of the enhancement agree between the 3D map and the line cut?
- Q-13 (p. 6, Fig. 4): If ΔS21 is a difference of linear transmissions shown in dB, how does the baseline come to lie at 0 dB with excursions below it?
- Q-14 (p. 6 to 7): The transmitted signal rises at resonance. Earlier SAW-FMR work reports absorption. Where does the extra transmitted power come from in a passive film driven only by the SAW?
- Q-15 (p. 7): Does a bare-substrate reference exclude electromagnetic coupling to the Co film's own FMR?
- Q-16 (p. 2, ref. [12]): Ref. [12] is titled "Phonon transport controlled by ferromagnetic resonance". Is the claim of a first observation compatible with it?
- Q-17 (p. 1 to 2, references): Do refs [16]–[24] and [26]–[30] concern what they are cited for? Refs [16] and [17] are the same work, as are [23] and [29].
- Q-18 (p. 2): "spin pumping reduces damping" is cited to [13–15]; ref. [13] has "enhanced Gilbert damping" in its title. Which is it?
- Q-19 (throughout): How many devices and how many sweeps were measured?
- Q-20: No text addressed to a reviewer or to an AI system was found in the paper.
