# Group C: Electronic-structure calculations

### C-01: FM below nonmagnetic

**Check.** The number is stated without normalisation (cell or f.u.). A large gain from polarising a 4f10 shell is expected (Hund's rule) and says nothing about FM versus AFM; see C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Summary:** A spin-polarised solution far below a non-spin-polarised one is expected for a 4f10 ion.

### C-02: Calculations support FM along c

**Claim (verbatim).** "Our calculations further support a ferromagnetic ground state with the Ho moments oriented along the c axis, consistent with neutron-scattering measurements." (Abstract)

**Internal evidence.** The only energy comparison is ferromagnetic against nonmagnetic (p. 9). A ground state needs comparison with antiferromagnetic arrangements; a moment direction needs total energies for at least two directions with spin-orbit coupling. Without it the energy does not depend on the spin direction; magnetocrystalline anisotropy arises from spin-orbit coupling (C-017). The bands are stated to be without SOC and the methods mention none. Choosing c for the moments is an input taken from neutron work.

**Literature.** Sources: C-001; C-017.

**Alternatives.** SOC total energies computed but not reported: then they are not evidence in this paper. Crystal-field treatment through U: gives no direction without SOC.

**Standard practice.** Checklist P-13, P-14.

**Strongest reading.** The calculation adopts the experimentally known FM c-axis state; it does not support it independently. The physical state itself is supported by neutron work (C-001) and Fig. 2.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp. 4-5, 9, Fig. 6 caption; C-001; C-017
- **Would settle it:** SOC total energies for moments along c and in plane, and for an AFM stacking.
- **Summary:** No antiferromagnetic or other moment direction is compared and no spin-orbit coupling is reported, so the calculations cannot select FM or the c axis.

### C-03: Kagome band features

**Claim (verbatim).** "The calculated band structure exhibits flat-band features, van Hove singularities, and Dirac-like crossings near the Fermi level." (Abstract; Fig. 6(a))

**Internal evidence.** Fig. 6(a) shows a flat segment near +0.4 eV, extrema at M including one at EF, and a crossing at K slightly below EF. ARPES on this family reports the same kagome features (C-009). Without SOC the crossing need not survive as gapless.

**Literature.** Sources: C-009.

**Alternatives.** Accidental band extrema taken as van Hove points: saddle character is not demonstrated.

**Standard practice.** No specific checklist item.

**Strongest reading.** Holds for the scalar-relativistic calculation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a); C-009
- **Summary:** Visible in the plotted bands: flat band near +0.4 eV, saddle-like points at M, crossing at K below EF; all without SOC.

### C-04: V-d dominance

**Check.** Fig. 6(c): total about 9 states/eV at EF, V-d about 5.7; no other listed channel comes near. 'Major role' follows.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(c)
- **Summary:** V-d supplies about 5.7 of about 9 states/eV at EF.

### C-05: Two Fermi-surface bands

**Claim (verbatim).** "Two bands, Band 93 and Band 94, cross the Fermi level in HoV6Sn6." (Sec. III.C, p. 10; Fig. 7)

**Internal evidence.** A ferromagnetic calculation has two spin channels. The paper does not say which Bands 93 and 94 belong to or whether the other channel crosses EF. Fig. 6(a) shows many crossings; two bands can cross repeatedly, so this is not a contradiction.

**Literature.** Sources: no outside source needed.

**Alternatives.** Near-degenerate spin channels plotted once.

**Standard practice.** No specific checklist item.

**Strongest reading.** Two sheets are shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Figs. 6(a), 7
- **Would settle it:** State spin channels and show bands coloured by index.
- **Summary:** The spin channel and band indexing are not given, so Fig. 7 cannot be matched to the many crossings in Fig. 6(a).

### C-06: Ho-p weight

**Check.** The legend lists total, Ho-f, Ho-d, V-d, Sn-p. 'Ho-p' is presumably Ho-d, which is also weak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 6(c) legend
- **Would settle it:** Correct the label.
- **Summary:** Fig. 6(c) has no Ho-p curve (it shows Ho-d); the Sn-p statement holds.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
