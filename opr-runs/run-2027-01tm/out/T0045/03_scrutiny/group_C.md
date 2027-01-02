# Phase 3: Group C, XAS and XMCD

### C-01: origin of XAS multiplets

**Claim (verbatim).** "These features reflect the characteristic Mn 3d electronic states and their multiplet related structure as observed in other Mn based systems" (Sec. V, Fig. 2(d))

**Internal evidence.** Fig. 2(d,f): L3 with resolved shoulders and split L2, measured in total electron yield. No cleaving or cleaning is described for the XMCD sample, and the chamber was ~1e-8 Torr.

**Literature.** The cited systems are dilute Mn in a halide perovskite and in Bi2Te3. Edmonds et al. found that untreated (Ga,Mn)As shows strong multiplets characteristic of MnO, which weaken and shift after the surface layer is removed [C-015]; that is another material.

**Alternatives.** Oxidized surface Mn (not excluded). Intrinsic localized Mn states (not demonstrated).

**Standard practice.** In-situ cleave or etch, O K-edge or a comparison spectrum. (P-22, P-8)

**Strongest reading.** The spectrum shows multiplet structure; whether it belongs to bulk MgMn6Sn6 is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Sec. II; C-015
- **Would settle it:** XAS/XMCD on an in-situ cleaved crystal, with the O K edge.
- **Summary:** Mn L3 multiplet structure also arises from MnO-like surface layers; the paper states no surface preparation and does not exclude oxidation.

### C-02: sum-rule moments

**Claim (verbatim).** "The effective spin and orbital magnetic moments per Mn atom are 0.374 µB /Mn and 0.036 µB /Mn, respectively" (Sec. V; Conclusion)

**Internal evidence.** With p = −0.046, q = −0.02, r = 3.7, nh = 5, C = 1.4: morb = −4(−0.02)(5)/(3×3.7) = 0.036; mspin,eff = −2[3(−0.046) − 2(−0.02)](5)(1.4)/3.7 = 0.37. The sum is 0.41 µB/Mn. Fig. 2(c) at 250 K, H∥c, 1.1 T reads 1.29 ± 0.1 µB/Mn, so XMCD gives about 0.32 of bulk. The 0.7 circular polarization is not said to be corrected; if it is not, the total is 0.41/0.7 = 0.59, still 0.46 of bulk. meff includes 7mT, so it is not mspin as the conclusion labels it. nh = 5 is assumed. No uncertainty.

**Literature.** Goering's abstract describes the jj-mixing correction for Mn [C-018]. Edmonds et al. (2005) obtained about 4.5 µB/Mn in (Ga,Mn)As with carefully prepared films [C-020].

**Alternatives.** Oxidized or magnetically dead surface; uncorrected polarization; background choice in the integrals; large mT term. None is tested.

**Standard practice.** Quote polarization-corrected values with uncertainties and check against bulk M. (P-4, P-19, P-20, P-22, P-23, P-24)

**Strongest reading.** A dichroism signal exists, giving these numbers for the probed surface under the stated assumptions; they are not established as bulk Mn moments.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(c,e,f), Sec. V; C-015
- **Would settle it:** Cleaved-surface XMCD at 5 T and low T, compared with M(H) of the same crystal.
- **Summary:** The arithmetic reproduces, but the total is about a third of bulk M at the same T and H; surface state, polarization correction and uncertainties are not given.

### C-03: SOC from the orbital ratio

**Claim (verbatim).** "The finite orbital-to-spin moment ratio revealed by XMCD suggests a significant role of spin–orbit coupling (SOC) in MgMn6 Sn6 ." (Abstract; Sec. V)

**Internal evidence.** Ratio 0.036/0.374 = 9.6%. q is a small plateau value of a noisy integral: a ±0.005 change in q (reviewer's assumed range) moves morb by ±25%. The ratio uses meff (with 7mT). The polarization factor cancels in the ratio.

**Literature.** Pal et al. infer an essential SOC role from magnetocrystalline anisotropy [C-002]. Zhang et al. use a ratio of about 0.22 in Fe3Sn2 as a calibration of SOC [C-010].

**Alternatives.** Surface Mn with different valence; integral background; mT in the denominator.

**Standard practice.** Uncertainty on q and a reference value for comparison. (P-9, P-19)

**Strongest reading.** SOC matters in MgMn6Sn6, mainly on the evidence of the anisotropy (B-02, FMR); the XMCD ratio is consistent with that but not a measure of it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V; C-002
- **Would settle it:** Ratio with uncertainty from a clean surface at saturation.
- **Summary:** A nonzero orbital moment and an SOC role are plausible and independently supported, but the 9.6% ratio is not established for bulk Mn and 'significant' has no stated scale.

### C-04: XMCD against magnetization

**Claim (verbatim).** "The total obtained effective moment (≈0.41 µB /Mn) for the studied MgMn6 Sn6 is slightly less than the value obtained from the isothermal magnetization data" (Sec. V)

**Internal evidence.** H∥c, 1.1 T: M(250 K) = 1.29 ± 0.1 against 0.41 (253 K); M(300 K) = 0.66 ± 0.1 against 0.26. The Discussion also says the moment 'agrees well with the magnetization data'. The geometry explanation does not help: at 250 K, 1.1 T is close to saturation (≈1.4 T) and M is already 1.29 of ≈1.6.

**Literature.** Fig. 2(c) is consistent with the saturation behaviour in [C-001].

**Alternatives.** Surface sensitivity (offered by the paper, untested); uncorrected polarization (factor 1.4).

**Standard practice.** State both numbers side by side. (P-24, P-5)

**Strongest reading.** XMCD moments are far below bulk magnetization at the same T and H.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(c), Sec. V
- **Would settle it:** State M at 253 K and 1.1 T and explain the factor.
- **Summary:** 0.41 µB/Mn is about a third of the 1.29 µB/Mn read from Fig. 2(c) at matching conditions; the later 'agrees well' statement fails the same way.

### C-05: 0.3 T and 300 K data

**Claim (verbatim).** "Lowering the field to 0.3 T at the same temperature further reduces the net moment to 0.32 µB /Mn (see SM, Fig.S4)." (Sec. V)

**Internal evidence.** No spectra in the main text. A fall from 0.41 to only 0.32 for a 3.7-fold lower field differs from the near-linear H∥c M(H) of Fig. 2(c), where 0.3 T at 250 K gives about a third of the 1.1 T value (about 0.44 against 1.30 µB/Mn).

**Literature.** Not applicable.

**Alternatives.** Remanent or surface contribution.

**Standard practice.** Show the spectra.

**Strongest reading.** None from the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V
- **Would settle it:** Fig. S4.
- **Summary:** The 0.3 T and 300 K spectra are only in the unavailable supplement.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
