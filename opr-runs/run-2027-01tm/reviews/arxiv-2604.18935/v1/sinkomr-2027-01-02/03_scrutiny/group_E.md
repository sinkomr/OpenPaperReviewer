# Group E: Current-induced switching

### E-01: Robust, deterministic, field-free SOT switching

**Claim (verbatim).** "This novel magnetic interface in turn allows a robust and deterministic spin-orbit torque switching without an external magnetic field" (Abstract)

**Internal evidence.** Fig. 4 shows one hysteretic RAHE-versus-pulse-current loop at each of 2, 100 and 200 K with the same sense, and none at 250 K. That is a real, reproducible-looking resistive memory. Its magnetic, spin-orbit origin is not established, for four reasons in the paper's own data. (1) At 200 K the two zero-current states differ by 3.45 Ω, while the field loop at 200 K has no remanence and a swing of ≈2.6 Ω within ±2 T (E-05). (2) The switching current is about the same at 2, 100 and 200 K (0.28–0.38e6 A cm^-2) while the coercivity of the component it should switch falls from 0.72 T to zero. (3) The loops are said to be unchanged up to 16 T in plane; the sub-tesla coercivity does not bound the anisotropy field, but immunity to 16 T needs a large anisotropy or exchange field, and none is measured. (4) No external symmetry-breaking field is needed and no internal one is identified (E-04). Repetition counts, pulse trains and a field-loop comparison on the same device are not given.

**Defence.** The paper says (p.5) that the weak AHE with strong switching at 200 K reflects an interfacial moment stabilized by MnTe. A moment pinned too hard for ±2 T to reverse, yet switchable by current, could explain the step; no measurement shows such a moment. The loops in Fig. 4 do support a narrower statement, field-free two-state switching of the Hall resistance up to 200 K, but that is not a narrower form of spin-orbit switching by a magnetic interface, which is what this claim asserts.

**Literature.** In a conventional demonstration the current-switched Hall change is compared with the field loop of the same device, and the loop reverses with the in-plane bias field [C-006]. Current pulses can produce switching-like transverse signals from non-magnetic resistance changes [C-008], shown there in antiferromagnet devices at current densities near damage.

**Alternatives.** Resistive changes from pulsing (heating, migration, charge trapping); reorientation of MnTe antiferromagnetic domains read through a transverse resistance; Cr2Te3 switching. The current density here is low, which makes damage less likely but does not exclude these. No control device is shown.

**Standard practice.** Field-loop comparison, in-plane-field reversal, repeated pulse sequences, and a non-magnetic control (P-22, P-14).

**Strongest reading.** Pulsed current toggles the transverse resistance between two states at 2–200 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 4; p.5; C-006; C-008
- **Would settle it:** field loop, repeated pulse train and current switching on one device at 200 K, with an identical device lacking the magnetic interface.
- **Summary:** The resistance loops are shown, but their magnetic spin-orbit origin is not: the field loops do not account for them, and no control or same-device comparison is given.

### E-02: Switching current density

**Claim (verbatim).** "manifesting a low switching current density Jc = 3 × 105 Acm−2 [37–39] with a typical channel thickness of 10 nm and a resistivity of 2 mΩ cm." (p.5)

**Internal evidence.** Fig. 4 transitions are at 0.28 and 0.35e6 A cm^-2 at 2 K, consistent with ≈3e5. The thickness is "typical", not that of the device; Fig. 1a shows ≈23 nm of film with three possibly conducting layers, and current sharing is unknown. With 10 nm and a 3 : 1 bar, 6 kΩ gives 2 mΩ·cm, as stated.

**Literature.** Benchmarks: ≈3e6 A cm^-2 for Bi2Se3/CoTb [C-006]; 9.26e11 A m^-2 = 9.3e7 A cm^-2 for MnBi2Te4/Pt [C-007]. Ref. [38] could not be opened [C-009].

**Alternatives.** If the switching is not magnetic (E-01), Jc is not an SOT benchmark.

**Standard practice.** Measured thickness, current partition, uncertainty (P-4, P-16).

**Strongest reading.** The loops switch near 3e5 A cm^-2 for an assumed 10 nm channel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 1a; C-006; C-007
- **Would settle it:** device thickness and a parallel-conduction model.
- **Summary:** The number matches the plotted loops but rests on an assumed thickness and unknown current partition.

### E-03: Independence of in-plane field to 16 T

**Check.** Fig. S9 was not supplied. The statement is unusual and is used against the claim in E-01.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S9 not supplied
- **Would settle it:** Fig. S9.
- **Summary:** Evidence is only in unavailable supplementary material.

### E-04: Strong internal exchange bias

**Claim (verbatim).** "suggesting strong internal AF exchange bias fields favorably facilitate the deterministic switching." (p.5)

**Internal evidence.** The Hall loops in Fig. 2b are centred on zero field: no out-of-plane exchange bias. No in-plane shift or unidirectional anisotropy is shown.

**Literature.** MnTe moments lie in plane [C-002].

**Alternatives.** An in-plane bias would not shift out-of-plane loops, so it is not excluded; but insensitivity to 16 T is also what a non-magnetic signal would show.

**Standard practice.** Field-cooling dependence of switching polarity.

**Strongest reading.** An internal in-plane field is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b; p.5
- **Would settle it:** switching after field cooling in opposite in-plane fields.
- **Summary:** No exchange bias is measured; it is inferred from field immunity alone.

### E-05: Switching at 100 and 200 K

**Claim (verbatim).** "SOT switching is also demonstrated well above TN for MBAT at 100 K and 200 K with little differences from the behavior at 2 K" (p.5)

**Internal evidence.** Fig. 4 shows the loops. At 200 K the zero-current states are 13.7 and 10.3 Ω, a difference of 3.45 ± 0.15 Ω. Fig. 2b at 200 K is single-valued, with ≈2.6 ± 0.3 Ω between −2 and +2 T, and Fig. 2e gives ΔRAHE ≈ 0.2 Ω. For a moment that the field loop reverses, two zero-field states should not be farther apart than the field-driven swing. The paper notes the weak AHE and says "the interfacial switching remains strong" without resolving this. At 100 K the switched step (3.9 Ω) is within the 6.7 Ω remanent loop.

**Literature.** In the reference demonstration the current-switched step (1.2 Ω) is compared with, and is not larger than, the field-loop step (1.4 Ω) [C-006].

**Alternatives.** Different device or cooldown for Figs. 2 and 4 (not stated); non-magnetic contribution; moments that a ±2 T field cannot reverse, which would not appear in the field-loop swing. The last is allowed by the data, so the two panels are unreconciled, not strictly contradictory.

**Standard practice.** Same-device comparison (P-3, P-22).

**Strongest reading.** Resistance switching is observed at 100 and 200 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. 2e; Fig. 4
- **Would settle it:** field loop and current loop at 200 K on the same device, over a wider field range.
- **Summary:** At 200 K the switched step exceeds the field-swept Hall signal, which has no remanence; the paper does not reconcile them, so spin-orbit switching is not demonstrated.

### E-06: Bulk spin Hall origin

**Check.** The argument from carrier density makes surface states a minor contributor, but no torque efficiency, thickness or doping series is measured, and the magnetic origin itself is open (E-01). The paper words it as "most reasonably attributed".

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5
- **Would settle it:** harmonic Hall or ST-FMR torque measurement against doping.
- **Summary:** No torque measurement identifies the mechanism.

### E-07: Interfacial moment up to TN of MnTe

**Claim (verbatim).** "These results are consistent with an interfacial magnetic moment that is stabilized by the interface up to the ordering temperature of the bulk MnTe moment." (p.5)

**Internal evidence.** Switching is absent at 250 K, below the 275 K kink that the paper assigns to MnTe ordering, and no Hall signal is visible at 250 K.

**Literature.** None needed.

**Alternatives.** Any temperature-limited non-magnetic mechanism; Cr2Te3.

**Standard practice.** Data between 200 and 300 K.

**Strongest reading.** The switching persists at 200 K and is gone at 250 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2, 4
- **Would settle it:** interface-sensitive magnetometry between 200 and 310 K.
- **Summary:** Nothing is observed between 250 K and the MnTe transition that shows an interfacial moment.

## Group E summary
- Verdicts: 0 Supported, 1 Partially Supported, 5 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
