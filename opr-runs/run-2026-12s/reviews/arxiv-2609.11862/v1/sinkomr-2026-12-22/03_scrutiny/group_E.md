# Group E: DFT site-resolved magnetism

### E-01: Site moments

**Check.** 2×(2.43+1.75+0.01) = 8.38 µB, matching 8.33 µB/f.u. within sphere integration. The collinear value of Fe(1) is 0.27 µB and the supplement estimates 0.28 µB after doping, which the paper states. U=0.3 eV is taken from a prior choice not opened here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; paper: Fig. S21
- **Summary:** Internally consistent calculation; the paper states the Fe(1) value rises to about 0.28 µB at the experimental filling.

### E-02: Moment versus Fe5GeTe2

**Claim (verbatim).** “This total moment/f.u. is only slightly higher than reported in Fe5 GeTe2 [22, 23], consistent with the near-zero net moments found at the Fe(1) sites.” (Sec. V, p. 7)

**Internal evidence.** Fig. 8c plots Fe5GeTe2 near 700 emu/cm³. With a cell volume of about 137 Å³ per f.u. this is 700 × 1.37e-22 / 9.27e-21 = 10.3 µB/f.u.

**Literature.** [48] Fig. 3e: about 9.5–10.6 µB/f.u. at x=0 [C-001]. [22], which the paper cites, shows M saturating near 2 µB/Fe at 2 K (Fig. 2b, read), about 10 µB/f.u. [C-008]. 8.33 is lower, not slightly higher.

**Alternatives.** A comparison with a different moment convention (per Fe) is not stated.

**Standard practice.** Quote the reference value (P-6).

**Strongest reading.** The calculated Fe6GeTe2 moment is below the measured Fe5GeTe2 saturation moment.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8c; C-001; C-008
- **Would settle it:** The reference value the authors intended.
- **Summary:** [48] reports about 10 µB/f.u. for Fe5GeTe2 and Fig. 8c implies the same, above the calculated 8.33 µB.

### E-03: Fe(1) dominates near-EF DOS

**Check.** Fig. 6a and the quoted 0.81, 0.48, 0.23 eV⁻¹ agree in order; Fe(1) is 53% of the Fe sum (calculation). Unshifted filling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a
- **Summary:** Fig. 6a shows Fe(1) with the largest weight at EF.

### E-04: Site-selective local and itinerant magnetism

**Claim (verbatim).** “we uncover a site-specific electronic landscape in which interior iron atoms primarily host localized moments while the outer iron atoms neighboring the tellurium layers produce spin-polarized itinerant carriers” (Abstract; Sec. V)

**Internal evidence.** All site resolution comes from calculation: PDOS, moments, exchange splitting (2.30, 1.50, 0.02 eV). ARPES and SR-ARPES are not site-selective and resonant measurements were not made. The calculation has ideal composition and needs a 380 meV shift to fit data. Fe(2), next to Ge, also carries 1.75 µB.

**Literature.** [35] supports Fe 3d/ligand hybridization with spin-polarized ligand states in Fe5GeTe2 [C-004]; it does not test this site assignment.

**Alternatives.** Different U, disorder or Ni occupation could redistribute moments; no sensitivity to U is shown.

**Standard practice.** Site-sensitive probe (Mössbauer, neutron refinement, resonant methods) or wording as a prediction (P-5).

**Strongest reading.** DFT for ideal Fe6GeTe2 predicts large moments on Fe(3) and Fe(2) and a near-EF, weakly split Fe(1) channel; measured spectra are compatible.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V; paper: Figs. 6, 7, S21
- **Would settle it:** Site-resolved moments from 57Fe Mössbauer or single-crystal neutron diffraction on the Fe-rich phase.
- **Summary:** This is a DFT result for ideal Fe6GeTe2; no experiment shown resolves Fe sites.

### E-05: Spin-polarized carriers across the vdW gap

**Claim (verbatim).** “the outer iron atoms neighboring the tellurium layers produce spin-polarized itinerant carriers that cross the vdW gap.” (Abstract; Sec. V, p. 9)

**Internal evidence.** Fig. 6d,e and S22 show a dispersive majority band with Fe(1) dz2–Te pz character. S22 sums density within 800 meV regardless of spin, so it does not by itself show spin-polarized density in the gap. The experimental side is C-07.

**Literature.** [34] reports an out-of-plane exchange path in Fe4.75GeTe2 [C-003], a different compound; it does not show spin-polarized carriers.

**Alternatives.** Interlayer exchange through localized or ligand-mediated paths.

**Standard practice.** Measured kz dispersion with spin resolution.

**Strongest reading.** DFT predicts interlayer-dispersive, spin-split Fe(1)–Te states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6d-e, S22; paper: Fig. 5b
- **Would settle it:** kz- and spin-resolved photoemission of the δ band.
- **Summary:** Calculated dispersion and density support it; the observed δ feature does not show the dispersion, and no transport or coupling measurement is made.

### E-06: Neighbour moments bias Fe(1) states

**Claim (verbatim).** “Therefore, the moments on the Fe(3) (Fe(2)) site bias the otherwise mixed spin-distribution of the itinerant Fe(1) states towards the majority (minority) spin channel.” (Sec. V, p. 9)

**Internal evidence.** 81% of Fe(1)-derived states are majority; 97% with >10% Fe(3) weight, 65% with >10% Fe(2) weight. No state counts, k-mesh or control calculation.

**Literature.** None.

**Alternatives.** Band-structure selection: states mixing with each site lie at different energies.

**Standard practice.** Constrained-moment calculation.

**Strongest reading.** Spin of Fe(1)-derived states correlates with their Fe(3) or Fe(2) admixture.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V
- **Would settle it:** Recompute with the Fe(3) or Fe(2) moment constrained.
- **Summary:** The percentages are a correlation of orbital weights with spin; causation by the neighbour moments is inferred.

### E-07: 3D mean-field model in [48]

**Claim (verbatim).** “lends plausibility to the magnetism in (Ni0.36 Fe0.64 )5.38 GeTe2 being better captured with a 3D mean-field model [48].” (Sec. V, p. 9)

**Internal evidence.** Nothing in this paper tests mean-field behaviour.

**Literature.** [48] gives TC = S(S+1)(z J+…)/3kB and calls its mechanisms 'purely speculative'; no critical-exponent or model comparison [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Critical-exponent analysis.

**Strongest reading.** [48] proposes stronger 3D couplings.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Critical-exponent analysis of magnetization near TC.
- **Summary:** [48] writes a mean-field TC formula and suggests stronger 3D coupling as speculation; it fits no data that would show one model captures the magnetism better.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
