# Phase 3: Group C, Device magnetoresistance

### C-01: Smooth devices: flat R(T)

**Check.** Two such R(T) curves are shown (Ni 30 and 35 nm), flat below about 6 K at 0.077 and 0.069 Ω. The number of devices behind 'all' is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1(a), S1(c)
- **Summary:** Both curves shown are flat below about 6 K; the number of devices is not stated.

### C-02: No valve response in smooth devices

**Claim (verbatim).** "no discernible spin-valve response was observed in devices with smooth interfaces within measurement resolutions" (Abstract; p. 4; Figs. 4(a), 4(b), S1)

**Internal evidence.** Three smooth devices (Ni 20, 30, 35 nm) show no step at 2 K. The 20 nm device has slow drifts of 1-2 mΩ; the other two scatter by about 0.1-0.3 mΩ (Fig. S1).

**Literature.** The earlier Nb/Pt/Ni/Nb device showed 1-2 mΩ at 4.8 K [C-002]. A signal of that size would be hidden in Fig. 4(b) but visible in Fig. S1.

**Alternatives.** The smooth devices are fully in their residual state at 2 K, so an effect that needs partly resistive electrodes could not appear in them. That limits what the null result means (D-03), not whether it was observed.

**Standard practice.** The resolution should be stated as a number.

**Strongest reading.** No step above about 2 mΩ in one smooth device and about 0.3 mΩ in two others.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); Fig. S1(b), S1(d)
- **Summary:** Three smooth devices show no 2 K step above 0.3-2 mΩ.

### C-03: Pronounced switching in rough devices

**Claim (verbatim).** "the 2K MR of the devices with rough interface showed pronounced switching behavior, as shown in the Fig 4(a)" (Results, p. 4; Fig. 4(a))

**Internal evidence.** Fig. 4(a): R drops from 0.67 to 0.43 Ω near −50 mT on the decreasing sweep and rises from 0.03 to about 0.2-0.28 Ω between +40 and +60 mT on the increasing sweep. The point scatter is about 0.02 Ω. Two further devices show ΔR of 0.2-0.3 Ω (Fig. S2).

**Literature.** Not needed for the observation.

**Alternatives.** Drift is excluded: the branches rejoin at high field.

**Standard practice.** Raw R(H) is shown for one device; the other two only as ΔR.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a), 4(b); Fig. S2(c), S2(d)
- **Summary:** Steps ten or more times the scatter in one device, with hysteretic ΔR in two more.

### C-04: Difference of 400 mΩ

**Claim (verbatim).** "a resistance difference of approximately 400 mΩ between the AP and P states" (Discussion, p. 5)

**Internal evidence.** ΔR in Fig. 4(b) is 0.38-0.44 Ω, so the value holds for that device at 2 K and +I. It is 0.32 Ω for −I in the same device, 0.26 and 0.13 Ω (+I, −I) in the second and 0.21 Ω in the third.

**Literature.** None needed.

**Alternatives.** Whether the two branches are P and AP states is judged in D-01.

**Standard practice.** Give the bias current, the number of devices and the spread.

**Strongest reading.** The hysteretic difference at 2 K is 0.13-0.44 Ω across three devices and both polarities, with 0.4 Ω the largest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b), 4(d); Fig. S2(c), S2(d)
- **Would settle it:** ΔR for all measured devices at a stated bias current
- **Summary:** 0.4 Ω holds for the best device at +I; the others and −I give 0.13-0.32 Ω.

### C-05: Order-of-magnitude enhancement

**Claim (verbatim).** "vertical device leads to an order of magnitude enhancement in the resistance difference between the parallel and antiparallel states" (Introduction, p. 2)

**Internal evidence.** The Discussion gives 1 mΩ and 400 mΩ, a factor of 400, not ten.

**Literature.** The earlier device was Nb/Pt(5 nm)/Ni(20 nm)/Nb, with one Pt layer, measured at 4.8 K and ± 150 µA [C-002]. This one has two 15 nm Pt layers, was measured at 2 K, and its current is not given.

**Alternatives.** Temperature alone changes ΔR about fivefold between 2 and 4 K (Fig. 4d).

**Standard practice.** Compare like stacks at one temperature and current.

**Strongest reading.** ΔR is two to three orders of magnitude larger than in an earlier device that also differed in structure and temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, p. 5; C-002
- **Would settle it:** rough and smooth versions of one stack measured at the same temperature and current
- **Summary:** The paper's numbers give a factor of 400, and the earlier device differed in Pt layers and temperature.

### C-06: Opposite steps as the signature of a spin valve

**Claim (verbatim).** "the direction of resistance switching was opposite during the forward and the reverse field sweeps, which is a clear signature of a spin valve behavior" (Results, p. 4)

**Internal evidence.** The opposite steps are in Fig. 4(a). They show that the resistance contains a term odd in the Ni magnetization.

**Literature.** A ferromagnet next to a superconducting film gives a critical current that is hysteretic, follows the magnetization and changes sign with it, without any spin valve [C-001].

**Alternatives.** A valve with a fixed reference layer gives such steps. So does any other signal odd in magnetization: a nonreciprocal critical current, or a thermoelectric voltage. The common two-ferromagnet valve gives the high state on both sweeps instead.

**Standard practice.** A signature must differ between the candidate explanations; this one does not.

**Strongest reading.** The signal is odd in the Ni magnetization.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a); C-001
- **Would settle it:** I-V curves at fixed field in both magnetic states
- **Summary:** Opposite steps show a term odd in magnetization, which stray-field nonreciprocity gives as well as a spin valve.

### C-07: Sign reversal with bias current

**Claim (verbatim).** "upon reversal of the bias current the resistance switching direction also reverses, as seen in the Fig 4(d) for the 2 K data" (Results, p. 4; Fig. 4(d))

**Internal evidence.** Fig. 4(d): +0.41 Ω and −0.32 Ω. Fig. S2(c): +0.26 Ω and −0.13 Ω. The sign reverses in both devices measured; the size does not match, by up to a factor of two.

**Literature.** Not needed.

**Alternatives.** The unequal sizes imply a further part that is even in current. The paper does not comment on it.

**Standard practice.** Show the raw R(H) for −I.

**Strongest reading.** As written, for two devices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(d); Fig. S2(c)
- **Summary:** ΔR changes sign with current in both devices tested, though its size differs by up to a factor of two.

### C-08: Reproducible in multiple devices

**Claim (verbatim).** "This same general feature was reproducible in multiple devices across various thicknesses of Ni layer as shown in the supplementary Fig S2(c) and (d)." (Results, p. 4; Fig. S2)

**Internal evidence.** Two further devices are shown. Fig. S2(c) (Ni 20 nm) repeats both the hysteresis and its reversal with current. Fig. S2(d) (Ni 40 nm) has a central plateau of +0.21 Ω and then lobes of −0.13 Ω near ± 35 mT, a sign change a two-state valve does not give, and no −I data.

**Literature.** Not needed.

**Alternatives.** The lobes could mean two regions switching at different fields.

**Standard practice.** State how many rough devices were made and how many showed the effect.

**Strongest reading.** The hysteresis appears in three devices with two Ni thicknesses; its reversal with current in two, both with 20 nm Ni.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2(c), S2(d)
- **Would settle it:** −I data for the 40 nm device and a count of all devices
- **Summary:** Hysteresis repeats in three devices, current reversal only at 20 nm Ni, and the 40 nm device shows opposite-sign lobes.

### C-09: Switching at the Ni switching field

**Claim (verbatim).** "the rough interface device has a significant resistance switching concurrent with the switching field of the Ni layer" (Results, p. 4)

**Internal evidence.** For the main device the 10 K MR peaks at −30 and +24 mT, the 2 K steps lie at −50 and +40 mT, a shift in the direction expected on cooling. For the 40 nm device the 10 K peaks lie near −38 and +32 mT but the central 2 K plateau ends at about ± 16 mT; the lobes, not the plateau edges, coincide with the 10 K peaks.

**Literature.** Not needed.

**Alternatives.** In that device something other than reversal of the whole Ni layer sets the main step.

**Standard practice.** Magnetization or normal-state MR at 2 K would settle it.

**Strongest reading.** The steps follow the Ni reversal in the 20 nm devices. In the 40 nm device the main step comes at half the 10 K switching field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), 4(a); Fig. S2(b), S2(d)
- **Would settle it:** M(H) at 2 K for the 20 and 40 nm stacks
- **Summary:** Plausible for 20 nm Ni; for 40 nm Ni the main 2 K step comes at half the 10 K switching field.

### C-10: Control by field or by current

**Claim (verbatim).** "Since the magnetic moment of the Ni layer and the current-induced triplet spin moment in the Pt layer are independently switchable using a magnetic field and bias current, respectively, the spin valve can be controlled via either parameters." (Abstract; Conclusion, p. 5)

**Internal evidence.** The sign of ΔR depends on the field history and on the current polarity in two devices. No measurement switches the resistance by current at fixed field, and no dependence on the size of the current is shown; its value is not given. The switching of a triplet moment is inferred from the sign of ΔR, not observed.

**Literature.** Critical-current asymmetry next to a ferromagnet has the same two controls [C-001].

**Alternatives.** Any signal odd in both magnetization and current polarity would be 'controlled via either'.

**Standard practice.** Show R against current polarity at zero field after each saturation, and against current magnitude.

**Strongest reading.** The sign of the hysteretic resistance difference is set by field history and by current polarity. What the current acts on is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 4(d); Fig. S2(c); C-001
- **Would settle it:** R at zero field for ± I after ± saturation, for a range of currents
- **Summary:** Two controls on the sign of ΔR are shown in two devices; that the current switches a triplet moment is inferred only.

## Group C summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-07
- Registry changes made in this phase: none
