# Phase 0: Extraction

Page numbers are the paper's printed page numbers (the PDF has 28 pages; the title page is page 1).

## 1. Bibliographic header

- **Title:** Time-resolved X-ray Magnetic Circular Dichroism Ptychography at the HERMES beamline of synchrotron SOLEIL
- **Authors as printed:** Lucía Gómez-Cruz, Niklas Martin, Lucas Perez, Christophe Thirion, Aurélien Masseboeuf, Olivier Fruchart, Rachid Belkhou
- **Venue:** arXiv preprint, cond-mat.mes-hall; 28 pages, 6 figures (arXiv listing). The paper's front matter calls itself a manuscript with a "Synopsis" (so it appears prepared for a journal, not named).
- **Identifier:** arXiv:2611.40044 (DOI 10.48550/arXiv.2611.40044, "pending registration" on the listing)
- **Version reviewed:** v1, submitted 29 Nov 2026; the PDF is dated "December 1, 2026". The paper is public, licence CC BY 4.0.
- **Landing page checked:** https://arxiv.org/abs/2611.40044v1, opened 2026-12-18. No correction, expression of concern or retraction notice. The listing shows no ancillary files.

## 2. Abstract (verbatim)

"We report the implementation of time resolution in soft-X-ray ptychography magnetic imaging at the HERMES beamline of synchrotron SOLEIL. We demonstrated the monitoring of domain-wall dynamics and magnetization switching with sub-100 ps resolution, spin-wave emission and propagation, and magnetic resonances, up to several GHz. Owing to the capability of ptychography to reach or exceed 10 nm spatial resolution, of acute relevance for nanomagnetism as comparable with the dipolar exchange length, we believe that time-resolved ptychography magnetic imaging will prove to be very valuable in the coming years. Partial filling modes of synchrotrons are particularly relevant for the physical and heat-management time scales of spintronics."

The arXiv listing abstract differs in punctuation only ("sub-100ps", "We demonstrated the monitoring of domain-wall dynamics and magnetization switching with sub-100ps resolution, and spin-wave emission and propagation, and magnetic resonances, up to several GHz."); the wording of the claims is the same. Synopsis (p. 2): "The HERMES beamline at SOLEIL synchrotron now offers time resolution for ptychography soft-X-ray magnetic imaging. This opens opportunities for addressing unexplored aspects of magnetization dynamics at the 10 nm length scale."

## 3. Figures, tables and equations

Section 1.1 "Soft X-ray ptychography" (p. 3) is a heading with no text.

**Fig. 1 (p. 8)** Static ptychography images of wires at rest. (a) Series 1 (diameter 245 nm), XMCD, a domain wall in view; (b) series 2 (135 nm, 100 nm modulation), transmission (top) and XMCD (bottom). Scale bar 500 nm. No contrast scale.

**Fig. 2 (p. 10)** (a, b) Circuit diagrams for pulse generator and for AWG with circulator. (c) Incident, reflected and transmitted voltage for a 3.5 ns square pulse "sent to a sample with resistance 5 Ω" (caption), time axis 0–25 ns, voltage 0–0.12 V. Text (p. 9): losses "a few percent at most". Section 2.2 (p. 7) gives resistivity "approximately 15 µΩ·cm" and electrode spacing 20–25 µm.

**Eq. (1) (p. 9)** V_out = R_out I = 2 R_out/(R_gen + R_s + R_out) · V_gen, with R_gen = R_out = 50 Ω.

**Table 1 (p. 10)** Filling modes at SOLEIL:

| Mode | Bunches | f (MHz) | T (ns) | Bunch FWHM (ps) | I (mA) |
|---|---|---|---|---|---|
| Full filling | 416 | 252.202 | 2.839 | 47 | 500 |
| Eight bunch | 8 | 6.7731 | 147.64 | 89 | 100 |
| Single bunch | 1 | 0.8476 | 1179.8 | 98 | 20 |

Text values (p. 9): f_RF = 352.202 MHz, T_RF = 2.839 ns, bunch FWHM 47 ps (18 ps RMS) in full filling, "pulse-to-pulse arrival-time jitter ... a few ps RMS", "effective time resolution ... on the order of 50 ps"; reference-signal delay adjustable "down to steps of 10 ps". The table's full-filling frequency, 252.202 MHz, differs from the text's 352.202 MHz.

**Fig. 3 (p. 13)** Series of XMCD images, wire "of composition Fe70Ni30 and diameter 245 nm" (caption; the text of Sec. 2.2 says the permalloy wires of this series are Fe20Ni80 with Fe70Ni30 modulations). (a) Full filling, sinusoidal J = 4×10^10 A/m², f = 352.202 MHz, 236 ps between images, 12 frames (counted in the embedded images). (b) 8-bunch mode, 5 ns square pulses J = 7×10^11 A/m², 250 ps between images, 6 frames shown. XMCD contrast ±15 %. Dotted lines mark the DW (guides to the eye). Text (p. 12): "the maximum velocity is determined to be v = 640 m/s, reached during around 500 ps when the DW is in its central position". Measured in Phase 7 from the embedded frames of Fig. 3a (Fig. 3 has one 500 nm bar, under panel (b), applied to (a) because the wire is equally wide in both: 1.09 nm per embedded pixel, ±3 %; frame numbers from the top): the DW boundary lies at about 180–250 nm in frame 1, near 500 nm in frame 7 and back at 150–180 nm in frame 10 (two readings of the contrast edge, 300–450 nm peak to peak); the largest two-interval (472 ps) average is on the return stroke, frames 8 to 10, ≈ 550–570 m/s ± 100 m/s, and the out-stroke reaches ≈ 400 m/s at most; the authors' dashed guide is a smooth curve of 312 nm peak to peak, steepest at ≈ 80 nm per frame (≈ 340 m/s). (A first reading made in Phase 0 from a 130 dpi render, 300 nm in two intervals on the out-stroke, mis-numbered the frames and was replaced.) From Fig. 3b, read from a 400 dpi crop (scale bar 500 nm = 190 px, ±3 %): the two DWs each travel ≈ 250–350 nm in ≈ 1.4 ns, ≈ 180–250 m/s; the paper gives no speed for 3b.

**Fig. 4 (p. 15)** Series 2 wire (Fe20Ni80, 135 nm, 100 nm Fe70Ni30 modulation), 3.6×10^11 A/m², 3 ns pulse, 8 frames at 0 to 700 ps in 100 ps steps, all at the same ±15 % scale. Scale bar 300 nm. The modulation shows a dark-over-bright spot pair at 0 and 100 ps (weaker at 200 ps), little contrast at 300 and 400 ps, and a reversed pair (bright above, dark below, with a strong dark spot) at 500–700 ps (grey levels read from the embedded images in Phase 7). The series ends at 700 ps; the pulse lasts 3 ns. Text (p. 14): "switching of circulation at the modulation is achieved in a few hundreds of picoseconds"; "the width ... and magnitude of the contrast appear smaller during 200 ps"; threshold for switching "3 × 10^11 A/m²" from static imaging.

**Fig. 5 (p. 27)** Series 1 wire (Fe20Ni80, 245 nm), DW in view, ac current 5.5×10^10 A/m², "f=1056.61 MHz" in the caption and "f=1056,51 MHz" printed in the figure. (a) static XMCD; (b) six XMCD images at T/6 steps (T/6 ≈ 158 ps), contrast ±0.06; (c) same-polarization differences between images π-shifted in time, contrast ±0.03; (d) longitudinal cross-sections of (c) averaged over 34 nm width, vertical scale bar "1%", with guide lines. Text (p. 16): "the wave moves away from the DW by one wavelength 170 nm over one period"; SWs on either side of the DW; neighbours' SWs "seem to move towards the DW"; TetraX simulations "confirmed" a band gap "for one direction of propagation"; details "elsewhere (Curci et al., 2027)". Current "up to 7 × 10^10 A/m²" and frequency "from 352 MHz up to 4.93 GHz, although results are shown here for only one value of each".

**Fig. 6 (p. 28)** Six time-resolved XMCD images (steps T/6) of a 135 nm wire, no modulation, at (a) 704.404 MHz and (b) 2817.616 MHz. No scale bar, no contrast scale, no current value in the caption. Text (p. 17–18): 2.2×10^10 A/m² (1 mT at the periphery), current "decreased by about 30 % at 2 GHz ... and could not be quantified at higher frequencies"; harmonics up to the eleventh, "from 352.202 MHz to 3885.222 MHz"; "we could not track the phase of the excitations in this experiment, so that we cannot discuss this response in relation to the resonance frequency, expected to be around 3.7 GHz ... based on micromagnetic simulations using TetraX".

**Other quantities stated in the text:**
- Zone plate outermost zone width 50 nm; interferometer stability "better than 2 nm"; camera 2048 × 2048 pixels of 11 µm; typical scan size "is 1.5 × 1.5 µm²"; probe overlap 30–50 % (p. 6). Photon energy "about 1 eV below the Fe L3 (707 eV) edge" (p. 7). No sample-to-detector distance, step size, exposure time, number of delays, reconstruction parameters or achieved resolution.
- 8-bunch advantage "30 : 1" (p. 14); flux reduction "fivefold", S/N reduction "only slightly above 2" (p. 19).
- Spatial resolution: "the spatial resolution has been proven to be 10 nm" (p. 5, no citation in the sentence); "detect spin waves with wavelength down to 25 nm or so" (p. 17).
- Time resolution: "limited to 50 ps at most" (p. 18).
- Data-rate arithmetic (p. 21): 2048 × 2048 pixels, 16 bit, 1 kHz, "about 67 Gbit/s".
- SOLEIL II bunch: 9 ps RMS, "about 21 ps FWHM" (p. 20).

## 4. Methods (with pages)

**Samples (p. 7–8).**
- Permalloy Fe20Ni80 cylindrical nanowires with Fe70Ni30 modulations, template-assisted electrodeposition (conditions in Gómez-Cruz et al. 2026), released, dispersed on Si with 20 nm Si3N4 windows (100 × 100 µm), contacted by laser lithography with two electrodes 20–25 µm apart, covered with 20 nm ALD alumina; resistivity "approximately 15 µΩ·cm".
- Series 1: diameter 245 nm, with or without modulation; segment length 3.6 µm, modulation length 60 nm; vortex state. Series 2: diameter 135 nm, segment length 4.5 µm, modulation length 100 nm; uniform axial magnetization, curling at modulations.
- Magnetized longitudinally before use (permanent magnets). No count of wires, devices or beamtimes is given.
- Samples shown per figure: Fig. 1a series 1; Fig. 1b series 2 with modulation; Fig. 3 series 1 ("Fe70Ni30", 245 nm, caption); Fig. 4 series 2 with modulation; Fig. 5 series 1 (Fe20Ni80, 245 nm); Fig. 6 series 2 without modulation (135 nm; Sec. 3.5 says "wires of series 2 ... but no modulations"). The abstract and the conclusion name no samples. Sec. 3.1 states the sample platform as "single cylindrical magnetic nanowires with diameter around 130 nm to 250 nm".

**Beamline and detection (p. 6–7).** HERMES STXM end station; two APPLE-II undulators (HU64, HU42); circular left/right polarization for all measurements; Fresnel zone plate with 50 nm outermost zone; Tucsen Dhyana95 CMOS camera with GPixel backside-illuminated sensor; reconstruction with PyNX; detector background measured with beam off and subtracted; images for the two polarizations aligned for drift; amplitude converted to optical density and combined to XMCD maps.

**Electronics (p. 8–9).** Keysight M8195 AWG (max 500 mV, 65 GSa/s); Active Technologies PG1502 pulse generator (rise/fall "slightly below a nanosecond", max 50 V, up to 40 MHz); Keysight UXR oscilloscope (10 GHz bandwidth); attenuators, resistive combiner, pick-off tee, circulator for ac; incident, transmitted and reflected voltage measured on isolated ns pulses; transmitted voltage used as current monitor; resistance changes used to estimate temperature rise (no values given). Reference trigger from the ring through the Timbel card, adjustable in 10 ps steps; used as trigger or external clock.

**Pump-probe protocol.** Stroboscopic: excitation at the RF frequency or its harmonics (full filling), or at the pulse repetition rate of low-filling modes; delay set between pump and the X-ray bunch. The text does not state how the camera integration is handled in partial filling modes, how many pulses are integrated per scan point, or how the delay zero is defined.

**Left unstated that a reader would need:**
- Spatial resolution actually reached in these data (no FRC, edge or line-profile estimate), reconstruction pixel size, sample-to-detector distance, scan step and number of positions, exposure time per position, photons per pattern, number of probe modes and iterations.
- X-ray incidence angle relative to the wire and the substrate (this sets which magnetization component XMCD sees).
- Delay zero and its uncertainty (cable and electronic delays), timing jitter and drift of the pulse generator and the AWG relative to the ring, and the shape of the current edge at the wire (rise time of the pulse at the sample).
- Acquisition time per image, per series and per delay point, repeat number, and sample drift or fatigue over a series.
- Measured heating (the temperature rise is said to be estimated but no values are given).
- Current in the wire during the ac experiments at the frequencies shown (Figs. 5, 6) and the amplitude of the response versus frequency.
- Number of wires and number of independent runs behind each figure; whether the figures show the first or a selected series.
- Frame counts and exact pulse sequences for Fig. 3b.

## 5. Supplementary material

None supplied; the main text refers to no supplementary file. The paper refers to six unpublished or forthcoming works for analysis that is not shown: Gómez-Cruz et al. 2026 (two entries), 2027a, 2027b, Curci et al. 2027, Martin et al. 2026. The arXiv listing has no ancillary files, and the paper has no published version (checked on the listing). The TetraX simulations behind the non-reciprocity statement (p. 16) and the 3.7 GHz resonance estimate (p. 18) are not shown.

## 6. Data and code availability

"Data supporting the results can be made available by the authors upon reasonable request" (p. 22). No code is mentioned beyond naming PyNX and TetraX.

## 7. Headline claims

1. **H-1** "We report the implementation of time resolution in soft-X-ray ptychography magnetic imaging at the HERMES beamline of synchrotron SOLEIL." (Abstract; p. 2) Tier 2.
2. **H-2** Monitoring of "domain-wall dynamics and magnetization switching with sub-100 ps resolution" (Abstract; p. 2; Sec. 3.2, 3.3; Figs. 3, 4). Tier 2.
3. **H-3** "spin-wave emission and propagation" demonstrated (Abstract; Sec. 3.4; Fig. 5). Tier 2.
4. **H-4** "magnetic resonances, up to several GHz" demonstrated (Abstract; Sec. 3.5; Fig. 6). Tier 2.
5. **H-5** "the capability of ptychography to reach or exceed 10 nm spatial resolution" (Abstract; p. 5). Tier 1 as a literature statement; its application to the present data is not shown.
6. **H-6** DW "maximum velocity is determined to be v = 640 m/s" (p. 12; Fig. 3a). Tier 2.
7. **H-7** "switching of circulation at the modulation is achieved in a few hundreds of picoseconds" (p. 14; Fig. 4). Tier 2.
8. **H-8** Spin-wave non-reciprocity: "a band gap is indeed open for one direction of propagation" confirmed by TetraX, and no SW is emitted from one of two DWs (p. 16). Tier 3.
9. **H-9** "Partial filling modes of synchrotrons are particularly relevant for the physical and heat-management time scales of spintronics." (Abstract; Sec. 3.3, 4.1) Tier 1.
10. **H-10** "In this particular case, the 8-bunch mode provides a 30 : 1 advantage." (p. 14) Tier 1.
11. **H-11** "we believe that time-resolved ptychography magnetic imaging will prove to be very valuable in the coming years" (Abstract). Tier 1 (opinion).

## 8. Open questions

- Q-1 (p. 2, 5, 17): The abstract credits ptychography with "10 nm spatial resolution". What spatial resolution do the time-resolved images in Figs. 3–6 reach, and how was it estimated?
- Q-2 (p. 2, 9, 18): The abstract says "sub-100 ps resolution", Sec. 2.3 says "on the order of 50 ps", and Table 1 gives 89 ps (8-bunch) and 98 ps (single bunch). Which time resolution applies to Figs. 3b and 4, which are 8-bunch data? Is the pulse generator timing (jitter, edge) included?
- Q-3 (p. 14–15): The pulse generator's rise time is "slightly below a nanosecond". Is the switching time of "a few hundreds of picoseconds" set by the current edge reaching the threshold (3.6 vs 3×10^11 A/m²) and not by the dynamics? How is delay zero defined?
- Q-4 (p. 14–15): Averaging over very many pulses blurs events with random timing. Could the width and magnitude of the contrast that "appear smaller during 200 ps" (Fig. 4) be switching-time jitter?
- Q-5 (p. 15): Fig. 4 stops at 700 ps of a 3 ns pulse. Is the final state compared with static before/after images?
- Q-6 (p. 17–18): The abstract says "magnetic resonances". The text says phase was not tracked and the response cannot be related to the resonance. Is any resonance observed (amplitude versus frequency)?
- Q-7 (p. 17): Fig. 6 has no scale bar, no contrast scale and no current; the current "could not be quantified" above 2 GHz. What is the response amplitude at the two frequencies shown?
- Q-8 (p. 16): Is the wave in Fig. 5c,d a travelling spin wave, or a standing/interference pattern or an artefact? How was the 170 nm wavelength obtained (the lines in Fig. 5d are guides)? The statement that phase velocity "is always positive" and that waves "seem to move towards the DW" is an observation that can also be a backward wave.
- Q-9 (p. 16): The TetraX simulations that "confirmed" the band gap are not shown. Which geometry, parameters and dispersion?
- Q-10 (p. 8, 10): Fig. 2c shows a sample of 5 Ω. Sec. 2.2 gives 15 µΩ·cm and 20–25 µm, i.e. about 64–80 Ω for 245 nm wires and 210–260 Ω for 135 nm wires. Which sample is shown, and what current densities were applied (the AWG maximum is 500 mV)?
- Q-11 (p. 13): The Fig. 3 caption says "Fe70Ni30" for the 245 nm wire; the text says Fe20Ni80 with Fe70Ni30 modulations.
- Q-12 (p. 10): Table 1 lists 252.202 MHz for full filling; the text gives 352.202 MHz. The text gives 18 ps RMS for 47 ps FWHM (a Gaussian gives 20 ps).
- Q-13 (p. 17): Eleventh harmonic is 3874.222 MHz, not 3885.222 MHz.
- Q-14 (p. 27): Fig. 5 prints "1056,51 MHz"; caption and text give 1056.61 MHz. Caption says "one sixth of the RF period"; the step is one sixth of the excitation period.
- Q-15 (p. 5, 6): Which X-ray incidence angle was used? At normal incidence the XMCD contrast of a wire lying in the plane has no axial component.
- Q-16 (p. 12): The 640 m/s is given without uncertainty; how is the DW position defined (the part of the wire left of the wall is gray in the first two frames of Fig. 3a), and why does the dashed guide imply about half that speed?
- Q-17 (p. 5): "the spatial resolution has been proven to be 10 nm" has no reference in the sentence.
- Q-18 (p. 14, 19): The "30 : 1" and "a reduction of S/N ratio of only slightly above 2" assume shot-noise-limited data and a full-filling reference with the same duty cycle. Are they intended as general figures?
- Q-19 (p. 3, 22–24): Section 1.1 has no text; the acknowledgements (p. 22) and the reference list (p. 23) have placeholders "CC-BY, (????)", two entries titled "Characterization of azimuthal anisotropy in FeNi nanowires" with different authors (2027a, 2027b) and two Gómez-Cruz et al. 2026 entries without a/b labels; Eisebitt et al. is given as Nature 332 (the volume is 432).
- Q-20 (p. 16): Frequencies from 352 MHz to 4.93 GHz were measured but "results are shown here for only one value of each". How were the shown frequencies chosen, and do the others agree?
- Q-21 (p. 12–13): The first two frames of Fig. 3a are "homogeneously gray" in part of the wire (text, p. 12). The authors give two explanations (cancellation, or non-reproducibility). Which applies, and does it bear on the 640 m/s value?
