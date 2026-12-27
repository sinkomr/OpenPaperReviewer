# Group A: Structure and magnetism

### A-01: c-axis versus thickness

**Check.** Fig. 1(f) points read 6.06, 6.16 and 6.21 Å at 3, 6, 10 nm, then 6.18 and 6.13 at 20 and 40 nm, matching the text; (004) peak positions in Fig. 1(c) move accordingly. No uncertainty on c is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read values match the text.

### A-02: Strain accumulation

**Claim (verbatim).** "indicating progressive strain accumulation during epitaxial growth" (p.4)

**Internal evidence.** Only the out-of-plane constant c is measured. No in-plane constant, reciprocal-space map or relaxation measurement is shown. The paper says the films are under in-plane compression from GaAs.

**Literature.** Co2MnGa strain on MgO in [C-002] is inferred from the out-of-plane constant under a stated constant-volume assumption, and there the thinner film is the more distorted one. [C-008] attributes a PMA fall with thickness to relaxation of residual compressive strain.

**Alternatives.** Epitaxial strain is normally largest in the thinnest films and relaxes as they thicken, the opposite of c rising from 3 to 10 nm. Composition, chemical order (Mn-rich tetragonal phase), or the Al-capped surface could change c at small thickness. Nothing in the paper separates these. A pseudomorphic elastic estimate (a_s = 5.653 Å, film 5.77 Å, Poisson ratio 0.3 assumed) gives c of about 5.87 Å, well below 6.05-6.21 Å, so substrate strain alone does not account for the elongation.

**Standard practice.** Reciprocal-space maps giving a(t) and c(t) per film (P-12).

**Strongest reading.** c varies non-monotonically with thickness; why is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.4, Fig. 1(f); C-002
- **Would settle it:** In-plane lattice constants by reciprocal-space mapping for each thickness.
- **Summary:** No in-plane data; trend is opposite to ordinary strain relaxation.

### A-03: Epitaxial relationship

**Check.** The MCG {220} and GaAs {220} φ peaks coincide at about 40, 130, 220 and 310 degrees, with fourfold symmetry. The film thickness measured is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Coincident fourfold peaks show the stated alignment.

### A-04: Chemical order

**Claim (verbatim).** "the presence of both (002) and (111) reflections indicates a high crystalline order" (p.4)

**Internal evidence.** (111) φ peaks exist (Fig. 1d), so some superlattice order is present. No intensity ratios or order parameter are given, and the thickness measured is not stated; the (002) peak in the 3 nm scan is barely visible above noise in Fig. 1(c).

**Literature.** Nothing further.

**Alternatives.** Partial order with substantial antisite disorder also gives both reflections.

**Standard practice.** Order parameter from integrated (002)/(004) and (111)/(220) ratios per film.

**Strongest reading.** At least one film has some (111)-type order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c), (d)
- **Would settle it:** Order parameters for each thickness.
- **Summary:** Presence of reflections shows some order, not its degree or per film.

### A-05: Perpendicular anisotropy

**Check.** Square out-of-plane loops and AHE loops with full remanence are shown for all five thicknesses (the 40 nm loop is more rounded). No in-plane loops are shown, but the AHE data agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two independent loop types show remanent perpendicular magnetization.

### A-06: PMA origin

**Check.** Calculated KU rises with c (Fig. 4b) and prior work on tetragonal Mn-Co-Ga reports KU correlating with c/a [C-012]. Interface anisotropy at the GaAs or Al side is not separated for the 3 nm film, so the attribution is established only as the main contribution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); C-012
- **Summary:** Consistent with calculation and prior tetragonal Mn-Co-Ga data.

### A-07: KU values

**Claim (verbatim).** "The KU reaches 3.8 ×106 erg/cm3 for films with thicknesses between 6 and 20 nm and decreases to 1.8 ×106 erg/cm3 at 40 nm" (p.5, Fig. 1(f))

**Internal evidence.** The method is in S1, which is not available. As a cross-check, the V1ω curvature of the 20 nm device (Fig. 3a: about 11.15 mV at 0, 10.85 at 2 kOe) gives, with V = V0(1 - H²/2Hk²), Hk of about 8.6 kOe (7.7-10 for ±0.05 mV reading). With Ms = 300 emu/cm3, KU = Ms Hk/2 + 2πMs² = 1.3e6 + 0.57e6 ≈ 1.9e6 erg/cm3, about half the quoted 3.9e6.

**Literature.** [C-001] uses the same parabolic V1ω form for the perpendicular case.

**Alternatives.** The device may differ from the VSM film, current heating may lower Hk, or V1ω may include a misalignment term.

**Standard practice.** State how KU was obtained (hard-axis loop area or Hk).

**Strongest reading.** Cannot be judged without S1; the harmonic curvature is in tension and should be reconciled.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), Fig. 1(f)
- **Would settle it:** S1 with in-plane hard-axis loops.
- **Summary:** Extraction is in missing S1; Fig. 3(a) curvature implies a lower value.

### A-08: KU and relaxation

**Claim (verbatim).** "This reduction correlates with strain relaxation, where the gradual release of in-plane compressive strain reduces the c-axis and consequently weakens the PMA." (p.5)

**Internal evidence.** From 20 to 40 nm c falls 6.18 to 6.13 Å and KU falls 3.9 to 1.8e6. But the 3 nm film has a smaller c (6.06) and a larger KU (2.2), and the calculated KU at 6.13 Å is about 2.5e6 by interpolation, so c does not by itself set KU.

**Literature.** [C-008] reports the same trend (PMA down, compressive strain relaxing) in a related Co-Mn-Al film.

**Alternatives.** Rounded 40 nm loop, domain structure or disorder can lower KU independently of c.

**Standard practice.** In-plane strain measurement.

**Strongest reading.** KU and c fall together between 20 and 40 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f), Fig. 4(b); C-008
- **Would settle it:** a(t) measurement.
- **Summary:** Co-variation shown; in-plane strain release is not measured.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-01
- Registry changes made in this phase: none
