# Phase 3: Group A: Design and operating principle

### A-01: Bardeen law for a short weak link

**Claim (verbatim).** "For a short superconducting weak link, the critical current follows the Bardeen relation" (II, p. 2, Eq. 1)

**Internal evidence.** The paper gives no bridge dimensions or coherence length, so whether its bridges are short cannot be checked. Its own points depart from Eq. 1 (claim C-03).

**Literature.** Battisti et al. state that the Bardeen equation "holds for a thin superconducting wire", fit it to Dayem bridges they argue are much longer than ξ, and note that the KO-1 model holds for L ≪ ξ [C-002]. Greco et al. state that short bridges (l ≲ 3.5 ξ0) are well approximated by KO-1 [C-003]. Bardeen's review was not opened [C-006].

**Alternatives.** An empirical (1−t²)^(3/2) fit can describe data from a bridge of intermediate length. That would make Eq. 1 a usable interpolation, not the law for a short link.

**Standard practice.** State the bridge geometry and justify the law (P-24), or calibrate each bridge against a reference thermometer with an empirical curve (P-22).

**Defence.** The paper can reply that Eq. 1 is not fitted to Fig. 2b and yet the points of the bridge shown follow it from about 50 to 120 mK (p. 3–4). That leaves the attribution to short links to be corrected; the calibration gaps are counted under A-04 and B-03.

**Strongest reading.** Eq. 1 is a commonly used fitting form for Dayem bridges of appreciable length; the paper does not show it applies to short links.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Would settle it:** Bridge length, width and coherence length, and a comparison of Eq. 1 with a Kulik–Omelyanchuk fit on per-device data
- **Summary:** The (1−t²)^(3/2) law is used in opened sources for long or wire-like bridges; short bridges are described by Kulik–Omelyanchuk theory.

### A-02: Tc and Ic(0) suffice

**Claim (verbatim).** "Knowledge of Tc and Ic (0) is sufficient to determine the device temperature from a measured Ic ." (II, p. 2)

**Internal evidence.** Eq. 1 can be inverted for T given the two constants. On Fig. 2b the measured points lie up to about 1 µA above the curve at 75 mK (C-03).

**Literature.** Switching-current thermometry calibrates the measured switching current against bath temperature on the device itself (Zgirski et al.) [C-004].

**Alternatives.** Switching current can differ from the depairing current (phase slips, noise), which changes its temperature dependence.

**Standard practice.** Per-device calibration (P-22) and a definition of switching probability (P-21) are what the claim needs.

**Strongest reading.** For a device that obeys Eq. 1 exactly, the two constants fix T(Ic).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 1; Fig. 2b
- **Would settle it:** Residuals of per-device data against the inverted curve
- **Summary:** Holds mathematically if Eq. 1 is exact and Ic is the measured switching current; neither is shown.

### A-03: Sensitive range and maximum

**Check.** d(Ic/Ic0)/d(T/Tc) = −3t(1−t²)^(1/2) peaks at t = 1/√2 with value 1.50; it is 1.38 at 0.55 and 0.89 at 0.95. "Roughly linear" is loose at the upper end but the statement about Eq. 1 is right.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Slope magnitude of Eq. 1 is 1.38, 1.50 and 0.89 at T/Tc = 0.55, 0.707 and 0.95, so the stated maximum is right and linearity is approximate.

### A-04: Tc of 166 mK

**Claim (verbatim).** "we are presenting a single bilayer composition with a 1/10 thickness ratio and a Tc of 166 mK." (II, p. 3; Fig. 2b inset)

**Internal evidence.** The inset shows resistance at 10 nA rising from 10 % of its plateau near 115 mK to 90 % near 225 mK (read ±10 mK). At 120 mK it is about 20 ± 10 Ω, not zero, while the thermometer of Fig. 2b carries 7.7 µA at 120 mK. So the calibration device and the thermometer are not superconducting under the same conditions, or their thermometry differs.

**Literature.** No outside source is needed.

**Alternatives.** The breadth could come from film inhomogeneity, the wider leads and pads transitioning separately, or thermometry offsets in the ADR; none is examined.

**Standard practice.** A Tc used as a calibration constant needs a stated definition and uncertainty (P-3, P-4).

**Strongest reading.** A device of similar design has a resistive midpoint near 166 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b inset
- **Would settle it:** Zero-resistance temperature and Ic-based Tc measured on the thermometer bridges themselves, with uncertainty
- **Summary:** 166 mK is the midpoint of a resistive transition about 110 mK wide on a similar device, with no uncertainty.

### A-05: Titanium range

**Claim (verbatim).** "Previous tests with Titanium (Ti) thermometers yielded adequate results for a proof-of-concept, but the temperature sensitive area of the critical current was in the range of 150 mK to 400 mK" (II, p. 3)

**Internal evidence.** No figure, value of Tc or reference is given.

**Literature.** None cited.

**Alternatives.** Not testable from the paper.

**Standard practice.** Show the data or cite it; the claim only motivates the Pd layer.

**Strongest reading.** None beyond the statement itself.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** The Ti-bridge Ic(T) data
- **Summary:** The earlier Ti data are not shown or cited.

### A-06: One lithography step, one film

**Claim (verbatim).** "they are straightforward to fabricate, requiring only a single electron-beam lithography step and a single superconducting thin-film deposition." (I, p. 2)

**Internal evidence.** Methods describe a separate liftoff step for the thermometers after the base metal, depositing a Pd/Ti bilayer.

**Literature.** Zgirski et al. describe an Al Dayem bridge made with conventional one-step e-beam lithography [C-004].

**Alternatives.** Not applicable.

**Standard practice.** State thicknesses, geometry and process order (P-2).

**Strongest reading.** A DB can be defined with one e-beam lithography and one deposition run.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-004
- **Would settle it:** A process flow listing the deposition and lithography steps added to the qubit process
- **Summary:** One lithography and liftoff, but the film is a Pd/Ti bilayer and the steps are added to the qubit process.

### A-07: Robustness to processing and discharge

**Claim (verbatim).** "DBs are comparatively robust to subsequent fabrication processes." (I, p. 2)

**Internal evidence.** No measurement of robustness appears.

**Literature.** None cited.

**Alternatives.** A continuous metal constriction is plausibly less fragile than a tunnel barrier, but a nanoscale constriction can be damaged by discharge too.

**Standard practice.** A statement of yield and drift through the process would do.

**Strongest reading.** Not established here; plausible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** Resistance and Ic yield before and after the junction process, and discharge tests
- **Summary:** No before-and-after or discharge data are given.

### A-08: Superconducting, so no decoherence channel

**Claim (verbatim).** "at base temperature they are in the superconducting state, and thus do not risk being a parasitic channel for decoherence by introducing normal or lossy metals into the qubit device." (I, p. 2)

**Internal evidence.** The bilayer contains a normal metal proximitized to Tc ≈ 166 mK, with a resistive transition from about 100 mK (Fig. 2b inset). Qubits are only measured on a chip that has the bridges.

**Literature.** Not checked against outside work.

**Alternatives.** Residual subgap loss in a proximitized bilayer and the bias wiring are both possible loss channels.

**Standard practice.** A with/without or distance-dependence control (P-6).

**Strongest reading.** Below about 100 mK the measured similar device has resistance near zero at dc.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b inset; p. 2
- **Would settle it:** Qubit T1 on chips with and without bridges, and with bridges near and far
- **Summary:** No comparison with and without bridges; the film contains Pd and its transition is broad.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-04
- Registry changes made in this phase: splits or merges, or none: none
