# Group E: Interpretation and mechanism

Passages re-read: Abstract; Introduction, p. 2; Results, p. 4; Discussion and conclusion, p. 5; Fig. 4 (panels cropped), Figs. S1, S2. Sources opened: [18] (C-005), [34] (C-006), [42] (C-010), Hou et al. (C-001), Stamopoulos et al. (C-002), [17] abstract (C-013).

Numbers used in this group, all from readings recorded in `00_extraction.md` and group D:

- Background slope of the rough device's R(H) at 2 K: (0.02 − 0.61) Ω / 187 mT = −3.15 mΩ/mT on the forward branch and (0.125 − 0.675) Ω / 187 mT = −2.94 mΩ/mT on the reverse branch; mean about −3.0 mΩ/mT.
- Field shift equivalent to the hysteresis: 0.42 Ω / 3.0 mΩ/mT ≈ 140 mT between the branches, so about ± 70 mT about their mean.
- Barrier resistance of the nominally identical smooth stack with superconducting electrodes: 0.07 Ω. Ratio 0.42 Ω / 0.07 Ω = 6.
- Parity in current: ΔV = ΔR × I is (+0.42 Ω)(+I) and (−0.32 Ω)(−I), the same sign for both polarities. Even part (0.42 + 0.32)/2 = 0.37 Ω·|I|; odd part (0.42 − 0.32)/2 = 0.05 Ω·|I|. For Fig. S2(c): 0.195 and 0.065 Ω·|I|.

### E-01: A spin valve formed by a current-induced triplet moment and the Ni moment

**Claim (verbatim).** "Here we demonstrate that this current induced triplet spin moment, in conjunction with the magnetic moment of a ferromagnetic layer, can enable a magnetic spin-valve response in Nb/Pt/Ni/Pt/Nb vertical nano-devices." (Abstract; p. 4; conclusion, p. 5)

**Internal evidence.** The observations stand (D-04, D-06, D-07, D-02). The attribution rests on transport alone; nothing detects a moment in Pt. Three features of the paper's own data do not fit a valve whose resistance comes from spin-dependent scattering in Pt/Ni.

1. Size. The step is 0.42 Ω. The same nominal Pt/Ni/Pt barrier between fully superconducting electrodes measures 0.07 Ω in all three smooth devices, and the rough device itself falls to 0.02 Ω at +37 mT. The steps are therefore far larger than anything a normal barrier contributes there; spin-dependent scattering in the barrier does not give that.
2. Where the resistance is. The rough devices are not fully superconducting at 2 K: of the two whose R(T) is shown, one is still falling and one levels off near 0.33 Ω (D-03). The main device's 2 K resistance, 0.02-0.68 Ω depending on field, is mostly not barrier resistance.
3. Field-odd background. On each sweep R(H) falls almost linearly at about −3.0 mΩ/mT until the Ni reverses, from 0.61 Ω at −150 mT to 0.02 Ω at +37 mT on the forward sweep (Fig. 4(a)), unmentioned in the text. The two branches are one line of that slope displaced by about ± 70 mT.

The bias current is not stated and no current-voltage curve is shown.

**Literature.** Hou et al., read in full [C-001], report hysteretic, magnetisation-controlled, current-direction-dependent transport in Nb/EuS and V/EuS films and trace it to fringing fields and vortex surface barriers: "neither Rashba SOC nor interfacial exchange with the FM are essential". Stamopoulos et al. [C-002] report stray-field magnetoresistance in NiFe/Nb/NiFe reaching ∆R/Rmin of 1000 % below Tc. The cited prediction [18] is for another geometry and regime (E-04).

**Alternatives.** (1) Stray field of the Ni on a resistive superconductor whose response is odd in field: R = R0 − k(µ0H + B_stray), with B_stray following the Ni magnetisation. This reproduces the opposite steps. Size: the needed shift is ± 70 mT; the return field over a 20 nm thick, 200-300 nm wide Ni element is of order N µ0 Ms with N ≈ t/w ≈ 0.07-0.1 and µ0 Ms ≈ 0.6 T (handbook value, recalled, not verified in this run), so 40-60 mT, the right order and sign (the return field opposes M, and the branch with M positive is the upper one). Such a response gives a voltage even in current, as the parity estimate above shows: 0.37 against 0.05 Ω·|I|. Nothing in the paper tests this. (2) A thermoelectric voltage odd in the Ni magnetisation has the same parity; not tested.

**Standard practice.** P-22 to P-25, P-11, P-12: the device state at the measurement bias, raw curves at both polarities, a decomposition in current parity, and a control that keeps the stray field while removing the claimed channel. The claim needs these.

**Strongest reading.** In three rough devices at 2 K, a partly resistive superconducting device shows a hysteretic resistance step that follows the field history and changes sign with bias polarity (D-04, D-06). That the step is a spin valve formed with a triplet moment is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a) (field-odd background; step against 0.07 Ω barrier); Fig. S1; Fig. S2(a), (b); Fig. 4(d); C-001; C-002
- **Would settle it:** Raw R(H) and current-voltage curves at both polarities with the bias stated, first- and second-harmonic detection, and the same rough device with a thin insulating spacer between Ni and Pt.
- **Summary:** The step is six times the resistance of the same barrier in smooth devices and rides on an unexplained field-odd background; stray-field or nonreciprocal transport of a resistive superconductor is not excluded.

### E-02: Opposite switching directions as "a clear signature" of a spin valve

**Claim (verbatim).** "the direction of resistance switching was opposite during the forward and the reverse field sweeps, which is a clear signature of a spin valve behavior" (p. 4)

**Internal evidence.** Fig. 4(a) shows the opposite steps (D-04). Opposite steps mean that the resistance contains a term odd in the Ni magnetisation: one level for M up, another for M down. A valve gives that only if a second moment stays fixed, which is the thing to be shown.

**Literature.** In ordinary valves the two states are parallel and antiparallel, "ΔR = R(AP) − R(P)" ([17], abstract [C-013]), and a field sweep passes through the antiparallel state on both sweeps, so both show the same excursion. Hysteresis that follows a ferromagnet and depends on current direction arises without any second moment in superconductor/ferromagnet films [C-001].

**Alternatives.** Any contribution odd in M gives the same picture: a stray-field shift of the field-odd background seen in Fig. 4(a) (E-01), or a Hall-type or thermoelectric pickup. The 10 K data of the same device (Fig. 3(b)) show the ordinary even peaks, so the odd term appears only in the superconducting, resistive state.

**Standard practice.** P-7, P-22: a diagnostic should be one that the alternatives do not share.

**Strongest reading.** The opposite steps show a resistance term odd in the Ni magnetisation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); Fig. 3(b); C-001
- **Would settle it:** A measurement that separates a fixed second moment from a field offset, for example minor loops at fixed bias and the dependence of the step on bias magnitude.
- **Summary:** Opposite steps show a term odd in the Ni magnetisation, which a stray-field shift of the field-odd background gives as well.

### E-03: The induced moment follows the bias current, not the ferromagnet

**Claim (verbatim).** "In our device geometry the direction of the induced triplet spin magnetization in Pt does not depend on the magnetization direction of the ferromagnet, rather depends it on the direction of the applied bias current [34]." (p. 2; p. 4)

**Internal evidence.** The sign reversal of ΔR with bias (D-06) is the only evidence here, and it is the observation the statement is meant to explain. The magnitudes differ between polarities (0.42 against 0.32 Ω; 0.26 against 0.13 Ω), which a moment that simply reverses does not explain.

**Literature.** [34], read in full [C-006], contains the same statement as an inference from a 1-2 mΩ asymmetry in a Nb/Pt/Ni/Nb device; it is not an independent determination of a moment or its direction. [18], read in full [C-005], gives an in-plane polarisation for a supercurrent flowing in the plane of the spin-orbit layer.

**Alternatives.** Symmetry question the paper leaves open: the bias current is along the stack normal, and the stack is on average symmetric about that axis, so a net in-plane moment linear in the current needs something that selects an in-plane direction. None is named. Fig. 4(c) draws M_S along the applied field and the same in both Pt layers, although the two Nb/Pt interfaces are mirror images of each other. The even-in-current voltage of E-01 gives the observed reversal without any moment.

**Standard practice.** P-25, P-26: a geometry argument or a direct probe of the moment.

**Strongest reading.** The sign of the hysteretic step depends on bias polarity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c), (d); Fig. S2(c); C-005; C-006
- **Would settle it:** The step as a function of in-plane field angle and of bias magnitude, with a symmetry argument for the direction of the moment.
- **Summary:** The only support is the bias reversal itself and the same inference in [34]; no argument fixes an in-plane moment for a perpendicular current.

### E-04: No Josephson coupling needed; a triplet correlation plus bias current gives a moment

**Claim (verbatim).** "Establishment of a Josephson coupling across the Nb layers is, however, not a requirement for the functioning of the spin valve devices. What is required for spin-valve operation is the establishment of a long range triplet correlation in the Pt layer which, in presence of a bias current, can lead to a non-equilibrium spin moment." (Discussion, p. 5)

**Internal evidence.** Asserted. The devices are resistive at 2 K (0.02-0.68 Ω) and "no signatures of Josephson coupling was established" (D-03).

**Literature.** The only theory cited for the moment is [18], read in full [C-005]. It treats a planar junction with the supercurrent in the plane of a two-dimensional spin-orbit layer and states: "The electric voltage across the junction is set to zero. Hence, the supercurrent is provided by the phase difference between two electrodes." The paper applies it to a dissipative current perpendicular to the layers with no phase-coherent coupling, which the source does not cover.

**Alternatives.** Not applicable; the question is whether the prediction extends.

**Standard practice.** P-26: a prediction is used within the conditions of its derivation, or the extension is derived.

**Strongest reading.** A spin polarisation is predicted for a dissipationless in-plane supercurrent through a spin-orbit layer [18]. Its existence for the present geometry and regime is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; Fig. S2(a), (b); C-005
- **Would settle it:** A calculation of the induced spin density for a perpendicular, dissipative current through Nb/Pt, or a direct probe of the moment in the Pt layer.
- **Summary:** The cited prediction [18] is for a zero-voltage in-plane Josephson supercurrent; the devices are resistive, vertical and show no Josephson coupling.

### E-05: Magnitude depends on the efficiency of singlet-triplet conversion

**Claim (verbatim).** "The magnitude of this spin-valve effect depends on the efficiency of singlet-triplet Cooper pair conversion at the Nb/Pt interface." (Abstract)

**Internal evidence.** The conversion efficiency is not measured, estimated or varied. What is varied is the growth pressure of the bottom Nb, at two values. The effect is 0.13-0.42 Ω in the three rough devices and below about 0.002 Ω in the three smooth ones. Among the rough devices the magnitude varies threefold with no roughness or efficiency measure to set against it.

**Literature.** [36], in the first paragraph of its introduction [C-009], notes that "the spin activity of the interface is not a measurable parameter", which is the difficulty here.

**Alternatives.** The magnitude may track the state of the electrodes (how far each device is into its resistive transition) and not anything at the Nb/Pt interface (E-07, E-08).

**Standard practice.** P-11, P-13: a dependence needs the independent variable measured at more than two values.

**Strongest reading.** The magnitude of the hysteretic step depends on how the stack was grown: large with the high-pressure bottom Nb, undetectable with the low-pressure one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Figs. 4(b), S1(b), (d), S2(c), (d)
- **Would settle it:** A series of devices with graded, measured interface roughness and matched electrodes, with an independent measure of triplet generation.
- **Summary:** The effect depends on the growth condition (two values); conversion efficiency was never measured, so the stated dependence is an inference.

### E-06: Two independently switchable moments, so control by field or by current

**Claim (verbatim).** "Since the magnetic moment of the Ni layer and the current-induced triplet spin moment in the Pt layer are independently switchable using a magnetic field and bias current, respectively, the spin valve can be controlled via either parameters." (Abstract; p. 2; conclusion, p. 5)

**Internal evidence.** Shown: the level of the resistance depends on the field history, and the sign of the hysteretic step depends on bias polarity, in two devices (D-04, D-06). Not shown: the resistance being switched by the current at fixed field, repeated switching, or retention; each polarity is a separate pair of field sweeps. The unequal magnitudes for the two polarities are not explained. The premise that a triplet moment is what the current switches is E-01 and E-03.

**Literature.** As for E-01 [C-001].

**Alternatives.** As for E-01: a voltage even in current gives a sign change of V/I on reversing I.

**Standard practice.** P-25, P-11.

**Strongest reading.** The device's 2 K resistance depends on both field history and bias polarity, so either changes its state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, E-03
- **Basis:** paper: Fig. 4(d); Fig. S2(c)
- **Would settle it:** Resistance against bias current swept through zero at fixed field for both Ni states, repeated, with the bias values stated.
- **Summary:** Dependence on field history and on bias polarity is shown; that two independent moments are being switched, and switching at fixed field, are not.

### E-07: The delayed transition of rough devices as triplet drainage

**Claim (verbatim).** "This delayed superconducting transition in the rough interface devices in supplementary Fig S2(a) and (b) could be a signature of the significant drainage of singlet cooper pairs due to triplet formation at the interface, as previously reported[42] by Banerjee et al." (Discussion, p. 5)

**Internal evidence.** Fig. S2(a), (b) against Fig. S1(a), (c): the rough devices' transition is spread over more than 6 K; the smooth devices' is complete by about 6 K. The rough devices also have higher normal-state resistance in two of three cases (14.2 and 16.7 Ω against 5.3-7.4 Ω; the third is 8.9 Ω), which points to more resistive electrodes or leads. The Tc, resistivity and critical current of Nb grown at each pressure are not reported.

**Literature.** [42], read [C-010], reports changes of Tc of tens of millikelvin ("a clear, rapid Tc suppression of 40 mK") with field orientation in one film, against Nb/Pt and Nb/Co/Pt controls. The present effect is some hundred times larger and is a difference between separately grown stacks.

**Alternatives.** The bottom Nb of the rough devices was sputtered at ten times the pressure. Degraded or granular Nb, with a lower and broader transition and a lower critical current, gives the same R(T) with no triplet channel. FIB-defined constrictions in a weaker film do the same. Nothing in the paper excludes these.

**Standard practice.** P-23, P-7: characterise the electrodes for each growth condition.

**Strongest reading.** The rough devices have a much broader superconducting transition than the smooth ones. The sentence is hedged ("could be"), and the ordinary reading is at least as likely. The paper draws no conclusion from it; the difference between the device families that it points to is judged in E-08 and E-05.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S1(a), (c), S2(a), (b); Figs. 3(b), (d); p. 3 (growth pressures); C-010
- **Would settle it:** R(T) and critical current of unpatterned Nb films and of plain Nb tracks grown at each pressure.
- **Summary:** A transition broadened by several kelvin in Nb grown at ten times the pressure is not the tens-of-millikelvin effect of [42]; electrode quality is not excluded.

### E-08: Smooth devices show nothing because triplet generation is negligible there

**Claim (verbatim).** "Both effects are practically negligible in very smooth interface devices, which minimizes the chances of triplet generation, thereby excluding the possibility spin-valve response in the devices." (Conclusion, p. 5)

**Internal evidence.** The null in smooth devices is established (D-02). The two "effects" (Rashba SOC and out-of-plane moment from roughness) are not measured in either family (A-04, C-04). The two families also differ in a third way the sentence does not mention: at 2 K the smooth devices are flat at the barrier resistance, 0.07 Ω, with fully superconducting electrodes (D-01), while the rough devices are partway through a resistive transition (D-03). A device whose only resistance is a 0.07 Ω normal barrier has no resistive superconducting part for a stray field or a nonreciprocal mechanism to act on, so the alternatives of E-01 predict the same null.

**Literature.** As for E-01 [C-001, C-002].

**Alternatives.** Stated above: the null follows equally from the state of the electrodes.

**Standard practice.** P-6: a control should differ from the test case in the one variable of interest.

**Strongest reading.** Smooth devices show no step; the two device families differ in roughness, in magnetic hardness and in the superconducting state of the device at 2 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S1(a), (c), S2(a), (b); Fig. 4(a); C-001
- **Would settle it:** A smooth device driven into the same resistive state (by bias or temperature) and a rough device with fully superconducting electrodes, compared at the same resistance.
- **Summary:** The smooth devices differ from the rough ones in electrode state as well as roughness, so their null does not single out triplet generation.

### E-09: A normal spin-Hall contribution is excluded

**Claim (verbatim).** "The possibility of a normal spin-hall effect contribution to the apparent spin moment in the Pt layer can be excludes because of two reasons." (Discussion, p. 5)

**Internal evidence.** Reason one: the step falls fivefold between 2 K and 4 K (D-07). A quasiparticle spin-Hall effect in Pt has no reason to collapse over 2 K, and at 10 K, in the normal state, the same device shows only the ordinary even peaks of about 1.5 mΩ (Fig. 3(b)). Reason two: a bulk spin-Hall effect in 15 nm of Pt would be present in the smooth devices, which show nothing above about 2 mΩ (D-02). Both arguments follow from data shown.

**Literature.** None needed for the logic.

**Alternatives.** The exclusion is of this one alternative. It leaves those of E-01, which are also tied to superconductivity and so share the temperature dependence.

**Standard practice.** P-7: argued from data, which is adequate for this narrow statement.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The collapse of the step between 2 K and 4 K and its absence in smooth devices and at 10 K argue against a normal-state spin-Hall origin.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-01)
- Registry changes made in this phase: none
