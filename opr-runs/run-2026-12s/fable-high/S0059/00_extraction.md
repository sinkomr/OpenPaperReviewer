# Phase 0: Extraction

Review mode: standard (the run is automated; the intake question was not asked, see `prompt.md`).

## 1. Bibliographic header

- **Title:** Interfacial Orbital Rashba Edelstein Effect Identified in CoO/Cu/Pt Trilayers
- **Authors as printed:** C. Schmitt, S. Krishnia, E. Galíndez-Ruales, H. Meer, T. Kikkawa, T. Denneulin, A. Kovács, O. Kuschel, R. E. Dunin-Borkowski, E. Saitoh, T. Kuschel, Y. Mokrousov, M. Kläui
- **Venue:** arXiv preprint, cond-mat.mtrl-sci
- **Identifier:** arXiv:2610.34292
- **Version reviewed:** v1, submitted 25 October 2026 (PDF dated October 25, 2026; 20 pages, of which pp. 16-20 are the Supplementary Information)
- **Publicly available:** yes, https://arxiv.org/abs/2610.34292v1
- **Notices on the landing page:** none found. The abstract page (fetched 2026-12-20) lists a single version, no comment field, no journal reference, no DOI, no withdrawal or correction notice, and no ancillary files.

## 2. Abstract (verbatim, from the PDF, p. 2)

> We investigate the generation of orbital angular momentum currents at engineered Cu–oxide interfaces using CoO/Cu/Pt thin-film trilayers. Angular-dependent magnetoresistance measurements on samples with varying Cu interlayer thickness reveal systematic changes in both longitudinal and transverse resistance components, including a sign inversion of the signal. By systematically varying the Cu interlayer thicknesses, we disentangle the spin and orbital contributions to the magnetoresistive response. Our results show that large orbital currents originate from the interfacial orbital Rashba–Edelstein effect due to the presence of the Cu–O bonds at the CoO/Cu interface. Unlike previously studied CoO/Cu bilayers that rely on uncontrolled natural oxidation, our trilayer geometry enables reproducible and stable orbital-current generation at ambient conditions. Our results identify Cu–oxide interfaces as efficient sources of orbital angular momentum and clarify the microscopic mechanism underlying orbital current generation. Consequently, this work establishes a well-defined materials platform for all-orbitronic devices that does not require relativistic spin–orbit coupling or orbital-spin interconversion processes.

The abstract on the arXiv listing is the same text (hyphens in place of en dashes).

## 3. Figures, tables and equations

The paper has no tables. Values read from plots were taken from panels cropped and rendered at 400-450 dpi.

**Fig. 1 (p. 5).** (a) X-ray reflectometry (XRR), intensity (a.u.) against 2θ = 0-12°, for the samples with 4 nm and 25 nm Cu, each with a fit. (b) HAADF-STEM cross-section with FFT inset, scale bar 5 nm; layers labelled Pt, Cu, CoO, MgO. (c) Map of in-plane deformation εxx from geometric phase analysis, referenced to MgO, colour scale −30% to +30%; printed labels "0%" (CoO/MgO), "−15%" (Cu), "−10%" (Pt region), and arrows marking "dislocations" at the CoO/Cu interface.
- Text values (pp. 4-5): roughness of CoO and Cu layers "below 0.4 nm"; Pt "maximum roughness of 0.3 nm"; dislocation spacing "approximately 1.3 nm". No fit-parameter table and no uncertainties.
- Read from Fig. 1(c): dislocation contrast repeats about every 28 px against a 5 nm scale bar of about 105 px in panel (b), i.e. 1.3 ± 0.1 nm. Layer thicknesses in panel (b): Cu about 5.5 ± 0.5 nm, CoO about 5.7 ± 0.5 nm. Which sample (Cu thickness) was imaged is not stated.

**Fig. 2 (p. 7).** (a) Hall-bar schematic: bar width 6 µm, arm width 2 µm, definition of the in-plane angle α between current jc (x) and field H. (b)-(d) Transverse ΔRxy (mΩ) against α, two sweep directions (blue and orange), for CoO(5)/Pt(2), CoO(5)/Cu(3)/Pt(2) and CoO(5)/Cu(6)/Pt(2). Conditions (text, p. 6): 200 K, μ0H = 11 T.
- (b) 0 nm Cu: sinusoid, maximum +10 mΩ at α ≈ 45°, minimum −10.7 mΩ at ≈ 135° (±0.5 mΩ); small hysteretic features near 0°, 90°, 180°.
- (c) 3 nm Cu: square-wave-like, plateaus +22.5 and −24.5 mΩ (±1 mΩ), switching near α ≈ 10°, 100°, 190° on the up-sweep; essentially flat within each plateau.
- (d) 6 nm Cu: sinusoid with minimum −10 mΩ at ≈ 45° and maximum +12.3 mΩ at ≈ 135° (±0.5 mΩ); hysteretic excursions near 0°, 90°, 180°, with up- and down-sweep separated by 17.5 ± 1.5 mΩ.

**Fig. 3 (p. 9).** ΔRxy/R̄xx (10⁻³) against Cu thickness for the sinusoidal component ("A × sin²", blue discs) and the "Hysteresis signal" (green squares). Markers are present at 0, 1, 2, 3, 4, 6 and 25 nm; there is no marker at 5 nm. Values read from marker centroids (axis ticks located to 1 px; ±0.03 × 10⁻³):

| tCu (nm) | sinusoidal (10⁻³) | hysteretic (10⁻³) |
|---|---|---|
| 0 | +0.12 (disc partly hidden) | 0.00 |
| 1 | +0.12 (disc partly hidden) | +0.33 |
| 2 | +0.05 | +0.45 |
| 3 | −0.02 | +0.91 |
| 4 | −0.29 | +0.99 |
| 6 | −7.12 | +2.57 |
| 25 | −5.27 | +1.88 |

R̄xx is not defined in the text and its values are not given. Error bars are smaller than the markers except at 6 nm.

**Text values with Fig. 3 (p. 9, from SI-3).** Cu(3 nm): sheet resistance 33 Ω/square, "roughly 82%" of the current in Cu. Cu(6 nm): 10 Ω/square, "about 94%".

**Fig. S1 (p. 17).** ΔRxy(α) for Cu thickness (a) 0, (b) 1, (c) 2, (d) 3, (e) 4, (f) 5, (g) 6, (h) 25 nm (the last panel is labelled "d)" in the figure). Panels (a), (d), (g) are the data of Fig. 2(b)-(d). Peak-to-peak ranges read from the panels: (b) 1 nm, +43 to −46 mΩ; (c) 2 nm, +32 to −31 mΩ; (e) 4 nm, plateaus near +15…+21 and −10…−18 mΩ, gap between sweeps 35 ± 2 mΩ; (f) 5 nm, reversible part −2 to +4 mΩ, gap between sweeps 18 ± 2 mΩ, with a drift at the end of the scan; (h) 25 nm, reversible part −1.3 to +2.1 mΩ, gap 3.4 ± 0.4 mΩ.

**SI-3 (pp. 18-19), resistivity model.** Equation: ρ(d) = ρ0 (1 + 3ℓ/8d) (simplified Fuchs-Sondheimer, fully diffuse). Inputs: ρCu,bulk = 1.68 × 10⁻⁸ Ωm, ρPt,bulk = 1.06 × 10⁻⁷ Ωm [37]; ℓCu = 39 nm [38], ℓPt = 10 nm [39]. Results: ρCu(6 nm) = 5.8 × 10⁻⁸ Ωm, ρCu(3 nm) = 9.9 × 10⁻⁸ Ωm, ρPt(2 nm) = 3.0 × 10⁻⁷ Ωm. Measured on CoO(5)/metal bilayers: ρCu,Exp(6 nm) = 4.9 × 10⁻⁸ Ωm, ρCu,Exp(3 nm) = 50.4 × 10⁻⁸ Ωm, ρPt,Exp(2 nm) = 23.5 × 10⁻⁸ Ωm (Cu uncapped and oxidised in these calibration samples). Current-division equation: ICu = Itotal × Rs,Pt/(Rs,Cu + Rs,Pt).

**Fig. S2 (p. 20).** (a) HAADF-STEM image and EELS elemental maps (Mg, Co, O, Cu, Pt), scale bar 5 nm. (b) Atomic-fraction profiles along the growth direction, probe position 0-20 nm. Read from (b): Cu plateau about 98 at.% between about 9.5 and 13 nm; Cu half-maximum at 8.5 and 15.3 nm (width 6.8 ± 0.3 nm); Co and O fall from 90% to 10% of their plateau over about 1.5 nm (8.0 to 9.5 nm) and Cu rises over about 1.2 nm; O is 0 ± 1 at.% from 10 to 17 nm; Pt peaks at 88 at.% at 16.4 nm; a Pt signal of 1-3 at.% is present from 8 to 13 nm; Cu shows a secondary bump of about 5-6 at.% at 17.5 nm, outside the Pt peak; O is 1-2 at.% between 17.5 and 20 nm. Which sample was measured is not stated.

## 4. Methods

As stated:
- Growth (p. 4; SI-1, p. 16): MgO(001)//CoO(5 nm)/Cu(tCu)/Pt(2 nm), reactive magnetron sputtering in a ULVAC QAM 4, base pressure < 1.2 × 10⁻⁵ Pa; MgO annealed 770 °C, 2 h; CoO from a Co target in Ar (15 sccm) + O2 (2 sccm) at 573 °C, RF 150 W; Cu and Pt by DC sputtering at room temperature in a separate chamber, in situ without breaking vacuum.
- Sample lists. Results (p. 4): "with the thickness tCu of the Cu layer varying between 0 nm and 25 nm". SI-2 (p. 17): "7 samples with Cu thicknesses varying between 0 nm and 6 nm in 1 nm steps and on an additional sample with 25 nm Cu interlayer". Data shown: Fig. 2 for 0, 3, 6 nm; Fig. S1 for all eight; Fig. 3 for seven (5 nm absent); XRR for 4 and 25 nm; STEM/EELS for one sample of unstated thickness.
- Devices (p. 5-6; SI-1): Hall bars along [100], bar 6 µm wide, two transverse arms 2 µm wide, separated by 6 µm; optical lithography and Ar ion etching.
- Transport (p. 6; SI-1): 200 K, in-plane field 11 T rotated by a piezo rotator in a VTI; current 105 µA from a Keithley 6221, alternating polarity (square wave, with a delay before acquisition); voltages with a Keithley 2182A; each value the mean of 100 measurements, each the mean of both polarities; "error bars denote the standard deviation".
- Structure (pp. 4-5; SI-4): XRR; HAADF-STEM and EELS on a FIB lamella (Ga+, 30 kV, final 5 kV), TFS Spectra at 300 kV with Gatan Continuum; GPA with Digital Micrograph and a plugin.
- Analysis: amplitudes of hysteretic and sinusoidal components "extracted" from Rxy (p. 8); current division from the model in SI-3.

Not stated:
- How the hysteretic and sinusoidal amplitudes are defined and extracted (fit function, angular range), and the definition and values of R̄xx used for Fig. 3.
- The longitudinal resistance or sheet resistance of any trilayer; no longitudinal magnetoresistance data are shown.
- Number of devices per sample, repeat measurements, device-to-device or run-to-run spread.
- Field dependence and temperature dependence of the signals (one field, one temperature).
- Any measurement over time or after storage in air.
- XRR fit parameters and their uncertainties; which sample the STEM/EELS lamella came from; EELS probe size, energy resolution, quantification method, and whether fine structure of the Cu L or O K edges was examined.
- Why the 5 nm sample is absent from Fig. 3.
- Any reference sample without CoO, without Pt, or with a different capping layer.

## 5. Supplementary material

The Supplementary Information (SI-1 to SI-4, Figs. S1 and S2) is part of the arXiv PDF and was read. The main text refers to "supplementary information-1", "-2", "supplementary material-3" and "Supplementary Information-4"; all four are present. No ancillary files are listed on arXiv. Nothing referred to is missing.

## 6. Data and code availability

The paper contains no data- or code-availability statement.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Transverse ADMR changes systematically with Cu thickness, including a sign inversion | Abstract; Figs. 2, S1 | 1 |
| H2 | Varying the Cu thickness disentangles spin and orbital contributions | Abstract; pp. 8-9 | 2 |
| H3 | Both orbital and spin Hall MR contribute to the signal | Conclusion, p. 10 | 2 |
| H4 | Large orbital currents originate from the interfacial OREE due to Cu-O bonds at the CoO/Cu interface | Title; Abstract; pp. 9-10 | 2 |
| H5 | The generation of dynamic OAM is attributed solely to the OREE at the CoO/Cu interface | Conclusion, p. 10 | 2 |
| H6 | The trilayer enables reproducible and stable orbital-current generation at ambient conditions | Abstract | 2 |
| H7 | Cu-oxide interfaces are identified as efficient OAM sources and the microscopic mechanism is clarified | Abstract | 2 |
| H8 | A platform for all-orbitronic devices that needs no relativistic spin-orbit coupling or orbital-spin interconversion | Abstract | 2 |

## 8. Open questions

- Q-1 (abstract, p. 2): the abstract reports changes in "both longitudinal and transverse" components; where are the longitudinal data?
- Q-2 (p. 9, Fig. 3): why is there no 5 nm point in Fig. 3 when Fig. S1(f) shows the 5 nm scan?
- Q-3 (p. 8, Fig. 3): how are the two amplitudes extracted, and what are R̄xx and its values for each sample?
- Q-4 (p. 9, SI-3): the current shares are 82% at 3 nm and 94% at 6 nm, yet the amplitudes in Fig. 3 change by 2.6× (hysteretic) and 25× (sinusoidal) between 4 and 6 nm; does the signal follow the current share?
- Q-5 (p. 9): is "saturation" at 6 nm established by two points (6 and 25 nm) that differ by about 26%?
- Q-6 (p. 6, p. 8): the sinusoidal component is described as not related to the Néel vector; is it nevertheless counted as orbital magnetoresistance, and what does Ref. [21] say about it?
- Q-7 (pp. 9-10; SI-4): the EELS shows "no significant oxidation"; what evidence shows that Cu-O bonds form at the CoO/Cu interface?
- Q-8 (pp. 9-10): are the Cu/Pt interface, the Pt layer itself and the Cu bulk excluded as sources by a measurement, or by argument only? Is there a sample without Pt or with another cap?
- Q-9 (abstract): what data show reproducibility, stability, or operation at ambient conditions (measurements are at 200 K and 11 T)?
- Q-10 (SI-3, p. 18): ℓPt = 10 nm is taken from Ref. [39] and ρPt,bulk from Ref. [37]; do these two values belong together? Bulk values are room-temperature values while the measurement is at 200 K.
- Q-11 (SI-3, p. 19): the measured Pt resistivity (23.5 × 10⁻⁸ Ωm) is below the model value (30 × 10⁻⁸ Ωm); are the quoted Cu shares then "lower estimates"?
- Q-12 (Fig. S2b, p. 20): what are the Cu bump at 17.5 nm (outside the Pt peak) and the O signal at 17.5-20 nm? Which sample is shown, and what is the spatial resolution?
- Q-13 (p. 5, Fig. 1c): the Pt region is labelled −10% while Cu is −15%; what does this say about the Cu/Pt interface?
- Q-14 (p. 4, p. 5): XRR is shown for two of eight samples and STEM for one; is layer continuity established for the 1-3 nm Cu layers?
- Q-15 (p. 4, p. 9): Ref. [36] is cited only for the absence of a CuO layer; does it report on the Cu/CoO interface as a source of orbital torque?
- Q-16 (p. 7-8): the comparison with CoO/Cu* in Ref. [21] ("closely match", "comparable", "slightly lower") gives no numbers; can it be checked against Ref. [21]?
- Q-17 (Fig. S1 caption and panel labels, p. 17; Fig. S2, p. 20): panel (h) is labelled "d)", a stray "f)" appears, and the copper map is labelled "Cupper".
- Q-18: no text addressed to a reviewer or to an AI system was found in the paper.
