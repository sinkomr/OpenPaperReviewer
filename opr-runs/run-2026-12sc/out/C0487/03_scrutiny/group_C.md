# Group C: Gap structure and pairing

### C-01: Gap models from specific heat

**Claim (verbatim).** "a mixed ‘s + s’-wave pairing model for RhGe4, whereas an ‘s + p’-wave model is favored for IrGe4, with the p-wave component estimated to be approximately 15.7%." (p. 15)

**Internal evidence.** Table S5: IrGe4 s+p has adj. R² 0.9995 and s+s 0.9994, the same number of parameters. RhGe4: single s 0.9989, s+s 0.9990 with a second gap of 0.0045 meV (0.02 kBTc) carrying 3.6 %; its s+p fit (11.3 % p weight) is worse (0.9980) than a single s gap. The fit curves in Fig. 4 overlap. The text also introduces a γres term that is not reported.

**Literature.** The cited method sums two independent gaps [C-016]; a weighted sum of an s-gap and a p-gap heat capacity is not by itself a parity-mixed state, for which the two spin-split bands have ψ ± d|g| [C-006].

**Alternatives.** Two s-wave gaps, an anisotropic single gap, or a residual non-superconducting or lower-Tc fraction.

**Standard practice.** Residuals, parameter uncertainties and an information criterion are needed to separate near-degenerate models (P-8, P-11).

**Strongest reading.** IrGe4 heat capacity is not described by one isotropic gap; a second, small or anisotropic, component of about 15 % improves the fit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S5, Fig. 4; C-006
- **Would settle it:** Fits with uncertainties and residuals on data to lower T, or a probe sensitive to spin parity.
- **Summary:** s+p and s+s fit equally well, so neither is selected.

### C-02: RhGe4 nodeless

**Check.** Δλ data (Fig. 5a) below Tc/3 fit T^3.5(2) (legend: 3.57), steeper than T or T²; Cel/T also tends to zero. Noise is about ±0.7 nm on a signal of a few nm and the base temperature is 0.13 Tc, which limits, but does not remove, the discrimination [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5a, 4a
- **Summary:** Two probes support a nodeless gap.

### C-03: Spin-split two-band fit

**Claim (verbatim).** "The optimal fit parameters, δ = 0.61 and ν = 0.158, reveal the dominant spin-triplet character and a significant difference in the density of states (DOS) between the two bands in IrGe4." (p. 18)

**Internal evidence.** The fit takes |g| = sin θ on a sphere. With ν = ψ/d = 0.158, ψ − d sin θ changes sign at sin θ = 0.158 (θ ≈ 9° and 171°), so band II has line nodes; the text calls it "the nodal band" without saying which kind. No parameter uncertainties or χ² are given, and the red curve lies close to the other good fits (Fig. 5d). The pure p-wave fit already reaches adj. R² 0.9991.

**Authors' reply considered.** SI p. 40 calls |g| = sin θ an effective model for qualitative analysis; the main text (p. 18) draws "dominant spin-triplet character" from it without that caveat.

**Literature.** For point group D3, g is αxx(kx, ky) plus αzz kz [C-007]; |g| = sin θ requires αzz = 0, which symmetry does not impose. The form used matches the in-plane g of the CePt3Si calculation [C-006].

**Alternatives.** Two s gaps (R² 0.9994) or a single anisotropic gap describe the data about as well, with no triplet component.

**Standard practice.** Fit with the symmetry-allowed g and show degeneracies between ν and δ (P-11, P-12).

**Strongest reading.** A parity-mixed model of this form can reproduce ρs(T) of IrGe4.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S6, Fig. 5d; C-006; C-007
- **Would settle it:** Refit with αzz free and report the covariance of ν, δ, Δ.
- **Summary:** A good fit of one non-unique model, with a g-vector not dictated by D3, does not show triplet dominance.

### C-04: RhGe4 described by a singlet state

**Claim (verbatim).** "For RhGe4, both specific heat and superfluid density are well described by a fully gapped spin-singlet state." (p. 20)

**Internal evidence.** Single-gap s fits reach adj. R² 0.9989 for both probes (Tables S5, S6). The low-T Δλ gap (1.11 kBTc) is below the full-range fit (1.67 kBTc), which the SI itself attributes to possible anisotropy or multiple gaps.

**Literature.** Heat capacity and penetration depth probe gap magnitude, not spin state.

**Alternatives.** A mixed state with a small triplet part would look the same.

**Standard practice.** P-11.

**Strongest reading.** The data fit a nodeless s-type gap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Tables S5, S6
- **Summary:** Good fits as stated; they do not prove singlet pairing.

### C-05: SOC raises the triplet part

**Claim (verbatim).** "both experimental approaches consistently point to the same conclusion: the larger spin-triplet component in IrGe4 compared to RhGe4 can be attributed to the increase in atomic number upon substituting Rh with Ir, which enhances the strength of ASOC." (p. 20; Abstract: "the enhancement of spin–orbit coupling (SOC) leads to the emergence of mixed parity pairing")

**Internal evidence.** The two approaches do not agree. Heat capacity s+p: p weight 11.3 % (RhGe4) and 15.7 % (IrGe4), a difference of 4 points with no uncertainties. Superfluid density s+p: p weight 0 (RhGe4) and 71 % (IrGe4). Neither fit weight is a triplet fraction. The RhGe4 heat-capacity s+p fit (0.9980) is worse than a single s gap (0.9989). No ASOC splitting is computed or compared.

**Literature.** Earlier dHvA work reports ASOC-split Fermi surfaces for these compounds [C-001]; it does not report pairing symmetry.

**Authors' reply considered.** Both probes put the p weight higher in IrGe4, and dHvA shows split Fermi surfaces (p. 20). The first is a fit weight without uncertainty; the second shows ASOC, not triplet pairing.

**Alternatives.** Ir and Rh also differ in Tc (1.1 vs 2.6 K), Fermi surface, disorder and specimen quality; two compounds cannot isolate SOC.

**Standard practice.** A SOC series, or a spin-sensitive probe (P-6, P-11).

**Strongest reading.** IrGe4 departs more from a single isotropic gap than RhGe4 does, and Ir has the stronger SOC.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01, C-03
- **Basis:** paper: Tables S5, S6, pp. 15, 20
- **Would settle it:** Spin susceptibility (NMR Knight shift or μSR) through Tc on both, or a Rh1−xIrx series.
- **Summary:** The triplet fractions are not established and the two probes disagree.

### C-06: Clear evidence of s+p in IrGe4

**Claim (verbatim).** "IrGe4 shows clear evidence of mixed s+p-wave pairing, enhanced by strong spin–orbit coupling." (Conclusions)

**Internal evidence.** IrGe4 data reject a single isotropic gap (adj. R² 0.985 for heat capacity, 0.990 for ρs). They do not select s+p over s+s (0.9995 vs 0.9994; 0.9997 vs 0.9994). The low-T exponent 2.3 is called inconclusive by the paper itself, and the paper notes that more sensitive probes would be more definitive (p. 16).

**Authors' reply considered.** p. 18 says the two-gap s model remains inconsistent, and the Fig. 5d inset shows it above the data near 0.15–0.35 K, where s+p follows better. The misfit is of order 0.01 in ρs, is against one s+s parameter set, and does not test anisotropic s-wave; heat capacity does not separate the two. It favours s+p over that fit, not parity mixing.

**Literature.** Parity mixing is allowed without inversion symmetry [C-007]; allowed is not observed. Line nodes in Li2Pt3B were identified from a clear linear Δλ(T), which is absent here [C-007].

**Alternatives.** Multigap s-wave; anisotropic s-wave; disorder or second surface-layer effects (the S1 transition in Fig. 5b is visibly broader than S2).

**Standard practice.** P-6, P-11.

**Strongest reading.** IrGe4 does not have a single isotropic gap; the data are compatible with, among other models, s+p.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Tables S5, S6, Fig. 5, pp. 16–17; C-007
- **Would settle it:** A probe of the spin state, or a test that s+s fails significantly, on data with quantified errors.
- **Summary:** Adjusted R² barely separates s+p from two s gaps, and neither probe determines parity.

### C-07: Two-gap values in the SI

**Check.** Table S6 gives Δ = 0.120 and 0.175 meV, weights 0.26 and 0.74. With kBTc = 0.0948 meV these are 1.27 and 1.85 kBTc, not 2.85. Recomputing ρs (Phase 7): the tabulated pair departs from the paper's s+p curve by 0.12 rms and cannot have adj. R² 0.9994; 1.27 and 2.85 kBTc (0.270 meV) give 0.007 rms. So the text is right and the table entry 0.175 meV is wrong (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI p. 40; Table S6; Fig. 5d
- **Would settle it:** Correct the 0.175 meV entry in Table S6.
- **Summary:** The text values reproduce the reported fit quality; the Table S6 entry appears to be a misprint.

### C-08: Slight discrepancies between probes

**Claim (verbatim).** "the fitted parameters obtained from the s+p model exhibit slight discrepancies between the specific heat and superfluid density measurements." (p. 20)

**Internal evidence.** Table S5: s 0.843, p 0.157 (Δ = 0.208, 0.242 meV). Table S6: s 0.29, p 0.71 (Δ = 0.168, 0.341 meV). The dominant component is reversed.

**Literature.** No outside source needed.

**Authors' reply considered.** The paper reports the discrepancy, explains it (p. 20), and both probes give IrGe4 more p weight than RhGe4. None of this makes a reversal from 16 % to 71 % "slight".

**Alternatives.** The explanation offered (lower T in TDO; Fermi-velocity weighting) is not tested; a weight change from 16 % to 71 % would need a large velocity ratio that is not estimated.

**Standard practice.** A joint fit of both data sets (P-11).

**Strongest reading.** The two probes give different weights.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables S5, S6
- **Would settle it:** A joint fit with Fermi velocities from the band calculation.
- **Summary:** The weights differ by a factor of about 4.5 and reverse the majority component.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: C-07 and C-08 added
