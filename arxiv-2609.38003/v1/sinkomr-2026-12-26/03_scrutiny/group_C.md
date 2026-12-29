# Group C: Antiferromagnetic readout and correspondence

### C-01: Nonlinear response distinguishes reversed Néel states

**Check.** Godinho et al. [C-004] report electrical detection of 180° Néel reversal in CuMnAs by a second-order response. There the reversal was written by current, and the signal depends on the angle between current and Néel vector (used in C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** The cited work reports what is attributed to it.

### C-02: Field response of the reference bar

**Check.** Fig. 4a shows a hysteresis loop with about ±0.7 Ω at zero field; Fig. 4b stays within 0.4 Ω with no loop. The [010] sweep covers ±2 T against ±5 T for [100].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The contrast is visible in Fig. 4a,b.

### C-03: XMLD-PEEM support for the easy axis

**Claim (verbatim).** "independently supported by X-ray magnetic linear dichroism photoemission electron microscopy (XMLD-PEEM) measurements (Extended Data Fig. 5), which reveal a uniaxial easy axis along [100]" (p. 5)

**Internal evidence.** Two zero-field images, at about 100 K, of an unspecified film: uniform for one polarization, mottled for 45°. Consistent with an axis along a cube edge; the images alone, without a reference level, do not show which of [100] or [010], and say nothing about the field response.

**Literature.** Wang et al. [C-003] report a uniaxial axis along the substrate [110], that is CuMnAs [100], for films of 20 nm or less on GaP(001).

**Alternatives.** Not applicable.

**Standard practice.** Quantify the asymmetry and give the sample and field history.

**Strongest reading.** With the literature, a [100] easy axis is well founded; the images support zero-field texture only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Ext. Data Fig. 5; C-003
- **Would settle it:** Quantified angle dependence on the device wafer.
- **Summary:** The easy axis is credible from prior work; the images alone support less.

### C-04: Remanent R_even hysteresis

**Check.** Fig. 4c: after large preparation fields R_even is about +0.8 Ω (negative) and −0.7 Ω (positive). The sign change from the reset value happens between about 1 and 2 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 4c at large preparation fields.

### C-05: Branches are opposite Néel-domain imbalances

**Claim (verbatim).** "these two branches indicate opposite imbalances between oppositely oriented Néel-domain populations retained after the field is removed." (pp. 5–6)

**Internal evidence.** Rests only on the sign of R_even. The orientation of the reference bar is not stated.

**Literature.** A field along the easy axis of a CuMnAs film of this thickness drives a spin-flop near 2 T, rotating the Néel vector to the perpendicular axis; the dichroism is symmetric in the field [C-003]. Deterministic 180° reversal was written with current [C-004]. In a fully compensated antiferromagnet the energy contains no term linear in H, so +H and −H are equivalent for +L and −L; choosing between them needs an uncompensated moment or another symmetry breaking, which the paper argues against (D-02) and does not identify. The second-order signal in [C-004] also depends on geometry: there the longitudinal signal was used for a Néel vector at 45° to the current and the transverse one for a vector along the current axis. In that deflection-plus-AMR model the longitudinal signal vanishes for a Néel vector parallel or perpendicular to the current. Fig. 4 is longitudinal, and the bar orientation is not stated. Symmetry can allow a longitudinal signal from other mechanisms when the current is perpendicular to the Néel vector, so this calls for the geometry to be stated; it does not exclude a Néel origin.

**Alternatives.** Uncompensated or interfacial moments, magnetic impurity phases, thermoelectric even-in-current voltages that depend on magnetic history (4 mA through a 10 µm bar). None is tested.

**Standard practice.** Image the domains, or reverse the state by current and compare the signal (P-7, P-13, P-14).

**Strongest reading.** The reference film has a field-polarity-dependent remanent even-order resistance. Its link to 180° domain populations is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, Methods p. 8; C-003; C-004
- **Would settle it:** XMLD/XMCD or current-written reference states showing that ±H preparation selects ±L, with the bar orientation stated.
- **Summary:** No shown mechanism or independent measurement makes ±H select ±L in a compensated antiferromagnet.

### C-06: R_even mirrors the diode reversal

**Claim (verbatim).** "Their polarity dependence closely mirrors the reversal of the remanent diode efficiency in Fig. 3d, providing an independent magnetic signature of the field-written states underlying the superconducting diode response." (p. 6)

**Internal evidence.** The field scales differ. In Fig. 3d η has taken the polarity of the preparation field by 0.1 T. In Fig. 4c at ±0.1 T R_even is still at its reset value (+0.9 Ω on the positive branch, −0.9 Ω on the negative), crosses zero only near ±1.3–1.45 T and saturates above about 2–4 T. At ±1 T, the largest field in Fig. 3b,d, R_even still has the reset sign (+0.4 and −0.3 Ω). The diode reverses at fields at least ten times smaller than the field at which the magnetic readout changes.

**Literature.** In other CuMnAs films on GaP(001) with field along the same axis, reorientation sets in between about 1 and 2 T: 1.5 T onset by dichroism in a 20 nm film at 200 K, and a step between 1 and 2 T in the magnetoresistance of a 10 nm film at 4 K, with partial rotation already at 1 T [C-003]. The same study finds that the spin-flop field of the 20 nm film falls on cooling. The values are consistent with Fig. 4c and well above the diode's reversal field, but are not a measurement of this 12.4 nm film under its AlAs/Al layers.

**Alternatives.** Different reset fields in the two experiments (the diode reset field is unstated; a 1 T reset would be below the switching range of Fig. 4c and could not set a saturated state); 5 K versus 20 mK and a different wafer. A spin-flop field does not fall tenfold between 5 K and 20 mK in a magnet ordering at 480 K (judgement).

**Standard practice.** Plot both on one field axis with the same protocol (P-9, P-13).

**Authors' best reply.** "Polarity dependence" means only that each quantity takes opposite values for opposite preparation polarities, and the diode film may switch at a lower field than the reference film. The first is true at large fields, but no diode data exist above 1 T, where the reference has not yet reversed. The second is possible and not measured; it would mean the reference does not report the state of the diode device.

**Strongest reading.** Both quantities depend on the sign of a sufficiently large preparation field along [100]; they change at very different fields. This narrower statement does not supply the "independent magnetic signature of the field-written states" that the claim asserts, so the headline correspondence is not left standing.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3d against Fig. 4c; C-003
- **Would settle it:** R_even and η on the same device, protocol and field points.
- **Summary:** η reverses by 0.1 T; the magnetic readout does not change sign until above 1 T.

### C-07: Direct correspondence established

**Claim (verbatim).** "Taken together, the shared crystallographic anisotropy and matching remanent field-history dependence establish a direct correspondence between the antiferromagnetic state of CuMnAs and the field-free diode response." (p. 6)

**Internal evidence.** The field-history dependence does not match (C-06). The shared anisotropy is qualitative (B-06, B-08), and the [100] bar departs (B-07).

**Literature.** As C-06.

**Alternatives.** Both measurements were made with in-plane fields on different samples; a shared dependence on field axis can have different causes.

**Standard practice.** Simultaneous or same-device readout (P-7).

**Strongest reading.** Both samples respond more strongly to fields along [100].

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: Figs. 3, 4; Ext. Data Fig. 4
- **Would settle it:** As C-06.
- **Summary:** The matching field history it rests on is not there.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06
- Registry changes made in this phase: none
