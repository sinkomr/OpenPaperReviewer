# Group B: Sample A (Al interlayer)

Re-read: Sec. III pp.3–4, Fig. 1 (p.2, viewed as an image), Table I, Sec. IV p.6, Sec. V p.8.

### B-01: Sample A indistinguishable from its SIsS reference

**Claim (verbatim).** "The electrodynamic properties of the SIsFS junction are indistinguishable from those of the corresponding reference SIsS junction fabricated on the same wafer" (Sec. III, p.3)

**Internal evidence.** In Table I the two rows (SIsS Al, SIsFS Al) are identical in all five quantities: A = 13 µm², jc = 0.3 A/cm², IcRN = 0.07 mV, RNA = 23 kΩ µm², 2Δ/e = 0.4 mV. The quantities are consistent with each other: 0.3 A/cm² × 23 kΩ µm² = 3×10⁻⁹ A/µm² × 2.3×10⁴ Ω µm² ≈ 0.069 mV. In Fig. 1(c) the 2Δ/e(T) points of the two devices overlap, and so do their BCS fits (Tc ≈ 1.3 K). In Fig. 1(d) the Ir/Ic(T) curves overlap within scatter. In Fig. 1(b) the two IcRN(T) curves agree to about 10–15 %. The SIsFS points lie slightly above the SIsS points between 0.3 and 0.7 K (about 0.075 against 0.065 mV), and the SIsS points at the lowest T scatter between 0.065 and 0.07 mV. No error bars are given for IcRN (P-17, P-18), so a difference of this size cannot be called significant. One device of each kind is shown (P-15, P-27).

**Literature.** [39] and [56] are cited for earlier Al-based SIsFS junctions from the same fabrication line. They were not opened, so they are not used here.

**Alternatives.** If Py had a strong effect, it would show up as lower jc and IcRN, and the data show neither. A Py layer that is not continuous or not magnetic would also give "indistinguishable" transport, but that bears on B-05, not on this observation.

**Standard practice.** A same-wafer control with identical barrier properties was used (Table I), and it is the right control. Repeating the comparison on several device pairs would show the spread, which a claim of "indistinguishable" needs as its scale (P-27). That would be good to have; this claim does not require it.

**Strongest reading.** For this device pair, at zero applied field and from 0.2 to 1.3 K, IcRN, 2Δ/e and Ir/Ic of the SIsFS junction agree with the SIsS reference to within the visible scatter, about 10–15 %.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-02: Py does not measurably modify transport (Sample A)

**Claim (verbatim).** "These results demonstrate that the insertion of the ferromagnetic layer with this choice of materials and thickness does not measurably modify the transport properties." (Sec. III, pp.3–4)

**Internal evidence.** The claim follows from B-01. It is limited to "this choice of materials and thickness" and to the quantities measured. "Measurably" here means within the scatter of single-device data, about 10–15 % on IcRN (Fig. 1(b)).

**Literature.** Not needed.

**Alternatives.** The magnetic state of Py was not reported or controlled (no Ic(H), no magnetization history; P-29, P-31), so the claim covers transport in the as-measured magnetic state only. Within that scope no alternative explanation changes the observation.

**Standard practice.** A Fraunhofer Ic(H) pattern would show that the supercurrent is uniform and would test for flux from Py (P-31). That is optional for this claim.

**Strongest reading.** As written, within single-device scatter, at zero field.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: thin-Al gap enhancement

**Check.** [59] (C-004, full text) gives "∆(d) = ∆bulk + ad−1, where ∆bulk ≃ 180 µeV" for d ≳ 3 nm, with a = 600 µeV·nm for its example curve. [57] (C-005, full text) records that Tc rises as thickness falls in Al films ("an increase in Tc with decreasing thickness in aluminium films"). [58] (C-006, abstract) reports enhanced Tc in thin Al films. With a = 600 µeV·nm, a 30-nm interlayer has Δ ≈ 200 µeV and 200-nm and 350-nm electrodes have Δ ≈ 183 and 182 µeV. "Slightly larger" is therefore correct. The measured 2Δ/e = 0.4 mV (Δ ≈ 200 µeV per side) is consistent with this scale. The interlayer gap itself is not measured.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: native AlOx at the Al/Py interface

**Claim (verbatim).** "a native or processing-induced AlOx layer at the Al/Py interface [60, 61] may transmit exchange correlations only weakly." (Sec. III, p.4)

**Internal evidence.** No measurement of the Al/Py interface is shown: no TEM, no interface resistance, no control in which the interface is formed without exposure. The process does have a step at which an oxide could form. The interlayer surface is exposed and then "cleaned by soft Ar ion milling" before Py is deposited (Sec. II). Whether milling removes the native oxide is not stated. The model gives Sample A no γB (Table S1 covers only the Nb devices), so the "reduced effective interface transparency" is not quantified either.

**Literature.** The references cited are [60] (EuS spin-filter tunnel barriers, 1990) and [61] (composite spin-filter barriers, 2014). Their bibliographic records (C-007, C-008) were checked, but their content was not opened. By their titles they concern EuS-based spin filters, not native AlOx between Al and permalloy, so they are at best indirect support. Unverified.

**Alternatives.** The same absence of a Py signature would arise from a magnetically dead or discontinuous 3-nm Py layer, or from any other high-resistance interface. Nothing in the paper distinguishes these possibilities.

**Standard practice.** An interface mechanism that carries a conclusion is normally backed by an interface measurement (P-20).

**Strongest reading.** A plausible hypothesis, stated with "may", that has not been tested in the paper.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Sec. III p.4; Table S1
- **Would settle it:** cross-sectional TEM/EELS of the Al/Py interface, or a Sample-A-type device with Py deposited without breaking vacuum

### B-05: explanation of the Sample A result

**Claim (verbatim).** "The Al-based device (Sample A) shows no measurable trace of the ferromagnetic barrier at any temperature, consistent with the combined effect of the thickness-enhanced superconducting gap of the thin Al interlayer and weak effective coupling across the processed Al/Py interface." (Sec. V, p.8)

**Internal evidence.** The first half restates B-01/B-02 and holds for the 0.2–1.3 K range measured. The second half is an explanation. The gap-enhancement part (B-03) makes the interlayer gap only about 10 % larger than the electrode gap (≈ 200 against 182 µeV). In the paper's own framework (A-04, [46]), what keeps the s layer superconducting is ds relative to dsc = (π/2)ξs and the pair breaking at the s/F interface, not a 10 % gap difference. Dirty Al films typically have coherence lengths well above 30 nm (a recollection of the field, not verified in this run), so with a transparent Py interface a 30-nm Al layer would be expected to be strongly suppressed. The authors' text points the same way when it says a reduced transparency "has to be taken into account". The explanation therefore rests mainly on the weak-coupling interface (B-04), which is untested. No calculation is shown for Sample A.

**Literature.** C-004 and C-005 support the gap-enhancement premise. C-007 and C-008 are unverified and indirect.

**Alternatives.** A magnetically dead or discontinuous Py layer, or a thick interfacial oxide, would give the same result. The magnetic state of Py in Sample A is not shown (P-29, P-31).

**Standard practice.** Testing a mechanism would mean varying the interlayer thickness or the interface preparation, or measuring the interface (P-20).

**Strongest reading.** Sample A shows no measurable Py signature from 0.2 to 1.3 K. The result is consistent with weak coupling across the Al/Py interface. The thickness-enhanced gap contributes little, and neither mechanism is tested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; Sec. III p.4; Sec. V; C-004; C-001
- **Would settle it:** Al SIsFS devices with varied interlayer thickness or interface preparation (in situ against ex situ Py), together with an Ic(H) check that the Py is magnetic

### B-06: Ambegaokar–Baratoff dependence in Sample A

**Claim (verbatim).** "Eq. (8) reduces to the Ambegaokar–Baratoff dependence observed experimentally, with no measurable signature of the ferromagnetic layer [Fig. 1(b)]." (Sec. IV, p.6)

**Internal evidence.** Fig. 1(b) shows an "SIsFS AB fit" whose shape follows the data from 0.2 to 1.3 K. The magnitude does not fit the AB form. With 2Δ/e = 0.4 mV (Table I) the AB value at T → 0 is IcRN = πΔ/2e ≈ π × 0.2/2 ≈ 0.31 mV, while the measured value is 0.07 mV, about 22 % of AB. The same ratio holds for the SIsS reference, so the shortfall is not caused by Py. The paper does not mention this ratio or say what was fitted (amplitude free?). For comparison, the Nb reference reaches 1.6 mV against πΔ/2e ≈ 2.0 mV (2Δ/e = 2.6 mV), about 78 %.

**Literature.** The AB relation [50] (record only, C-009).

**Alternatives.** IcRN well below AB in small Al junctions commonly comes from premature switching caused by noise or thermal activation, which matters when the Ic are tens of nA (Fig. 1(a)), or from non-uniform barriers. The paper does not discuss either.

**Standard practice.** An IcRN reported against AB normally gives the ratio to πΔ/2e (P-32).

**Strongest reading.** The temperature dependence of IcRN in Sample A has the AB shape. Its magnitude is about a fifth of the AB value, in both the SIsFS device and the reference.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Fig. 1(b)
- **Would settle it:** a statement of the fit's free parameters and of the measured IcRN/(πΔ/2e), with switching-current distributions

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02 (F-01, F-06, F-08)
- Registry changes made in this phase: none
