# Group B: Zero-field spectroscopy

### B-01: Zero-field spectrum

**Check.** Fig. 1(a) shows peaks at about ±0.45 to ±0.48 mV, peak value 1.42, zero-bias value 1.02 and a flat background to ±4 mV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a)
- **Summary:** Directly visible in Fig. 1(a).

### B-02: Ballistic or diffusive contact

**Claim (verbatim).** "This flatness i.e., the absence of any additional features like critical current driven dips ensures that the contacts are in the ballistic (or diffusive) regime of mesoscopic transport" (p. 4)

**Internal evidence.** No dips are visible. Rc = 9.64 Ω and a = 47 nm are printed in Fig. 1(a); no mean free path is given, and the method that gave a is not in v2.

**Literature.** [24] ties dips to non-ballistic contacts [C-012]; their absence is a useful sign, not a guarantee.

**Mean free path.** The v1 supplement shows ρ just above Tc of about 24 μΩ cm [C-011] but gives no l. A free-electron conversion depends strongly on the assumed Fermi surface, and [8] quotes both about 44 nm and about 305 nm from different estimates for its own samples [C-002]. None of these establishes l at the contact.

**Strongest reading.** The contact shows Andreev reflection without heating features; whether it is ballistic or diffusive is not settled.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a); C-012; C-002
- **Would settle it:** State the local mean free path and how a = 47 nm was obtained.
- **Summary:** No dips, but the paper gives no mean free path, so a < l is not shown.

### B-03: Single-gap fit

**Check.** An independent BTK-Dynes calculation with these parameters at 0.47 K gives peaks of 1.43 at 0.46 mV and a zero-bias value of 1.023, matching the figure (05_methods.md, Topic 2). The basis of the ±0.005 meV is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a)
- **Summary:** Reproduced independently from the printed parameters.

### B-04: BCS temperature dependence

**Check.** The points follow the curve; Δ falls to about 0.065 meV at 2.7 K. **Calculation:** with Δ(0) = 0.48 meV and Tc = 2.7 K, 2Δ/kBTc = 0.96/(0.0862 × 2.7) = 4.1, above the weak-coupling 3.53, so the curve has a free amplitude. A BCS-like Δ(T) does not by itself fix the gap symmetry (B-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)
- **Summary:** The measured Δ(T) follows a BCS-shaped curve.

### B-05: Z and Γ constant

**Claim (verbatim).** "The fitted Z and Γ parameters remain nearly constant up to Tc" (p. 4, Fig. 1(c) inset)

**Internal evidence.** The inset shows Γ between about 0.075 and 0.095 meV up to 2.47 K. Z(T) is not plotted or tabulated anywhere.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(c) inset
- **Would settle it:** Plot or tabulate Z(T).
- **Summary:** Γ is shown to be nearly constant; Z is not shown.

### B-06: Zero field probes a nodeless surface-state gap

**Claim (verbatim).** "These zero-field spectra establish that the low-energy conductance is dominated by a nodeless superconducting order parameter associated with the PdTe surface states" (p. 4; Abstract)

**Internal evidence.** A single isotropic gap fits the spectrum very well (B-03). Nothing measured distinguishes a surface-state gap from a bulk gap: one contact orientation, not identified, and no momentum or depth selectivity.

**Literature.** The Fermi arcs of [9] are on the (010) face [C-001]; the paper does not say which face the tip touched. The contact has Tc ≈ 2.7 K, against a bulk Tc of about 4.3 K in the v1 supplement, which attributes the difference to tip pressure [C-011]. v2 states neither number's comparison.

**Alternatives.** (i) a nodeless bulk gap of a strained region; (ii) the larger gap of a multigap bulk superconductor [C-006]. Neither is excluded.

**Strongest reading.** At this contact (Tc ≈ 2.7 K) the zero-field spectrum is described by one isotropic gap of 0.475 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1; Fig. 4(c); C-001; C-011
- **Would settle it:** Spectra on identified (010) and (001) faces, with contacts that keep the bulk Tc.
- **Summary:** A single nodeless gap fits; its surface-state origin is not shown.

### B-07: s-wave confirmed

**Claim (verbatim).** "This description, along with the BCS temperature dependence also confirms that ∆s is s-wave." (p. 9)

**Alternatives.** An isotropic s-wave fit shows consistency. No anisotropic form was fitted to compare, and point-contact averaging can hide moderate anisotropy in Γ [C-008, C-010]. Another point-contact study of PdTe could not fit most of its spectra with s-wave [C-005].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; C-005; C-008
- **Would settle it:** Fit p- and d-wave forms to the same spectra and compare residuals.
- **Summary:** Consistent with s-wave, not confirmed.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
