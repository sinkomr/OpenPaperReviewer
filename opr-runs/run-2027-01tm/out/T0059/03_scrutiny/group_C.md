## Group C: bidirectional spin pumping

### C-01: IREE signal independent of injection direction

**Claim (verbatim).** "For Rashba-type interfacial conversion, described by Eq. (1.2), the generated charge current is independent of the spin-current injection direction" (p. 6)

**Internal evidence.** Eq. 1.2 uses a fixed laboratory ẑ and a fixed α_R.

**Literature.** For one given Rashba interface approached from either side, the statement is the basis of the direction-reversal test: [C-002] used it (and found opposite signs in Ag/Bi, i.e. no IREE there); [C-003] reports IREE at Ag/Bi interfaces with ferromagnetic metals; [C-004] and [C-013] state the same rule. The Rashba Hamiltonian is (α_R/ħ)(ẑ × p)·σ with ẑ the direction of inversion-symmetry breaking [C-005], so α_R carries the sign of that direction.

**Alternatives.** Not applicable.

**Standard practice.** The test requires the same interface, or interfaces with a known sign of α_R (P-7).

**Strongest reading.** True for a single interface of fixed orientation. It does not carry over to two interfaces of opposite orientation, such as MoTe2/Py and Co/MoTe2: mirroring the stack reverses α_R along with the injection direction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 1.2, Fig. 4d; C-005; C-002
- **Would settle it:** An argument or measurement fixing the sign of α_R at each of the two MoTe2 interfaces.
- **Summary:** The rule holds for one interface; the trilayer has two, with opposite surface normals.

### C-02: Co/Pt/Py peaks of opposite sign

**Check.** Fig. 4b,c show a positive Co resonance and a negative Py resonance, the expected bulk ISHE pattern. One field polarity is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The control behaves as expected for Pt.

### C-03: Co/MoTe2/Py peaks of the same sign

**Claim (verbatim).** "in the Co/MoTe2/Py trilayer both resonances have the same polarity, despite the opposite spin-current injection directions." (p. 6)

**Internal evidence.** Fig. 4e shows two negative features; the Co one (near 0.7 kOe) is small and sits on the Py tail. After subtracting the Co(7) self-conversion (≈ −4.5 nA, inset of Fig. 4b) about −7 nA remains (Fig. 4f). Fig. 4c,f show smooth curves, not subtracted data. Only one field direction is shown, unlike Figs. 2 and 8, and one device.

**Literature.** No outside source bears on this device.

**Alternatives.** The remainder is comparable to the correction itself; Co grown on SiO2 under MoTe2 need not have the self-conversion of the bare reference film (its surface and interface differ); a field-even thermoelectric or rectification background would keep its sign.

**Standard practice.** Both field polarities, the subtraction shown on data, and an uncertainty on the Co remainder (P-10).

**Strongest reading.** The total signal is negative at both resonances; the MoTe2-attributed Co-side current is a small, uncertain negative value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e,f
- **Would settle it:** φ = 0° and 180° spectra, subtracted data with uncertainty, and a Co/MgO/Py-type control.
- **Summary:** The Co-side remainder is about the size of the correction and is shown only as a curve at one field polarity.

### C-04: direct evidence for interfacial Rashba states

**Claim (verbatim).** "This behavior is precisely that predicted by Eq. (1.2) for the ISREE, providing direct evidence that spin-to-charge conversion in MoTe2 is dominated by interfacial Rashba states rather than by bulk states." (p. 6)

**Internal evidence.** In the trilayer the Py resonance probes the MoTe2/Py side and the Co resonance the Co/MoTe2 side; Fig. 4f even labels the two peaks by interface. For interface conversion these are two different interfaces facing opposite ways. To the extent they are alike, their α_R values have opposite sign, and with spin accumulations of the same polarization the two currents should then be **opposite**, as for bulk ISHE. Same sign is possible only if the two interfaces happen to have α_R of the same sign along ẑ, which the paper neither argues nor measures. A single Rashba state shared by both injections through 3 nm of MoTe2 would contradict the paper's placement of the conversion at MoTe2/Py.

**Literature.** The two-sided test in [C-002] uses one shared interface. [C-003] reports that the IREE at Ag/Bi depends strongly on the adjacent ferromagnet. [C-004] applies the same sign rule to a Co/Sb/Py stack; that is an application of the premise, not an independent demonstration for two interfaces.

**Alternatives.** Residual self-conversion in Co or Py (C-03); thermal or rectification voltages; interfaces of unrelated α_R sign.

**Standard practice.** An interface-order reversal or a known-sign reference (P-7, P-8).

**Strongest reading.** The authors' best reply is that bulk conversion would require opposite signs, so a same-sign pair excludes it, and that Co and Py differ, so α_R at the two interfaces need not be opposite. The first holds only if the ≈ −7 nA Co-side remainder is real (C-03). The second allows a Rashba reading but predicts no sign, so the observation is not direct evidence for it. What remains is that the Co/MoTe2/Py stack does not show the sign pattern of the Pt control.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-01, C-03
- **Basis:** paper: Fig. 4; C-005; C-002
- **Would settle it:** Spin injection into one and the same MoTe2 interface from both sides, or stacks with the MoTe2/Py order reversed.
- **Summary:** Same polarity from two oppositely oriented interfaces is not what a common Rashba origin predicts.

### C-05: weaker Co-side signal from mixing conductance and roughness

**Check.** No mixing conductance, linewidth or roughness of the Co films is reported. The wording is tentative.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.1, p. 6
- **Would settle it:** Damping of the Co resonance and AFM of the Co film.
- **Summary:** Neither proposed cause was measured.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
