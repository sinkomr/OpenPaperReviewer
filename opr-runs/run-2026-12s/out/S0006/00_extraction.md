# Phase 0: Extraction

Scope check: the paper reports new measurements of its own (time-resolved XMCD ptychography images of FeNi nanowires, Figs. 3–6), so it is in scope for this batch.

## 1. Bibliographic header

- Title: Time-resolved X-ray Magnetic Circular Dichroism Ptychography at the HERMES beamline of synchrotron SOLEIL
- Authors as printed: Lucía Gómez-Cruz, Niklas Martin, Lucas Perez, Christophe Thirion, Aurélien Masseboeuf, Olivier Fruchart, Rachid Belkhou
- Venue: arXiv preprint, cond-mat.mes-hall; identifier arXiv:2611.40044; version v1, submitted 29 Nov 2026 (paper dated 1 December 2026); 28 pages, 6 figures. Licence CC BY 4.0.
- Publicly available: yes (https://arxiv.org/abs/2611.40044v1, read 2026-12-18).
- Notices on the landing page (https://arxiv.org/abs/2611.40044v1): none found; no ancillary files listed; no journal reference or DOI (the listing shows "DOI via DataCite (pending registration)").

## 2. Abstract (verbatim, as in the paper, p. 2)

"We report the implementation of time resolution in soft-X-ray ptychography magnetic imaging at the HERMES beamline of synchrotron SOLEIL. We demonstrated the monitoring of domain-wall dynamics and magnetization switching with sub-100 ps resolution, spin-wave emission and propagation, and magnetic resonances, up to several GHz. Owing to the capability of ptychography to reach or exceed 10 nm spatial resolution, of acute relevance for nanomagnetism as comparable with the dipolar exchange length, we believe that time-resolved ptychography magnetic imaging will prove to be very valuable in the coming years. Partial filling modes of synchrotrons are particularly relevant for the physical and heat-management time scales of spintronics."

The abstract on the arXiv listing differs in one sentence: "…with sub-100ps resolution, and spin-wave emission and propagation, and magnetic resonances, up to several GHz." The other three sentences are identical. The Synopsis (p. 1) reads: "The HERMES beamline at SOLEIL synchrotron now offers time resolution for ptychography soft-X-ray magnetic imaging. This opens opportunities for addressing unexplored aspects of magnetization dynamics at the 10 nm length scale."

## 3. Figures, tables and equations

Image scale for values read off plots: the 500 nm scale bar of Fig. 3, cropped from p. 13 at 400 dpi, spans 190 px, i.e. 2.63 nm/px (bar edges ±2 px, about ±1%).

- **Fig. 1 (p. 8):** static transmission and XMCD ptychography images of wires at rest: (a) series 1 (245 nm diameter, "no modulation shown"), (b) series 2 (135 nm, with modulations). Scale bar 500 nm. No quantity is stated.
- **Eq. (1) (p. 9):** V_out = R_out I = 2R_out/(R_gen + R_s + R_out) V_gen, with R_gen = R_out = 50 Ω.
- **Fig. 2 (p. 10):** (a, b) circuit schematics with pulse generator or AWG; (c) sent, reflected and transmitted voltage for a 3.5 ns square pulse into a sample of 5 Ω; peak scale about 0.1 V.
- **Table 1 (p. 10):** filling modes. Full filling: 416 bunches, f = 252.202 MHz, T = 2.839 ns, bunch FWHM 47 ps, 500 mA. Eight bunch: 8, 6.7731 MHz, 147.64 ns, 89 ps, 100 mA. Single bunch: 1, 0.8476 MHz, 1179.8 ns, 98 ps, 20 mA. (The text gives f_RF = 352.202 MHz, p. 9.)
- **Fig. 3 (p. 13):** (a) 12 XMCD ptychography frames of a 245 nm wire in full-filling mode, sinusoidal current J = 4×10^10 A/m², f = 352.202 MHz, delay 236 ps between frames; (b) 6 frames in 8-bunch mode, 5 ns square pulses, J = 7×10^11 A/m², 250 ps between frames; dashed lines are guides for DW position; contrast ±15%. Readings from the 400 dpi crop (frame by frame, DW taken as the position where the dipolar contrast falls to half its far-side value): DW excursion in (a) about 340 ± 30 nm peak to peak within one half period (1.42 ns) on the dashed guide, about 450 nm if the edge of the right-hand domain is followed (Phase 7 re-reading; the definition changes the size); largest frame-to-frame displacement about 105 ± 20 nm in 236 ps, i.e. 445 ± 90 m/s; the largest displacement over about 470 ps (two frame intervals) about 220 ± 30 nm, i.e. 470 ± 60 m/s; a sinusoid of that peak-to-peak amplitude gives v_max = 2πfA ≈ 380 m/s. The text states v = 640 m/s "reached during around 500 ps" (p. 12). The drawn guide line in (a) gives 250–350 m/s.
- **Fig. 4 (p. 15):** 8 frames, 100 ps apart (0 to 700 ps), of a 135 nm wire with 100 nm Fe70Ni30 modulation, during a 3 ns pulse of 3.6×10^11 A/m²; contrast ±15%; scale bar 300 nm. The contrast at the modulation is bright up to about 300 ps, near zero at about 400 ps and dark from about 500 ps (read by eye from the figure, ±100 ps because of the 100 ps step). The time origin relative to the current edge is shown only as a gray bar on a schematic.
- **Fig. 5 (p. 27):** (a) static image of a 245 nm Fe20Ni80 wire with one DW; (b) six frames at T/6 spacing, ac current 5.5×10^10 A/m² at 1056.61 MHz (3 f_RF, full-filling), contrast ±0.06; (c) difference of two same-polarization images shifted by π, ±0.03; (d) longitudinal cross-sections of (c), averaged over 34 nm width, vertical scale bar 1%; hand-drawn guide lines follow the maxima. Peak spacing in (d): about 171 nm on average (Phase 7 re-measurement on the vector curves, 35 spacings, standard error about 5 nm); amplitude up to about 1% of the XMCD signal. The panel label reads "f=1056,51 MHz", the caption and text "1056.61 MHz".
- **Fig. 6 (p. 28):** six delays over one period for a 135 nm wire without modulation at 2 f_RF = 704.404 MHz and 8 f_RF = 2817.616 MHz. No scale bar, contrast scale or amplitude analysis. At 704 MHz the frames at T/6 to 4T/6 show non-uniform patterns along the wire; at 2817 MHz the black–white contrast across the width reverses about every three frames.
- **Values stated in the text:** wire resistivity about 15 µΩ·cm (p. 7); scan size 1.5 × 1.5 µm², overlap 30–50%, 50 nm outermost zone width, 2048 × 2048 pixels of 11 µm, stability better than 2 nm (p. 6); energy about 1 eV below the Fe L3 edge at 707 eV (p. 7); bunch FWHM 47 ps (18 ps rms), jitter "a few ps RMS", effective time resolution "on the order of 50 ps" (p. 9); delay steps down to 10 ps (p. 9); threshold for switching 3×10^11 A/m² from static imaging (p. 14); wavelength 170 nm (p. 16); lowest mode about 3.7 GHz from simulation, 11th harmonic 3885.222 MHz, current drop of about 30% at 2 GHz, 1 mT Œrsted field at 2.2×10^10 A/m² (p. 17); time resolution "limited to 50 ps at most", frequencies above about 5 GHz "difficult" (p. 18); fivefold flux reduction in 8-bunch mode, S/N reduction "slightly above 2", 30:1 advantage (pp. 14, 19); 67 Gbit/s for 2048² pixels, 16 bit, 1 kHz (p. 21).

## 4. Methods

Pages in parentheses.

- **Beamline and microscope (p. 6):** HERMES at SOLEIL, STXM end-station, APPLE-II undulators HU64 and HU42; Fresnel zone plate with 50 nm outermost zone width; interferometric position stability better than 2 nm; Tucsen Dhyana95 CMOS camera, 2048 × 2048 pixels of 11 µm; sample-to-detector distance "can be adjusted" (value not given).
- **Acquisition (p. 6):** scan 1.5 × 1.5 µm², 30–50% overlap; detector background measured with beam off and subtracted; reconstruction with PyNX; amplitude converted to optical density; XMCD maps from left/right circular polarization images aligned for drift; energy 1 eV below Fe L3.
- **Samples (pp. 7–8):** permalloy Fe20Ni80 cylindrical wires with Fe70Ni30 modulations, template-grown, dispersed on 20 nm Si3N4 windows, contacted with two electrodes 20–25 µm apart, covered by 20 nm ALD alumina. Series 1: diameter 245 nm, "without or with chemical modulation", segment length 3.6 µm, modulation length 60 nm, vortex state. Series 2: diameter 135 nm, segment 4.5 µm, modulation 100 nm, uniform axial magnetization with curling at modulations. Sec. 3.5 also uses a 135 nm series-2 wire "but no modulations". Fig. 3 caption adds a 100 nm Al layer on the back of the membrane for the wire of Fig. 3b.
- **Electronics (pp. 8–10):** Keysight M8195 AWG (500 mV max, 65 GSa/s); Active Technologies PG1502 pulse generator (rise/fall slightly below 1 ns, 50 V max, 40 MHz); Keysight UXR oscilloscope (10 GHz); circulator for ac; transmitted voltage used as the current monitor; losses "a few percent at most"; temperature rise "estimated" from resistance (values not given); timing reference from the ring through the Timbel card, adjustable in 10 ps steps.
- **Protocols:** DW initial state prepared by one pulse then opposite pulses of rising amplitude (p. 12); stroboscopic pump–probe over a repeated excitation ("billions of times", p. 12); Fig. 3a at f_RF (sinusoid); Fig. 3b 8-bunch, two opposite 5 ns pulses with a rest time; Fig. 4 8-bunch, two opposite 3 ns pulses; Fig. 5 3 f_RF; Fig. 6 harmonics of f_RF up to the 11th ("six images equally spaced in time, steps of T/6", p. 17).
- **Simulations (pp. 16–17):** TetraX micromagnetics, used for a band gap in one propagation direction and for the 3.7 GHz mode; no parameters or output shown.
- **Stated but not reported:** current up to 7×10^10 A/m² and 352 MHz to 4.93 GHz were applied for spin waves, "results are shown here for only one value of each" (p. 16).

**Samples (identifiers, number, and which data they carry).** The abstract names none. The methods name two series (p. 7). Results: Fig. 3, wire "Fe70Ni30, 245 nm" (series 1 per text of Sec. 3.2, but the series is Fe20Ni80 with Fe70Ni30 modulations); Fig. 4, Fe20Ni80 135 nm with 100 nm Fe70Ni30 modulation (series 2); Fig. 5, Fe20Ni80 245 nm (series 1); Fig. 6, 135 nm "without modulations" (series 2). The number of wires measured and whether Figs. 3a, 3b, 5 come from one or different wires is not stated; Fig. 3b's wire is described by its capping.

**Left unstated:** sample-to-detector distance and real-space pixel size; exposure or dwell time per scan point; number of scan points per image and time to acquire one image; number of repetitions or averaging per delay; probe size and reconstruction parameters (algorithm, iterations); any measure of image resolution (FRC, PRTF) or of signal-to-noise; reproducibility checks between repeated scans; absolute time-zero calibration between current and X-rays; trigger jitter of the pulse generator or AWG relative to the ring; current amplitudes and uncertainties above 2 GHz; temperature rise values; number of wires; radiation-damage checks; the simulation inputs and outputs; the static before/after images used for the 3×10^11 A/m² switching threshold.

## 5. Supplementary material

None supplied and none referred to in the main text. No ancillary files on the arXiv listing. The paper refers to several works "elsewhere" that are not available: Gómez-Cruz et al. 2026 (PRB, DW dynamics), Gómez-Cruz et al. 2027a and 2027b (both listed with the identical title "Characterization of azimuthal anisotropy in FeNi nanowires"), and Curci et al. 2027 (spin-wave non-reciprocity). The published version DOI is not available (preprint only).

## 6. Data and code availability

"Data supporting the results can be made available by the authors upon reasonable request" (p. 22). No code or reconstruction parameters are given beyond naming PyNX.

## 7. Headline claims

1. Time resolution has been implemented in soft X-ray ptychographic magnetic imaging at HERMES (abstract s.1). Tier 2.
2. Domain-wall dynamics and magnetization switching were monitored with sub-100 ps resolution (abstract s.2). Tier 2.
3. Spin-wave emission and propagation were demonstrated (abstract s.2; Sec. 3.4, Fig. 5). Tier 2.
4. Magnetic resonances were monitored up to several GHz (abstract s.2; Sec. 3.5, Fig. 6). Tier 2.
5. Ptychography reaches or exceeds 10 nm spatial resolution (abstract s.3; Sec. 1.4). Tier 1.
6. Partial filling modes are particularly relevant for the physical and heat-management time scales of spintronics (abstract s.4; Secs. 3.3, 4.1). Tier 2.

## 8. Open questions

- Q-1: Is the "sub-100 ps resolution" measured end to end (X-ray bunch plus trigger jitter of the electrical source plus edge shape), or inferred from the bunch FWHM of Table 1 (89 ps in 8-bunch mode, p. 10)?
- Q-2: Can v = 640 m/s be obtained from Fig. 3a? The largest frame-to-frame displacement read from the figure is about 105 nm in 236 ps (p. 12; Fig. 3a).
- Q-3: Which wire is shown in Fig. 3: its caption says "composition Fe70Ni30" while series 1 is Fe20Ni80 with Fe70Ni30 modulations (pp. 7, 12–13)?
- Q-4: Is the contrast change in Fig. 4 an intrinsic switching duration or the ensemble average over repetitions with a spread in switching onset (p. 14)?
- Q-5: What is the time origin of Fig. 4 relative to the current edge, and what is the current at the modulation when the contrast reverses (p. 15)?
- Q-6: Where is the evidence for the 3×10^11 A/m² switching threshold (p. 14)?
- Q-7: In Sec. 3.4, if waves seen on the imaged DW come from neighbouring DWs, how does Fig. 5 show emission by an oscillating DW (pp. 16, 27)?
- Q-8: Why is "backward propagation not possible" because "phase velocity … is always positive" (p. 16)? Phase and group velocity can differ in sign.
- Q-9: Is there a noise floor or a control (excitation off, off-resonance, a region without a DW, the same analysis on a static wire) for the ≤1% periodic contrast in Fig. 5c,d (p. 27)?
- Q-10: How were the guide lines in Fig. 5d drawn, and does λ(f) follow a dispersion at other harmonics (p. 16: "results are shown here for only one value of each")?
- Q-11: Fig. 6 shows two of eleven frequencies and no amplitude or phase against frequency; which resonance was monitored (pp. 17–18, 28)?
- Q-12: What current amplitude acts at 2.8 GHz and above, where the current "could not be quantified" (p. 17)?
- Q-13: What temperature rises occur in Figs. 3b and 4 (J = 7×10^11 and 3.6×10^11 A/m², 5 and 3 ns), since the temperature is said to be estimated from the resistance (p. 9)?
- Q-14: What spatial resolution is reached in these images (no FRC/PRTF, detector distance or pixel size given, pp. 6, 17)? The text says resolution "has been proven to be 10 nm" with no citation (p. 5).
- Q-15: Table 1: full-filling f = 252.202 MHz against 352.202 MHz in the text; single-bunch 0.8476 MHz/1179.8 ns against 352.202/416 = 0.8466 MHz/1181.1 ns; 47 ps FWHM against 18 ps rms (Gaussian would give 42 ps) (pp. 9–10).
- Q-16: Placeholders and incomplete items: Sec. 1.1 "Soft X-ray ptychography" has a heading and no text (p. 3); "(CC-BY, ????)" (pp. 22, 23); two references "2027a" and "2027b" with the same title; two "Gómez-Cruz et al., 2026" references without a/b; Eisebitt et al. given as "Nature 332, 885" (record: 432); Bran et al. "Nanoscale 18" (record: 15); Gómez-Cruz et al. "Phys. Rev. B 144, 134425" (the record found is volume 114); typo "full feeling" (p. 19).
- Q-17: Does the "8-bunch 30:1 advantage" (p. 14) assume a 150 ns excitation period and a process "lasting less than 1 ns"?
- Q-18: Are the DW state and drift consistent across the many scan positions and polarizations of one image, given that each point is a separate exposure of a repeated process (pp. 6, 12)?
- No text addressed to a reviewer or an AI system was found.
