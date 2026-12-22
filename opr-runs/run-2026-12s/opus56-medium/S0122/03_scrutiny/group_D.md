# Group D: Surface topography and tunnelling spectra

### D-01: Change in RMS roughness

**Claim (verbatim).** "A clear decrease in RMS roughness was observed from 27.23 nm when freshly exfoliated to 12.52 nm after exposure" (Sec. IV.v, p. 6; Abstract)

**Internal evidence.** No STM image appears in the paper. Scan size, processing and number of areas are not given, nor whether the same area was measured. An RMS of 27 nm is about 42 TiTe2 layers (27.23/0.65), unusually large for a cleaved van der Waals surface and for a "few-layer" flake; it suggests steps or folds dominate, which vary from area to area.

**Literature.** None cited.

**Alternatives.** A different area, a different flake after re-exfoliation, tilt and plane subtraction, or a changed tip.

**Standard practice.** Images at the same scale, several areas, spread (P-2, P-11, P-13).

**Strongest reading.** RMS values of 27 and 12.5 nm were obtained on unspecified areas before and after exposure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.v, p. 6; no STM image among Figs. 1-9
- **Would settle it:** The STM images, with scan size, and roughness statistics over several areas of one flake before and after exposure.
- **Summary:** Two roughness values are quoted without images, scan size, number of areas or uncertainty, so a change caused by exposure is not established.

### D-02: Roughness indicates an adlayer

**Claim (verbatim).** "a clear change in surface roughness which indicates the formation of an adlayer on the surface of the sample" (Abstract; Sec. IV.v)

**Internal evidence.** If heights h become h + t after adding a layer of thickness t, the spread of t must be at least 27.23 - 12.52 = 14.7 nm (triangle inequality for standard deviations). A uniform layer changes nothing, and a thin one (a few nanometres) cannot do it. XPS after exposure still shows about 80% telluride Te 3d (C-05), and photoelectrons at these energies escape only from the outer few nanometres (general knowledge), so most of the area is not under thick oxide. The authors could reply that oxide fills the hollows: 37 nm over a fifth of the area would give the required spread. The paper shows no image or profile of such patches.

**Literature.** None is needed for this point.

**Alternatives.** See D-01: area-to-area variation explains the numbers without any adlayer.

**Standard practice.** Independent thickness, for example AFM of a step (P-6, P-11).

**Strongest reading.** Air exposure forms a thin oxide layer (from XPS, C-08); the STM numbers do not add evidence for it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.v; Fig. 8(d)
- **Would settle it:** STM or AFM of one step edge before and after exposure.
- **Summary:** A surface oxide layer is established by XPS, but the roughness change does not show it: a thin or uniform layer cannot halve the roughness, and no image shows thick patches.

### D-03: Fresh surface is metallic

**Claim (verbatim).** "bulk TiTe2 single crystals exhibit a metallic density of states behavior with flat band conditions, when freshly exfoliated" (Sec. IV.v, p. 6; Fig. 9(a))

**Internal evidence.** Fig. 9(a) is close to linear from -25 to +22 mV, passing through zero, slope about 3.5 nS. A linear I-V over 50 mV shows a finite density of states near zero bias. "Flat band conditions" adds nothing testable for a metal.

**Literature.** TiTe2 is a semimetal [C-013, C-001].

**Alternatives.** A gap smaller than thermal broadening would also look linear, but there is no reason to expect one.

**Standard practice.** One curve is shown (P-13); enough for an expected result.

**Strongest reading.** As written, apart from "flat band".

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9(a); C-013
- **Summary:** The I-V curve is nearly linear through zero bias, as expected for a semimetal at room temperature.

### D-04: Exposed I-V is nonlinear

**Check.** Read as a description of shape, Fig. 9(b) shows it: current below about 0.01 nA between -8 and +6 mV, rising to 0.5-0.6 nA at ± 20 mV. What the shape means is judged in D-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9 caption; Fig. 9(b)
- **Summary:** The plotted curve has a flat centre and steep wings, the shape usually called semiconducting.

### D-05: Metal-to-semiconductor transition

**Claim (verbatim).** "find a metal-to-semiconductor transition at the surface" (Abstract; Sec. IV.v; Fig. 9)

**Internal evidence.** All measurements were at 298 K (Sec. III), so kT = 25.7 meV and the thermal resolution, 3.5 kT, is 90 meV. The whole of Fig. 9(b) spans ± 24 mV, less than kT. For elastic tunnelling with a flat tip density of states and a bias-independent barrier, I(V) = ∫ g(E)[f(E-eV) - f(E)]dE with g ≥ 0, so I(V2)/I(V1) ≤ [exp(eV2/kT) - 1]/[exp(eV1/kT) - 1] for any sample density of states. From 8 to 20 mV the limit is 3.2. The plot gives 0.51 nA / 0.026 nA = 20 (from 7 mV: limit 3.8, plot about 37). The curve is therefore not a thermally broadened spectrum on the axis shown. It also passes 0.51 nA at 20 mV, a conductance of 26 nS, 28 times the 0.9 nS of the stated set point of 1 nA at 1.1 V, and falls with rising bias near 11 and 14 mV, both signs of an unstable or differently set junction. At 20 mV the exposed surface carries about 0.51 nA and the fresh one about 0.07 nA, the reverse of the "decreasing the conductivity" that the text gives as the cause (Sec. IV.v, p. 6), unless the tip height differed. No dI/dV curve is shown, although Sec. III says dI/dV was measured.

**Literature.** The thermal width of 3.5 kT is standard [C-004].

**Alternatives.** A bias axis in the wrong units, contact or tip instability, a poorly conducting oxide between tip and sample, or charging. Oxidized TiTe2 may well tunnel differently; but these explanations are not a semiconducting phase of the surface, and nothing excludes them. The strongest reply is that metallic behaviour returned after re-exfoliation and that the cycle was repeated (Sec. III, p. 3; Sec. IV.v, p. 6). No such curve is shown (D-08), and it would show that the surface changed, not that it became a semiconductor.

**Standard practice.** dI/dV with lock-in, a bias range many kT wide, set-point tests, many curves and low temperature (P-11, P-12, P-13).

**Strongest reading.** One tunnelling curve on an air-exposed surface is strongly nonlinear while one on a fresh surface is linear. This does not identify a semiconductor.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 9(b); Sec. III, p. 3 (298 K, set point); C-004
- **Would settle it:** Raw I-V and dI/dV files with a checked bias calibration, over ± 1 V at 298 K and at low temperature, on several areas.
- **Summary:** The gap-like feature is a third of kT at the 298 K measurement temperature; an I-V that sharp cannot come from tunnelling into a semiconducting density of states at that temperature.

### D-06: Gap of 8.22 meV

**Claim (verbatim).** "The semiconducting phase shows a small bandgap of around 8.22 meV." (Sec. IV.v, p. 6)

**Internal evidence.** 8.22 meV / 25.7 meV = 0.32 kT. A real gap that small would leave the 298 K curve almost linear. The method and uncertainty are not given. In Fig. 9(b) the current stays below 0.01 nA from about -8 to +6 mV, a width of 14 ± 2 mV. That width depends on the threshold chosen, and the paper does not say how 8.22 meV was read. Whatever the rule, a true gap of this size obeys the limit in D-05, a rise of at most 3.2 between 8 and 20 mV, and the plot shows about 20.

**Literature.** 3.5 kT resolution limit [C-004].

**Alternatives.** As in D-05.

**Standard practice.** Gap from normalized dI/dV with thermal deconvolution and spread (P-2, P-12).

**Strongest reading.** None for a gap value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 9(b); Sec. III, p. 3 (298 K); C-004
- **Would settle it:** Low-temperature dI/dV on the exposed surface.
- **Summary:** A gap of 8.22 meV is a third of kT and a tenth of the 90 meV thermal width at 298 K; the plotted curve is far sharper than such a gap could give.

### D-07: n-type to p-type

**Claim (verbatim).** "This suggests an n-type behavior in vacuum and p-type after exposure, due to p-doping effects as a result of surface contamination." (Sec. IV.v, p. 6)

**Check.** Fig. 9(a) is linear. In Fig. 9(b) the current at -20 and +20 mV is -0.58 and +0.51 nA, nearly symmetric, so no band edge is seen closer to the Fermi level. The statement is not used in the abstract or summary. Hall effect or a wide-range dI/dV would test it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 9(a, b)
- **Would settle it:** Wide-range dI/dV or work-function measurement before and after exposure.
- **Summary:** Neither curve carries information on carrier type: one is linear and the other almost symmetric about zero.

### D-08: Metallic again after re-exfoliation

**Claim (verbatim).** "The air-exposed sample was exfoliated in vacuum again where the metallic behavior resurfaced" (Sec. IV.v, p. 6)

**Check.** This is a well-chosen control: it would show that the change is confined to the surface and that the tip recovers. No data are shown. The statement is plausible, and showing the curves would settle it. Nothing in the abstract depends on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.v, p. 6; Fig. 9 shows no re-exfoliated curve
- **Would settle it:** The I-V curves after re-exfoliation, with the number of cycles.
- **Summary:** No curve is shown for the re-exfoliated surface and no count of repeats is given.

### D-09: Bulk stays crystalline

**Check.** The Te and Ti telluride components that survive in Fig. 8(c, d) show unoxidized TiTe2 within the XPS probing depth. "Reconstruction" and "crystallinity" are not tested: no diffraction was taken after air exposure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(c, d)
- **Would settle it:** XRD or LEED after air exposure and after re-exfoliation.
- **Summary:** XPS shows telluride remaining beneath a thin oxidized layer; crystallinity after air exposure was not measured.

### D-10: Adlayers explain the SAED superstructure

**Claim (verbatim).** "These adlayer(s) also contribute to the super periodic structure seen previously in the SAED pattern" (Sec. IV.v, p. 6)

**Internal evidence.** The paper says the extra spots correspond "to the diffraction planes of Ti and Te oxides and hydroxides". No spot is indexed and no d-spacing is compared with any oxide. The pattern was taken after beam exposure of an ethanol-dispersed flake.

**Literature.** Oxide domains do add spots on Pb [C-009]; the analogy is reasonable but not evidence here.

**Alternatives.** As for B-12. This explanation also competes with the abstract's, which reads the same spots as non-stoichiometric TixTey.

**Standard practice.** Index the spots (P-9).

**Strongest reading.** An untested possibility.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-12
- **Basis:** paper: Fig. 3(b); Sec. IV.v, p. 6
- **Would settle it:** Indexing the satellites to a named oxide.
- **Summary:** The SAED sample was irradiated, not deliberately air-exposed, and no spot is indexed to an oxide or hydroxide.

### D-11: Non-uniform oxidation from the gap

**Claim (verbatim).** "As the bandgap in the semiconducting phase of our sample was considerably lower, we conclude that the surface is not oxidized uniformly" (Sec. IV.v, p. 7)

**Internal evidence.** The argument compares 8.22 meV with 3.2 eV for TiO2 and 3.5-3.75 eV for tellurium oxide. With the gap value gone (D-06) nothing is left to compare.

**Literature.** The 3.2 eV value is in the cited abstract [C-016].

**Alternatives.** A thin uniform oxide on a semimetal also gives current at low bias by tunnelling through it, so a small apparent gap would not imply patches.

**Standard practice.** Spatial maps (P-11, P-15).

**Strongest reading.** The surface contains both oxide and telluride within the XPS depth.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Sec. IV.v, p. 7; Fig. 9(b)
- **Would settle it:** dI/dV maps or lateral chemical imaging of the exposed surface.
- **Summary:** It rests on the 8.22 meV gap, which the measurement cannot resolve; non-uniform oxidation is plausible but would need mapping.

### D-12: Surface becomes TixTey

**Claim (verbatim).** "the sample surface is no longer a dichalcogenide after air exposure, rather turns into some form of TixTey at the surface" (Sec. IV.v, p. 7; Sec. V)

**Internal evidence.** After exposure Fig. 8(c, d) shows the original telluride positions (Ti 455 eV; Te 572.5 eV) and oxide positions, and no third Ti-Te species. No x and y are given. The Summary turns this into "an unstable TixTey surface".

**Literature.** None cited.

**Alternatives.** TiO2 with some Te oxide on unchanged TiTe2 accounts for all the XPS data and is what Sec. IV.iv concludes.

**Standard practice.** Quantified ratio of the telluride components (P-3, P-15).

**Strongest reading.** The surface becomes a mixture of titanium oxide, some tellurium oxide and TiTe2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8(c, d); Sec. IV.iv, p. 6
- **Would settle it:** Te:Ti ratio from the telluride components before and after exposure, with uncertainty.
- **Summary:** XPS shows oxides forming beside the original telluride; no Ti:Te ratio or new Ti-Te component is reported.

### D-13: Low-temperature semiconducting phase

**Check.** A wave that forms at 92 K cannot be why a phase appears only below 1.5 K. The study that measured 92 K, listed as [5], reports a pseudogap of about 28 meV in a single layer at 4.2 K and no transition in two-layer or multilayer TiTe2 [C-001]; [42] calls bulk TiTe2 metallic with no wave [C-012]. The samples here are few-layer to bulk at 298 K, so no conclusion depends on it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.v, p. 6; C-001; C-012
- **Would settle it:** Correct the sentence and cite [5] for 92 K.
- **Summary:** The two temperatures conflict, and the 92 K wave exists only in single layers, where a pseudogap was seen; two-layer and thicker TiTe2 shows none.

### D-14: TiTe2 band overlap

**Check.** [5] states "a metal/semimetal with a negative band gap of about −0.8 eV" [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV.v, p. 6
- **Summary:** The source gives a negative gap of about -0.8 eV.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 6 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
