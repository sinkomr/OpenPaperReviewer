# Group E: Interpretation as a shift-current bulk photovoltaic effect

## Two checks from first principles, used by several blocks

**Symmetry.** In the structure the paper adopts (Cc, point group m, mirror plane perpendicular to b), a second-order current along the layer normal z for light polarized in the plane is J_z = σ_zxx E_x² + σ_zyy E_y² (the mixed term σ_zxy is forbidden by the mirror). With the field at angle θ this is a constant plus a cos 2θ term, with extrema along the crystal axes. A sign change with θ is allowed if σ_zxx and σ_zyy have opposite signs; it is not required. In a centrosymmetric structure (C2/c) the bulk term is zero. Any current that is quadratic in the optical field, whatever its origin, has the same 180° period, so the period identifies no mechanism.

**Size.** A shift current displaces each photo-excited carrier by a shift vector R, so the current through a layer of thickness d is I = e × (photons absorbed per second) × R/d, and the responsivity is (e/ħω) × A × R/d, with A the absorbed fraction. With e/ħω = 0.327 A/W at 3.06 eV, R of order 0.1 nm and d = 90 nm, this is 3.6 × 10⁻⁴ A/W × A, or 36 to 360 µA/W for A between 0.1 and 1. The measured 2.5 to 6.6 nA/W is roughly 10⁴ to 10⁵ times smaller (5 × 10³ to 1.5 × 10⁵). A junction collecting every carrier would give up to 0.327 A/W × A, so the measured value is 10⁻⁸ to 10⁻⁷ of that. Either mechanism can supply nA/W many times over, and so small a net signal is what a near-cancellation of two opposed currents would give. The size does not discriminate. These are order-of-magnitude estimates by the reviewer, with R and A assumed.

### E-01: Sign changes and power law are consistent with a shift-current origin

**Claim (verbatim).** "This sign-dependence combined with a characteristic power-law transition from linear to square-root scaling are consistent with a shift-current origin to this bulk photovoltaic effect (BPVE)." (Abstract, p. 1)

**Internal evidence.** The three observations stand for the one device measured (D-02, D-06, D-07). By the symmetry check above, a shift current in a Cc crystal may change sign with polarization, and nothing forbids a sign change with photon energy; the size check shows that the magnitude tests nothing. The sentence also presupposes that the photocurrent is a bulk effect ("this bulk photovoltaic effect"), which needs a non-centrosymmetric bulk (A-03, not established) and the exclusion of the contacts (not attempted beyond one sentence, E-04).

**Literature.** In the paper's Ref. [5] the shift current is "proportional to light intensity" [C-007]. Refs. [38] and [41] report a linear to square-root transition and say it agrees with a shift-current model [C-005, C-006], so "characteristic" has backing in the cited literature (E-07). But the paper's own account of the square root, "quadratic recombination processes", is a property of photocarriers in general, and a junction current limited by recombination bends the same way. The paper's Ref. [37] states that in vertical heterostructures bulk and interface responses "are comparable" and that separating them is "often challenging" [C-004].

**Alternatives.** The device has two unequal Schottky junctions (A-06), and the paper's own schematic (Fig. 1c) draws their photocurrents as opposed. Their difference gives a zero-bias current that (i) changes sign with photon energy when the absorption depth shortens and the top junction takes over, here just above the strong absorption features at 3.35 to 3.40 eV; (ii) changes sign with polarization if the monoclinic crystal absorbs differently along its two in-plane axes: at 405 nm the response averages only ≈ +0.9 nA/W with a modulation of ± 1.6 nA/W (Fig. 3b), so a modest anisotropy would do; and (iii) goes sub-linear at high power through bimolecular recombination or junction saturation. This reading needs no bulk effect. The non-zero response below the gap (≈ +1 nA/W at 1.9 to 2.3 eV, Fig. 3a; about 0.03 pA) shows that a contribution other than interband absorption in the crystal, or an uncorrected offset of that size, is present. Nothing in the paper excludes this alternative: there is no thickness series, no photocurrent map, no second device, no device with matched contacts and no flipped flake (P-25, P-27).

**Standard practice.** For a tier-3 attribution the evidence should exclude the ordinary mechanism (P-11): a measurement whose outcome differs between junction and bulk (P-7, P-25), the structure shown for these crystals (P-26), and a tensor analysis with known crystal axes and the absorption anisotropy removed, as Ref. [37] does (P-27). "Characteristic" suggests the power law separates bulk from junction; it does not (P-28).

**Strongest reading.** The observations do not rule out a shift current, if the crystal is non-centrosymmetric. They are equally what two unequal junctions give. "Consistent with" holds only in that weak sense; the power law does not separate the two.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-03
- **Basis:** paper: Fig. 3; Fig. 1c; Sec. III D; C-004; C-005; C-006; C-007
- **Would settle it:** A thickness series or a scanning photocurrent map showing whether the zero-bias current scales with the bulk or is localized at the contacts.
- **Summary:** The observations are compatible with a shift current but equally with two opposed Schottky junctions, which nothing excludes.

### E-02: Solid evidence for a polarization-sensitive BPVE

**Claim (verbatim).** "offer solid evidence for a polarization sensitive BPVE" (Sec. III D, p. 6)

**Internal evidence.** This is the unhedged form of E-01, and the introduction is stronger still: "a zero-bias photocurrent enabled by the bulk photovoltaic effect". The evidence is the same three dependences in one device (D-02, D-06, D-07). None of them separates a bulk current from a junction current (E-01), the paper's single argument against the contacts does not hold (E-04), and the structural premise is not established (A-03). A polarization-sensitive zero-bias photocurrent is shown; that it is a bulk photovoltaic effect is not.

**Literature.** Ref. [37] of the paper shows what solid evidence looks like in the same geometry: the photocurrent is normalized by the measured anisotropic absorption, after which the response at one wavelength becomes "almost constant" with angle and is assigned to the interface [C-004]. No such step is taken here.

**Alternatives.** As in E-01: opposed junction photocurrents with absorption that depends on photon energy and polarization.

**Standard practice.** One device, one spot, one laser wavelength (P-19). Independent lines of evidence (P-12) and a control in which the effect should vanish (P-6), for example a centrosymmetric layered crystal between the same contacts, are absent.

**Strongest reading.** A polarization-sensitive zero-bias photocurrent in one device, of undetermined origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-03, E-04
- **Basis:** paper: Fig. 3; Fig. 1c; Sec. III D; C-004
- **Would settle it:** The same measurements on devices of several thicknesses and with exchanged or matched contacts, with a photocurrent map.
- **Summary:** The data show a polarization-sensitive zero-bias photocurrent in one device, not that its origin is bulk.

### E-03: The spectral sign change reflects a reversal of ∆χcv

**Claim (verbatim).** "The sign change in PR is consistent with a reversal in the sign of ∆χcv as different ... probe different regions of the Brillouin zone." (Sec. III D, pp. 5-6)

**Internal evidence.** No calculation of the shift current of CuScP2S6 is offered, so there is nothing to compare the 3.41 eV crossover with. The statement singles out one of the two terms of the shift vector, which has no separate physical meaning (E-08).

**Literature.** The paper cites [34]-[36] for sign changes with wavelength elsewhere. The abstract of [36] says a first-principles shift-current calculation reproduces the measured "photocurrent direction and magnitude as a function of light frequency" in BaTiO3 [C-009], which supports the general point that the direction can depend on frequency. In [34] the sign change found is with a model parameter, not with photon energy [C-013]. Ref. [35] was not read.

**Alternatives.** The junction mechanism of E-01, in which the crossover follows the absorption depth.

**Standard practice.** A calculated spectrum for the material, or a measurement that removes the contacts (P-7).

**Strongest reading.** A shift current can change sign with photon energy in general. That this one does, for the reason given, is not testable from what is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Sec. III D; C-009; C-013
- **Would settle it:** A first-principles shift-current spectrum for the structure, compared with Fig. 3a.
- **Summary:** No calculation supports the proposed reversal; the statement is too general to test.

### E-04: The comparable magnitudes are hard to explain by the Schottky contacts

**Claim (verbatim).** "making the observed sign change difficult to explain when solely accounting for possible photocurrent contributions originating from the Schottky contact regions" (Sec. III D, p. 6)

**Internal evidence.** This is the only place where the paper argues against the contacts. The premise is that the positive and negative peaks are of comparable size (6.6 and −5.7 nA/W, D-03). No reason is given why that is hard for junctions to produce. Two junctions of opposite polarity and similar strength are expected to give contributions of similar size and opposite sign, with the net sign set by where the light is absorbed; the paper's own schematic shows the two junction currents opposed (Fig. 1c), and its I-V shows two junctions of unequal but comparable strength (A-06). The argument therefore runs the wrong way: comparable magnitudes are what the junction picture predicts.

**Literature.** Ref. [37] of the paper describes bulk and interface responses in vertical heterostructures as "comparable" and reports a crossover between them as the photon energy changes [C-004].

**Alternatives.** Not applicable: this claim is itself the dismissal of the alternative.

**Standard practice.** An alternative should be excluded by a measurement, not by an argument (P-7, P-25).

**Strongest reading.** The two peaks are of similar size. That does not weigh against a junction origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III D; Fig. 1c; Fig. 3a; C-004
- **Would settle it:** A photocurrent map or thickness series; or the spectrum of a device with nominally identical top and bottom contacts.
- **Summary:** Similar magnitudes of opposite sign are what two opposed junctions give; the argument does not exclude them.

### E-05: The polarization sign change reflects a tunable shift-vector component

**Claim (verbatim).** "A sign change is observed, consistent with the polarization" (Sec. III D, p. 6; the sentence continues "tunable ∇k φvc^a component of the shift vector")

**Internal evidence.** By the symmetry check above, a shift current in a Cc crystal can change sign between the two in-plane axes. The paper does not make this analysis: no response tensor is written, the crystal axes are not related to θ = 0°, and the extrema are not shown to lie along them. The next sentence, that the larger response "indicates an enhanced R oriented out of plane", restates the data in the model's terms. The term singled out has no separate meaning (E-08).

**Literature.** For "similar polarization dependent BPVE responses" the paper cites [37]-[39]. Ref. [37] finds that part of the polarization dependence in its vertical device is anisotropic absorption acting through the interface, and removes it before assigning the rest to the bulk [C-004].

**Alternatives.** Anisotropic absorption shifting the balance between two opposed junction currents where they nearly cancel (E-01); polarization-dependent throughput of the optics after the wave plate, if power was not measured at each angle; a displaced spot in the two-setting measurement (D-06). None is tested (Q-16).

**Standard practice.** Known crystal axes, the allowed tensor, polarized absorption of the flake and a photocurrent map (P-27).

**Strongest reading.** The sign change with polarization is symmetry-allowed for a shift current in a non-centrosymmetric crystal. It is not shown to be one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-03, E-02
- **Basis:** paper: Fig. 3b; Sec. III D; C-004
- **Would settle it:** Polarized absorption of the flake and the angular dependence referred to the crystal axes, on a device where the contact contribution has been separated.
- **Summary:** Allowed by symmetry but not analysed; anisotropic absorption acting on the junctions gives the same angular form.

### E-06: The 180° period mirrors the two-fold symmetry of reported SHG

**Check.** The SHG polarization pattern is in [3] and [4]. The abstract of [3] mentions "polarization dependent transmission second harmonic generation" but gives no pattern [C-001], and [4] could not be reached [C-010], so the comparison cannot be made. Independently of that, a 180° period is shared by every response quadratic in the field (symmetry check above), so the resemblance would carry little weight even if confirmed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001; C-010
- **Would settle it:** The SHG polar plot from Ref. [4], with the crystal axes marked on both it and Fig. 3b.
- **Summary:** The cited SHG pattern could not be read; a 180° period is in any case common to all second-order responses.

### E-07: The same power-law transition occurs in other BPVE materials

**Check.** Two of the five cited works were read in full and say so: Ref. [38], "Power-dependent photocurrents show a transition from linear to square-root dependence" [C-005], and Ref. [41], "a transition from linear to square-root dependence when power increases" [C-006]. The main text of [42] contains no such statement (its supplement was not read) [C-012]; the abstract of [40] says the shift-current origin "was confirmed by an analysis of the excitation power dependence" without giving its form [C-011], and the abstract of [43] does not mention a power law [C-016]. The statement holds on the strength of two sources.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005; C-006
- **Summary:** Two of the cited works, read in full, report the linear to square-root transition in devices read as shift-current devices.

### E-08: Separate roles for the two terms of the shift vector

**Claim (verbatim).** "A second term controls the magnitude of the electron displacement, the change in Berry connection between the final conduction band (c) and initial valence band (v) states" (Sec. I, p. 1)

**Internal evidence.** The introduction writes the shift vector as R = ∇k φvc^a + ∆χcv, citing [5], and gives the terms separate jobs: the phase derivative sets the "direction" and is "polarization axis (a) dependent"; the Berry-connection difference "controls the magnitude" and is "energy dependent". The two sign changes are then read one term at a time (E-03, E-05).

**Literature.** Ref. [5] was read in full. Of the same two terms it says: "Although each of the individual terms in equation (8) depends on the arbitrary gauge of the wavefunctions, their sum is gauge-independent and is a well-defined physical quantity" [C-007]. A quantity that changes with an arbitrary choice of phase cannot separately control a direction or a magnitude; only the sum is physical, and both terms depend on k and on the polarization component. The source does not support the division of roles.

**Alternatives.** Not applicable.

**Standard practice.** Interpret measured dependences through the gauge-invariant shift vector, or the response tensor, as a whole.

**Strongest reading.** The expression for R is as in the cited source. The separate roles given to its two terms are not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I; C-007
- **Would settle it:** Rewording the interpretation in terms of the full shift vector or the response tensor.
- **Summary:** The cited source says the two terms are individually gauge-dependent, so they cannot carry separate physical roles.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 5 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-01), E-02 (A-04, F-03)
- Registry changes made in this phase: none
