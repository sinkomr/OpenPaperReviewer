# Phase 0: Extraction

Page numbers are PDF pages of the arXiv v1 file (15 pages: main text pp. 1–10, references pp. 10–15). No supplementary file is included in the PDF.

## 1. Bibliographic header

- **Title (PDF):** Ultrafast Magnetization Induced by Raman-Active Axial Chiral Phonons
- **Title (arXiv listing):** Ultrafast Magnetization Induced from Raman-Active Axial Chiral Phonons (the preposition differs between the PDF and the listing)
- **Authors as printed:** Chuankun Huang†, Alexander Milner†, Jiaming Luo†, Jianbo Ye, Gaihua Ye, Junjie Zhang, Cynthia Nnokwe, Boris I. Yakobson, Rui He, Valery Milner*, Hanyu Zhu* (†equal contribution; *corresponding).
- **Venue / identifier:** arXiv:2609.14179, version v1, submitted 12 Sep 2026. Reviewed: v1 (PDF downloaded 2026-12-18).
- **Public:** yes (arXiv).
- **Notices:** the abstract page (https://arxiv.org/abs/2609.14179v1) shows no correction, withdrawal, retraction or expression of concern, no journal reference and no ancillary files. Only v1 exists.

## 2. Abstract (verbatim, PDF p. 1)

"Axial chiral phonons, which carry angular momentum and exhibit unusually large magnetic moments, provide a new degree of freedom for controlling the time-reversal symmetry and magnetic properties of quantum materials. While infrared-active axial phonons are efficiently excited to large amplitudes by circularly polarized terahertz pulses, their application may be constrained by short lifetimes, small penetration depths, low spatial resolution, and limited availability of optical sources. Here, we report that an axial Raman-active phonon mode in CeF3 exhibits a significant magnetic moment and an exceedingly long lifetime that more closely matches the paramagnetic spin dynamics. The axial phonon population is resonantly driven by a near-infrared laser pulse with rotating linear polarization, known as an optical centrifuge, a coherent control scheme never applied to solids before. The phonon-driven magnetization observed by time-resolved Faraday rotation scales quadratically with incident power and rapidly decreases at high temperatures, consistent with the phonon inverse Faraday effect from many-body spin-phonon coupling. Our findings open a new avenue for using shaped laser pulses from widely accessible light sources to manipulate coherent axial chiral phonons and ultrafast spintronics."

The arXiv listing abstract (citation_abstract metadata) is word-for-word the same, except that it reads "consistent with phonon inverse Faraday effect" (no "the") at one place.

## 3. Figures, tables and equations

**Fig. 1 (p. 4).** Magneto-Raman of CeF3.
- 1A: circular-polarization-resolved Raman spectrum, 7 T, 11 K, two channels. E(1)g peak near 2.35 THz (peak heights ≈0.88 and ≈0.64 of full scale, p. 4); three further Eg pairs at ≈9.5, ≈11.3 and ≈11.9 THz that split much more. Axis is broken between 2.4 and 9 THz.
- 1B: peak position of E(1)g versus B at 11 K, 0–7 T, 8 field values, error bars on every point. At 7 T read from the 300 dpi crop: upper branch 2.3549 ± 0.0013 THz, lower branch 2.3482 ± 0.0010 THz (axis ticks 2.348, 2.352, 2.356). Splitting at 7 T ≈ 0.0067 ± 0.0016 THz. Zero-field positions ≈2.3509 and ≈2.3514 THz (error bars ≈ ±0.0015). Reading uncertainty of the axis ≈ ±0.0003 THz.
- 1C: schematic of the shear mode and the centrifuge field. No data.
- Text, p. 3: moment "0.07" (unit symbol lost in extraction, taken to be Bohr magnetons) at 11 K; "elastic scattering lifetime … more than 6 ps"; DFPT atomic displacement in Fig. 1C and Fig. S2 (not supplied); first-principles frequency in Table S1 (not supplied).

**Fig. 2 (p. 5).** Centrifuge-driven dynamics.
- 2A: setup (796 nm centrifuge, Pockels cell reverses rotation direction at 26 Hz per the timing diagram, frequency-doubled probe, LHe cryostat, balanced polarimeter with boxcar and lock-in). No numbers.
- 2B: 3D map of Raman intensity against centrifuge frequency (±1–7 THz range stated in text p. 4) and Raman shift; resonance at ±2.35 THz. No intensity scale beyond "arb. units", the map is shown as a perspective plot.
- 2C: Raman intensity against delay, 1.4 K, ≈30 points from −150 to ≈1600 ps; peak at ≈ +25 ps (±20), model fit "τph = 281 ± 7 ps". Read from plot: intensity ≈0.37 at 300 ps, ≈0.09 at 700 ps, ≈0.03 at 1000 ps, ≈0.01 at 1300 ps (±0.03).
- Eq. (1), p. 6: driven damped oscillator for Q(t). Eq. (2), p. 6: paramagnetic relaxation dM/dt = −M/τs + χ B(t)/μ0-type driving, with B(t) = B0 n(t), B0 free.
- Text, p. 6: fitted spin lifetime "74 ± 5 ps at 1.4 K".

**Fig. 3 (p. 7).** Faraday rotation.
- 3A: rotation (µrad) against delay, 300–600 ps. Resonant 2.35 THz: RP (blue) −34 µrad at 300 ps, −29 at 350, −23 at 400, −17 at 450, −16 at 500, −12 at 550, −9 at 600; LP (red) +33, +29, +25, +18, +17, +15, +12 (reading uncertainty ±1.5 µrad). Non-resonant 1.96 THz: 4 delays (300, 400, 500, 600 ps) per helicity, values between −3 and +3 µrad. No error bars. Temperature and pump energy of this panel are not stated in the caption or text (the caption of 3B gives 1.4 K).
- 3B: rotation against pump energy at 350 ps, 1.4 K: 0 µrad at 0 µJ (±1), 1.7 ± 1.3 at ≈20 µJ, 3.1 ± 1.2 at ≈24 µJ, 9.8 ± 1.7 at ≈41 µJ, 19.7 ± 2.3 at ≈49 µJ (energy bars ≈ ±1.5 µJ). Quadratic fit curve passes ≈16 µrad at 49 µJ and 23 µrad at 59 µJ. Five points in total, four with non-zero energy, covering a factor 2.5 in energy.
- Text, p. 7: delay 350 ps = 2.5 τFWHM, pump intensity there "below 0.06% of peak power"; polarization-drag estimate "10-8 rad" (Supplementary Sec. 6, not supplied); OIFE from one CP component "three orders of magnitude larger than PIFE"; remnant OIFE "below 1 μrad".

**Fig. 4 (p. 9).**
- 4A: peak splitting against T at B = 7 T, two samples. Sample 1 (red): ≈0.0071 ± 0.0014 THz at 11 K, 0.0038 ± 0.0017 at 20 K, 0.0021 ± 0.0019 at 30 K, 0.0005 ± 0.0018 at 50 K, 0.0004 ± 0.0023 at 80 K. Sample 2 (blue): 0.0050 ± 0.0010 at ≈14.5 K, 0.0034 ± 0.0011 at 20 K, 0.0030 ± 0.0015 at 30 K, 0.0032 ± 0.0013 at 50 K, 0.0017 ± 0.0023 at 80 K (±0.0003 reading). Solid curve ("Fit") rises as ≈1/T and crosses the plot top (0.009 THz) at T ≈ 8.4 K ± 0.3 K.
- 4B: rotation (µrad) at 350 ps delay against T, no error bars: 24 at ≈1.4 K; ≈52 at 8 K, ≈51 at 10 K, ≈47 at 12 K, ≈43 at 15.5 K; none between 16 and 20 K; 32 at 20 K, 26 at 21 K, 19 at 24 K, 13 at 26 K, 10 at 28 K, ≈7 at 30 K, ≈3 at 31–33 K. Red dashed "1/T dependence" curve is off the top of the plot (>60 µrad) below ≈15 K, ≈47 µrad at 20 K, ≈37 at 25 K, ≈21 at 45 K (reading ±3 µrad). Pump energy not stated. Caption: "The 2–8 K gap is due to the unreliable temperature control from helium convection."
- Text, p. 8: saturation splitting "0.008 THz" at 7 T; known out-of-plane g-factor (value not given, cites ref 56).
- Text, pp. 9–10: effective field "on the order of 10 µT at 10 K"; theory "20 mT" at "~47 GW/cm2" with "Q ≃ 0.7" and 2–3 pm displacement.

**Equations:** Eq. 1 (p. 6), Eq. 2 (p. 6). Other expressions on p. 8 (CEF terms, tanh population) did not survive text extraction; read from the page image.

## 4. Methods (as stated)

- **Samples:** "CeF3 crystals", "bulk CeF3 crystal", "single crystalline CeF3" (pp. 3, 5, 10). Fig. 4A names Sample 1 and Sample 2 (magneto-Raman). Which sample or how many crystals were used for Figs. 2 and 3 is not stated. The abstract says "CeF3", the methods and results "CeF3", the discussion "single crystalline CeF3"; LaF3 appears only as a literature comparison for Raman (ref 40).
- **Laser:** Ti:sapphire, 35 fs transform limit, 1 kHz, 796 nm centre (p. 3). Centrifuge pulse τFWHM = 139 ps at near-constant rotation frequency (p. 4). Probe is frequency-doubled, shaped to 0.03 THz bandwidth, ≈5 ps (p. 4–5); the shortest probe ≈70 fs for birefringence (Fig. S3, not supplied).
- **Detection:** time-resolved Raman via spectrometer; Faraday rotation via Wollaston prism and balanced detector, boxcar and lock-in at 26 Hz helicity modulation (Fig. 2A).
- **Temperature:** liquid-helium cryostat, 1.4 K to ≈33 K (Fig. 4B); static magneto-Raman at 11 K, 7 T.
- **Analysis:** Raman time trace fitted with a four-wave-mixing model plus phonon population (Supplementary Sec. 6, not supplied); Faraday data fitted with Eq. 2, B0 free, n(t) taken from the Raman fit.
- **Calculations:** DFPT/first-principles (VASP, refs 60–64 appear only in the reference list and are not cited in the main text).
- **Stated but not shown:** sample thickness, orientation, size, quality; pump spot size; pump energy for Figs. 3A and 4B; number of repeats; error-bar definitions; g-factor value; Verdet constant value; calibration from µrad to magnetization; the "centrifuge frequency" convention (rotation frequency versus Raman shift); how the OIFE subtraction was done ("after carefully subtracting the trivial optical inverse Faraday effect (OIFE) from each individual beam", p. 3).

**Left unstated:** crystal thickness and axis relative to beam; pump focal size and peak intensity used in the experiments; pump energy for Figs. 3A and 4B; how many data sets or crystals back each figure; definition of error bars; whether Fig. 3A was taken at 1.4 K; the pulse-energy range over which signals were linear or quadratic; the equilibrium Verdet constant and its source for 398 nm at low T; a Faraday measurement of the helicity-odd signal on LaF3 or any non-4f crystal; the value of the CEF transition frequency compared with the centrifuge frequency.

## 5. Supplementary material

Not supplied (the PDF holds the main text and references only; arXiv lists no ancillary files). The main text refers to: Supplementary Sec. 3 (centrifuge frequency), Sec. 6 (four-wave-mixing model; polarization-drag estimate; OIFE estimate; quasi-static 1/T model; Verdet constant), Fig. S2 (displacement pattern), Fig. S3 (birefringence oscillation), Fig. S4A (excitation efficiency against centrifuge frequency precision), Table S1 (DFPT frequencies). References 60–73 are in the list but are not cited in the main text, which suggests they belong to the supplement. Not found on a publisher's page (no published version).

## 6. Data and code availability

The PDF contains no data availability or code availability statement.

## 7. Headline claims

| Id (later) | Claim | Location | Tier |
|---|---|---|---|
| H1 | An axial Raman-active mode at 2.35 THz in CeF3 has "a significant magnetic moment" (0.07 at 11 K) | Abstract; p. 3; Fig. 1 | 2 |
| H2 | The phonon has "an exceedingly long lifetime": population lifetime 281 ps at 1.4 K, two orders longer than other modes | Abstract; pp. 2–3, p. 6; Fig. 2C | 3 |
| H3 | An optical centrifuge resonantly drives the axial phonon population, "never applied to solids before" | Abstract; pp. 2–6; Fig. 2B | 3 |
| H4 | Phonon-driven magnetization is observed by time-resolved Faraday rotation, with helicity-controlled sign | Abstract; p. 6–7; Fig. 3A | 3 |
| H5 | The magnetization "scales quadratically with incident power" | Abstract; Fig. 3B | 2 |
| H6 | The signal "rapidly decreases at high temperatures, consistent with the phonon inverse Faraday effect from many-body spin-phonon coupling" | Abstract; p. 9; Fig. 4 | 2 |
| H7 | The effect is separated from the optical inverse Faraday effect, the nonlinear Kerr effect, the mechanical Faraday effect and direct CEF excitation | pp. 3, 7–8 | 3 |
| H8 | Spin lifetime 74 ± 5 ps and the effective field model reproduce the magnetization dynamics | p. 6 | 2 |
| H9 | The phonon magnetic moment arises from many-body spin-lattice coupling (Zeeman splitting follows spin population) | p. 8; Fig. 4A | 2 |
| H10 | The work "opens a new avenue" for shaped laser pulses to control axial phonons and spintronics | Abstract; p. 10 | 1–2 |

## 8. Open questions

- Q-1 (p. 3, Fig. 1B): The 7 T splitting read from Fig. 1B is ≈0.0067 THz. Is the "0.07" moment defined so that splitting = μ·B/h (which gives 0.068) or 2μ·B/h (which gives 0.034)?
- Q-2 (p. 6): The time window of Fig. 3A (300–600 ps) is after the pump. If M(t) follows n(t) there, how is τs = 74 ± 5 ps constrained, given that B0 is free?
- Q-3 (p. 7, Fig. 3A): What are the pump energy, temperature and sample for Fig. 3A? What are the error bars? The 350 ps value is ≈29 µrad here but ≈20 µrad at 49 µJ in Fig. 3B and ≈24 µrad at 1.4 K in Fig. 4B.
- Q-4 (p. 7, Fig. 3B): The energy range is 20–49 µJ (factor 2.5). Can a quadratic dependence be distinguished from other power laws or from an offset (for instance a threshold from multiphoton absorption, since 3 × 1.56 eV = 4.7 eV exceeds the stated 4.5 eV gap)? Is an exponent with uncertainty available?
- Q-5 (p. 7): The off-resonance control is at one frequency (1.96 THz) with four delays per helicity. Is there a Faraday-rotation-versus-centrifuge-frequency scan, and a control on a crystal without 4f electrons?
- Q-6 (p. 9, Fig. 4B): No error bars; no pump energy; a 16–20 K gap as well as the stated 2–8 K gap; the signal at 1.4 K is half that at 8 K. Is the rapid fall above 25 K due to τph(T), τs(T) or both? No τph(T) or τs(T) is shown.
- Q-7 (p. 8, Fig. 4A): The solid curve rises as 1/T and exceeds the stated saturation value of 0.008 THz below ≈10 K. The tanh form given in the text would not. Which function was fitted, and what is g?
- Q-8 (p. 5–6): The Raman signal decay (281 ps) is taken as the phonon population lifetime. What independent evidence (for instance antiStokes/Stokes ratio, or temperature dependence) separates population decay from other long-lived effects (for instance heating, CEF populations)?
- Q-9 (pp. 9–10): The paper's predicted effective field is 20 mT and the observed is "10 µT at 10 K", a factor ≈2000. Is the model then tested in amplitude at all?
- Q-10 (p. 10): The abstract says "ultrafast" but data start at 300 ps after the pulse centre, and the time resolution of the response is set by a 139 ps pump and a 5 ps probe. What time scale does "ultrafast" refer to?
- Q-11 (p. 2): "previously been overlooked in the literature": does the 2.35 THz E(1)g mode appear in earlier CeF3 Raman and magneto-Raman work (refs 23, 24, 41)?
- Q-12 (p. 2): ref 21 (arXiv 2607.08519), cited for polaritons, reports in the same material a helicity-dependent magnetization from crystal-field transitions at 4.2 and 8.8 THz. Does the paper discuss this as a competing route?
- Q-13 (p. 3): "after carefully subtracting the trivial optical inverse Faraday effect" – the subtraction is not described in the main text. What does it consist of?
- Q-14 (p. 10): No data or code availability statement.
- Q-15 (p. 4): The paper defines the "centrifuge frequency" as the rotation frequency of the polarization. For a two-fold symmetric Raman tensor (E_g) the driven term rotates at twice that frequency. Is the plotted frequency the Raman shift (2 × rotation frequency)?
