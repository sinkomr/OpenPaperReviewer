# Group A: Device and definitions

### A-01: In-situ fabrication

**Check.** The process is described (p.2) and a companion fabrication paper is cited [25]; the statement rests on the description, which is ordinary for a method claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.2
- **Summary:** A process description, consistent with the cited fabrication work.

### A-02: Pristine interfaces

**Claim (verbatim).** "we realize multiterminal hybrid junctions based on selectively grown topological-insulator nanoribbons with pristine interfaces via ultra-high-vacuum lithography." (Abstract)

**Internal evidence.** The paper describes an all-in-situ stencil process (p.2). No image, spectroscopy or interface-transparency figure of the measured device is given. The only micrograph of the stack is Fig. S2, from another device made by the same process, and it shows a break in the Al. The measured zero-bias suppression is shallow (Fig. S3b: about 4.25 against 5.7 in 2e²/h), a soft gap; the conclusion itself lists a hard gap as something still to be optimized.

**Literature.** Interface work is cited as [28]; its abstract, read in Phase 7, reports atomically sharp epitaxial interfaces between Bi2Te3 and Al obtained with interlayers that include Pt (C-009). The full text was not opened, and the material there is Bi2Te3, not the (Bi,Sb)2Te3 used here. [25] reports an induced gap on a related ribbon (C-007), which supports that the process can give proximity coupling, not that these interfaces are pristine.

**Alternatives.** A soft gap and junction conductances of several 2e²/h can come from interface scattering, leaky Al2O3 barriers or many channels; nothing separates these.

**Standard practice.** A claim of pristine interfaces normally shows cross-sectional microscopy or a transparency figure for the device or wafer measured (P-13). Items: P-13, P-19.

**Strongest reading.** The junctions were fabricated without breaking vacuum, with an interface recipe shown elsewhere to give sharp epitaxial interfaces. "Pristine" is read in the sense p.2 gives it (never exposed to air); it does not say the measured gap is hard.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.2; paper: Fig. S2; C-009
- **Summary:** In-situ processing, a sister-device micrograph and the cited interface study support it; the measured junctions themselves are not imaged.

### A-03: Ribbon and stack

**Check.** The values are labelled nominal and are used consistently; none is measured for this device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.2
- **Summary:** Stated as nominal design values.

### A-04: Conductance matrix definition

**Claim (verbatim).** "The differential conductance matrix of this setup is given by … gLL gLR dIL /dVL dIL /dVR" (p.2, Eq. (1))

**Internal evidence.** Eq. (1) sets g_LR = dI_L/dV_R with the same current that makes g_LL positive. In the circuit of Fig. 2a, raising V_R raises the island voltage V_s, which lowers the current from the left source into the device: dI_L/dV_R = -G_L dV_s/dV_R < 0, where G_L is the left junction conductance. Yet the high-bias nonlocal conductance is plotted as about +1.65 (2e²/h) (Fig. 2i), and the simulation, built on Eq. (4), is also plotted positive (Fig. 2j). The plotted nonlocal quantity is therefore evidently -dI_L/dV_R.

**Literature.** Maiani et al. [30] define the nonlocal conductance for inflowing current and obtain G = G0(T_he - T_ee) (C-004), the form the paper uses on p.5. Tikhonov and Khrapai note that their inflow convention gives the opposite sign to that of another experiment (C-002).

**Alternatives.** A different current orientation on the left and right converters could also produce it; the paper states none.

**Standard practice.** A multiterminal paper states which current direction is positive (P-21). Items: P-4, P-21.

**Strongest reading.** Both nonlocal elements are measured and plotted with one consistent, but unstated, sign convention.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1); paper: Fig. 2i; paper: Fig. 2a
- **Would settle it:** A statement of the current direction for each lock-in channel, and Eq. (1) or the plots corrected to match.
- **Summary:** The plotted nonlocal elements have the opposite sign to Eq. (1) applied to the paper's own circuit.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
