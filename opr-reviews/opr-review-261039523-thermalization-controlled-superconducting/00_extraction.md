# Phase 0: Intake and extraction

Mode: standard review. Intake: stated in the request (automated run; no concerns listed).

## 1. Bibliographic header

- **Title:** Thermalization-Controlled Superconducting Diode-Like Transport in Disordered Molybdenum and NbN Thin Films
- **Authors (as printed):** Akhilesh Kumar, Shivani Soni, Gomathi Natarajan, Ramanathaswamy Pandian, Thameemul Ansari M, Pooja Gupta, Sanjay Rai, Edward Prabu Amaladass (corresponding)
- **Affiliations (as printed):** Material Science Group, Indira Gandhi Centre for Atomic Research, Kalpakkam; Homi Bhabha National Institute, Mumbai; Synchrotrons Utilisation Section, Raja Ramanna Centre for Advanced Technology, Indore, India
- **Venue:** arXiv preprint
- **Identifier:** arXiv:2610.39523
- **Version reviewed:** v1 (submitted 29 Oct 2026), 13 pages, PDF
- **Public:** yes
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2610.39523, opened 2026-12-13) lists only v1, no ancillary files, and no withdrawal, correction or comment notice.

## 2. Abstract (verbatim)

"Superconducting diode effects are characterized by direction-dependent critical currents in the superconducting state. Here, we investigate diode-like transport in 128-nm-thick Mo thin film deposited on Si/SiO₂ substrate by DC magnetron sputtering. The thin film exhibit a superconducting transition temperature TC ≈5.8 K. Pronounced current-direction asymmetry and hysteresis are observed in current-voltage characteristics measured in a closed-cycle refrigerator (CCR). In contrast, the same thin film exhibits a substantially more symmetric response in a 14T cryogenic system with improved sample thermalization. We attribute this strong dependence on the measurement environment to electrothermal effects arising from current-induced Joule heating and finite thermal relaxation. As the current approaches the superconducting-to-resistive switching condition, the emergence of a resistive component leads to a rapid increase in Joule heating, raising the sample temperature and modifying the switching condition. Conversely, during the resistive-to-superconducting transition, residual heating and finite thermal relaxation reduce the switching current. Since P=I2R is independent of current polarity, the observed asymmetry is not associated with polarity-dependent Joule heating but with the interplay of thermal relaxation, sweep history, and thermal boundary conditions. The suppression of the asymmetry under improved thermalization, together with similar behavior observed in NbN reference films, indicates that the apparent diode-like response is strongly influenced by electrothermal effects. These results highlight the need to distinguish thermal switching and hysteresis from intrinsic nonreciprocal superconductivity when identifying superconducting diode effects in transport measurements."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Abstract, keywords | p. 1 | As above. |
| Introduction | pp. 1–3 | Review of nonreciprocal transport and SDE mechanisms (finite-momentum pairing, vortex diodes, Josephson CPR, magnetic heterostructures, zero-field SDE); motivation: can diode-like transport appear in a plain disordered elemental film? |
| 2. Experimental Method | pp. 3–4 | Mo sputtering parameters; SEM, GI-XRD (RRCAT BL-2), Raman; four-probe transport in a CCR (RDK-101D) and a 14 T Cryogenic Ltd system; Keithley 6221/2400 + 2182A; sweep +20 to −20 mA, 1 mA step. NbN measured "under identical electrical conditions". |
| 3.1 Enhanced superconductivity and anomalous nonreciprocal transport | pp. 4–5 | R(T), Tc ≈ 5.8 K; CCR I-V with hysteresis and "asymmetry"; field dependence to 0.5 T; weak-link hypothesis (Fig. 2). |
| 3.2.1–3.2.3 GI-XRD, Raman, SEM | pp. 5–6 | Mo + MoO₂ + MoO₃ phases; Raman hump at 821 cm⁻¹; granular SEM, cross-section 128 nm. |
| 3.2.4 Experimental approach to distinguish weak-link and heating effects | pp. 7–8 | NbN as reference; CCR vs 14 T comparison (Fig. 4); η definition (Eq. 1) and values; electrothermal interpretation; cooling capacities; Fig. 5 mounting schematic. |
| 3.2.5 Thermal Simulation | pp. 9–10 | Energy2D simulations with room-temperature material constants, conduction vs conduction+convection (Fig. 6). |
| Conclusion | pp. 10–11 | Restates electrothermal interpretation; thermalization as a critical experimental parameter. |
| Acknowledgements, References [1]–[37] | pp. 11–13 | |

## 4. Figures, tables and equations

- **Fig. 1(a)** R(T) of Mo-128 nm, 0–300 K, inset 0–15 K; Tc ≈ 5.8 K; normal-state R ≈ 7.5 Ω with weakly negative dR/dT. Supports A-level Tc claim.
- **Fig. 1(b)** CCR I-V at 4.5 K, forward (I+, green, −20→+20 mA) and backward (I−, orange) sweeps. On inspection: forward sweep re-enters zero voltage near −2 to −3 mA and switches to the resistive state near +12.5 mA; backward sweep re-enters near +3 mA and switches near −13 mA. Basis for "asymmetry and hysteresis".
- **Fig. 1(c)** CCR I-V at 4 K for 0–0.5 T; switching current decreases with field. Only one sweep direction appears to be plotted per field (voltage steps on the negative side at ≈ −15 to −17 mA and small features near +5 mA).
- **Fig. 2(a)** Schematic of Mo grains in a Mo-oxide matrix with "intrinsic Josephson junctions" (illustration, not data). **Fig. 2(b)** forward-sweep-only I-V at 4.5 K (same as Fig. 1(b) green trace).
- **Fig. 3(a)** GI-XRD, 2θ 15–45° (wavelength not stated). Labels: strongest peaks (020/200) at ≈17.8° and (202) at ≈29° marked with the MoO₂ symbol; Mo (110) and (211) as weak shoulders/peaks; MoO₃ (212) at ≈20.5°; MoO₂ (−233), (330). **Fig. 3(b)** Raman 0–3200 cm⁻¹: weak hump near 800 cm⁻¹ labelled MoO₃ on a strongly rising background. **Fig. 3(c)** plan-view SEM (100 nm scale bar) and cross-section inset, "Thickness: 128 nm".
- **Fig. 4(a)** Mo CCR 4.5 K (as Fig. 1(b)), V range ±0.16 V. **Fig. 4(b)** Mo 14 T system 4.5 K, both sweeps, V range ±0.08 V; zero-voltage plateau only ≈ −4 to +4.5 mA; resistive-branch slope ≈ 2.5–3 Ω (CCR branch slope ≈ 7.5 Ω). **Fig. 4(c)** NbN-100 nm CCR 10 K, both sweeps, V range ±2 V; switching near ±12 mA, retrapping near ∓1 mA. **Fig. 4(d)** NbN 14 T system at 12 K, forward sweep only, current range ±4 mA, smooth nonlinear I-V with no sharp switching. These four panels carry the headline argument.
- **Eq. 1** η = (|I_C+| − |I_C−|)/(|I_C+| + |I_C−|), where (p. 8) "IC- is the switching current corresponding to the transition from the normal state to the superconducting state and IC+ is the switching current corresponding to the transition from the superconducting state to the normal state during a negative to positive current sweep". Values: Mo 0.71 (CCR) → 0.16 (14 T); NbN 0.84 (CCR) → 0 (14 T).
- **Fig. 5** Mounting schematics: CCR (conduction cooling; gold-coated puck, insulating tape, cold finger 4.2 K) vs 14 T system (conduction + He-vapour convection in VTI).
- **Fig. 6** Energy2D temperature maps and sample-temperature vs time for conduction vs conduction+convection, 30 s, 1 min, 4 min; colour scale 0–50 °C.

## 5. Methods summary

- **Samples:** one Mo film, 128 nm, DC magnetron sputtered on Si/SiO₂ (base 3×10⁻⁶ mbar, Ar 3.2×10⁻³ mbar, 50 W, 15 min, 99.95% target). One NbN film, 100 nm. **Unstated:** NbN deposition method, substrate and Tc; NbN structural characterization; lateral sample geometry (width, length, voltage-probe spacing), whether films were patterned; contact type; number of samples; time between CCR and 14 T measurements and storage conditions.
- **Characterization:** SEM (Zeiss Crossbeam 340, 3–5 kV, in-lens), GI-XRD at RRCAT BL-2 (**unstated:** wavelength, incidence angle, phase-identification cards), Raman 532 nm (**unstated:** power, acquisition).
- **Transport:** four-probe; Keithley 6221 or 2400 source, 2182A nanovoltmeter; CCR RDK-101D with Mercury iTC; 14 T Cryogenic Ltd system. Sweep +20 → −20 mA, 1 mA steps. **Unstated:** dwell time per step, sweep rate, DC vs pulsed/delta mode, whether 6221 or 2400 was used for which data, thermometer location relative to the sample, temperature stability, field orientation in Fig. 1(c), the remanent field of the 14 T magnet, number of repeated sweeps.
- **Analysis:** η from Eq. 1 read from single I-V curves; no uncertainty; switching currents limited by the 1 mA step. 77.5% / 4.4-fold reduction computed from 0.71 and 0.16.
- **Simulation:** Energy2D, 2D stacks with room-temperature k, c_p, ρ ([35–37]); imposed initial gradient; no Joule source; conduction-only vs conduction+convection. **Unstated:** convection parameters, boundary temperatures, mesh.

## 6. Supplementary material

None supplied and none referred to. The arXiv page lists no ancillary files.

## 7. Data and code availability

No statement.

## 8. Headline claims

1. Pronounced current-direction asymmetry and hysteresis in CCR I-V of the Mo film (Abstract; Figs. 1(b), 4(a)). Tier 2.
2. The same film shows a substantially more symmetric response in the 14 T system with improved thermalization (Abstract; Fig. 4(b); η 0.71 → 0.16). Tier 2.
3. The environment dependence is due to electrothermal effects (Joule heating, finite thermal relaxation) (Abstract; pp. 8, 10–11). Tier 2.
4. The asymmetry arises from thermal relaxation, sweep history and thermal boundary conditions, not polarity-dependent heating (Abstract; p. 8). Tier 2.
5. NbN reference films show similar behaviour (asymmetry in CCR vanishing in 14 T; η 0.84 → 0) (Abstract; Fig. 4(c,d)). Tier 2.
6. Apparent diode-like response is strongly influenced by electrothermal effects; thermalization is a critical experimental parameter for SDE identification (Abstract; Conclusion). Tier 2.
7. Thermal simulations reproduce the distinct equilibration of the two cooling configurations (p. 3; Conclusion; Fig. 6). Tier 1–2.
8. Mo film has Tc ≈ 5.8 K, enhanced over bulk (Abstract; Fig. 1(a)). Tier 1.

## 9. Open questions

- Q-1. Eq. 1 defines I_C− as the normal→superconducting (retrapping) current and I_C+ as the superconducting→normal (switching) current within one sweep. Is η then a measure of hysteresis rather than of polarity nonreciprocity, and how do the switching currents for +I and −I compare with each other?
- Q-2. Do the forward-sweep switching current (≈ +12.5 mA) and backward-sweep switching current (≈ −13 mA) in Fig. 4(a) differ beyond the 1 mA step?
- Q-3. Why is the Mo switching current in the 14 T system (≈ 4.5 mA) much smaller than in the CCR (≈ 12.5 mA) if thermalization is better, and why is the resistive-branch slope ≈ 2.5–3 Ω instead of the ≈ 7.5 Ω normal-state resistance?
- Q-4. The NbN comparison uses 10 K in the CCR and 12 K in the 14 T system, and a ±20 mA vs ±4 mA current range. What is the NbN Tc, and is the 14 T result a temperature effect?
- Q-5. Fig. 4(d) shows only the forward sweep. On what data is "no appreciable hysteresis" and η = 0 based?
- Q-6. What were the sweep rate and dwell time? The thermal-relaxation argument depends on them.
- Q-7. Is the "nominal cooling capacity of approximately 1-1.5 W at 4.2 K" correct for an RDK-101D cold head?
- Q-8. In Fig. 3(a) the strongest peaks carry the MoO₂ symbol, yet the text says "The prominent diffraction peaks are attributed to crystalline Mo". Which phase dominates? What X-ray wavelength was used?
- Q-9. MoO₂ is usually metallic; on what basis is the oxide matrix "insulating"?
- Q-10. Is ref. [31] (MoO₂ nanosheets) an appropriate source for MoO₃ Raman modes, and is a broad hump near 800 cm⁻¹ characteristic of MoO₃?
- Q-11. Several in-text citations appear misnumbered (e.g. "In 2007, Hu et al. … [15]" while [15] is a 2025 paper and [27] is Hu, Wu, Dai 2007; "observed in 2009 … [16]" while [16] is dated 2010).
- Q-12. Room-temperature material constants and a 0–50 °C gradient over minutes: is the simulation relevant to millisecond-scale relaxation at 4 K?
- Q-13. Only one Mo and one NbN sample, one sweep each, no repeat or error bars: how reproducible are η values?
- Q-14. Are the CCR data in Fig. 1(b) and Fig. 4(a) the same curve?
- Q-15. No prompt-injection or reviewer-directed text was found in the paper.

## 10. Summary

The authors sputtered a 128-nm molybdenum film that superconducts at about 5.8 K, far above bulk Mo. In a closed-cycle refrigerator, its current-voltage curves are hysteretic and the switching current for one sweep direction differs from the return current, which they describe as diode-like. X-ray, Raman and electron-microscopy data indicate molybdenum oxides in the film, and they first propose oxide weak links. The same film measured in a better-thermalized 14 T cryostat is much more symmetric (their asymmetry parameter drops from 0.71 to 0.16), and an NbN film behaves similarly (0.84 to 0). They conclude that the apparent diode response comes from Joule heating and slow thermal relaxation, not intrinsic nonreciprocal superconductivity, and support this qualitatively with a simple heat-transfer simulation. They urge care with thermalization in diode-effect experiments.
