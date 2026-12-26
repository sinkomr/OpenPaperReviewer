# Extraction

## 1. Bibliographic header

- **Title:** Bias-free superconducting microwave nonreciprocity from a passive nonlinear resonator
- **Authors (as printed):** Brendan MacKay, Abdul Mohamed, Andrea Alù, Shabir Barzanjeh
- **Server / identifier:** arXiv:2611.10915v1 [quant-ph], 7 Nov 2026; 17 pages; publicly available
- **Landing page:** https://arxiv.org/abs/2611.10915v1 (fetched in this run). Only v1 listed; no withdrawal, replacement, journal reference or other notice; no ancillary files. arXiv non-exclusive distribution licence.

## 2. Abstract (verbatim)

Routing microwave tones in a nonreciprocal fashion in a superconducting chip usually requires an external bias, commonly in the form of static magnetic fields, pump tones or temporal modulation. Here we demonstrate microwave nonreciprocity in a bias-free, passive platform, a single nonlinear superconducting resonator patterned in one film without Josephson junctions. Unequal coupling with the two feeding ports makes its nonlinear resonance shift direction-dependent, and its sharp Fano lineshape converts this asymmetric response into a large transmission contrast when excited from opposite directions. Our niobium nitride (NbN) device reaches a directional contrast of 53.0 dB at an insertion loss of 4.6 dB, and it exceeds 20 dB over 9.7 MHz. Time-resolved measurements show that the device routes pulses from 2 µs to 1 ms with more than 30 dB of contrast and switches within a few microseconds. Made with the same technology as superconducting amplifiers, such bias-free nonreciprocal components could simplify the on-chip routing of strong pump and control tones in quantum processors.

The listing abstract was returned only as a paraphrase by the fetch tool; no difference in numbers was seen.

## 3. Figures, tables and equations

- **Fig. 1** (p. 2): device sketch; model Fano curves for forward/backward drive (drive near the linear zero, about -3.3 half-linewidths).
- **Fig. 2** (p. 3): idealized pure-Kerr mechanism at ω-ω0 = -4.5γ. d: 43 dB, window 10 log10 ρ = 3.8 dB. e: ceiling against ε at c = 3.25.
- **Eq. (1), (2)** (p. 5): Fano form and contrast ceiling.
- **Fig. 3** (p. 4): circuit, layout, micrographs; d, e linear data and fits (zero -50 dB at 10.032 GHz, max -3.9 dB at 10.050 GHz; reflection dips 30 dB and 4.6 dB); f ceiling map.
- **Fig. 4** (p. 6): forward, backward and contrast maps, both sweep directions. Upward-sweep high-contrast region above about 0.2 dBm starts sharply at 10.016 GHz (read ± 0.5 MHz). Maxima 53.0 dB (10.0254 GHz, +0.7 dBm) and 52.8 dB.
- **Fig. 5** (p. 7): a envelope (-3.8 to -3.95 dB); b peak contrast vs power, model peak 33 dB; c minimum -50 to about -57 dB; d bandwidth (about 10 MHz at 20 dB); e 5 µs and 1 ms pulses: forward level -9.6 dB, switching near 3 ± 0.3 µs in the 5 µs trace, forward about -29 ± 2 dB and backward about -42 dB at 2 µs; f grid-maximum contrast vs time; g delays 0.2-1.3 µs; h zero shift.
- **Fig. 6** (p. 8): mode 1 (8.493 GHz, zero above) and mode 2; e peak contrast vs Kerr shift (mode 2 data to δ/γ ≈ 1.9, about 18 dB; reversed mode-1 model about 32 dB at 3.1, about 41 dB above 3.3).
- Text values (p. 5-6, 12-13): γ1, γ2, γp, γi over 2π = 2.60, 1.08, 0.29, 1.38 MHz; ρ = 2.41; |tb|^2 = -14.6 dB; Z = -0.941 + 3.25i; Q loaded/external/internal 940/1370/3640; collapse shift 2.43 dB; K/2π = -0.75 Hz per photon (fit), -1.2 ± 0.2 (slopes); β = 0.187.

## 4. Methods

- **Samples:** one chip, one device (NbN 10 nm on Si); two resonator modes; DC port unbonded for main CW data, bonded later for current tuning and pulses.
- **CW:** dilution refrigerator about 10 mK; R&S ZNB, 1 kHz IF, 2001 points 10.00-10.08 GHz; -30 to +5 dBm (0.1 dB steps) up and down; attenuator step 0.88 dB corrected above -5 dBm.
- **Calibration:** noise thermometry (G = 50.78 ± 0.06 dB, 0.27 dB systematic; 13.6 added quanta), Ain = 41.6 dB; path factors fitted jointly with the linear model; 0.7 dB systematic on absolute transmission.
- **Pulses:** SGS100A source, FSW zero span; 2 µs/20 µs, 5 µs/50 µs, 1 ms/10 ms; 30-pulse average; divided by bypass; 1.7 ± 0.5 dB route offset removed.
- **Fits:** linear fit 60 random starts; nonlinear soft-l1, two parameters; transient frequencies (±1.2 MHz) and hysteretic regions excluded.
- **Unstated:** pulse-integrated forward loss; which sweep gives 9.7 MHz; CW data with DC bonded; residual and phase plots of the linear fit; uncertainty on fitted rates; repeat cooldowns.

## 5. Supplementary material

Not supplied and not in arXiv ancillary files: Supplementary Information (Notes 4-17, Figs. S1, S13 and others, comparison of on-chip approaches, collapse, layout model) and Supplementary Software. No journal version was found (no DOI other than the arXiv one).

## 6. Data and code availability

Data on request; layout-model code as Supplementary Software (not available); analysis code on request.

## 7. Headline claims

1. Passive, bias-free, junction-free single-resonator nonreciprocity (abstract; tier 2).
2. Direction-dependent Kerr shift converted by Fano lineshape (abstract; tier 2).
3. 53.0 dB contrast at 4.6 dB insertion loss (abstract; tier 2).
4. More than 20 dB over 9.7 MHz (abstract; tier 2).
5. Pulses 2 µs to 1 ms with more than 30 dB; switching within a few µs (abstract; tier 2).

## 8. Open questions

- Q-1: What is the forward insertion loss for pulses? (p. 9)
- Q-2: Do 2 µs pulses reach 33 dB at the 5 µs operating point? (p. 9)
- Q-3: Does the backward wave really barely shift the resonance at the measured optimum? (p. 4, 6)
- Q-4: Is the stored photon number consistent with input power and transmission? (p. 8)
- Q-5: Does the 10.016 GHz switching event affect the bandwidth? (p. 6-7, 11)
- Q-6: Does the self-calibration affect the third-channel inference? (p. 12)
- Q-7: Why does the pulsed collapse shift (3.3 dB) differ from CW (2.43 dB)? (p. 9)

No text addressed to a reviewer or AI system was found in the paper.
