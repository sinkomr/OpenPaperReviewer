# Group C: Ferroelectric switching in gated devices

### C-01: Two states are ±P by 180° switching

**Claim (verbatim).** "Gate voltages of VG = ±2.8 V produce two reproducible resistance states, corresponding to the +𝐏 and −𝐏 ferroelectric polarization states induced by preferred 180° ferroelectric switching" (p10)

**Internal evidence.** ED Fig. 9c: a hysteretic leakage current between 3.37 and 3.57 nA at 0.5 V, about a 6 % change. This shows a remanent, switchable resistance.

**Literature.** For BiFeO3 films, 180° reversal of the DM vector has been reported to proceed by a particular two-step path [C-010, abstract]; an electric field across a (001) film need not reverse all components of P. Switching also changes which cycloid directions are stable [C-009].

**Alternatives.** Out-of-plane-only (71°) or 109° switching, partial switching, or a change in domain populations.

**Standard practice.** PFM (and for the cycloid, NV imaging) before and after the gate pulses (P-16). Not shown.

**Strongest reading.** The pulses set two remanent resistance states, consistent with reversal of at least part of the out-of-plane polarization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: ED Fig. 9c; C-009; C-010
- **Would settle it:** Vector PFM and NV images of a gated device in both states.
- **Summary:** Remanent resistance switching is shown; 180° reversal is not.

### C-02: VCMA excluded

**Claim (verbatim).** "The anomalous Hall loops measured for the two polarization states show nearly identical coercive fields and perpendicular magnetic anisotropy, excluding a voltage-controlled magnetic anisotropy effect" (pp10-11)

**Internal evidence.** ED Fig. 10: identical loops with coercive field about ±5 mT and Rxy about ±20 Ω. Fig. 3d,e: coercive fields of about 0.3-0.6 mT and Rxy about ±16 Ω under ±1.4 mA. The two sets differ tenfold in coercive field; the paper does not say whether they are the same device or why they differ.

**Alternatives.** A different device, or strong current-induced heating or nucleation at 1.4 mA. An unchanged coercive field at zero current does not show that it is unchanged under bias. VCMA alone would not give a shift that is odd in current.

**Strongest reading.** In the device and conditions of ED Fig. 10, the gate state does not change the loop.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e; ED Fig. 10
- **Would settle it:** Loops in both states on the Fig. 3 device at zero and at ±1.4 mA, and an explanation of the coercive-field difference.
- **Summary:** The control's coercive field is ten times that of the measurement it controls for.

### C-03: Loop shift reverses with polarization state

**Claim (verbatim).** "At a fixed current polarity, ∆𝐁𝑧 reverses deterministically upon ferroelectric switching (Fig. 3f)" (p11)

**Internal evidence.** Fig. 3f: at 1.3 and 1.4 mA, ΔBz = +0.06 and +0.07 mT (VG = −2.8 V) and −0.07 and −0.09 mT (+2.8 V), error ±0.025 mT set by the 0.05 mT field resolution. The signs are opposite at 2.3-3.7 times the error. Loops at 1.4 mA (Fig. 3d,e) show the shifts. Only two currents per state show a nonzero value.

**Alternatives.** Loop-to-loop coercive-field scatter from stochastic domain nucleation is not measured; it may exceed the resolution-based error bar. Oersted fields would not reverse with P unless the current path changed.

**Standard practice.** Repeated gate cycles, repeated loops per point, several devices (P-7, P-17). None is stated, so "deterministically" is not shown.

**Defence pass.** The reversal is visible in the raw loops (Fig. 3d,e) and the two states differ by about 4 standard errors at each of 1.3 and 1.4 mA. The gate-dependent sense of current-induced switching (Fig. 4c,d) repeats it, and the logic sequence repeats it over two gate cycles (Fig. 4e), which answers the objection that determinism is not shown. Repeat statistics of ΔBz itself would still strengthen it; that is a note.

**Strongest reading.** As written, for one device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d-f; Fig. 4c-e
- **Would settle it:** ΔBz over many alternating gate pulses, with repeat-loop statistics, on more than one device.
- **Summary:** Opposite loop shifts in the two gate states, repeated by the gate-dependent switching; one device.

### C-04: Detection threshold

**Claim (verbatim).** "The extracted ∆𝐁𝑧 becomes detectable above a bias current of approximately 1 mA" (p11)

**Internal evidence.** Fig. 3f: at 1.2 mA, ΔBz ≈ 0.02 and 0.00 mT with error ±0.025 mT, both consistent with zero. The first nonzero points are at 1.3 mA.

**Strongest reading.** Detectable from about 1.3 mA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f
- **Would settle it:** Denser current points with repeat statistics.
- **Summary:** Detectable from about 1.3 mA; the 1.2 mA points are zero within error.

### C-05: The out-of-plane component reverses on switching

**Claim (verbatim).** "This component exhibits the crystalline angular dependence predicted by theory and reverses upon ferroelectric switching" (Abstract)

**Internal evidence.** The angular part is judged in B-09 (not sin φE). The reversal is inferred from the loop shift of C-03, on a different stack (Ta/CoFeB detector) from the ST-FMR stack (Py), at a single current angle.

**Alternatives.** The paper's projector (σ·D)D does not change sign when D reverses (p24); an added factor χ is invoked. If the reversal is real, the projector account is incomplete; if D does not reverse (C-01), another cause is needed.

**Defence pass.** The sign change with gate state is shown (C-03, D-03). What remains is the angular law (B-09) and that the gate reverses BiFeO3 by 180° (C-01), so the abstract's sentence holds only in that narrower form.

**Strongest reading.** The current-odd out-of-plane effective field changes sign with the gate state (C-03).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-09
- **Basis:** paper: Figs. 2g, 3; p24
- **Would settle it:** ST-FMR or second-harmonic measurement of ξz on the same gated junction in both states.
- **Summary:** A gate-dependent sign change is shown; the sine law and 180° reversal are not.

### C-06: Switching reverses the chirality and the splitting

**Claim (verbatim).** "In BFO, switching the ferroelectric order reverses the cycloidal chirality and the sign of the associated magnon spin splitting." (p14)

**Internal evidence.** No measurement of the cycloid, its handedness or any magnon branch after switching. The statement follows from D = P×q at fixed q (A-05) and the model (A-04). The only observable is a loop-shift sign (C-03), which does not measure the splitting (B-12).

**Literature.** The magnetoelectric coupling of the cycloid to P is reported to be maintained through electric switching, but switching can move the propagation vector, restricted by epitaxial anisotropy [C-009]. Phase-field theory finds the wave-vector axis kept in 180° switching [C-011]. The fixed-q assumption needs a check on these devices.

**Alternatives.** q changing with P so that D does not simply reverse; partial switching.

**Defence pass.** The paper's model and definitions (Eqs. 1, 9, 14; p4) establish that a 180° reversal of P at fixed q reverses D and the calculated splitting, and p10 words this as what is "expected". That narrower statement stands, so by the headline rule the finding is Major, not Critical. The sentence on p14, written as established for BiFeO3, is not shown by any measurement.

**Strongest reading.** Theory predicts that a 180° reversal of P at fixed q reverses the calculated splitting.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-12, C-01
- **Basis:** paper: Eqs. 1, 9, 14; pp4, 10-14; C-009; C-011
- **Would settle it:** NV imaging of handedness and spectroscopy or nonreciprocal transport in both states.
- **Summary:** Holds as a model prediction for 180° reversal at fixed q; not measured in these devices.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-06
- Registry changes made in this phase: none
