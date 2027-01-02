# Group E: Mechanism and significance

### E-01: DFT: distortion plus canting gives σyx

**Claim (verbatim).** "Our DFT calculations show that incorporating the orthorhombic distortion and experimentally determined out-of-plane canting produces a finite σyx" (p. 5, Fig. 4f)

**Internal evidence.** Fig. 4f shows nonzero σyx(E) for a periodic cell with the canting angles, of order 100 Ω^-1 cm^-1 at E_F (reading ±30), against 12 measured; the paper does not compare them. The cell, coordinates and the separate roles of distortion and canting are not given.

**Literature.** Symmetry analysis for the coplanar case [C-005].

**Alternatives.** The unequal canting alone leaves a net c-axis moment that already allows σyx; the orthorhombic distortion may play no part.

**Standard practice.** State the cell, and compute with canting and distortion separately (P-23).

**Strongest reading.** A periodic structure with unequal canting has a finite σyx.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f
- **Summary:** As a statement about a periodic cell it follows from symmetry and is plotted; it does not by itself explain the experiment.

### E-02: σzx and σyz preserved

**Check.** Fig. 4f shows σzx for the distorted cell; σyz is not labelled or discussed (an unlabelled blue trace near zero is not identified).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f
- **Would settle it:** Plot σyz and label every trace.
- **Summary:** σzx is shown; σyz is not.

### E-03: Evidence for correlated disorder

**Check.** The conclusion rests on D-01 and D-06, which hold in narrower form. Site disorder is estimated from composition only; Table S1 scatter allows about 1% excess or deficit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 7
- **Would settle it:** The model comparisons of D-01 and D-04.
- **Summary:** Suggestive model fits, not a demonstration.

### E-04: Correlated disorder activates a forbidden tensor component

**Claim (verbatim).** "Correlated lattice and spin disorder can therefore activate tensor components forbidden by the average symmetry without condensing into a long-range structural phase" (p. 5)

**Internal evidence.** The loop is attributed to short-range canting and distortion (ξ ≈ 9 Å). A macroscopic conductivity has the symmetry of the average over local configurations (Neumann's principle). The mPDF posterior is degenerate between (θ1,θ2) and (−θ1,−θ2), so σyx averages to zero unless a field along z and its history select one sign. With this model the selected sign also gives a c moment: 3 × 2.19 μB × (sin 11.2° − sin 15.7°) = −0.50 μB per cell, 0.25 μB per formula unit (0.34 from the medians). Fig. 2c reaches at most about 0.018 μB at high field (Fig. 1e would imply up to about 0.065), and Fig. 6c shows no remanence, while the in-plane weak moment of about 0.006 μB is visible as loops (Figs. 2c, 6a,b). A remanent aligned fraction is then of order 1%, which scales a DFT σyx of order 100 to about 1 Ω^-1 cm^-1, not 12. These are order-of-magnitude estimates that assume σyx is proportional to the aligned fraction.

**Literature.** Symmetry statements [C-005] apply to the average state.

**Alternatives.** Contact mixing (B-02), which needs no new symmetry breaking. A different local order with σyx but almost no moment is conceivable; the paper does not propose one.

**Standard practice.** A claimed symmetry-forbidden response needs the selecting field and order parameter identified and measured (P-8, P-9).

**Strongest reading.** A field-selected state with unequal canting would allow σyx without a structural transition; the data do not show that such a state exists, and the proposed one would be too weakly aligned to give the measured size.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 4e,f, Fig. 6c, Fig. 7; C-003
- **Would settle it:** Exclude misalignment (B-02), then show a hysteretic c-axis moment of the size the canted structure implies, or a mechanism that gives σyx without it.
- **Summary:** Averaged short-range canting gives no σyx without selection, and the selected state would carry a c-axis remanence the magnetization does not show.

### E-05: Disappearance shows cooperation with long-range order

**Claim (verbatim).** "the disappearance of σyx below TN2 indicates that local symmetry lowering alone is insufficient and must act cooperatively with the long-range magnetic order" (p. 5)

**Internal evidence.** The loop is absent below TN2 (B-06) while Ama2 fits persist (D-02).

**Literature.** The disappearance of the AHE below about 275 K was already known for flux crystals and tied to the magnetic transition [C-007].

**Alternatives.** A projection of σzx and σyz vanishes below TN2 for the same reason they do. The mPDF canting was measured only at 300 K, so it is unknown whether the proposed local state persists below TN2.

**Standard practice.** mPDF below TN2 (P-6).

**Strongest reading.** The xy loop, like the other AHE components, is seen only in the inverse-triangular phase.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: p. 4 (mPDF at 300 K only), Fig. S2d
- **Would settle it:** The tilt series of B-02 and mPDF refinement at 220 K.
- **Summary:** The disappearance is expected for an artifact too, and local canting below TN2 was not examined.

### E-06: Correlated disorder as a new transport degree of freedom

**Claim (verbatim).** "Our results establish correlated disorder as an active degree of freedom for reshaping Berry-curvature-driven transport without requiring a long-range crystallographic symmetry-breaking transition" (p. 5)

**Internal evidence.** Rests on E-04 and E-05.

**Literature.** No opened source reports such a mechanism in Mn3Sn.

**Alternatives.** As B-02 and E-04.

**Standard practice.** Exceptional claims need tests aimed at ordinary explanations (P-8, P-10).

**Strongest reading.** The paper raises a hypothesis that local canting might contribute to Hall response.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-04, E-05
- **Basis:** paper: Figs. 2, S2, 6c
- **Would settle it:** The measurements listed for B-02 and E-04.
- **Summary:** The general conclusion depends on an effect that is not established.

### E-07: Breathing as origin of noncoplanarity

**Claim (verbatim).** "The pronounced breathing character of the average kagome lattice provides a possible microscopic origin for the local magnetic noncoplanarity" (p. 5)

**Internal evidence.** An argument from bond lengths with no exchange or anisotropy calculation.

**Literature.** None opened that supports it.

**Alternatives.** Excess or deficit Mn, thermal fluctuations, or fit artefacts.

**Standard practice.** Calculated exchange constants would be expected (P-10).

**Strongest reading.** It is a suggestion, worded as possible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; A-04
- **Would settle it:** Compute exchange and anisotropy for the two breathing amplitudes.
- **Summary:** No calculation or measurement links the two, and B-type crystals have comparable breathing.

### E-08: Stoichiometry reorganizes local distortions

**Check.** Park et al. [C-006] study magnetic excitations, refine exchange and anisotropy terms and discuss excess Mn on Sn sites; the full text read does not report local lattice distortions changing with stoichiometry.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** Cite a local-structure study across compositions.
- **Summary:** The cited source does not report the reorganization of local distortions.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
