# Phase 3: Group E, ab-plane anisotropy and spectral structure

### E-01: Low-pressure zero-bias peak

**Claim (verbatim).** "a prominent broad in-gap zero-bias conductance peak (ZBCP) with a half-height-width (HHW) of 0.98 meV. This spectral feature is consistent with that observed at ambient pressure [36]" (Results, pp. 4–5)

**Internal evidence.** Fig. 5a shows the peak; the drawn half-height bar is about 0.90 mV, within reading error of 0.98.

**Literature.** The preprint of ref. 36 [C-005] reports single broad ab-plane zero-bias peaks on two samples.

**Alternatives.** Not at issue for the observation.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure and the prior ambient work agree.

### E-02: Peak widths under pressure

**Claim (verbatim).** "the corresponding HHW slightly expands to 1.12 meV at 0.65 GPa and 2.0 meV at 0.98 GPa" (Results, p. 5)

**Internal evidence.** Half-height bars measured from the panels: about 1.0 mV (c), 1.7 mV (e), 1.8 mV (f), each ±0.1. The 2.0 value is outside that; the broadening itself is clear.

**Literature.** Not applicable.

**Alternatives.** A different height criterion could give 2.0; none is stated.

**Standard practice.** State the criterion.

**Strongest reading.** The width roughly doubles from 0.18 to 1.19 GPa.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e
- **Would settle it:** State how HHW was measured.
- **Summary:** The bar drawn at 0.98 GPa spans about 1.7 mV, not 2.0.

### E-03: Model reproduces low-T data

**Claim (verbatim).** "This anisotropic s-wave BTK model reproduces the low-T normalized conductance G(V )/GN with excellent accuracy" (Results, p. 5)

**Internal evidence.** The central peak is matched. In Fig. 5a the fit lies above the data by about 0.02–0.05 on both flanks (|V| ≈ 1–2 mV); in Fig. 5f neither curve follows the flanks, and the single anisotropic curve (blue) is far too narrow in e and f.

**Literature.** The angular form follows usage for this compound [C-009]; BTK theory does not produce the dips [C-008].

**Alternatives.** Dips from non-ideal contacts distort the line shape (A-01).

**Standard practice.** Residuals, Z and Γ (P-16).

**Strongest reading.** The models reproduce the height and core of the peaks.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a, f
- **Would settle it:** Residuals and all fit parameters.
- **Summary:** The peak cores match; the flanks do not, especially at 0.18 and 1.19 GPa.

### E-04: Anisotropic gap in the ab plane

**Claim (verbatim).** "a strongly anisotropic gap within the ab plane" (Abstract, p. 1)

**Internal evidence.** At 0.18 GPa one anisotropic gap (Δ = 0.42 meV, r = 0.80) is fitted. No isotropic fit is shown for comparison, Z and Γ are not given, and above 0.55 GPa a second isotropic gap is added and r falls to 0.30.

**Literature.** Ambient ab-plane spectra were fitted with r = 0.70 ± 0.10 [C-005]; bulk penetration-depth work finds an anisotropic full gap at ambient pressure [C-009].

**Alternatives.** Low-barrier, broadened or dip-distorted contacts also give one sharp zero-bias peak [C-008].

**Standard practice.** Show the failure of isotropic models with free Z and Γ (P-16, P-17).

**Strongest reading.** At low pressure the data are consistent with the anisotropic gap known at ambient pressure; over the whole pressure range the label strong does not apply even on the paper's own r.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-005; C-009
- **Would settle it:** Isotropic and anisotropic fits with all parameters on dip-free junctions.
- **Summary:** Consistent with prior ambient results at low pressure; the present data alone do not discriminate and the claim needs a pressure limit.

### E-05: Anisotropy suppressed by pressure

**Claim (verbatim).** "For ab-plane junctions, the superconducting gap anisotropy is gradually suppressed above P1" (Abstract, p. 1; Conclusion, p. 6)

**Internal evidence.** r = 0.80, 0.70, 0.60, 0.50, 0.41, 0.30 from 0.18 to 1.19 GPa, so it already falls below P1. The model changes from one gap (0.18) to two (0.55 on), with Δa, Δs, ω, r plus unreported Z and Γ free; Δ jumps 0.42→0.85 meV between 0.18 and 0.55 GPa while the peak width hardly changes; Δs falls 0.45→0.18 meV. No uncertainty or uniqueness test on r. Fits are poor at 0.98–1.19 GPa. The 0.65 GPa Δ(T) panel repeats the 0.98 GPa one (E-06).

**Literature.** No opened source reports r(P) for this compound.

**Alternatives.** Broader peaks can come from a larger gap, different Z or Γ, a changing second-gap weight, or contact degradation; none is excluded. In a clean spectrum, reduced anisotropy at fixed gap should split or flatten the peak in a predictable way, which was not tested.

**Standard practice.** A parameter-uniqueness map (r against Δ, ω, Γ, Z) and a repeat junction (P-16, P-12).

**Strongest reading.** The ab-plane zero-bias peak broadens with pressure (width about 0.9→1.8 mV).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a–f, m–r
- **Would settle it:** Fits with Z and Γ reported and r varied over its range, showing that r is constrained and falls, on two junctions.
- **Summary:** The broadening is real, but its assignment to falling anisotropy rests on an underconstrained model with unreported parameters.

### E-06: Temperature dependence of ab gaps

**Claim (verbatim).** "The corresponding SC gaps ∆ extracted from the BTK fitting as a function of T" (Caption of Fig. 5(m)–(r), p. 5)

**Internal evidence.** Panels (o) and (q) show the same points, error bars and curves (Δ(0) = 0.70 and 0.23 meV, Tc = 6.0 K). (o) is in the 0.65 GPa position, whose printed gaps are 0.88 and 0.41 meV (Fig. 5c) and whose spectra have nearly vanished at 5.0 K (Fig. 5i). The values in (o) are those of 0.98 GPa (Fig. 5e, q).

**Literature.** Not applicable.

**Alternatives.** None for two panels presented as different pressures; how it arose is not addressed here.

**Standard practice.** Each panel from its own data (P-11).

**Strongest reading.** Δ(T) is shown for five of the six pressures.

**Severity.** The pressure trend r(P) is drawn from the 0.30 K fits (Fig. 5a–f; Conclusion, p. 6), not from the Δ(T) panels, so no conclusion changes when the panel is replaced.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c, i, o, q
- **Would settle it:** The 0.65 GPa Δ(T) data.
- **Summary:** The panel for 0.65 GPa duplicates the 0.98 GPa panel.

### E-07: Peak-dip-hump emerges

**Claim (verbatim).** "accompanied by the emergence of a pronounced peak-dip-hump structure" (Abstract, p. 1)

**Internal evidence.** The arrows near |V| = 3 mV mark undulations of about 0.01 or less in G/GN on a peak of 0.3. Panels without arrows (0.18, 0.55 GPa) carry dips and bumps of 0.01–0.02 between 1 and 2.5 mV. Only one bias side is marked, and no derivative or background analysis is shown.

**Literature.** Sharp dips outside the gap are a known contact effect [C-007][C-008]. The cited STM work sees peak-dip-hump features at about 1.2–1.4 meV [C-010], not near 3 meV.

**Alternatives.** Background oscillation, critical-current dips, normalisation; the low-pressure spectra show such structure is present without any claimed emergence.

**Standard practice.** Symmetry in ±V, temperature and pressure evolution of dI²/dV², compared with a control spectrum (P-4).

**Strongest reading.** Small oscillations of the conductance are present outside the gap at several pressures.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5a–f
- **Would settle it:** Unnormalised spectra and second derivatives showing a symmetric feature that grows from zero above a stated pressure.
- **Summary:** The marked features are no larger than structure already present at low pressure.

### E-08: Bosonic coupling enhanced near P1

**Claim (verbatim).** "suggests that the coupling between superconducting quasiparticles and a bosonic excitation becomes particularly pronounced near P1" (Results, p. 6)

**Internal evidence.** No mode energy is extracted, no temperature dependence followed, and the arrows are not stronger near P1 than at 0.98 GPa.

**Literature.** Hu et al. [C-010] report a bosonic mode in Ta-doped and pristine CsV3Sb5 by STM, with features near 1.2–1.4 meV, and do not report pressure.

**Alternatives.** As for E-07.

**Standard practice.** Mode energy against gap and pressure, in the Eliashberg sense.

**Strongest reading.** Bosonic-mode coupling is a possibility raised by other work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-07
- **Basis:** paper: Fig. 5; C-010
- **Would settle it:** A reproducible feature at a definite energy above the gap, tracked with T and P.
- **Summary:** It rests on features not shown to be more than background.

### E-09: Analogy with Ti doping

**Claim (verbatim).** "This similarity suggests that chemical substitution and hydrostatic pressure can produce qualitatively similar changes in the superconducting gap anisotropy" (Results, pp. 5–6)

**Internal evidence.** The pressure side of the analogy is E-05.

**Literature.** Yang et al. [C-011] (preprint, full text) report V-shaped gaps at low Ti content and U-shaped at high content, as cited.

**Alternatives.** As for E-05.

**Standard practice.** Establish the pressure trend first.

**Strongest reading.** Ti substitution changes the STM gap shape; the parallel with pressure is conjecture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Fig. 5; C-011
- **Would settle it:** As for E-05.
- **Summary:** The doping side is as cited; the pressure side is not established.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
