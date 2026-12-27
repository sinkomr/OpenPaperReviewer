# Group F: Synthesis and significance

Re-read: Abstract, Sec. I pp.2–3, Sec. IV p.7 (design guidelines), Sec. V p.8, Table I.

### F-01: three distinct transport regimes identified

**Claim (verbatim).** "By varying the superconducting material and the thickness of the intermediate superconducting layer, we identify three distinct transport regimes: a tunnel-dominated SIS-like regime, a temperature-driven crossover, and a complex weak-link regime." (Abstract)

**Internal evidence.** Three devices, one for each regime, show three clearly different IcRN(T) behaviours:
- Sample A matches its SIS reference (B-01).
- Sample B is 31 % below its reference at low T and has a smooth tail to about 7.5 K (C-01, E-04).
- Sample C is 20–30 times lower and decays from the lowest temperatures (D-01).

The qualitative ordering is established. Three points weaken the specific labels.
1. *"Temperature-driven crossover."* Sample B's data show no feature at T* (Fig. S1). The crossover is located by the model input Tc,s = 6 K, which comes from a source this review could not confirm (C-03, C-04).
2. *"Complex weak-link regime".* The paper models Sample C as a tunnel junction with the current evaluated at the barrier (Eq. (8)). In [46] the SInFS mode has "the weak ... always located in the tunnel barrier". The Ir/Ic and Vswitch evidence for different dynamics is not independent of the small Ic (D-06). Sample C behaves as a tunnel junction to a strongly weakened proximity electrode. "Weak-link" in the sense of the phase drop moving off the barrier is not shown.
3. *Sample basis.* Each regime rests on one device (P-15, P-27). "By varying the superconducting material and the thickness" means comparing devices that differ in several respects (A-02, C-02).

**Literature.** C-001 predicts the modes (1a), (1b) and (2), and the paper's regimes correspond to them reasonably.

**Alternatives.** Magnetic-flux suppression of Ic (C-02) would alter the amplitudes, though probably not the overall ordering (D-01).

**Standard practice.** Establishing regimes as a function of a control parameter normally needs more than one device per point and more than two thicknesses for Nb (P-27).

**Strongest reading.** One Al device and two Nb devices show three qualitatively different IcRN(T) behaviours. These are consistent with the predicted SIsFS modes: bulk-like s (A), reduced and proximity-rounded s (B), and strongly suppressed s (C). The B "crossover" and the C "weak-link" labels are interpretations based on the model.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1–4; Table I; Eq. (8); Fig. S1; C-001
- **Would settle it:** several devices per configuration, plus at least one intermediate Nb interlayer thickness (e.g. 15–20 nm) measured the same way

### F-02: IcRN(T) as a direct experimental signature of the three regimes

**Claim (verbatim).** "The evolution of Ic RN (T ) thereby provides a direct experimental signature of the three transport regimes." (Abstract)

**Internal evidence.** IcRN(T) does separate the three devices clearly (F-01). The regime *assignment*, though, comes from fitting a model with sample-dependent correlated parameters (E-02). The authors write that "Ic RN (T ) does not determine every microscopic parameter uniquely" (p.3). The Sample B crossover is not a visible feature of the curve (C-04). A signature that needs a multi-parameter fit to read is not "direct".

**Alternatives.** Uncontrolled Py magnetic flux (C-02) affects the IcRN amplitude, which the signature depends on.

**Strongest reading.** IcRN(T), read through the Usadel model, distinguishes the three devices. The amplitude and the low-T shape are direct observables. The regime labels are inferred.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. I p.3; Figs. 1(b), 2(b), 3(b); Table S1
- **Would settle it:** an IcRN(T) feature tied to a regime boundary that is visible without fitting, e.g. through a series of interlayer thicknesses

### F-03: regimes previously predicted theoretically or accessed separately

**Check.** C-001 does predict the modes (1a), (1b) and (2) and their crossover. The claim that they had been "accessed separately" in experiments carries no citation in Sec. V, but SIsFS experiments in single regimes are cited in Sec. I ([28]–[33]). As a statement about prior work it is reasonable. "Within one set of devices" should be read as one study across three device types.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-04: decisive role of material, thickness and S/F interface transparency

**Claim (verbatim).** "This comparison demonstrates the decisive role of the superconducting materials intermediate-layer thickness and of the transparency of the S/F interface in determining the operating regime of hybrid SIsFS junctions." (Sec. I, p.3)

**Internal evidence.** Material and thickness change together with geometry and barrier from device to device (A-02). Interface transparency is never measured. It enters as an untested hypothesis for Al (B-04) and as a fitted γB (2 against 4) for Nb, correlated with other parameters (E-02). With three devices the comparison is consistent with these factors mattering. It cannot single out transparency as "decisive".

**Strongest reading.** Changing from Al to Nb and from 30 to 10 nm Nb goes with large changes in regime. The role of interface transparency is a model inference.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Table S1; Sec. III p.4
- **Would settle it:** devices that differ only in interface preparation, with interface resistance measured

### F-05: Nb junctions with thick interlayers suit fast memory and tunable parametric amplifiers

**Claim (verbatim).** "Nb junctions with sufficiently thick s interlayers are well suited for high-speed cryogenic memory elements and tunable superconducting parametric amplifiers" (Abstract)

**Internal evidence.** Sample B keeps IcRN ≈ 1.1 mV (C-01). That figure of merit sets the characteristic frequency, 2eIcRN/h ≈ 530 GHz. Neither memory operation (two Ic states under field switching), switching speed, nor amplifier performance is measured here. Earlier Nb SIsFS memory work is cited ([33]) and a patent application for the amplifier ([52]); neither was opened.

**Strongest reading.** Nb SIsFS junctions with a 30-nm interlayer keep a high characteristic voltage, which is a prerequisite for fast devices. Suitability for memory or amplifiers is not tested here.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; Sec. V; Abstract
- **Would settle it:** Ic(H) memory switching and readout on Sample-B-type devices, or amplifier gain and bandwidth measurements

### F-06: Al junctions as natural candidates for coherent quantum circuits

**Claim (verbatim).** "while Al junctions are natural candidates for coherent superconducting quantum circuits." (Abstract)

**Internal evidence.** Sample A's transport matches an Al SIS junction (B-01). No coherence, loss or qubit measurement is reported. The argument for Py in a ferro-transmon is magnetic tunability ([41]). Here Sample A shows "no measurable trace" of Py in zero-field transport, and the paper shows no Ic(H) demonstrating that the Py still provides tunability.

**Strongest reading.** Adding Py to Al SIsFS junctions does not degrade the zero-field tunnel characteristics that Al qubit junctions rely on. Coherence is untested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1; Table I; Sec. V
- **Would settle it:** a qubit or resonator measurement incorporating Sample-A-type junctions (T1, T2), together with Ic(H) tunability

### F-07: ds ∼ 3ξs marks a practical design boundary

**Claim (verbatim).** "The crossover identified for Sample B (ds ∼ 3 ξs) thus marks a practical design boundary: below it, Nb-based SIsFS memory elements risk losing the high-Ic RN and high-speed advantage" (Sec. IV, p.7)

**Internal evidence.** Only two Nb thicknesses were measured, ds/ξs = 2.80 and 0.93, and the IcRN difference between them also reflects different fitted Py/interface parameters (E-02). Two points cannot locate a boundary. Sample B itself already loses 31 %. The theoretical critical thickness from C-001 is (π/2)ξs ≈ 1.6ξs, not 3ξs.

**Strongest reading.** Between ds/ξs ≈ 2.8 and ≈ 0.9 the Nb devices lose more than 20× in IcRN. Where the boundary lies is not determined.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Table S1; C-001
- **Would settle it:** IcRN for several interlayer thicknesses between 10 and 30 nm

### F-08: Al interlayers can be thinned essentially without penalty

**Check.** Only a 30-nm Al interlayer was measured. The claim extrapolates to thinner layers, which were not tested, and it rests on the untested interface mechanism (B-04, B-05). It is unsupported by the data shown. Would settle it: Al SIsFS devices with thinner interlayers (e.g. 10–20 nm).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; Sec. IV p.7

### F-09: a stronger ferromagnet needs a thicker interlayer

**Check.** Only one ferromagnet (Py) was studied, so the data do not test the claim. In the GL limit treated by C-001 the critical thickness is dsc = (π/2)ξS(T) and does not depend on the exchange energy, so the cited theory does not give this dependence directly either. Qualitatively it is plausible, since stronger pair breaking suppresses more. The claim would become testable with devices using ferromagnets of different exchange energy at fixed ds.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV p.7; C-001

### F-10: practical guidance for Nb memory elements (conclusions)

**Check.** This restates F-05 in the conclusions, adding "temperature stability". Sample B's IcRN is flat to about 2 K (Fig. S1(a)), which supports stability at memory operating temperatures. Memory suitability itself is not tested (F-05).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1(a); Sec. V
- **Would settle it:** as for F-05

## Group F summary

- Verdicts: 1 Supported, 7 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
