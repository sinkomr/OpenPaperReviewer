# Group D: Photoelastic analysis

### D-01: Thickness change of order 1e-3

**Check.** Peak 3.1e-3, oscillatory part 1.3e-3 at 2.97 mJ/cm².

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Read from the model: 1–3e-3.

### D-02: Not thickness modulation alone

**Claim (verbatim).** "This comparison indicates that the large oscillation observed in Fig. 2 cannot be attributed to thickness modulation alone but instead originates from an enhanced strain-induced optical response." (p. 9)

**Internal evidence.** Estimate: ΔT/T ≈ 2k0·κ·Δd with k0 = 6.1e6 m⁻¹, Δd = 1.3e-3 × 28 nm = 0.036 nm, κ = 3–5 (assumed; not given) gives 0.13–0.22%, against 0.72% for No. 5. Interference factors are neglected.

**Alternatives.** Temperature-driven optical changes are in the subtracted background and do not oscillate.

**Strongest reading.** As written, for plausible optical constants.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 9; Fig. 2b
- **Summary:** A purely geometric change gives several times less than observed for plausible κ.

### D-03: Detection formula

**Claim (verbatim).** "Based on the theory of the photoelasticity33,50,51, the strain-induced transient differential transmission (see derivation in Supplemental Material S5) could be written as" (p. 9; Eq. (4); S5)

**Internal evidence.** The film phase is δ = k0·ñ·d, so dδ = k0(Δñ·d + ñ·Δd). S11 keeps only k0(∂ñ/∂η)∫η dz; the term k0·ñ1·∫η dz is absent, although p. 10 says the integral represents the thickness change. The interference prefactors of S12–S13 otherwise agree with a first-order perturbation calculation. Neglected geometric part relative to the third term: |ñ1|/|∂ñ/∂η| = 4–25% for |ñ1| = 1–6 (assumed).

**Reply from the paper.** S5 says Eq. (S13) was also derived by a Green-function and transfer-matrix route, and p. 10 says the third integral is the thickness change. Neither supplies the missing factor ñ1 in front of that integral.

**Literature.** Thomsen et al. [C-009] describe strain-induced optical changes; only the abstract was read, so the finding rests on the paper's own algebra.

**Alternatives.** The authors' coefficient could be read as absorbing ñ1 in the thickness term, but it does not in the two interface-reflection integrals.

**Standard practice.** P-10, P-11.

**Strongest reading.** Eq. (4) captures the photoelastic part; the geometric part is missing, which shifts the fitted coefficient by an amount set by ñ1, not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (4); S5 (S8–S13)
- **Would settle it:** Add the interface-displacement term, state ñ1 and n_substrate, and refit.
- **Summary:** Eq. (4) has the index change but not the optical path change from the moving film faces.

### D-04: One common coefficient

**Claim (verbatim).** "We perform a global fit to the data from films of different thicknesses, assuming a common, thickness-independent photoelastic coefficient" (p. 10; S6)

**Internal evidence.** At 2.97 mJ/cm² the 25 nm films give 1.33% (No. 4) and 0.72% (No. 5), a ratio of 1.86. The fit uses No. 2, 5, 7, 8 (three of them Mn3.1Sn0.9, one Mn2.98Sn1.02). No reason for choosing them is given. The 20 and 30 nm pairs agree to 5%.

**Reply from the paper.** The two 25 nm films differ in composition (S1), and one complex value fits the four chosen traces (Fig. 4a). But at 20 and 30 nm the two compositions agree, so composition alone does not explain No. 4.

**Alternatives.** Composition, thickness or optical constants may differ between films; No. 4 may be an outlier.

**Standard practice.** P-5, P-9: selection rule and fits to the other films.

**Strongest reading.** A common coefficient describes the four chosen films; the other films, above all No. 4, are not shown to share it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Fig. 4a; S1; S6
- **Would settle it:** Fit every film separately and report the spread; explain No. 4.
- **Summary:** Same-thickness films differ almost twofold in amplitude; the fit uses one of each thickness.

### D-05: Fit quality

**Claim (verbatim).** "Figure 4(a) shows the global fitting results for 20, 25, 30, and 40 nm films, demonstrating good agreement with the experimental results." (p. 10; Fig. 4a)

**Internal evidence.** The 20, 25 and 40 nm fits follow the data closely over the first cycles. At 30 nm the fit keeps oscillating (about −0.2% at 23 ps) while the data nearly stop (about −0.05%). Early features below 3 ps are not in the model. No residuals or goodness of fit are given.

**Strongest reading.** Good agreement for the first one or two cycles.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Show residuals and a goodness-of-fit measure per film.
- **Summary:** First cycle agrees; 30 nm departs after about 20 ps.

### D-06: Photoelastic coefficient

**Claim (verbatim).** "The photoelastic coefficient in Mn3Sn is determined to be 𝜕𝑛̃1 /𝜕𝜂33 ~ 23.9(±1.2) − 𝑖8.4(±1.4)" (p. 10; Fig. 4b; S6)

**Internal evidence.** S6: 1000 runs from perturbed initial guesses; their spread is the error bar. Eq. (S13) is linear in Re and Im of the coefficient: ΔT/T = 2[Re C·Re X − Im C·Im X]. Minimising a squared or absolute residual of a linear model is convex, so runs can differ only by optimiser tolerance or flat directions, not by measurement or model error. The error budget omits β (factor ≈1.2, C-04), the missing geometric term (D-03), film-to-film spread up to 1.9 (D-04), optical constants, absorptance, E and ν.

**Literature.** No independent measurement of this coefficient is cited.

**Alternatives.** Errors in strain amplitude scale the coefficient inversely.

**Standard practice.** P-2: an uncertainty propagated from the inputs; P-1: no code or residual definition.

**Strongest reading.** The effective coefficient at 1030 nm is of order 10–30 in magnitude for these films, with the strain taken from the authors' model. It is extracted at 2.97 mJ/cm², where the model film is partly above T_N.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S6; Eq. (S13); Fig. 2b; C-002
- **Would settle it:** Solve the linear fit directly, propagate input uncertainties and fit each film separately; or measure the strain independently.
- **Summary:** Size of order 10–30 is indicated; the quoted ±1.2 and ±1.4 are not an uncertainty of the value.

### D-07: Several times conventional materials

**Claim (verbatim).** "Mn3Sn possesses an unusually large near-infrared photoelastic coefficient, several times greater than those in conventional materials" (Abstract)

**Internal evidence.** Magnitudes from Fig. 4b: Mn3Sn 25.3, GaAs 18.7, Cr 7.0, black phosphorus 4.0, Ni 1.9. Ratios: 1.35, 3.6, 6.3, 13. Probe wavelengths are 410–830 nm against 1030 nm.

**Reply from the paper.** p. 10 narrows the comparison to 'conventional metals', for which the plotted ratios (3.6 for Cr, 13 for Ni) bear it out. The abstract, the claim judged here, says 'conventional materials', which takes in the GaAs point of Fig. 4b.

**Literature.** Values in refs [51]–[53] could not be checked: abstracts give no numbers [C-010, C-011, C-012], and [52] has an erratum.

**Alternatives.** Photoelastic coefficients depend strongly on photon energy, so a cross-material ratio at different wavelengths mixes material and wavelength.

**Standard practice.** P-7.

**Strongest reading.** The effective coefficient is larger than the plotted Cr and Ni values by a factor of a few or more, and comparable to the GaAs value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Tabulate the comparison values with wavelengths and sources, preferably near 1030 nm.
- **Summary:** Several times Cr and Ni as plotted, but only about 1.35 times GaAs, at other wavelengths.

### D-08: Sensitivity of electronic states

**Claim (verbatim).** "indicating a remarkable sensitivity of the electronic states to lattice distortions" (Abstract; p. 11)

**Internal evidence.** The inference rests on the coefficient and on its comparison. No spectral dependence or band calculation ties it to particular states.

**Literature.** Ref [57] is cited for a flat band near E_F; it was not opened.

**Alternatives.** A nearby interband resonance at 1.2 eV, common in metals, or an underestimated strain.

**Standard practice.** P-4, P-7.

**Strongest reading.** The 1030 nm optical constants of these films respond strongly to strain.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; p. 11
- **Would settle it:** Probe-wavelength dependence with a strained band-structure calculation.
- **Summary:** A large optical response to strain is indicated; its degree and electronic origin are not isolated.

## Group D summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04, D-06
- Registry changes made in this phase: none
