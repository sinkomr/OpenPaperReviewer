# Group F: Interpretation and significance

Passages re-read: Abstract; pp. 12–15 (Figs. 5, 6, Conclusion); p. 14 statement of limits; Figs. 3(a), 4, 6.

### F-07: Spin accumulation and spin torques drive sustained oscillations of the interfacial magnetization

Taken first, because F-01, F-05 and F-09 rest on it.

**Claim (verbatim).** "The physical origin of these oscillations lies in spin accumulation at the antiferromagnetic/ferromagnetic or antiferromagnetic/paramagnetic interface. Depending on the nature of the adjacent material, spin torques act at the interface either unidirectionally or bidirectionally, leading to sustained oscillations of the interfacial magnetization." (Conclusion, p. 15)

**Internal evidence.** The evidence is the field-periodic ripple of E-01 (Py) and the irregular excursions of E-02 (Pt), with the schematic Fig. 5. No measurement probes magnetization dynamics: no microwave spectrum, no time trace, no frequency or linewidth (P-24). Several checks from first principles, using the paper's own numbers:
- *Geometry.* The device is a film with two contacts (Figs. 3a, 5); no lateral dimensions or patterning are given (P-26).
- *Current density.* At 0.1 mA through 16 nm of metal, J = 6 × 10⁵ A/cm² even for a 1 µm wide strip and 6 × 10² A/cm² for 1 mm; reaching 10⁷ A/cm² would need a 60 nm wide channel (Topic 3 of `05_methods.md`, sweep table). The paper does not give J (p. 14).
- *Amplitude.* A time-averaged AMR change of 0.2 Ω out of the 4.6 Ω AMR of this sample at 300 K (Fig. 6c minus 6a) requires a precession cone of θ ≈ (2 × 0.2/4.6)^{1/2} ≈ 0.3 rad ≈ 17° over the whole film between the contacts, sustained from 4 to 70 kOe.
- *Field dependence.* The ripple has constant period and amplitude from 4 to 70 kOe. For the linear spin-wave mode the threshold current increases with field [C-001]; in a macrospin estimate it scales as H + 2πM_eff, about eight times larger at 70 kOe than at 4.5 kOe for 4πM_eff ≈ 10 kOe. The same review notes that the spin-wave bullet mode has "a relatively constant threshold current" [C-001], so this point alone does not exclude spin-torque dynamics; it adds to the others. Nothing in the paper explains a constant response, or why a time-averaged resistance should vary periodically in field at all.
- *Direction.* The ripple is the same for field along and perpendicular to the current, against the angular selection rule of spin-Hall torque (E-04).
- *Current.* No current-polarity reversal (spin-torque effects are odd in current) and no current series on one sample; the 0.05 mA data of Fig. 4 come from a sample whose 300 K resistance (≈ 570 Ω) differs from the Fig. 6 sample's (≈ 510 Ω) (P-27).
- The paper itself states that "the available current sweep and the present device geometry do not allow us to determine a quantitative critical current density" and that a systematic study "would be required to establish the threshold current" (p. 14).

**Literature.** Spin-torque and spin Hall oscillators are established and are detected electrically, through GMR, TMR or AMR, as microwave signals [C-001, C-002, C-004]. In extended or micrometre-sized films, uniform spin-Hall torque narrowed the resonance linewidth but did not produce auto-oscillation, which needed nanoscale confinement of the current [C-001]. Reported current densities are below 10⁷ A/cm² for nanopillars and 10⁸–10⁹ A/cm² for nanocontacts [C-001].

**Alternatives.** (i) An instrumental or thermal periodicity in time (temperature control, magnet supply, sampling) mapped onto field by a constant sweep rate: a 4.5 kOe period would be 45–450 s at 10–100 Oe/s (speculation; sweep rate not given). (ii) Sample- or cooldown-specific artefacts, since one sample is shown per material. Nothing in the paper excludes either.

**Standard practice.** Frequency-domain detection, current and field series, current reversal and a reference sample (P-6, P-8, P-24 to P-27). These are needed, not optional, for a claim of spin-torque-driven dynamics.

**Strongest reading.** The DC resistance of one IrMn₃/Py film at 300 K and 0.1 mA has a field-periodic ripple of unknown origin. Nothing shows that it arises from spin accumulation or spin torque.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Figs. 3(a), 3(c), 5; p. 14; C-001
- **Would settle it:** a microwave spectrum (or time trace) of the voltage under DC current, showing a peak whose frequency follows the field and which appears above a current threshold for one current polarity.
- **Summary:** No dynamics are measured; current density, geometry, field and direction dependence all argue against spin-torque oscillation, and artefacts are not excluded.

### F-01: NMSHE and MSHE exhibit oscillations as the triangular moments evolve with temperature

**Claim (verbatim).** "In this study, it was observed that, in non-collinear IrMn3, both the non-magnetic spin Hall effect (NMSHE) and the magnetic spin Hall effect (MSHE) exhibit oscillations as the triangularly ordered magnetic moments of IrMn3 evolve with temperature." (Abstract, p. 1)

**Internal evidence.** Four links are needed and none is shown. The films' triangular order is not established (A-03). No measurement tracks the evolution of the IrMn₃ moments with temperature; Fig. 2 tracks exchange bias of IrMn₃/Py, and its interpretation as interfacial ordering fails (B-01, B-07). No measurement isolates the NMSHE or MSHE (C-08; F-05). The "oscillations" are a field-periodic ripple at one temperature and current in one Py sample (E-01) and irregular excursions in one Pt sample (E-02), not shown to be dynamics (F-07). The temperature dependence rests on two temperatures at 0.1 mA (10 K: none; 300 K: ripple), with 75 K measured only at 0.05 mA.

**Literature.** The MSHE was established in Mn₃Sn [C-008]; its presence in IrMn₃ is not demonstrated here.

**Alternatives.** As for F-07.

**Standard practice.** As for F-07, plus a temperature series at fixed current.

**Strongest reading.** At 300 K, but not at 10 K, the R(H) of an IrMn₃/Py film carries a field-periodic ripple. No narrower statement about the NMSHE, MSHE or the IrMn₃ moments is supported.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Blocked by:** F-07, A-03, B-07
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(b), 2, 3, 4, 6; p. 14
- **Would settle it:** as for F-07, plus the same measurement at several temperatures at fixed current.
- **Summary:** Neither the triangular order, its temperature evolution, the NMSHE/MSHE nor oscillatory dynamics are measured.

### F-02: The oscillations are strongly influenced by the interface magnetism

**Claim (verbatim).** "These oscillations are strongly influenced by the magnetic properties at the interface between IrMn3 and the adjacent material." (Abstract, p. 1)

**Internal evidence.** The only comparison is between the IrMn₃/Py and IrMn₃/Pt samples (Fig. 6). They differ in far more than interfacial magnetism: one contains a 6 nm ferromagnet whose AMR is ~1700 times the other sample's total angular MR (C-05). No measurement varies the interface at fixed adjacent material (spacer layers, interface treatment, thickness).

**Literature.** Not needed.

**Alternatives.** The bulk AMR of Py, the different resistances, or a sample-specific artefact. Nothing excludes them.

**Standard practice.** A series varying the interface alone; a sample without IrMn₃ (P-6, P-8).

**Strongest reading.** The R(H) features at 300 K differ between an IrMn₃/Py and an IrMn₃/Pt sample.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Blocked by:** E-02
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(d), 3(f), 6
- **Would settle it:** R(H) at 300 K for IrMn₃/Cu/Py with varying Cu thickness, and for MgO/Py/Ti.
- **Summary:** Only the narrower statement holds, that the R(H) features depend on the adjacent layer; Py and Pt differ in much more than interface magnetism.

### F-03: The pioneering nature of the phenomenon

**Claim (verbatim).** "Such experimental analyses demonstrate the pioneering nature of this phenomenon, which is validated through magnetoresistance measurements performed under different experimental conditions." (Abstract, p. 1)

**Internal evidence.** "This phenomenon" is the SHE-driven oscillation of F-01, which is not established. The "different experimental conditions" are two currents, three temperatures and three field directions, with the decisive 300 K / 0.1 mA condition on one sample per material.

**Literature.** As for F-04.

**Alternatives.** Not applicable.

**Standard practice.** P-12, P-14.

**Strongest reading.** None beyond E-01.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Blocked by:** F-01
- **Confidence:** Medium
- **Basis:** paper: Abstract; Fig. 6
- **Would settle it:** as for F-07.
- **Summary:** The phenomenon whose novelty is claimed is not established, so neither is its pioneering nature.

### F-04: A new method for observing oscillations based on magnetoresistance

**Claim (verbatim).** "In this work, we demonstrate a new method for observing oscillations based on magnetoresistance measurements." (Conclusion, p. 14; also p. 12, "representing a novel approach to observing such phenomena")

**Internal evidence.** The method is a DC two-contact resistance measured during a field sweep (Figs. 5, 6). The paper does not cite earlier electrical detection of spin-torque oscillations.

**Literature.** Magnetoresistive detection of current-driven magnetization oscillations has been the standard technique since direct electrical measurement of microwave dynamics in spin-valve nanopillars [C-002], through MTJ readout of spin-Hall-driven oscillations [C-004], to spin Hall nano-oscillators that "must however rely on the smaller anisotropic magnetoresistance (AMR) effect" [C-001]. Electrical observation of spin-torque oscillations through magnetoresistance, including AMR, is therefore not new.

**Alternatives.** The narrower reading, that inferring oscillations from a DC resistance-versus-field sweep is new, would be new only if that measurement could be shown to detect oscillations, which it is not (F-07).

**Standard practice.** Discussion of prior art (P-14).

**Strongest reading.** None: as a general method, MR-based observation of oscillations is established; the specific DC-sweep version is not shown to observe oscillations.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-004; paper: Conclusion, p. 14
- **Would settle it:** a comparison of the method with established microwave detection on the same device.
- **Summary:** Magnetoresistive (GMR, TMR, AMR) detection of spin-torque oscillations is established, and the DC-sweep variant is not shown to detect oscillations.

### F-05: MSHE drives the Py oscillations; NMSHE dominates in Pt

**Claim (verbatim).** "When permalloy is used as the adjacent layer, the oscillating magnetoresistance is primarily driven by the magnetic spin Hall effect (MSHE), whereas in the case of platinum, the non-magnetic spin Hall effect (NMSHE) dominates." (Conclusion, p. 15)

**Internal evidence.** No measurement separates the MSHE from the NMSHE. The MSHE of a non-collinear antiferromagnet is identified by its sign change when the magnetic order is reversed [C-008]; the paper reverses neither the IrMn₃ order (for example by opposite field cooling before the Fig. 6 measurement) nor the current. The attribution is by material alone: Py is magnetic, so MSHE; Pt is not, so NMSHE. Both IrMn₃ and Pt have conventional spin Hall effects, and the IrMn₃ layer is the same in both samples. The angular argument of E-04 weighs against a conventional SHE origin in Pt.

**Literature.** C-008, as above.

**Alternatives.** As for F-07.

**Standard practice.** Field-cooling reversal of the IrMn₃ order, current reversal, and a sample without IrMn₃ (P-6, P-27).

**Strongest reading.** None: the assignment of mechanism is not tested.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Blocked by:** F-07
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; pp. 13–15; C-008
- **Would settle it:** the ripple measured after opposite field cooling of the IrMn₃ (MSHE changes sign; NMSHE does not) and with reversed current.
- **Summary:** No measurement separates MSHE from NMSHE; the assignment is by material only.

### F-06: Oscillation intensity scales with DC current

**Claim (verbatim).** "The intensity of the oscillations is found to scale with the applied DC current." (Conclusion, p. 15)

**Internal evidence.** The data at 300 K are 0.05 mA (Fig. 4e, no ripple visible) and 0.1 mA (Fig. 6, ripple), on samples whose 300 K resistances differ (≈ 570 versus ≈ 510 Ω), so current is confounded with sample. Fig. 4(e) also cannot show that the ripple is absent: its axis spans 12 Ω in about 205 pixels (≈ 17 px/Ω at native resolution), so a 0.2 Ω ripple would span about 3 px, less than half the diameter of the overlapping markers (≈ 8 px), against ≈ 9 px in Fig. 6(a) (Phase 7 reading). Two currents cannot establish a scaling. The paper's own discussion says the reverse: "A systematic current-dependent study would be required to establish the threshold current and the scaling of oscillation frequency and amplitude with IDC" (p. 14). The supporting statements at 0.05 mA (D-02, D-03) are themselves unsupported.

**Literature.** Not needed.

**Alternatives.** Sample-to-sample difference. Not excluded.

**Standard practice.** Amplitude versus current on one sample, both polarities (P-27).

**Strongest reading.** A ripple appears in the 0.1 mA data; none is visible in the 0.05 mA data, which are plotted on a scale too coarse to show one of the same size and appear to come from a different sample.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Blocked by:** D-02, D-03
- **Confidence:** High
- **Basis:** paper: Figs. 4(e), 6; p. 14
- **Would settle it:** ripple amplitude versus current on one sample.
- **Summary:** Only two currents on apparently different samples; the paper's own p. 14 says the scaling is not established.

### F-08: The oscillations originate from uncompensated Mn surface spins

**Claim (verbatim).** "The oscillations detected here through anisotropic magnetoresistance (AMR) measurements in IrMn3/adjacent-material heterostructures originate from uncompensated Mn spins at the surface of the IrMn3 layer." (p. 12)

**Internal evidence.** Asserted; Fig. 5 is a schematic. The surface-spin picture rests on B-01 and B-07, which are not supported, and the oscillation interpretation on F-07. No measurement distinguishes surface from bulk IrMn₃, or IrMn₃ from the adjacent layer.

**Literature.** None cited at this sentence.

**Alternatives.** As for F-07.

**Standard practice.** IrMn₃ thickness series and samples without IrMn₃ (P-6, P-13).

**Strongest reading.** None.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Blocked by:** B-07, F-07
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; p. 12
- **Would settle it:** the ripple measured for several IrMn₃ thicknesses and with IrMn₃ absent.
- **Summary:** The surface-spin origin is asserted with a schematic and rests on unsupported interface and dynamics claims.

### F-09: Spin Hall effects provide effective control of the oscillations

**Claim (verbatim).** "These results demonstrate that both the magnetic and non-magnetic spin Hall effects provide effective means to control the AMR response, and thus the oscillation behavior, in IrMn3/adjacent-material heterostructures." (p. 14)

**Internal evidence.** No parameter that sets the spin Hall effects (current, spin Hall material, IrMn₃ order) is varied on one sample while the oscillation is measured. Control is not demonstrated.

**Literature.** Not needed.

**Alternatives.** As for F-07.

**Standard practice.** P-27.

**Strongest reading.** None.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Blocked by:** F-05, F-06
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 6; p. 14
- **Would settle it:** oscillation amplitude versus current and versus IrMn₃ order on one device.
- **Summary:** No spin Hall parameter is varied on one device, so control is not shown.

## Group F summary

- Verdicts: 0 Supported, 2 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-07 (F-01, F-05, F-08), F-01 (F-03)
- Registry changes made in this phase: none. F-02 and F-06 were first judged Unsupported; on applying the headline rule, the narrower statement each block names was recognised as standing, so both are Partially Supported (Major).
