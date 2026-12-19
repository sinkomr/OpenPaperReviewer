# Group G: Interpretation, novelty and significance

### G-01: Intrinsic ESD protection in a 1.2 nm channel

**Check.** ESD protection is tested by fast high-current pulses (TLP, HBM) up to failure; none was applied. The largest current in the paper is 100 µA (Fig. 1d, the sweep end), 3–4 orders below typical protection-device currents of an ampere scale (a general figure I recall, not opened). No pulse response, clamping voltage, failure current or recovery time is given. The sentence in the introduction and "compact circuit protection units" in the conclusion therefore describe a prospect. The thickness number is itself unmeasured (A-02).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: p. 2, 11; Fig. 1d (maximum 100 µA)
- **Would settle it:** TLP or HBM stress with the failure current and clamping voltage.
- **Summary:** No ESD pulse was applied and the maximum current is 100 µA.

### G-02: High current-handling capability

**Check.** Maximum currents are 100 µA (Fig. 1d) and 0.5 µA (Fig. 2a, 2i). Those are the sweep limits, not a failure current. In a conventional thyristor, current handling means amperes at low on-voltage; here the ON-state voltage at 100 µA is about 5 V (Fig. 1d) and 11–37 V in Figs. 3d and 4d. No power-handling or failure test is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2; Fig. 1d, 2a
- **Would settle it:** The current at which the device fails, and the ON-state voltage against current.
- **Summary:** "High" has no basis: the maximum is a 100 µA sweep limit.

### G-03: Opening the way for reconfigurable 2D ICs

**Check.** The abstract and conclusion state a prospect: "adaptive logic", "compact circuit protection units", "low-to-moderate power controlling devices", "reconfigurable electronic and photonics ICs". No circuit, logic gate, array, switching time, endurance, or integration with transistors is shown; the evidence is one two-contact-plus-gate device type measured by DC and ms-pulse sweeps, with large device-to-device spread (B-01). The statement is an outlook and cannot be tested from the paper's data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-03, B-02
- **Basis:** paper: Abstract; Conclusion p. 11
- **Would settle it:** A demonstration of a circuit element in operation, with switching time and endurance data.
- **Summary:** The IC prospect is stated; no circuit, speed or endurance data are given.

**Severity (Phase 7 re-rating).** The wording is prospective ("opening the way for", "establish a viable platform"; Abstract last sentence, Conclusion p. 11). The paper's measured conclusions stand without it, so the finding calls for rewording as outlook: Minor, not Major. G-01, G-02 and G-04 stay Major because they state device properties as achieved (p. 2 "provides intrinsic ESD protection", "high current-handling capability"; p. 11 "offers contactless, electrically isolated, fast switching").

### G-04: Contactless, isolated, fast switching

**Check.** All optical data (Fig. 4) are quasi-static I–V sweeps; no switching time, no optical pulse response and no isolation test are shown. "Fast", "high-speed" and "low-power" are not measured (the optical power is 0.74–70 µW at a device that breaks over at 17–70 V).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-02
- **Basis:** paper: p. 10–11; Fig. 4
- **Would settle it:** Turn-on time under pulsed illumination.
- **Summary:** No speed or isolation data are shown for the optical switching.

### G-05: Thyristors unexplored on atomically thin platforms

**Check.** In a limited search of Crossref and arXiv (queries on 2D/van der Waals thyristor, p-n-p-n with MoS2/WSe2, 2D silicon-controlled rectifier), I found no earlier 2D-material thyristor report, only this paper; the search was not exhaustive and does not cover conference papers or S-type 2D switches that might be called thyristor-like. Related 2D devices with negative differential resistance exist, so the claim is narrower than "unexplored". The paper cites none of this literature (its thyristor refs. 22, 28, 29 are organic, GaAs and SiC).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: p. 1–2
- **Summary:** I found no earlier 2D thyristor in a limited search; novelty is not checked exhaustively.

### G-06: Canonical thyristor behaviour triggered by gate, heat and light

**Check.** Established: S-shaped hysteretic switching in current-source mode that is lowered by gate bias (Fig. 2a, 2e), temperature at CG = 2 V (Fig. 3e) and light (Fig. 4c) in many devices; ON state holds above a holding current (D-04). Not established: that it is thyristor action (regenerative p-n-p-n gain: C-10), that avalanche triggers it (C-01), that a gate pulse latches it (D-03), that the architecture is needed (B-03). "Canonical" implies a thyristor's gain, gate-turn-on and dI/dt behaviour, none of which is characterised.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03, D-03
- **Basis:** paper: Figs. 2a, 3e, 4c; Conclusion p. 10
- **Would settle it:** Controls under B-03, gain measurements under C-10, and the gate-pulse test under D-03.
- **Summary:** An S-type hysteretic switch tunable by gate, heat and light is shown; thyristor action is not isolated from other mechanisms.

### G-07: "Reconfigurable electro-optical thyristor"

**Check.** V_BO is tunable by CG, temperature and light (Figs. 2, 3, 4), so "electro-optical" and "tunable" are supported; "reconfigurable" is not defined and no reconfiguration of function (for example a switch between logic functions) is shown. The thyristor part rests on G-06.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2–4
- **Summary:** V_BO is tunable by gate and light; "reconfigurable" is not defined or shown.

## Group G summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-06
- Registry changes made in this phase: none
