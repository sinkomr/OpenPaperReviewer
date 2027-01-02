# Group E: Mechanism

### E-01: c3 changes sign along the chain at large flux

**Check.** c3 is odd in flux with period Φ0, and local flux spans 0.775–0.99 of the peak, so once the spread exceeds 0.5 Φ0 (peak Φ above about 2.3 Φ0) some SNAILs must have opposite signs. Recomputed from the digitized profile; agrees with Fig. 5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the profile and Eq. 1.

### E-02: Each sign domain compensates the accumulated mismatch

**Claim (verbatim).** "Within each domain boundary the sign reversal compensates the accumulated phase mismatch, so the contribution of the domain adds to the broadband amplification rather than canceling." (Sect. V)

**Internal evidence.** Quasi-phase matching needs the sign to reverse about every coherence length ℓc = π/Δk. The paper gives ℓc = 98, 70, 50 cells. Its Fig. 5b shows, at 1.74 Φ0, one sign over about 800 cells (8 ℓc); at 2.81 Φ0, one sign over about 570 cells (8 ℓc); at 6.29 Φ0, interior lobes of about 90–180 cells (2–3.5 ℓc). Short domains near the chain ends (about 15–80 cells) do not change this for the bulk of the line. The pattern is fixed by the field profile and flux, not by the pump, and is not periodic.

**Literature.** In the cited scheme the nonlinearity is poled periodically with domain length ℓc (period 2ℓc) [C-001].

**Alternatives.** The authors could answer that domains of odd multiples of ℓc give higher-order quasi-phase matching; that does not make the sign reversal within a domain compensate the mismatch, and the domains here are not periodic. They could also answer that ℓc is longer than quoted: with the App. B values this review obtains 175, 129 and 97 cells (E-03), which brings the 12 GHz lobes to about 1–2 ℓc, while the 10 and 11 GHz central domains (800 and 550 cells) remain more than 4 ℓc. Gain can still rise without quasi-phase matching, because a non-uniform c3(n) has spatial Fourier components or short effective sections that partly cancel the dispersive phase. A linear three-wave coupled-mode calculation by this review (digitized profile, App. B values, no loss, reflections or Kerr terms, reduced pump) gave more 6 GHz gain with the inhomogeneous profile than with a uniform one for 11 and 12 GHz pumps. That supports an effect of inhomogeneity, not the domain-by-domain compensation stated.

**Standard practice.** Show the spatial integral of g(n)exp(i∫Δk) or the signal amplitude along the chain (P-14, P-15).

**Strongest reading.** A non-uniform c3 can change the effective mismatch and raise 3WM gain at some fluxes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b and the ℓc values, p.8; C-001
- **Would settle it:** signal power against position in the harmonic-balance solution at the three thresholds, with and without the profile.
- **Summary:** Domains in Fig. 5b are 2–8 times the paper's own coherence length.

### E-03: Coherence lengths 98, 70, 50 cells

**Check.** The parameters used are not stated. With App. B values (Cg = 100 fF, CS = 45.3 fF, Ic = 2.1 µA) Eq. 3 gives 175, 129, 97 cells at 0.354 Φ0; Cg = 80 fF gives 196, 144, 108; a 100 fF series capacitance with Cg = 100 fF gives 70, 50, 36. None reproduces the quoted set. The trend with pump frequency holds in all.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sect. V p.8, App. B p.13
- **Would settle it:** L, Cg and CJ used for ℓc.
- **Summary:** The quoted lengths do not follow from the stated parameters.

### E-04: Lower pump frequency needs smaller negative areas

**Claim (verbatim).** "Since lower pump frequencies exhibit lower phase mismatches it means that we need smaller negative c3 areas and, respectively, smaller external magnetic flux offsets, to compensate for the arising phase mismatch." (Sect. V)

**Internal evidence.** Lower mismatch at lower pump frequency follows from Eq. 3. The link to a required "negative area" is not derived. By Fig. 5b the fraction of one sign does not grow steadily with flux, and at Φ = 2.0 Φ0 (the Fig. 4 value for 10 GHz) the digitized profile gives no reversal at all.

**Literature.** [C-001] gives the matching condition as periodic poling, not a total area.

**Alternatives.** The thresholds may follow from the particular spatial spectrum of c3(n) at each flux, and from dispersion lowering gain at higher pump frequency regardless of any domain rule.

**Standard practice.** A calculated threshold against frequency with a stated criterion (P-14).

**The paper's own caveat.** Sect. V p.6 calls this an "intuitive model" and hands its validation to the numerical models (pp.6–7), so the finding calls for a caveat; the observed threshold trend (B-06) does not depend on it.

**Strongest reading.** Larger dispersion at higher pump frequency needs a larger compensating effect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, Sect. V p.6
- **Would settle it:** Φt(fp) computed from the model with a stated criterion, compared with data.
- **Summary:** The mismatch trend holds; the area argument is not shown.

### E-05: Phase matching by field inhomogeneity is demonstrated

**Claim (verbatim).** "Here, we experimentally demonstrate a phase-matching approach using a homogeneous nonlinear medium based on Josephson elements by exploiting a magnetic field inhomogeneity." (Abstract)

**Internal evidence.** The measurements show 3WM gain only at large flux offsets (B-03), an onset that moves with pump frequency (B-06), and a flux spread along the chain (D-01). The step to "inhomogeneity causes phase matching" rests on the two models. Neither is run with a uniform field, and no measurement changes the inhomogeneity at fixed flux. The inhomogeneity grows in proportion to the flux, so every flux-dependent effect correlates with it.

**Literature.** Phase matching by spatial sign modulation is established in principle [C-001].

**Alternatives.** (i) Changes of L, plasma frequency or impedance with flux: the local bias is periodic in flux, so a uniform line would repeat each Φ0; the non-repetition does point to non-uniformity. (ii) Removal of a loss channel (SHG) at large flux: not excluded (C-01). (iii) A special working point near 6.2 Φ0 where 4WM also revives (B-02). (iv) Vortex entry in the Nb at large coil current: not discussed. A calculation by this review (E-02) makes the inhomogeneity explanation plausible for 11 and 12 GHz.

**Standard practice.** Control with a uniform field or a second coil geometry, or at least a simulated uniform line with identical parameters (P-4, P-15).

**Strongest reading.** 3WM gain of about 10 dB appears in a uniform-design SNAIL line under non-uniform bias, and inhomogeneity is a plausible, model-supported cause.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2–5
- **Would settle it:** the same chip with a deliberately more uniform and a more graded field (two coils or a different coil), or the simulations with Δ0 = 0 beside Fig. 4c.
- **Summary:** Gain is shown; its attribution to the inhomogeneity has no control.

### E-06: Sign reversal and stabilization of amplification

**Claim (verbatim).** "We show how the latter may lead to the sign reversal of the 3-wave mixing nonlinearity and stabilization of the parametric amplification." (Abstract)

**Internal evidence.** Sign reversal is shown in the model (E-01). "Stabilization" is not defined, and no stability quantity (gain against time, power, flux or compression) is measured.

**Literature.** None specific.

**Alternatives.** If "stabilization" means the onset of gain, E-05 applies.

**Standard practice.** Define the property and measure it (P-8).

**Strongest reading.** The inhomogeneity can reverse the sign of c3 in part of the chain, and 3WM gain appears in that flux range.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract, Fig. 5
- **Would settle it:** a definition of stabilization and data for it.
- **Summary:** Sign reversal follows from the model; stabilization is not shown.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
