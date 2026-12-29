# Phase 3: Group D

### D-01: Threshold DMI of 0.2 mJ/m²

**Claim (verbatim).** "we estimate this critical threshold to be approximately Dthr = 0.2 mJ/m2" (p. 6)

**Internal evidence.** Calculation: Dthr = 2µ0Ms²/(π²/(t ln 2) + π/Δ). With Ms → fMs (f = 2.55/8.55 = 0.298), t → 8.55 nm, Δ = 8.6 nm: 0.19 mJ/m². With f = 0.85/3.85 and t = 11.55 nm: 0.13. A single 0.85 nm layer with full Ms: 0.25. So 0.2 matches the first. In interfacial units this is 0.19/f = 0.63 mJ/m². No uncertainty; Ms and Δ are from a different Pt(4.5)/Co(0.8)/Pt(3.5) film [C-001].

**Literature.** The critical value 4ΔK/π is Thiaville et al. [C-003]; with the thin-film wall demagnetizing factor it gives Eq. (1). Lemesh et al. was not opened [C-012].

**Alternatives.** Not applicable.

**Standard practice.** State the effective quantities and propagate Ms (±10 % in [C-001]), Δ (P-2, P-8).

**Strongest reading.** An effective-medium threshold near 0.19 mJ/m², to be compared only with an effective-medium D.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 1; calculation; C-001, C-003
- **Would settle it:** The inputs used, and measured Ms and anisotropy of this film.
- **Summary:** The number reproduces as an effective-medium value, which is not an interfacial D of the Co layer.

### D-02: D exceeds the threshold

**Claim (verbatim).** "The observed chirality of the skyrmions is consistent with DMI strength exceeding this threshold, within uncertainty, separating Dzyaloshinskii and hybrid skyrmions." (p. 6)

**Internal evidence.** Calculation from the paper's inputs. D = Δ·Ms·B_DMI = 8.6 nm × 1310 kA/m × 20 mT = 0.225 ± 0.11 mJ/m² uses the Co-layer Ms, so it is an interfacial value. The threshold 0.2 is effective-medium (D-01). Either D_eff = fD = 0.067 ± 0.034 against 0.19, or D = 0.22 ± 0.11 against 0.63: ratio 0.36, about 3.6 times the quoted uncertainty below. Treating one isolated 0.85 nm layer instead gives 0.22 ± 0.11 against 0.25: the central value is not above, though the two agree within the uncertainty. That reading ignores interlayer coupling and is not the effective-medium approach the paper states. Its own pair, 0.22 ± 0.11 against 0.2, does not resolve an excess either.

**Literature.** [C-003] for the criterion. Legrand et al. [C-010] show that interlayer dipolar fields can make walls hybrid and layer-dependent; their stacks differ.

**Alternatives.** The observed Néel-like images could coexist with a D below this estimate if Δ, Ms or anisotropy of this film differ, or if the true D is larger than Fig. S3 gives (C-03 leaves it undetermined). Varying Δ from 5.5 to 15 nm keeps D_eff (0.04–0.12) below the threshold (0.17–0.20).

**Standard practice.** Compare like with like, with uncertainties (P-8).

**Strongest reading.** The comparison does not show that D suppresses a Bloch component in this stack.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 6, Methods p. 7, Fig. S3; calculation
- **Would settle it:** An independent D (Brillouin light scattering) and measured Ms, anisotropy and Δ of this stack, with micromagnetics of the three-layer film.
- **Summary:** On a like-for-like basis the measured D is about one third of the threshold.

### D-03: Conclusion: threshold 0.22 ± 0.11 and sufficient

**Claim (verbatim).** "We estimated the threshold DMI value to be 0.22 ± 0.11 mJ/m2, which is sufficient to stabilize the Dzyaloshinskii DWs and skyrmions in our ultrathin sample." (Conclusion, p. 6)

**Internal evidence.** Page 6 reads 'Dthr = 0.2 mJ/m2 < Δ·Ms·Bdmi=0.22 ± 0.11 mJ/m2 extracted from our skyrmion expansion measurements'. The conclusion moves the measured number and its error onto the threshold. 'Sufficient' fails as under D-02.

**Literature.** None needed.

**Alternatives.** A drafting slip for the labels; the sufficiency statement would still not follow.

**Standard practice.** P-7.

**Strongest reading.** The number 0.22 ± 0.11 is the paper's D estimate, itself resting on C-03.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: p. 6, Results and Conclusion
- **Would settle it:** Corrected sentence and the like-for-like comparison of D-02.
- **Summary:** The Results give 0.2 as threshold and 0.22 ± 0.11 as the measured D.

### D-04: Threshold grows linearly with thickness

**Claim (verbatim).** "According to Eq. (1), Dthr increases almost linearly with the ferromagnetic layer thickness, t. Consequently, in multilayers with tens of Co/Pt repeats, the threshold quickly becomes unattainable" (p. 6)

**Internal evidence.** Calculation: Dthr → 2µ0Ms²Δ/π for t ln 2 ≫ πΔ ≈ 27 nm. Tens of 3.85 nm repeats give t of order 100 nm, past the linear range.

**Literature.** Legrand et al. [C-010] find that in multilayers with many repeats large D (2.5 mJ/m² for their 20 repeats) is needed to remove Bloch-like parts.

**Alternatives.** Not applicable.

**Standard practice.** P-8.

**Strongest reading.** The threshold rises with total thickness and can become hard to reach, but not linearly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1; C-010
- **Would settle it:** Reword to state the saturation.
- **Summary:** Eq. (1) is linear only while t ln 2 is much smaller than πΔ, and then saturates.

### D-05: Degeneracy strictly broken; defect-free homochirality

**Claim (verbatim).** "when D exceeds Dthr, this degeneracy is strictly broken. Violating the preferred chirality instead costs a DMI energy penalty…" (p. 6)

**Internal evidence.** The general argument is sound for D > Dthr; the premise is not established for this film, and homochirality along a written wall is not measured.

**Literature.** None needed.

**Alternatives.** Pinned walls can keep Néel-like or mixed structure for other reasons.

**Standard practice.** P-6.

**Strongest reading.** Any nonzero D lifts the degeneracy in energy; how completely is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02, B-07
- **Basis:** paper: p. 6
- **Would settle it:** As for D-02.
- **Summary:** It presupposes D above threshold, which is not shown.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
