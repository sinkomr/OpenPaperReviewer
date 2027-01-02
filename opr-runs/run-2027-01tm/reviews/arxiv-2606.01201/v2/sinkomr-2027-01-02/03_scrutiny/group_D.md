# Group D: FMR damping

### D-01: Linewidth fits

**Check.** Slopes read from Fig. 3a give α ≈ 7.6, 11.6 and 9.5 × 10⁻³ at 0, 4, 8 nm (γ/2π = 2.95 GHz/kOe, FWHM), matching Fig. 3b. Eq. 3 prints 4πf/γ without α, a typographical slip.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Linewidths are linear in f and slopes reproduce the plotted damping; Eq. 3 omits α as printed.

### D-02: Spin injection through Ti

**Check.** Fig. 3b: α exceeds the 0 nm (Ti/NiFe) value by 1.4, 4.1 and 2.3 × 10⁻³ at 2, 4, 8 nm, consistent with spin absorption (C-006). At 12 nm the excess is only about 0.4 × 10⁻³.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Damping rises above the Ti/NiFe reference at 2-8 nm, as spin pumping predicts.

### D-03: 55% at 4 nm

**Claim (verbatim).** "The Bi₂Se₃ thickness dependence of the Gilbert damping reveals a pronounced ~55% enhancement at a thickness of 4 nm" (Abstract; Fig. 3b)

**Internal evidence.** Series A: α = 7.30 (0 nm) and 11.35 × 10⁻³ (4 nm), error bars about ±0.1; ratio 1.55 ± 0.03. Fig. 3a slopes agree.

**Literature.** Damping enhancement in TI/FM bilayers is reported by Jamali et al. (C-003).

**Alternatives.** A single sample per thickness: film-to-film variation or intermixing could move one point. The claim is about this series and is not a mechanism.

**Standard practice.** No replicate (P-13), optional here.

**Strongest reading.** The 4 nm series A film has 55% higher damping than the Ti/NiFe reference.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** 11.35/7.30 = 1.55, as stated.

### D-04: Hybridization reading

**Claim (verbatim).** "consistent with the hybridization of the top and bottom surface states of the topological insulator layer." (Abstract; p.9)

**Internal evidence.** A rise from 0 to 4 nm and fall after; six thicknesses, one film each.

**Literature.** Zhang et al. (C-005) find a gap below six quintuple layers (about 6 nm) in MBE films. Xue et al. (C-012, abstract only) tie damping in Fe/Bi2Te3 to surface states.

**Alternatives.** The rise from 0 nm follows from any absorber thinner than its spin diffusion length. The fall could come from thickness-dependent roughness, intermixing or crystallinity, which the resistivity data suggest vary. Nothing excludes these. Gapped surfaces would be expected to absorb less below 6 nm than above, opposite to the large drop at 12-16 nm.

**Standard practice.** P-7 departs.

**Strongest reading.** The damping maximum falls at a thickness where hybridization occurs in high-quality films.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, p.9; C-005; C-012
- **Would settle it:** Damping for many thicknesses below 8 nm on replicate films, with ARPES or transport showing the gap in the same films.
- **Summary:** The peak lies in the hybridization thickness range, but nothing ties it to hybridization.

### D-05: Surface-state dominance

**Claim (verbatim).** "This behaviour indicates dominant surface-state-mediated spin scattering for thicknesses above 4 nm." (p.9; Conclusion)

**Internal evidence.** Δα falls from 4.1 (4 nm) to 0.4 and 0.26 × 10⁻³ (12, 16 nm).

**Literature.** Zhang et al. (C-005) show decoupled surfaces above six layers; that does not show they dominate spin absorption.

**Alternatives.** A top surface next to Ti exists at every thickness above 6 nm, so decoupling does not predict that absorption should almost disappear. Deorani et al. (C-002) instead find thickness dependence described by bulk diffusion with λ = 6.2 nm, the value the paper itself adopts. Film-quality changes are a further alternative.

**Standard practice.** P-7 departs: no measurement discriminates.

**Strongest reading.** Damping is largest at 4 nm and small at 12 and 16 nm.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-06
- **Basis:** paper: Fig. 3b, Fig. 1c
- **Would settle it:** A gate or Fermi-level series, or a buried insertion layer that separates surface from bulk absorption, with replicate films.
- **Summary:** Damping excess nearly vanishes at 12-16 nm and no measurement separates surface from bulk.

### D-06: Series B peak

**Claim (verbatim).** "It shows a sharp peak at t = 8 nm, the same as in sample series A" (p.10)

**Internal evidence.** Fig. 3b legend and axes: A peaks at 4 nm, B at 8 nm.

**Literature.** None needed.

**Alternatives.** No reading of the figure puts A's maximum at 8 nm; the next sentence of the paper says B's peak 'shifts'.

**Standard practice.** P-12 departs.

**Strongest reading.** B has a sharp maximum at 8 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Correct the sentence.
- **Summary:** Series A peaks at 4 nm, series B at 8 nm.

### D-07: Dead-layer explanation

**Claim (verbatim).** "This shift can be attributed to a reduction in the effective TI thickness arising from intermixing at the TI/FM interface." (p.10)

**Internal evidence.** Asserted; no thickness measurement.

**Literature.** Walsh et al. (C-009) support that reaction consumes Bi2Se3.

**Alternatives.** The much larger damping in B (2.85 × 10⁻²) may include two-magnon or spin-memory-loss terms with their own thickness dependence.

**Standard practice.** P-17 departs.

**Strongest reading.** Intermixing is a plausible cause of the different curve.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.10
- **Would settle it:** Cross-section TEM with elemental mapping of B4 to B12.
- **Summary:** No dead-layer thickness is measured.

### D-08: Xue analogy

**Claim (verbatim).** "Similar observations were made by Xue et al. in Fe/Bi2Te3 heterostructure, where hybridization of the surface states was shown using spin-resolved ARPES measurements" (p.9)

**Internal evidence.** Citation only.

**Literature.** Xue et al. (C-012): the abstract reports thickness-tuned damping and spin relaxation linked to surface states; ARPES is not named.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Xue et al. link damping in Fe/Bi2Te3 to surface states.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-012
- **Would settle it:** The full text of ref. 39.
- **Summary:** Only the abstract was reached; it does not mention spin-resolved ARPES.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
