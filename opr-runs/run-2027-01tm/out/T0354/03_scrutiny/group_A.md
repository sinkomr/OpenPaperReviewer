# Scrutiny, group A: Crystal, magnetism and susceptibility

### A-01: Crystal structure

**Check.** Lattice parameters and R factors are given; occupancies are not. A published study of RCr6Ge6 reports off-stoichiometry and a disordered variant of the structure [C-013], and the title of the paper's ref. [44] refers to atomic disorder in TbCr6Ge6, so stating the site occupancies would be a useful addition; it does not contradict the unit cell.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods, p. 7; C-013
- **Summary:** Lattice constants and refinement factors are reported; site disorder is not discussed.

### A-02: Ferrimagnetic transition

**Check.** Fig. 1d shows a kink at about 10-11 K at low field and Fig. 1e places Tc at about 10.3 K at 0.1 T. A later single-crystal study reports a canted-ferrimagnet transition at 10.8 K [C-010, abstract]. The text's 8-10 K sits slightly below these. The sublattice arrangement is not measured here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,e; C-010
- **Summary:** A transition near 10 K is seen in susceptibility and reported elsewhere; the spin arrangement is taken from literature.

### A-03: Moment angles from neutron data

**Claim (verbatim).** "the Tb and Cr moments are tilted by approximately 25◦ and 143◦ from the c axis, with ordered moments of 8.74 µB /Tb and 0.48 µB /Cr, respectively" (Results, p. 2)

**Internal evidence.** Nothing in this paper measures the values. Ref. [44] exists as cited [C-012] but neither its text nor an abstract could be opened, so the numbers are unverified. No conclusion of the paper is computed from them.

**Literature.** Cited: [44].

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-9; see the close-out in 05_methods.md.

**Strongest reading.** The numbers come from a neutron paper that could not be opened in this review.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Results, p. 2; C-012
- **Would settle it:** Open ref. [44] (paywalled; no open copy found).
- **Summary:** The numbers come from a neutron paper that could not be opened in this review.

### A-04: Susceptibility maximum

**Claim (verbatim).** "A pronounced maximum appears near 10 K, progressively broadening and shifting to lower temperatures as the magnetic field increases." (Fig. 1d caption)

**Internal evidence.** In Fig. 1d every curve increases, or stays flat, as T decreases from 20 K to 1.7 K. At the lowest fields there is a kink near 10-11 K followed by a plateau and a further rise; no curve passes through a maximum near 10 K. The kink does move to lower T and broaden with field.

**Literature.** No outside source is needed for this check.

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-9; see the close-out in 05_methods.md.

**Strongest reading.** A kink near 10 K that broadens and moves down with field at low field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d, p. 3
- **Would settle it:** Correct the caption, or plot the quantity that has a maximum.
- **Summary:** Fig. 1d shows susceptibility rising monotonically on cooling to a shoulder or plateau; there is no maximum.

### A-05: Transition moves down with field

**Claim (verbatim).** "With increasing field, this transition broadens and shifts to lower temperatures, indicating a gradual suppression of the low-field ordered state." (Results, p. 2)

**Internal evidence.** The points of Fig. 1e fall from about 10.3 K (0.1 T) to about 9.6 K (0.35 T), then rise: about 13 K at 1 T, 21 K at 3 T, 28 K at 6 T. The same page's text later says the temperature increases with field above Hc. Fig. 1d shows fields up to 4 T, while Fig. 1e has points at 5 and 6 T and above 20 K, outside the plotted data.

**Literature.** No outside source is needed for this check.

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-9; see the close-out in 05_methods.md.

**Strongest reading.** Between 0.1 and 0.35 T the transition temperature decreases by under 1 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1e, p. 3
- **Would settle it:** State that the shift is downward only below the saturation field.
- **Summary:** The extracted temperature falls only slightly up to about 0.35 T and then rises to about 28 K at 6 T.

### A-06: Short-range-ordered regime

**Claim (verbatim).** "for µ0 H > µ0 Hc , the characteristic temperature increases with ﬁeld and marks the short-range-ordered (SRO) regime" (Results, p. 2; Fig. 1e)

**Internal evidence.** The fitted crossover temperature does rise with field. A field-induced magnetization crossover in a field-polarized paramagnet rises with field in the same way, and no measurement separates it from short-range order. Fit parameters and quality are not shown.

**Literature.** Cited: [52].

**Alternatives.** Field polarization of paramagnetic Tb moments; nothing in the paper excludes it.

**Standard practice.** Checklist P-4, P-12; see the close-out in 05_methods.md.

**Strongest reading.** Above about 0.4 T a susceptibility crossover scale increases with field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e and Eq. 1, p. 2-3
- **Would settle it:** A zero-field-probe of correlations (specific heat, neutron diffuse scattering) above Tc.
- **Summary:** A temperature scale that rises with field is shown; that it marks short-range order is not tested.

### A-07: Correlations above Tc

**Claim (verbatim).** "the persistence of anomalies above Tc demonstrates that short-range magnetic correlations survive into the paramagnetic regime" (Introduction, p. 1)

**Internal evidence.** The only features above Tc are the broad, field-induced crossovers of Fig. 1d, which polarized independent moments would also give.

**Literature.** No outside source is needed for this check.

**Alternatives.** Brillouin-like polarization of paramagnetic moments.

**Standard practice.** Checklist P-4; see the close-out in 05_methods.md.

**Strongest reading.** In-field crossovers above Tc do not by themselves show short-range correlations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,e
- **Would settle it:** Zero-field specific heat or neutron diffuse scattering above Tc.
- **Summary:** In-field crossovers above Tc do not by themselves show short-range correlations.

### A-08: Anisotropy of magnetization

**Claim (verbatim).** "Normalized magnetization m(H) displaying strong anisotropy and rapid saturation above 0.5 T." (Fig. 2d caption)

**Internal evidence.** Fig. 2d shows low-temperature saturation near 0.5 T. The curves differ by temperature, not by direction. Methods say H ∥ ab was measured but it is not shown; a study of the same compound reports highly anisotropic magnetism [C-010].

**Literature.** No outside source is needed for this check.

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-9, P-13; see the close-out in 05_methods.md.

**Strongest reading.** Rapid saturation for H ∥ c at low temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; Methods, p. 7
- **Would settle it:** Show the H ∥ ab curves that the Methods say were measured.
- **Summary:** Saturation is shown for H ∥ c only; no second orientation is plotted, so anisotropy is not shown.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
