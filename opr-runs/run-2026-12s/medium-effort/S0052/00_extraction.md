# Phase 0: Extraction

Page numbers refer to the 13-page arXiv PDF (v1). Figures were taken from the PDF's embedded images at native resolution (`pdfimages`, 972x517 to 1336x351 px, 183-230 ppi) because the figures are raster images; values read from them carry the reading uncertainty stated.

## 1. Bibliographic header

- Title: Resonantly Enhanced Phonon Transport by Magnon Pumping in a Ferromagnetic/Piezoelectric Bilayer
- Authors as printed: André José, Carlos Eduardo, Adrielson Dias, José Araújo, José Holanda (affiliations: Universidade Federal Rural de Pernambuco; Universidade Federal de Pernambuco, Brazil)
- Preprint server: arXiv, cond-mat.mes-hall (cross-lists cond-mat.mtrl-sci, physics.app-ph, quant-ph); identifier arXiv:2609.27101v1; submitted 22 Sep 2026
- Version reviewed: v1 (only version). Publicly available: yes.
- Landing page (https://arxiv.org/abs/2609.27101v1, opened 2026-12-19): no correction, expression of concern or retraction notice; no ancillary files, no journal reference, no comments field.

## 2. Abstract (verbatim, p. 1)

"We report the first experimental observation of resonantly enhanced propagating phonon transport induced by magnon pumping in a ferromagnetic/piezoelectric bilayer. Surface acoustic waves (SAWs) generated in a 128° Y-cut LiNbO3 delay-line device resonantly excite magnetization dynamics in an adjacent Co film through magnetoelastic coupling. The enhancement of the transmitted acoustic signal occurs exclusively when the SAW frequency satisfies the ferromagnetic resonance (FMR) condition predicted by the Kittel dispersion, providing a direct experimental fingerprint of resonant magnon–phonon coupling. A systematic comparison between the Co/LiNbO3 bilayer and the bare LiNbO3 substrate demonstrates that the observed transmission enhancement originates solely from the dynamic interaction between propagating phonons and coherent magnetization precession. Furthermore, measurements performed at different SAW harmonics reveal that only the harmonic satisfying the FMR condition produces a measurable enhancement, confirming the frequency-selective nature of the phenomenon. These findings establish an efficient mechanism for transferring energy from magnons to propagating phonons and provide a new strategy for actively controlling coherent acoustic transport in hybrid spintronic, straintronic, and quantum phononic platforms."

The arXiv listing abstract is the same text (LaTeX-formatted).

## 3. Figures, tables and equations

**Fig. 1 (p. 4).** (a) Schematic and optical micrograph of the Co/LiNbO3 SAW device, IDTs either side of the Co film, in-plane field H at angle θ to k_SAW (θ is not given a value anywhere). (b) S21 of the delay line vs frequency, 0–4 GHz, odd harmonics 1st–11th, 11th circled. Values read from the plot (±0.05 GHz, ±1 dB): 1st ≈ 0.32 GHz (≈16 dB); 3rd ≈ 0.95 GHz (≈13 dB); 5th ≈ 1.6 GHz (≈11 dB); 7th ≈ 2.25 GHz (≈10.5 dB); 9th ≈ 2.9 GHz (≈9 dB); 11th ≈ 3.52 GHz (≈7.8 dB). S21 axis runs 0–24 dB (positive "dB"). The micrograph labels "4.2 mm" under the Co film.

**Fig. 2 (p. 5).** (a) FMR spectrum of the 60 nm Co film, dip at ≈220 Oe, labelled 3.52 GHz; dip full width at half depth read as ≈120 ± 30 Oe (from ≈150 to ≈290 Oe; baseline noisy and asymmetric). Y axis "FMR Signal (a. u.)" with no scale. (b) Five points (≈220 Oe, 3.5; ≈450, 5; ≈630, 6; ≈820, 7; ≈1040, 8) on the Kittel curve; y axis is labelled "FMR Signal (a. u.)" but ranges 0–9 and, by the Kittel equation in the caption, must be frequency in GHz. No error bars. Text (p. 5): Kittel f = γ·sqrt(H(H+4πMeff)), γ = 2.8 GHz/kOe fixed, 4πMeff = 6900 G, "[27-30]". Text and Fig. 2a give no numerical linewidth.

**Fig. 3 (p. 7).** 3D surface plots over frequency 3.4–3.7 GHz and field ≈120–320 Oe. (a) Co/LiNbO3 S21: flat plateau ≈10.5 dB with a ridge rising to ≈12 ± 1 dB near the blue Kittel curve. (b) bare LiNbO3 S21: flat ridge top ≈10.4 dB, no field dependence, no visible noise on the top. (c) ΔS21: a small localized peak, height ≈3 ± 1 dB read from the 3D axis, on a dark-red skirt that spans a much wider frequency/field range; zero floor. S21 axis 0–16 dB.

**Fig. 4 (p. 9).** ΔS21 (dB) vs field for 7th, 9th, 11th harmonic. Three traces in adjacent field windows: 7th ≈30–120 Oe (orange), 9th ≈120–175 Oe (blue), 11th ≈175–290 Oe (red). Dashed arrows mark ≈92 Oe (7th), ≈150 Oe (9th), ≈220 Oe (11th). The 11th shows one peak of height 3.8 ± 0.1 dB at 220 ± 2 Oe with full width at half height ≈12 ± 3 Oe; all else ≈0 dB. Text and caption say the 7th and 9th do not satisfy the FMR condition "within the investigated magnetic-field range".

**Equations (inline).** λ_SAW = 2(w+g) (p. 3); Kittel equation (p. 5, caption p. 5); P = 10^((Transmission in dB)/10) (p. 6); ΔH = ΔH0 + (α/γ)f (p. 5, not used). No numbered equations; no tables.

## 4. Methods (as stated)

- Substrate: 128° Y-cut, X-propagating LiNbO3 (p. 3).
- Co film: 60 nm thick, 4 × 4 mm², DC magnetron sputtering, substrate temperature 600 K, base pressure 3 × 10⁻⁷ Torr (p. 3). No capping layer, adhesion layer, structural or magnetic characterization (XRD, VSM, roughness) stated.
- IDTs: Al, 60 nm, finger width w and spacing g 4 µm, λ_SAW = 2(w+g) = 16 µm (p. 3). Number of finger pairs, aperture, metallization ratio not stated.
- Delay line: length 4.2 mm, Co at centre, "separated from the nearest IDTs by approximately 1 mm" (p. 3).
- Measurement: VNA S21, temporal gate "centered at 145 ns with a width of 45 ns" (p. 3). Field in plane at angle θ to k_SAW (θ not given). Power, averaging, IF bandwidth, temperature, field sweep rate not stated.
- Conventional FMR: broadband microwave measurement (setup not described), Lorentzian fit, Kittel fit with γ fixed; 5 frequencies (p. 5).
- SAW transmission: Co/LiNbO3 and a "reference LiNbO3 substrate without the ferromagnetic layer under identical experimental conditions" (p. 6). Whether this is the same die before deposition or a second device is not stated.
- Processing: dB → linear conversion, subtraction (bilayer minus reference), result "represented in logarithmic units" for display (p. 6).
- Sample list: one Co/LiNbO3 device and one reference LiNbO3 device; abstract, methods, results and conclusion all describe the same single pair. No repeat devices or replicates.
- Not stated: θ used in Figs. 3–4; SAW power/linearity; number of repeats; noise level; how the 60 nm Co film's mass loading/short-circuiting affects the transducer response; field-sweep direction/hysteresis; how the bare-substrate and bilayer S21 were normalized; the Co saturation magnetization.

## 5. Supplementary material

None supplied, and the main text refers to none. No ancillary files on arXiv. No published version found.

## 6. Data and code availability

"Data will be made available on reasonable request." (p. 11). No code statement.

## 7. Headline claims

1. "We report the first experimental observation of resonantly enhanced propagating phonon transport induced by magnon pumping in a ferromagnetic/piezoelectric bilayer." (Abstract, p. 1; also p. 3) — tier 3.
2. "The enhancement of the transmitted acoustic signal occurs exclusively when the SAW frequency satisfies the ferromagnetic resonance (FMR) condition predicted by the Kittel dispersion" (Abstract) — tier 2.
3. "A systematic comparison between the Co/LiNbO3 bilayer and the bare LiNbO3 substrate demonstrates that the observed transmission enhancement originates solely from the dynamic interaction between propagating phonons and coherent magnetization precession." (Abstract) — tier 3.
4. "measurements performed at different SAW harmonics reveal that only the harmonic satisfying the FMR condition produces a measurable enhancement, confirming the frequency-selective nature of the phenomenon." (Abstract) — tier 2.
5. "These findings establish an efficient mechanism for transferring energy from magnons to propagating phonons" (Abstract) — tier 3.
6. "the present work directly demonstrates that coherent magnetization dynamics can actively control the transport of propagating acoustic phonons. This capability introduces a new paradigm" (Conclusion, p. 11) — tier 2 (see registry).

## 8. Open questions

- Q-1 (p. 3): The gate is centred at 145 ns (width 45 ns). For a 4.2 mm delay line at any plausible SAW velocity (≈3.9–5.1 km/s) the acoustic delay is ≈0.8–1.1 µs. Does the gate contain the acoustic pulse?
- Q-2 (p. 3, Fig. 1a): A 4 mm Co film with ≈1 mm gaps to each IDT needs ≥6 mm between the IDTs, but the delay line is 4.2 mm long. Which dimensions are right?
- Q-3 (p. 3, Fig. 1b): 11th harmonic at ≈3.52 GHz with λ = 16 µm gives v ≈ 5.1 km/s, well above a Rayleigh wave on 128° YX LiNbO3 (≈3.9 km/s in the work the paper cites as [12]). Which mode is excited?
- Q-4 (Fig. 1b, 3): Why is S21 positive (0–16 dB), and why does the 11th-harmonic peak read ≈7.8 dB in Fig. 1b but ≈10.4 dB in Fig. 3b?
- Q-5 (p. 3, 9): What value of θ was used? SAW-driven FMR by magnetoelastic coupling vanishes at θ = 0° and 90° and the angle dependence is the standard fingerprint (ref. [1]); no angle dependence is shown.
- Q-6 (p. 9, Fig. 4): By the paper's own Kittel parameters the 7th (≈2.25 GHz) and 9th (≈2.9 GHz) harmonics resonate at ≈92 and ≈152 Oe, inside the field windows plotted; the figure's own arrows are there. Why do they show nothing?
- Q-7 (Fig. 2a vs Fig. 4): The FMR dip is ≈120 Oe wide; the ΔS21 peak is ≈12 Oe wide. Why is the SAW-driven peak ten times narrower than the FMR line?
- Q-8 (Fig. 2a, p. 5): The "relatively narrow linewidth" is not given as a number; what is ΔH, and what is the damping?
- Q-9 (p. 5): 4πMeff = 6900 G for a 60 nm Co film is far below the saturation induction of bulk Co (≈17.5 kG, recalled, unverified): is there a large perpendicular anisotropy, and why do refs [27–30] support this value?
- Q-10 (p. 6): The differential map is "represented in logarithmic units". A log of a difference of linear coefficients is undefined at zero and for negative differences, yet Figs. 3c and 4 have a 0 dB floor. What exactly is plotted, and where are negative differences (absorption)?
- Q-11 (p. 6, Fig. 3): Is the reference LiNbO3 a different device from the bilayer? Two devices would not give identical baselines (10.4 vs 10.5 dB) unless normalized.
- Q-12 (p. 2): Refs [16]–[30] (e.g. [16] YIG three-magnon, [26] CrMnFeCoNi alloy moduli, [27] Pt–Co permanent magnets) are cited for statements they do not appear to address; [16] and [17] are the same paper, [23] and [29] are the same paper.
- Q-13 (p. 2): Ref. [12] (a Ni/LiNbO3 study of phonon transmission controlled by FMR) is cited for "paramagnetic/ferromagnetic heterostructures" and is not discussed as prior work on the same question. Does it change the novelty claim?
- Q-14 (p. 6): Why does a passive resonance increase transmission above the off-resonance value when the SAW is the only drive? Prior SAW-FMR work reports attenuation at resonance.
- Q-15 (p. 11): Data "on reasonable request"; no raw S21 traces, no repeats.
