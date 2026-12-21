# Group E: Figure of merit and comparison with bulk

Fig. 8 values (±0.01) at 300 to 600 K in 50 K steps: 82 nm 0.33, 0.40, 0.52, 0.55, 0.62, 0.71, 0.83; 199 nm 0.36, 0.50, 0.61, 0.69, 0.78, 0.69, 0.76; 616 nm 0.37, 0.44, 0.51, 0.67, 0.92, 1.02, 0.91; 813 nm 0.36, 0.49, 0.57, 0.67, 0.93, 0.91, 0.90; comparison curve, interpolated to the same temperatures, about 0.31, 0.39, 0.46, 0.53, 0.61, 0.67, 0.71. No error bars.

### E-01: ZT calculated from the measured transport data

**Claim (verbatim).** "Based on the measured experimental data for electrical and thermal transport, we calculated the thermoelectric figure of merit for SnS thin films, as shown in Figure 8." (Sec. 3, p. 13; Fig. 8; Eq. (1))

**Internal evidence.** The arithmetic is reproduced from the plotted values (P-17): 616 nm at 550 K, 27.7×10⁻⁴ W m⁻¹ K⁻² × 550 K / 1.5 W m⁻¹ K⁻¹ = 1.02 (plotted 1.02); 82 nm at 300 K, 23.3×10⁻⁴ × 300 / 2.1 = 0.33 (0.33). Fig. 8 is Eq. (1) applied to Figs. 5 and 7.

**Geometry.** The inputs are not measured along the same direction. A ZEM-3 passes current along the sample, for a film along its plane (Sec. 2). TDTR with a metal transducer on top of the film (Fig. 1) measures heat flow through it: in the usual configuration the signal is "most sensitive to the thermal properties in the through-plane direction (Kz and G)" [C-005]. The paper states neither direction (P-22, P-25). The plotted quantity is S²σ (in-plane) × T / κ (through-plane), which is a ZT only if the film's κ is isotropic.

**Literature.** SnS is not isotropic: "The cross-plane lattice thermal conductivity κL is 40-60% lower than the in-plane values" [C-004]. A randomly oriented polycrystal averages this out; a textured film does not, and no diffraction data are given (A-04). If the layers lie in the film plane, the plotted ratio overstates in-plane ZT by up to about a factor of two.

**Alternatives.** Isotropic films: possible, not shown.

**Standard practice.** All three properties along one direction, or isotropy demonstrated (P-25); uncertainty propagated into ZT (P-4). Neither is done: Fig. 8 has no error bars although κ alone carries ±7 to ±10 % (Fig. 7).

**Strongest reading.** Fig. 8 correctly plots S²σT/κ from the paper's in-plane electrical and through-plane thermal values. That this number is the figure of merit of the films along any one direction is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2 (ZEM-3 and TDTR descriptions), Fig. 1 (Al transducer on the film), Figs. 5, 7, 8; C-005; C-004
- **Would settle it:** an in-plane thermal conductivity measurement of the same films (or diffraction evidence of random orientation), and error bars on ZT.
- **Summary:** The arithmetic is reproduced, but ZT combines in-plane S and σ (ZEM-3) with through-plane κ (TDTR) in an anisotropic compound, with no isotropy check and no uncertainty.

### E-02: ZT depends strongly on thickness and temperature

**Claim (verbatim).** "the thermoelectric figure of merit (ZT) displaying a pronounced dependence on both film thickness and temperature" (Abstract 6; Fig. 8; Sec. 4)

**Internal evidence.** Temperature: every film's plotted ZT rises by a factor of 2.1 to 2.5 from 300 to 600 K. Since ZT contains T explicitly and PF/κ changes by only +8 to +26 %, this dependence is robust to the uncertainties discussed below. Thickness: from 500 K the two thick films (0.90 to 1.02) lie above the two thin ones (0.62 to 0.83) by 0.1 to 0.3; below 450 K the four films lie within 0.1 of each other and their order changes from point to point (at 400 K: 199 > 813 > 82 > 616 nm). The dependence on thickness is not monotonic in thickness at most temperatures.

**Uncertainty.** ZT has no error bars (P-3, P-4). With κ alone uncertain by 7 to 10 % and S entering squared, a combined uncertainty of 13 to 15 % is a reasonable minimum (reviewer's estimate: 5 % assumed on S and on σ, added in quadrature with κ; 22 to 25 % if simply summed), that is ±0.12 to ±0.14 at ZT near 0.9. The gap between thick and thin films is one to two times this at 500 and 550 K (0.14 to 0.33) and comparable to it at 600 K (0.07 to 0.15); the low-temperature differences are well inside it. Each thickness is one sample with no repeat (P-20).

**Literature.** None needed.

**Alternatives.** The thick-thin difference at high temperature comes mainly from the power-factor "recovery" at 500 to 550 K, which is one or two points per film (C-09); sample-to-sample variation unrelated to thickness is not excluded with one sample each.

**Standard practice.** Error bars on a derived headline quantity and more than one sample per condition (P-4, P-20, P-21). The thickness part of the claim needs them.

**Dependence.** The values are subject to E-01 (mixed measurement directions).

**Strongest reading.** The plotted ZT rises strongly with temperature for every film. At 500 K and above the two thicker films plot higher than the two thinner ones; below that, no thickness dependence is resolved.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8 (no error bars); Fig. 7 (κ error bars); Sec. 2 (one sample per thickness)
- **Would settle it:** ZT with propagated error bars on at least two samples per thickness.
- **Summary:** The temperature dependence is clear; the thickness dependence appears only from 500 K between thick and thin pairs, without error bars, and the ZT values mix measurement directions.

### E-03: All four films markedly superior to bulk SnS

**Claim (verbatim).** "All four SnS thin films exhibit thermoelectric performance that is markedly superior to that of bulk SnS." (Abstract 7; Sec. 3, p. 13, "significantly superior"; Fig. 8; Sec. 4)

**Internal evidence.** Ratios of plotted film ZT to the comparison curve at the seven temperatures: 82 nm 1.07, 1.04, 1.14, 1.04, 1.02, 1.07, 1.17; 616 nm 1.20, 1.15, 1.12, 1.26, 1.53, 1.53, 1.29. Every film point is above the curve, but the 82 nm film is within 2 to 7 % of it at five of seven temperatures, less than the κ error bar alone (7 to 10 %), and its power factor is below the curve at every temperature (ratios 0.73 to 0.86, Fig. 5). The 199 nm film is 3 to 5 % above the curve at 550 K. The two thick films exceed the curve by 12 to 27 % below 500 K and by 27 to 54 % from 500 K. "All four … markedly superior" is not what Fig. 8 shows; "the two thicker films above 450 K" is.

**What is compared with what.** (1) The comparison material is described as "undoped bulk SnS" (p. 6) and "traditional bulk materials" (p. 13); the abstract of [32] describes "hole-doped tin sulfide (SnS) crystals" whose properties that work then improves with Se [C-001]. It is a state-of-the-art doped single crystal, measured along a crystal direction this review could not confirm (full text not accessible). (2) The film ZT combines in-plane electrical with through-plane thermal data (E-01). (3) The film κ may include interface resistance (D-03). A comparison that mixes these is not like-for-like in material, doping or direction (P-6).

**Literature.** For scale, the abstract of [8] gives "its high ZT of 0.6" for doped SnS, with the accompanying Seebeck coefficient and thermal conductivity quoted at 873 K [C-002]. Undoped sputtered films with ZT of 0.8 to 1.0 at 550 to 600 K would exceed that, and at a temperature well below the one that abstract quotes; the paper does not note or account for this (P-15).

**Alternatives.** Overestimated σ (substrate conduction, geometry; C-07), underestimated κ in the measurement direction relevant to S and σ (E-01), interface resistance counted as film resistance (D-03), single-sample scatter (E-02). None is excluded (P-12).

**Standard practice.** A reference prepared and measured the same way; uncertainties on ZT; independent confirmation of an exceptional value (P-6, P-12, P-13, P-21).

**Strongest reading.** The ZT values computed for the 616 and 813 nm films exceed the values plotted for the hole-doped crystal of [32] by about 30 to 50 % at 500 to 600 K, subject to E-01. The 82 nm film is not distinguishable from that curve, and no comparison with undoped or like-for-like bulk SnS is made.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 7, 8; C-001; C-002
- **Would settle it:** S, σ and κ measured along one direction on the films and on a bulk SnS reference of the same doping state, with error bars.
- **Summary:** Only the 616 and 813 nm films clearly exceed the comparison curve; the 82 nm film is within 2-7 % of it (inside the κ error) with lower PF, and the comparator is a hole-doped crystal.

### E-04: ZT of 1.01 at 550 K, 1.5 times bulk

**Claim (verbatim).** "Notably, the 616 nm thin film sample achieved a ZT value of 1.01 at 550 K, representing an approximately 1.5-fold improvement over bulk materials." (Sec. 3, p. 13; Fig. 8)

**Internal evidence.** The point is in Fig. 8 (1.02 ± 0.01 read) and follows from Figs. 5 and 7: 27.7×10⁻⁴ × 550 / 1.5 = 1.02. The comparison curve interpolates to about 0.67 at 550 K, so the ratio is 1.5. Both numbers are reproduced.

**How firm the value is.** It is a single temperature point on a single sample, the peak of a curve that reads 0.92 at 500 K and 0.91 at 600 K. The κ error bar at that point is about ±0.1 on 1.5 (±7 %), giving at least ±0.07 from κ alone; with S and σ uncertainties of about 5 % each (assumed; none are stated) the combined uncertainty is about ±0.13 in quadrature (±0.2 if simply summed). The power factor at this point sits on the one- to two-point "recovery" of C-09. The 813 nm film, 32 % thicker, reads 0.91 at the same temperature.

**Meaning of the value.** As E-01: in-plane S²σ over through-plane κ. And as E-03: the "bulk" is a hole-doped crystal [C-001].

**Literature.** ZT of 0.6 is the figure the abstract of [8] gives for doped SnS, with its other values quoted at 873 K [C-002]. A ZT of about 1 at 550 K in an undoped film is far beyond that and calls for evidence aimed at the ordinary sources of error (P-12, P-15).

**Alternatives.** As E-03.

**Standard practice.** Error bar, repeat sample, heating and cooling runs, same-direction κ (P-3, P-4, P-20, P-25).

**Strongest reading.** The value S²σT/κ computed from the paper's data for the 616 nm film at 550 K is 1.0 ± 0.13 or more, about 1.5 times the value plotted for the crystal of [32]. That it is the film's figure of merit, and that it is reproducible, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 7, 8; C-005; C-001; C-002
- **Would settle it:** the measurement repeated on a second 616 nm film, with error bars and an in-plane κ.
- **Summary:** The number is reproduced from Figs. 5 and 7, but it is one point on one sample with no error bar (at least ±0.13), from mixed-direction data, against a hole-doped crystal.

### E-05: ZT rises because κ falls faster than PF

**Claim (verbatim).** "Although both the power factor and thermal conductivity decrease with increasing temperature, the more pronounced decline in thermal conductivity leads to an increase in the ZT value." (Sec. 3, p. 13; Figs. 5, 7, 8)

**Internal evidence.** Both do fall, and κ falls somewhat faster: between 300 and 600 K, PF/κ rises by a factor of 1.24 (82 nm), 1.08 (199 nm), 1.23 (616 nm) and 1.26 (813 nm). ZT rises by 2.5, 2.2, 2.5 and 2.5. The remaining factor of 2 is the temperature itself in ZT = PF·T/κ. So the faster fall of κ accounts for 8 to 26 % of the increase and the explicit factor T for the rest. The paper's next sentence, that "thermal properties exhibit stronger temperature sensitivity than electrical properties, thereby driving the overall upward trend", gives the smaller contribution as the driver.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Recomputation from plotted values (P-17).

**Strongest reading.** κ falls slightly faster than PF, which adds 8 to 26 % to a rise in ZT that is mainly the factor T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 5, 7, 8; Eq. (1)
- **Would settle it:** a plot of PF/κ against temperature.
- **Summary:** κ does fall faster than PF, but PF/κ rises only 8-26 % from 300 to 600 K; most of the 2.2-2.5-fold rise in ZT is the explicit factor T.

## Group E summary

- Verdicts: 0 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03
- Registry changes made in this phase: none
