# Phase 0: Extraction

Review mode: standard. The intake question was not asked: the request says the run is automated and nobody can answer (recorded in `prompt.md`).

## 1. Bibliographic header

- **Title:** Thermalization-Controlled Superconducting Diode-Like Transport in Disordered Molybdenum and NbN Thin Films
- **Authors (as printed):** Akhilesh Kumar, Shivani Soni, Gomathi Natarajan, Ramanathaswamy Pandian, Thameemul Ansari M, Pooja Gupta, Sanjay Rai, Edward Prabu Amaladass
- **Venue:** arXiv preprint, cond-mat.supr-con
- **Identifier:** arXiv:2610.39523 (https://arxiv.org/abs/2610.39523v1)
- **Version reviewed:** v1, submitted 29 Oct 2026; PDF of 13 pages
- **Publicly available:** yes
- **Notices on the landing page:** the arXiv abstract page (opened 2026-12-20) shows a single version, no withdrawal notice, no comment field, no journal reference and no ancillary files.
- **How the paper was read:** full text by `pdftotext`; all pages rendered and viewed; Figs. 1 and 3(a,b) are vector graphics, so their data points were read from the path coordinates of the PDF (`pdftocairo -svg`); Fig. 4 is a 300-dpi raster, read by pixel analysis against its tick marks.

## 2. Abstract

In the paper (p. 1), verbatim:

> Superconducting diode effects are characterized by direction-dependent critical currents in the superconducting state. Here, we investigate diode-like transport in 128-nm-thick Mo thin film deposited on Si/SiO₂ substrate by DC magnetron sputtering. The thin film exhibit a superconducting transition temperature TC ≈5.8 K. Pronounced current-direction asymmetry and hysteresis are observed in current-voltage characteristics measured in a closed-cycle refrigerator (CCR). In contrast, the same thin film exhibits a substantially more symmetric response in a 14T cryogenic system with improved sample thermalization. We attribute this strong dependence on the measurement environment to electrothermal effects arising from current-induced Joule heating and finite thermal relaxation. As the current approaches the superconducting-to-resistive switching condition, the emergence of a resistive component leads to a rapid increase in Joule heating, raising the sample temperature and modifying the switching condition. Conversely, during the resistive-to-superconducting transition, residual heating and finite thermal relaxation reduce the switching current. Since P=I2R is independent of current polarity, the observed asymmetry is not associated with polarity-dependent Joule heating but with the interplay of thermal relaxation, sweep history, and thermal boundary conditions. The suppression of the asymmetry under improved thermalization, together with similar behavior observed in NbN reference films, indicates that the apparent diode-like response is strongly influenced by electrothermal effects. These results highlight the need to distinguish thermal switching and hysteresis from intrinsic nonreciprocal superconductivity when identifying superconducting diode effects in transport measurements.

The abstract on the arXiv listing is the same text with plain-text symbols ("Si_SiO2", "TC of 5.8 K" without "≈", "Since P is equal to I2R it is independent of current polarity"). No difference of substance.

## 3. Figures, tables and equations

The paper has six figures, one numbered equation and no tables.

**Fig. 1 (p. 4).** R(T) of the Mo film and I-V curves in the CCR.

- (a) R(T), 2.4 K to 294 K, inset 2 K to 15 K. From the vector data: R = 0 for every point up to 5.29 K; the next point is 7.25 Ω at 5.78 K; then 7.55 Ω at 6.37 K and 7.57 to 7.60 Ω up to 15 K. There is no data point inside the transition. R(294 K) = 6.89 Ω, so R(294 K)/R(6.4 K) = 0.91. Label "Tc = 5.8 K". Reading uncertainty ±0.03 K, ±0.03 Ω (vector coordinates).
- (b) I-V at T = 4.5 K, "In CCR", legend "I+ (forward)" and "I- (backward)". Data points are 2 mA apart from −20 mA to +20 mA (vector coordinates). Forward sweep (−20 → +20 mA): V = −148.6 mV at −20 mA, −29.9 mV at −4 mA, 0 at −2 mA, 0 up to +12 mA, +103.1 mV at +14 mA, +147.0 mV at +20 mA. Backward sweep (+20 → −20 mA): +29.9 mV at +4 mA, 0 at +2 mA, 0 down to −12 mA, −103.8 mV at −14 mA, −148.5 mV at −20 mA. Resistance on the resistive branch 7.35 to 7.46 Ω.
- (c) I-V at T = 4 K in the CCR for 0, 0.1, 0.2, 0.3, 0.4, 0.5 T. Data points 1 mA apart; each curve starts at I = 0, runs to +25 mA, to −25 mA and back to 0. Last zero-voltage point before the jump to the resistive branch, positive / negative side: 0 T +17 / −17 mA; 0.1 T +15 / −15; 0.2 T +14 / −14; 0.3 T +14 / −14; 0.4 T +13 / −13; 0.5 T +12 / −12 mA. Return to zero voltage (last resistive point → first zero point), positive / negative: 0, 0.1, 0.2 T: +4 → +3 / −4 → −3 mA; 0.3 T: +4 → +3 / −3 → −2 mA; 0.4, 0.5 T: +3 → +2 / −3 → −2 mA. Resistive branch 7.3 to 7.5 Ω. Field direction relative to film and current not stated.

**Fig. 2 (p. 5).** (a) Drawn schematic of Mo grains separated by Mo-oxide regions with "intrinsic Josephson weak link" symbols; not data. (b) The forward sweep of Fig. 1(b) alone (return to zero between −4 and −2 mA, jump between +12 and +14 mA).

**Fig. 3 (p. 6).** Structure of the Mo film.

- (a) GI-XRD, 2θ = 15° to 45°, intensity in arbitrary units; X-ray wavelength not stated anywhere. Peak positions and heights above background from the vector data (±0.03°): 17.80° (367), 20.47° (44), 29.07° (116), 34.21° (29), 35.80° (19); a bump at 32.13° of height about 3 to 5; nothing else above about 4. Labels in the figure: 17.8° "(020/200)" MoO₂; a "(110)" Mo star at about 19°, where the curve has no local maximum (it falls monotonically from 137 at 17.99° to 0 at 19.9°); 20.5° "(212)" MoO₃; 29.1° "(202)" MoO₂; 32.1° "(211)" Mo; 34.2° "(−233)" MoO₂; 35.8° "(330)" MoO₂.
- (b) Raman spectrum, 100 to 3200 cm⁻¹, arbitrary units: a background that falls from 100 to about 620 cm⁻¹ and rises steeply above 1100 cm⁻¹; on it one broad hump, maximum between about 790 and 825 cm⁻¹, about 25 units above the neighbouring minima at about 620 and 1070 cm⁻¹ (full range of the plot about 480 units), labelled "MoO₃".
- (c) Plan-view SEM, scale bar 100 nm, fine granular texture; inset cross-section with a thickness marker and the label "Thickness: 128 nm" (no separate scale bar in the inset).

**Fig. 4 (p. 7).** I-V of Mo and NbN in the two cryostats (raster; reading uncertainty about ±0.3 mA and ±2% in V unless stated).

- (a) Mo, CCR, 4.5 K: same data as Fig. 1(b).
- (b) Mo, "14 T Cryogenic system", 4.5 K, ±20 mA, forward and backward sweeps nearly on top of each other. Backward sweep: resistive branch down to about +4.5 mA, V → 0 at +3.0 ± 0.4 mA; on the negative side V = 0 to about −3.5 mA, resistive branch reached at about −5 mA. Forward sweep: still resistive at −3.1 mA, jump on the positive side between about +4 and +5 mA. Resistive branch: 53.8 mV at 19.8 mA and 21.4 mV at 8.0 mA, a straight line through the origin with slope 2.7 Ω.
- (c) NbN 100 nm, CCR, 10 K, ±20 mA. Forward sweep: return to zero at about −1 mA, jump between +11.0 and +12.5 mA. Backward sweep: return to zero at about +1 mA, jump between −11.7 and −12.8 mA. Resistive branch about 65 Ω (1.245 V at 19.1 mA); V ≈ 0.8 V just after the jump.
- (d) NbN 100 nm, 14 T system, 12 K, ±4 mA, one sweep only (legend "I+ (forward)"). Smooth curve with no jump: about ±1 mV at ±1 mA, ±3.5 to 4 mV at ±2 mA, ±58 mV at ±3.9 mA (V/I ≤ 15 Ω).

**Eq. 1 (p. 8).** η = (|Ic+| − |Ic−|) / (|Ic+| + |Ic−|), with the definition "Here IC- is the switching current corresponding to the transition from the normal state to the superconducting state and IC+ is the switching current corresponding to the transition from the superconducting state to the normal state during a negative to positive current sweep". Values in the text (p. 8): Mo 0.71 (CCR) → 0.16 (14 T system), "~ 77.5% (4.4-fold reduction)"; NbN 0.84 (CCR) → "zero".

**Fig. 5 (p. 9).** Drawn schematics of the two mounts: CCR ("Stage-1 40 K", "Stage-2 4.2 K", cold finger, gold-coated puck, insulating tape, "Conduction Cooling") and 14 T system (sample rod, copper washer, puck, insulating tape, He vapour, VTI, "Conduction + Convection Cooling"). Not data.

**Fig. 6 (p. 10).** Energy2D screenshots and sample-temperature curves for "conduction + convection" (left, with fan symbols) and "conduction" (right) at 30 s, 1 min and 4 min. Colour scale 0 °C to 50 °C. A hot strip lies under a stack of five equally thick layers labelled "Solid". The plotted sample temperature rises with time from 0 °C: after 30 s about 14.5 °C against 3.6 °C; after 1 min about 18.5 °C against 7 °C; after 4 min about 22.5 °C against 20.5 °C (reading ±0.5 °C).

Values stated in the text that later phases use: cooling capacities "approximately 1-1.5 W at 4.2 K" for the CCR and "approximately 0.2-0.5 W" for the 14 T system (p. 8); simulation layer sizes and room-temperature material constants (p. 9); deposition 15 min at 50 W, base pressure 3 × 10⁻⁶ mbar, argon 3.2 × 10⁻³ mbar (p. 3).

## 4. Methods

As stated:

- **Mo film:** DC magnetron sputtering on Si/SiO₂; substrates cleaned in DI water, acetone, isopropyl alcohol; target 99.95% Mo; base pressure 3 × 10⁻⁶ mbar; 15 min at 50 W DC; Ar 3.2 × 10⁻³ mbar (p. 3). Thickness 128 nm from cross-sectional SEM.
- **Characterisation:** SEM (Zeiss Crossbeam 340, 3 to 5 kV); GI-XRD at beam line BL-2, RRCAT Indore; Raman at room temperature, 532 nm (Renishaw InVia) (p. 3).
- **Transport:** four-probe; Keithley 6221 or Keithley 2400 as current source, Keithley 2182A nanovoltmeter; CCR "Oxford Instruments, Model RDK-101D" with Mercury iTC controller; "The I-V characteristics were measured by sweeping the current from +20 mA to −20 mA with a step size of 1 mA"; second system "14 T cryogenic magneto-transport system (Cryogenic Ltd., UK)"; "The same four-probe configuration, current source, and nano-voltmeter were used" (pp. 3-4).
- **Simulation:** Energy2D; stack sizes and room-temperature constants on p. 9; an initial temperature gradient relaxes with and without convection; "No Joule-heating power was used as a source term".
- **Statistics:** none. No uncertainties on any quantity, no repeated sweeps, no second sample of either material.

Lists of samples, each time the paper gives one:

- Abstract: "128-nm-thick Mo thin film"; "NbN reference films".
- Introduction (p. 3): "128 nm thick superconducting Mo thin films"; "The control experiment on NbN thin films".
- Methods (pp. 3-4): "Molybdenum (Mo) thin films"; "NbN thin-film samples were also measured in both systems".
- Results (pp. 7-8): "an NbN thin film"; "the 128 nm thick Mo thin film"; "a 100 nm thick NbN thin film"; "the same NbN thin film".
- Conclusion: "Mo and NbN thin films".

Data are shown for one Mo film (Figs. 1 to 4) and one NbN film (Fig. 4c, d). The plural "films" is not matched by data for more than one of each.

Left unstated, and needed by a reader:

- The X-ray wavelength or energy of the GI-XRD, the incidence angle and the reference patterns used for indexing.
- Any composition measurement of the Mo film (oxygen, nitrogen, carbon content).
- How the NbN film was made, its Tc, its R(T) and any structural data.
- The sample geometry for transport: patterned or not, width, contact spacing, contact type and contact resistance; the measuring current for R(T); which cryostat Fig. 1(a) was taken in.
- Where the thermometer sits relative to the sample in each cryostat; the helium pressure or flow in the 14 T system; whether R(T) or Tc was checked in the 14 T system.
- The dwell time per current step, the sweep rate, and whether the source was run DC or pulsed.
- The order and dates of the two cryostat measurements and whether contacts were remade between them.
- The direction of the magnetic field in Fig. 1(c).
- The origin of the quoted cooling capacities.
- The Energy2D boundary conditions (temperatures, fan settings, fluid).

## 5. Supplementary material

None supplied and none referred to in the main text. The arXiv listing has no ancillary files. Nothing is missing.

## 6. Data and code availability

The paper makes no statement about data or code availability.

## 7. Headline claims

1. "The thin film exhibit a superconducting transition temperature TC ≈5.8 K." (Abstract; Fig. 1a). Tier 1.
2. "Pronounced current-direction asymmetry and hysteresis are observed in current-voltage characteristics measured in a closed-cycle refrigerator (CCR)." (Abstract; Figs. 1b, 4a). Tier 2.
3. "In contrast, the same thin film exhibits a substantially more symmetric response in a 14T cryogenic system with improved sample thermalization." (Abstract; Fig. 4b). Tier 2.
4. The mechanism: "As the current approaches the superconducting-to-resistive switching condition, the emergence of a resistive component leads to a rapid increase in Joule heating … residual heating and finite thermal relaxation reduce the switching current." (Abstract; Sec. 3.2.4). Tier 2.
5. "Since P=I2R is independent of current polarity, the observed asymmetry is not associated with polarity-dependent Joule heating but with the interplay of thermal relaxation, sweep history, and thermal boundary conditions." (Abstract). Tier 2.
6. "The suppression of the asymmetry under improved thermalization, together with similar behavior observed in NbN reference films, indicates that the apparent diode-like response is strongly influenced by electrothermal effects." (Abstract). Tier 2.
7. "These results demonstrate that measurement induced electrothermal effects can generate apparent diode-like superconducting transport even without an intentionally engineered nonreciprocal element." (Conclusion; title). Tier 2.
8. "These results highlight the need to distinguish thermal switching and hysteresis from intrinsic nonreciprocal superconductivity when identifying superconducting diode effects in transport measurements." (Abstract). Tier 1.

No claim is tier 3: the paper's thesis is that an apparent effect has an ordinary cause.

## 8. Open questions

- Q-1 (p. 4, Fig. 1b): Do the switching currents differ between the two current polarities, or only between the two sweep directions?
- Q-2 (p. 8, Eq. 1): Does η, defined from a switching current on one side and a return current on the other, measure anything other than hysteresis?
- Q-3 (p. 7, Fig. 4a, b): Why is the resistive-branch resistance of "the same film" 7.4 Ω in the CCR and 2.7 Ω in the 14 T system?
- Q-4 (p. 7, Fig. 4a, b): Why is the superconducting-to-resistive switching current about three times lower in the system said to cool better?
- Q-5 (p. 7, Fig. 4c, d): Can a ±4 mA sweep at 12 K be compared with a ±20 mA sweep at 10 K?
- Q-6 (p. 7, Fig. 4d): Is hysteresis testable from a single sweep direction that never reaches a switching event?
- Q-7 (p. 3 against Figs. 1b, 1c, 4d): Was the sweep "+20 mA to −20 mA with a step size of 1 mA" in every figure?
- Q-8 (p. 6, Fig. 3a): At what wavelength was the diffraction pattern taken, and do the labelled reflections fit that wavelength?
- Q-9 (p. 6, Fig. 3a): Where is the Mo (110) peak? The label sits on a falling tail.
- Q-10 (p. 5 against p. 6): The text says "The prominent diffraction peaks are attributed to crystalline Mo"; the figure labels the prominent peaks MoO₂. Which is meant?
- Q-11 (p. 6, Fig. 3b): Is one broad hump enough to assign MoO₃, and does reference [31] (a paper on MoO₂ nanosheets) give that assignment?
- Q-12 (p. 6): Is the film "uniform" (SEM paragraph) or "patchy" and "inhomogeneous" (summary paragraph)?
- Q-13 (p. 8): What is the source of "1-1.5 W at 4.2 K" for the RDK-101D and "0.2-0.5 W" for the 14 T system?
- Q-14 (p. 4, Fig. 1a): By what criterion is Tc ≈ 5.8 K, given R = 0 at 5.29 K and no point inside the transition?
- Q-15 (pp. 9-10, Fig. 6): What can a room-temperature simulation in °C over minutes, with no heat source, say about a film at 4 K?
- Q-16 (p. 10): Where is "the faster thermalization observed experimentally" measured?
- Q-17 (pp. 7-8): Is there any characterisation of the NbN film behind "highly stable against oxidation"?
- Q-18 (pp. 1-2, references): Citation [15] is given for a 2007 proposal by Hu et al.; entry [15] is a 2025 paper and entry [27] is the 2007 one. Are other numbers shifted?
- Q-19 (p. 8): "the intrinsic switching current density (Jsw) from the experimentally observed switching current density (Jsw)": the same symbol is used for both, and no current density is ever computed. What are the film width and Jc?
- Q-20 (whole paper): Is any quantity given with an uncertainty, and was any measurement repeated?

No text addressed to a reviewer or to an AI system was found in the paper.
