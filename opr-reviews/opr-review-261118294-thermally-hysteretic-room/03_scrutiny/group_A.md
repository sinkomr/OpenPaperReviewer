# Group A: Samples, linear transport and method

Passages re-read: pp. 1-2 (structure, symmetry, rho_bb narrative); Fig. 1; SI Notes 1-3 and 6 (pp. 9-12, 15); Figs. S3.

### A-01: Orientation and quality from XRD

**Check.** Fig. 1(c) shows only (00l) reflections, (006) to (0028), which shows the plate face is the ab plane; the in-plane a and b axes were set with a goniometer diffractometer (SI Note 3), but no in-plane scan, Laue pattern or angular accuracy is shown (P-29, P-30). "High quality" rests on sharp (00l) peaks only; no composition analysis (P-28). The claim as written (surface along ab) is routine and shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: rho_bb hysteresis indicates the CDW

**Check.** Fig. 1(d) shows warming and cooling rho_bb(T) separating between about 200 K and 400 K, with the cooling branch lower above about 320 K, as in Refs. [37] [C-003] and [41]. [C-003] reports the hysteresis as within the CDW state (a minor loop with the CDW present to above 500 K), so "indicates the presence of a CDW transition" is loose: the hysteresis signals switching within the CDW, not the CDW onset. The observation itself is routine and agrees with the literature.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Metallic domain-boundary picture of rho(T)

**Claim (verbatim).** "This complex temperature dependence could be understood by assuming the existence of metallic CDW domain boundaries. However, these metallic pathways occupy a very small volume fraction, and thus do not pull down the bulk resistivity by orders of magnitude." (p. 2)

**Internal evidence.** The account (connection of boundaries below 80 K, shunting between 80 and 360 K, expansion above 360 K, sluggish contraction on cooling) is narrative; no measurement of domain boundaries, their volume fraction or their conductivity is offered. The text also says "Below 80 K, the metallic domain boundaries gradually become connected upon warming, and the high-resistance CDW phase dominates", which is internally hard to follow (connection of metallic paths would lower, not raise, resistance).

**Literature.** [C-003] interprets the hysteresis as switching of interlayer CDW stacking, not as metallic boundaries.

**Alternatives.** Thermally activated carriers in a CDW semiconductor with a hysteretic gap ([C-003] shows the gap itself is hysteretic) would also give the hysteresis.

**Standard practice.** A model of this kind is normally supported by imaging or by fitting; neither is given.

**Strongest reading.** A possible qualitative picture, offered as an assumption.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1(d); C-003
- **Would settle it:** spatially resolved conductivity (e.g. scanning microwave or conductive AFM) across the hysteresis loop.

### A-04: Tensor form for the polar CDW layer

**Check.** For P21cn (point group mm2 with the two-fold axis along a), Neumann's principle leaves χaaa, χabb, χacc, χbab and χcac (SI Eq. S3), and with E in the ab plane the 2x3 form of p. 2; this is the standard result and matches the polar axis along a reported in [C-001]. The derivation is for an ideal single-domain crystal; how domains with opposite polarisation add is not modelled.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: Extraction of χabb and χaaa

**Claim (verbatim).** "Based on the Ohm's law E2ω = ρ·J2ω, where ρ is the linear resistivity tensor, the nonlinear conductivities (χabb and χaaa) can be rigorously extracted from the measured Iω and V2ω (Supplemental Note 2)." (p. 2)

**Internal evidence.** Eqs. (S12)-(S13) are correct algebra for a uniform bar, but Eq. (S12) uses "assuming ρa ≈ ρb", and ρaa is not shown anywhere (Q-9; P-18). The sample dimensions w, d, l are not given (P-2), so no χ value can be recomputed. χ scales as ρ^-3, so any anisotropy enters strongly. No uncertainties are given for χ (P-3, P-4).

**Literature.** None cited.

**Alternatives.** Not applicable; the issue is the assumption and the missing inputs.

**Standard practice.** Measured ρaa(T) on both branches, stated dimensions, and propagated uncertainties.

**Strongest reading.** χ can be estimated from V2ω and ρbb under the assumption ρa ≈ ρb; "rigorously" is not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Note 2, Eq. (S12)
- **Would settle it:** ρaa(T) on both branches and the device dimensions.

### A-06: Ohmic contacts at T ≥ 100 K

**Claim (verbatim).** "In contrast, at higher temperatures (≥ 100 K) [Fig. S3(d)], the Rc is significantly lower (around 150 Ω) and becomes basically independent of the applied current, confirming the presence of good Ohmic contacts." (SI Note 6)

**Internal evidence.** Fig. S3(d) shows Rc of 139-159 Ω, flat within about 2% from 0 to 5 mA, at 60-140 K, measured with current along a (sample 2). No Rc data are shown for 200-400 K, where the headline results lie, or for sample 1. An Rc of ~150 Ω carrying 5 mA dissipates about 4 mW per current contact, which is a local heat source relevant to B-04.

**Literature.** None.

**Alternatives.** None for ohmicity in the range shown.

**Standard practice.** Contact I-V or Rc(I) at the temperatures of the main results and on both devices (P-17).

**Strongest reading.** Sample-2 contacts are ohmic at 60-140 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3(d)
- **Would settle it:** Rc(I) for both devices at 200-400 K.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04 (B-02, B-03), A-05 (C-07, E-03)
- Registry changes made in this phase: none
