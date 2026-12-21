# Group E: Shift-current interpretation

Passages re-read: Sec. I (p. 1), Sec. III.D (pp. 5–6), Sec. IV (p. 7), Fig. 3 (p. 6); Ref. [5] Sec. on the shift vector (C-003).

### E-01: Sign dependence plus power-law transition are consistent with a shift-current BPVE

**Claim (verbatim).** "This sign-dependence combined with a characteristic power-law transition from linear to square-root scaling are consistent with a shift-current origin to this bulk photovoltaic effect (BPVE)." (Abstract)

**Internal evidence.** Three observations stand. The zero-bias photocurrent exists (D-03), it changes sign with photon energy (D-04), and it changes sign with in-plane polarization (D-05). It is also sublinear in power (D-12). Each is consistent with a shift current. None is specific to it:
- the 180° polarization period is generic to field-quadratic responses (D-09);
- the photon-energy sign change coincides with the IB1 absorption onset, which is also where opposing Schottky junctions would change balance (D-06);
- the polarization dependence and the polarization-dependent crossover can come from linear dichroism acting on the same junction balance (D-11, D-15);
- sublinear power laws are the ordinary behaviour of recombination-limited drift photocurrent, while Ref. [5] gives the shift current itself as proportional to intensity [C-003] (D-13).

The crystal symmetry that would allow a bulk out-of-plane shift current is not established in this paper (A-04). The paper names the contacts "sub-optimal back-to-back Schottky contacts" (p. 7) but does not test their contribution.

Order of magnitude (calculation): the PR is 2.5–6.6 nA/W at zero bias. That is three orders below the µA/W 1PA response of the lateral device at 3 V. On its own it neither supports nor excludes a bulk origin, but it is small enough for modest junction asymmetries to matter.

**Literature.** The cited works that make the same argument [C-005, C-006] add spatial photocurrent mapping and structures of opposite symmetry to exclude Schottky and photothermoelectric currents. That control is absent here. Zhou et al. note that a polarization-dependent term "is complicated since it is influenced by both anisotropic properties of ReS2 domains and IPVE" [C-006], which is the dichroism caveat that applies here.

**Alternatives.** Back-to-back Schottky junctions of unequal strength, with absorption-depth and dichroism-dependent balance; photothermoelectric currents at graphite contacts. Nothing in the paper measures against them.

**Standard practice.** P-6, P-8, P-26, P-27: scanning photocurrent maps, an inverted-stack device, a thickness series, polarization-resolved absorption, and comparison with a calculated σ(ω). None is reported.

**Strongest reading.** The device shows a zero-bias photocurrent whose sign depends on photon energy and on polarization and which is sublinear in power. These facts are compatible with a shift current. The sentence is hedged ("consistent with"), but it presupposes a bulk effect ("this bulk photovoltaic effect") and calls the power law "characteristic", while Ref. [5] gives a shift current proportional to intensity [C-003]; the title drops the hedge (E-03). They are equally compatible with junction photocurrents modulated by absorption depth and dichroism, and the paper does not distinguish the two.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-04, D-05, D-12, A-04
- **Basis:** paper: Fig. 3, p. 6; Fig. 1c centre, p. 3; Sec. IV, p. 7; C-003; C-005; C-006
- **Would settle it:** scanning photocurrent maps and an inverted graphite/CuScP2S6/graphite stack, which reverses a bulk out-of-plane shift current but not the junction ordering.
- **Summary:** The observations fit a shift current but no measurement separates it from opposing Schottky junctions plus dichroism.

### E-02: Solid evidence for a polarization-sensitive BPVE

**Claim (verbatim).** "Together, the spectral, polarization, and power dependence measurements of photocurrent in our vertical CuScP2S6 device offer solid evidence for a polarization sensitive BPVE" (Sec. III.D, p. 6)

**Internal evidence.** As E-01. "Solid evidence" for a bulk effect needs the bulk origin separated from interface effects, and that is not done (D-06). The sentence continues "though further theoretical studies are required to clarify the precise origin of this observed phenomenon". So the paper concedes the mechanism is open, but not that the effect might be extrinsic.

**Literature.** C-005, C-006 (the controls the comparison works used).

**Alternatives.** As E-01.

**Standard practice.** P-12, P-20, P-26: one device, no spatial control.

**Strongest reading.** Solid evidence for a polarization-sensitive zero-bias photocurrent in one device. "Bulk" is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Sec. III.D, p. 6; Fig. 3, p. 6; C-005
- **Would settle it:** as E-01.
- **Summary:** The polarization-sensitive photocurrent is solid; its bulk (BPVE) origin is not separated from contact effects.

### E-03: Title: polarization-tunable shift current

**Claim (verbatim).** "Polarization-Tunable Shift Current in the Layered Semiconductor CuScP2S6" (Title)

**Internal evidence.** The polarization tunability of the zero-bias current is shown (D-05). That the current is a shift current is not established (E-01).

**Literature.** As E-01.

**Alternatives.** As E-01.

**Standard practice.** P-14: the title states as fact what the abstract calls "consistent with".

**Strongest reading.** Polarization-tunable zero-bias photocurrent in a graphite/CuScP2S6/graphite device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** E-01, D-05
- **Basis:** paper: Fig. 3b, 3d, p. 6; C-005
- **Would settle it:** as E-01.
- **Summary:** Polarization-tunable zero-bias photocurrent is shown; that it is a shift current is not.

### E-04: Phase-derivative term sets direction, Berry-connection term sets magnitude

**Claim (verbatim).** "A second term controls the magnitude of the electron displacement, the change in Berry connection between the final conduction band (c) and initial valence band (v) states" (Sec. I, p. 1)

**Check.** Ref. [5] gives R as the sum of the two terms and states: "Although each of the individual terms in equation (8) depends on the arbitrary gauge of the wavefunctions, their sum is gauge-independent and is a well-defined physical quantity" [C-003]. The text's division of labour, with the phase derivative giving the direction and Δχ the magnitude, has no basis in that source. Each term, and so its "direction" or "magnitude", can be changed by a gauge transformation. Both terms are components along the same Cartesian index. The quotation attributed to [11] ("describes the change in position that occurs as an electron absorbs a photon") could not be checked: [11] was reached only at the record level [C-011]. The error is in the framing; restating it with the gauge-invariant R leaves the conclusions as they are.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. I, p. 1; C-003
- **Would settle it:** restating the framework with the gauge-invariant shift vector, as in Ref. [5].
- **Summary:** Ref. [5] states that each term of the shift vector is gauge dependent, so neither alone sets direction or magnitude.

### E-05: Conclusions: sign change and polarization dependence consistent with changes in the shift vector

**Claim (verbatim).** "BPVE driven photocurrent measurements show a wavelength dependent sign change and strong optical polarization orientation dependence consistent with changes in the shift vector." (Sec. IV, p. 7)

**Internal evidence.** The sign change and polarization dependence are shown (D-04, D-05). "BPVE driven" and "consistent with changes in the shift vector" carry the same unexcluded alternatives as E-01. The conclusions also note the "sub-optimal back-to-back Schottky contacts" without drawing the consequence for the mechanism.

**Literature.** As E-01.

**Alternatives.** As E-01.

**Standard practice.** P-14.

**Strongest reading.** The zero-bias photocurrent shows a wavelength-dependent sign change and a strong polarization dependence. Its BPVE origin is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** E-01
- **Basis:** paper: Fig. 3a, 3b, p. 6; Sec. IV, p. 7
- **Would settle it:** as E-01.
- **Summary:** The observations hold; calling them BPVE-driven and shift-vector changes outruns the controls.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-04, F-05)
- Registry changes made in this phase: none
