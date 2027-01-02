## Group E: Calculations, temperature fit and interpretation

### E-01: Dirac dispersion destroyed in the 2D model

**Check.** Fig. 5b shows hybridized bands near E_F, but a Dirac-like cone with a gap of about 0.2 eV near −1.4 eV and steep branches above it remain. The gap at the Dirac point is not at the Fermi level. Only graphene-projected weight is plotted. "Destroys" overstates; strong reconstruction near E_F is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b
- **Would settle it:** Unfolded bands with orbital weights.
- **Summary:** Bands near E_F are reconstructed; the cone itself persists.

### E-02: Dirac dispersion restored in 3D

**Check.** Fig. 5c shows near-linear branches crossing E_F, with a gap of about 0.24 eV at the Dirac point and a pocket at Γ. The number of Sr layers in the model is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.3, Fig. 5c
- **Would settle it:** The model structure and layer number.
- **Summary:** Linear branches return at E_F in an unspecified model; the cone stays gapped.

### E-03: Temperature dependence agrees with the anomaly

**Claim (verbatim).** "…the functional form of the temperature dependence of the magnetoresistance agrees with the chiral anomaly." (Abstract)

**Internal evidence.** The stated function, proportional to (T² + μ²/π²)⁻¹, goes to zero at high T. The red curve in Fig. 6b levels off at about 0.14. It is reproduced by a = 0.14 + 0.86·T0²/(T² + T0²), with T0 = μ/(πk_B) = 10.3 K for μ = 2.8 meV (0.84 at 5 K, 0.32 at 20 K). So a constant was fitted that the function does not contain. The text mentions "some residual contribution" but not that it is in the fit. No uncertainties are given. The coefficients come from B² fits that do not describe the data well (D-04).

**Literature.** In Li et al. [C-001] the (T² + μ²/π²) factor assumes the chiral chemical potential is much smaller than μ and T. Their conductivity also carries the chirality-changing time τV, whose temperature dependence the one-function fit ignores.

**Alternatives.** A constant plus a step-down in T0²/(T² + T0²) has three free numbers and fits many decreasing quantities, such as an interference correction that weakens as dephasing grows [C-006]. No competing form is tried.

**Standard practice.** Compare with at least one non-anomaly law and quote errors (P-18).

**Strongest reading.** a(T) is compatible with the anomaly form plus an added constant; this does not distinguish the anomaly from other origins.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6b and §3.2; C-001
- **Would settle it:** The fit without a constant, and with alternative forms, with parameter errors.
- **Summary:** The agreement needs an unstated constant and does not discriminate.

### E-04: a falls tenfold

**Check.** Digitized values in Fig. 6b run from 1.00 to 0.11 (75 K) and 0.16 (150 K): a factor of 6 to 9.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Would settle it:** Tabulated coefficients.
- **Summary:** The fall is six- to ninefold.

### E-05: Chiral chemical potential of 2.8 meV, against 9 meV in ZrTe5

**Claim (verbatim).** "The optimized value of 𝜇 is rather low, about 2.8 meV (cf. 9 meV in ZrTe5…)" (§3.2; the sentence before calls μ "the chiral chemical potential")

**Internal evidence.** The fit gives a temperature scale of 10 K.

**Literature.** In Li et al. [C-001], μ in this factor is the ordinary chemical potential; the chiral one is a separate symbol, μ5. Their numerical estimate uses μ ≈ 100 meV. No 9 meV was found in the preprint read; the published version was not opened.

**Alternatives.** If μ is the chemical potential, it should be the carriers' Fermi energy. From the 2D oscillation frequency (n ≈ 1.15×10¹³ cm⁻²) graphene's E_F is about 0.4 eV, over 100 times 2.8 meV; the 3D carriers are denser still. So the fitted scale cannot be the Fermi energy of the graphene carriers.

**Standard practice.** Compare the fitted μ with an independent Fermi energy (P-18).

**Strongest reading.** The fit has a crossover near 10 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 3a
- **Would settle it:** The source of the 9 meV figure and a Fermi energy for the carriers said to host the anomaly.
- **Summary:** The cited model's μ is not a chiral chemical potential, and 2.8 meV does not match the graphene carriers.

### E-06: A signature of the chiral anomaly

**Claim (verbatim).** "3D Gr/Sr/SiC exhibits a signature of the chiral anomaly" (Abstract; this entry judges the interpretation)

**Internal evidence.** A −0.5 % parallel-field MR at 9 T in one sample. Its field dependence is not B² (D-04) and its temperature fit does not discriminate (E-03). The non-anomaly 2D control shows a larger negative MR (D-03). No angular dependence, planar Hall effect or perpendicular data are shown. The geometry is a square four-contact sample, where current and field are not parallel everywhere. No Weyl or Dirac nodes or chirality source are identified in the sample. The conclusion says this is not proof; it still claims a signature.

**Literature.** The review [7] [C-004] treats angle dependence and tests against current artefacts as central. fcc Sr is predicted to have nodal lines near E_F without spin–orbit coupling [C-008], which keeps a topological origin conceivable for thick Sr but does not show it here.

**Alternatives.** Interference and roughness effects in parallel field [C-006]; negative longitudinal MR without Weyl nodes, shown for metals in the quantum limit [C-007], which these carrier densities are far from; field misalignment; current redistribution. Classical current jetting is unlikely: it sets in at μB of about 5–10 [C-005], and transport estimates from Rs and carrier density give μB below about 2 (below 1 for the 3D sample).

**Standard practice.** Angle maps, defined current path, geometry tests, thickness series (P-8, P-16, P-17).

**Strongest reading.** A small negative in-plane-field MR of unidentified origin.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4, 6, §2.2
- **Would settle it:** Angle-resolved MR on patterned bars showing a narrow maximum at B ∥ J that vanishes in thinner Sr.
- **Summary:** Nothing shown separates the anomaly from ordinary sources of negative parallel-field MR.

### E-07: The signature is in the built-in graphene

**Claim (verbatim).** "…the discovered signature of chiral anomaly in the built-in graphene…" (Abstract)

**Internal evidence.** The MR is a property of the whole stack. No gate, Sr-only film or channel-resolved analysis assigns it to graphene. The paper's own conclusion calls the mechanism of chiral imbalance unclear.

**Literature.** None supports the assignment.

**Alternatives.** The MR arises in the Sr layer, at an interface, or from parallel conduction (C-02).

**Standard practice.** Isolate the channel (P-6, P-9).

**Strongest reading.** The stack containing graphene shows negative MR.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: §3.2, §4
- **Would settle it:** A matched Sr film without graphene, or channel-resolved transport.
- **Summary:** No measurement locates the effect in graphene.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06
- Registry changes made in this phase: none
