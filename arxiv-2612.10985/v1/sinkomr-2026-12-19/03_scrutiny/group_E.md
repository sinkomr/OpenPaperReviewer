# Group E: Topological null result, framework, significance and cited background

### E-01: The devices show no signs of topological signals

**Claim (verbatim).** "While the devices do not show signs of any topological signals" (Abstract; the related limitation is stated in Sec. VII)

**Internal evidence.** No analysis of the TI data for a specific signature is shown, and the signature is not quantified for these devices: the paper says the effect gives "an oscillation period of 4Φ0 compared to the standard Φ0 period" (Sec. I, E-05) but gives no field period in Gauss and no expected amplitude. The TI low-field data in Suppl. Fig. S7 show: clear ripple only in S7c; S7d a stepped pattern on a flat top; S7a, b, e, i weak or irregular features; S7g "no oscillations". The paper states the design cannot resolve long-period signals: "The vortices that enter plaquettes hamper the detection of periodic signals with a period much larger compared to the conventional oscillations ... and therefore our analysis focuses on geometrical effects ... instead of topological effects" (Sec. VII), and the abstract names the need for "many oscillation periods" to separate topological from trivial ones. Over the TI series the number of resolved periods is a few. TI devices are measured at 30 mK with Ic of about 1 uA, Au devices at 0.5-1 K with Ic of about 580 uA (Fig. 4a, b); the two differ in film (10 nm BST against 110 nm Au), temperature and Ic by a factor of about 600, so the Au arrays are not a like-for-like control (P-6). An upper limit on a 4 Phi0 component is not given, and simulations include no topological effects ("Note that the topological effects are not taken into account", Suppl. p. 3).

**Literature.** The authors' earlier experiment [18] (C-004) reports "no clear sign of an axion charge-related interference effect"; the theory [17] (C-002) predicts an 8 pi periodicity in dV/dI under different conditions.

**Alternatives.** Absence of a signal may come from lack of sensitivity (few periods, weak modulation), TI film quality, junction transparency or temperature, as well as from absence of the effect.

**Standard practice.** A null result states the expected signal, the sensitivity and an upper limit (P-12, P-13, P-27).

**Strongest reading.** In the data shown, no feature that the authors identify as topological was found; the paper does not establish that such a feature, if present, could have been seen. Likely reply from the authors: Sec. VII states the limitation (plaquette vortices "hamper the detection of periodic signals with a period much larger") and says the analysis "focuses on geometrical effects ... instead of topological effects". Answer: that caveat is in the conclusions, but the abstract states the null result without it, and the caveat concerns long-period signals, not the expected 4 Phi0 signature, which is never quantified. The verdict and the Major rating stand because the claim is a headline claim that holds only in the narrower form above (rubric: a headline claim judged Partially Supported is Major).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Suppl. Fig. S7 (TI panels); Fig. 4b, 4d; Sec. VII; Sec. I
- **Would settle it:** the expected 4 Phi0 modulation (period in Gauss and amplitude) for each TI geometry and an upper limit from the data at the measured noise.
- **Summary:** No topological feature is reported, but no signal definition, sensitivity or limit is given.

### E-02: A framework for complex-shaped arrays

**Claim (verbatim).** "the results provide a framework for the analysis of complex-shaped Josephson junction array devices." (Abstract)

**Internal evidence.** What is offered: a description of three field regimes, an effective-area expression for square rings with a fixed ring count (Eq. 1), a flux-focusing area, RCSJ simulations of up to N = 66. Eq. (1) disagrees with the paper's simulations (C-02), the per-device flux-focusing inputs are not tabulated (C-03), the device series has N and M varying together (C-06), reported periods differ between figures (C-05), and only square arrays with one hole are studied; no complex-shaped array is analysed. There is no data or code availability statement (P-1, P-2), although the simulation package is cited.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** A framework should be tested on geometries other than those used to build it (P-24).

**Strongest reading.** The paper provides a regime classification and a data set of nine square ring devices with periods, with an area-based interpretation that is approximate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Sec. V; Eq. (1); Suppl. Secs. D, E; Suppl. Fig. S1, S10
- **Would settle it:** the model applied, with its inputs fixed beforehand, to a device of different shape or hole position.
- **Summary:** The regime picture and data stand; the quantitative framework is unvalidated and tested on square rings only.

### E-03: The work as a benchmark

**Claim (verbatim).** "The present work hereby forms a benchmark for future studies on topological effects in ring-shaped Josephson junction arrays." (Sec. I, p. 1)

**Internal evidence.** The paper provides periods for a set of devices (with the inconsistencies of C-05), no measured data or code are said to be available, and the TI devices show no topological signal (E-01). No criterion for what makes it a benchmark is given.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** A benchmark needs data others can reuse (P-1, P-2).

**Strongest reading.** A first set of device data and simulations for such arrays.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Sec. I; no data availability statement
- **Would settle it:** deposit the device table, raw Ic(B) data and simulation inputs, and state the reference quantities.
- **Summary:** "Benchmark" is asserted; no data or code release is stated.

### E-04: Findings crucial for interferometric applications

**Claim (verbatim).** "These findings are crucial to understand the applicability of ring-shaped Josephson junction arrays in interferometric applications such as the detection of fractional charges" (Sec. VII, p. 7)

**Internal evidence.** Asserted; the supporting result is the effect of plaquette vortices on the signal (Sec. VII), which is part of C-06/D-07 and is not tested for a topological signal (E-01). Too vague to test as written: "crucial" and "applicability" have no criterion.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** An implication claim states what changes in design.

**Strongest reading.** The paper shows that plaquette vortices limit the observable window of hole-periodic oscillations to a few periods in simulation (B-02).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Sec. VII; Fig. 2c
- **Would settle it:** a design rule stated as a number, such as the largest usable hole size for a given array.
- **Summary:** Too vague to test as worded; the supporting evidence is the simulated limit on oscillation count (B-02).

### E-05: 4 Phi0 period attributed to [17]

**Check.** [17] (C-002, full text opened) reports the e/4 vortex charge and, for anyon interference in the flux-flow regime of a JJ array on a TI surface, "we predict an 8π periodicity in the differential resistance of the JJ array". The passage does not say what the 8π periodicity is a period of. If it is the interference phase accumulated with flux, 8π = 4 x 2π corresponds to the 4 Phi0 factor, and the earlier work [18] (C-004 abstract) states a "4×2π" period; the sentence is then a fair reading of the premise. What [17] does not contain is a statement about the critical-current oscillation period around the central hole of a ring array (no "4Φ0" occurs in its text). It also mentions that the Aharonov-Casher effect for vortices in JJ arrays on a trivial insulator was demonstrated [26 of that paper, Elion et al.].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-004
- **Would settle it:** cite the source that states the 4 Phi0 period for ring arrays, or derive it.
- **Summary:** [17] predicts an 8π periodicity in dV/dI of a JJ array (variable not stated); it does not treat Ic around a ring hole.

### E-06: Vortex interference first introduced for Corbino disks

**Check.** [14] (C-005, abstract) treats a vortex in a Corbino-geometry Josephson array as a quantum particle, finds periodicity in the enclosed charge and discusses its relation to the Aharonov-Casher effect, as a theoretical proposal. "Introduced" is accurate. The experimental observation, Elion et al., Phys. Rev. Lett. 71, 2311 (1993) (C-007, abstract read: "We have observed quantum interference of vortices in a Josephson-junction array"), is not cited; [17] (C-002) describes it as demonstrated "already 25 years ago". Whether it was the first observation is not established by the sources read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005; C-007
- **Summary:** [14] proposes the Corbino-array vortex interference and relates it to the Aharonov-Casher effect.

### E-07: Axion electrodynamics gives e/4 charge on Josephson vortices

**Check.** [15] (C-001, full text) reports that "at the interface of the junction each flux quantum attains a fractional electrical charge of e/4" for a TI weak link; [16] (C-003, as arXiv:2505.06334, whose identifier the paper misprints) finds a charge of -e/4 on vortices in 3D TI heterostructures and proposes a vortex-interference experiment. The sentence is accurate as theory.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-003
- **Summary:** [15] and [16] both report the e/4 charge for vortices at TI interfaces.

### E-08: Plateau seen in 1D MgB2 arrays and attributed to screening

**Check.** The abstract of [27] (C-006) concerns Shapiro steps and an Ic spread below 3.5% in a series MgB2 array; it does not mention an Ic(B) plateau or screening. The full text was behind a paywall.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-006
- **Would settle it:** the full text of [27] and the passage on the plateau and screening.
- **Summary:** The abstract of [27] does not mention a plateau or screening; the body was not reached.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
