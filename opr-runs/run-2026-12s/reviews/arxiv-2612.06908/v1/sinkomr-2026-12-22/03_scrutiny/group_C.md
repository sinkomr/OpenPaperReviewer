# Group C: Series model, conductivity and limits

### C-01: Film adds thermal resistance

**Check.** Fig. 3a rises monotonically in both series (a: 14.2, 21.9, 27.6 m² K GW⁻¹). Interlayer variation could contribute part of the small c-series rise (2.9 m² K GW⁻¹) but not the a-series rise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Resistance rises with thickness in both series, most clearly for the amorphous films.

### C-02: Zero-thickness conductance is twice as high for a-SrTiO3

**Internal evidence.** Intercepts of Fig. 3a: c 14.4 and a 6.5 m² K GW⁻¹, i.e. 69 and 154 MW m⁻² K⁻¹, matching the text. For a-SrTiO3 the intercept is 2R(2) − R(4). With resistance errors of about 0.54 and 0.78 m² K GW⁻¹ (from the Fig. 2 bars), the intercept is 6.5 ± 1.3, i.e. about 128–192. No uncertainty is stated.

**Alternatives.** The series model assigns every difference between samples to d/κ or to one common intercept. An interlayer of 1–2 nm (A-03) that differs between the 2 and 4 nm films shifts the intercept by twice the 2 nm error and once the 4 nm error. The c films were also annealed at 490 °C and the a films grown at 150 °C, so their interlayers may differ for reasons unrelated to SrTiO3 order.

**Standard practice.** At least three thicknesses in the fitted phase and a propagated uncertainty (P-1, P-11).

**Strongest reading.** Within a model with common interfaces, the a-series extrapolates to a smaller zero-thickness resistance than the c-series. The factor of about two is not established with stated precision.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b, Sec. 2.3
- **Would settle it:** A third fully amorphous thickness, interlayer thickness for each sample, and a fit uncertainty.
- **Summary:** The amorphous value is a two-point extrapolation without uncertainty that presumes identical interfaces at 2 and 4 nm.

### C-03: Gd=0 comparable to Al/oxide/Si values

**Check.** Only the abstract of ref. 16 was reachable [C-006]; it does not give these numbers. Taking them as quoted, the a-SrTiO3 value (~150) is close to them but the c-SrTiO3 value (~70) is 37–52% below, so "comparable" fits only the former.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3; C-006
- **Would settle it:** The values in ref. 16.
- **Summary:** The cited numbers could not be read; in addition, about 70 is well below all three.

### C-04: Higher a-SrTiO3 Gd=0 attributed to bonding and anharmonicity

**Internal evidence.** No measurement of bonding or anharmonicity.

**Literature.** El Hajj et al. [C-007] find higher conductance for Au on amorphous than on crystalline Si and SiO2 in molecular dynamics and attribute it to bonding and anharmonicity. That is a different metal, different materials and a simulation. Fabian and Allen (refs. 18, 19) were not opened.

**Alternatives.** Different interlayers from the two growth and anneal histories (A-03); uncertainty of the two-point intercept (C-02). Nothing excludes either.

**Strongest reading.** A candidate explanation by analogy. Minor: Sec. 2.3 words it as a suggestion ("may promote inelastic phonon transmission"), and the Conclusions (Sec. 3) report only the higher conductance, with no mechanism, so no conclusion rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3; C-007
- **Would settle it:** Interlayer characterization of both series, or an interface simulation for Pt/SrTiO3 and SrTiO3/Si.
- **Summary:** Neither bonding nor anharmonicity was measured or computed for these interfaces, and interlayer differences are not excluded.

### C-05: c-SrTiO3 conductivity about 2 W/mK

**Internal evidence.** Three-point fit of Fig. 3a: slope 0.46 m² K GW⁻¹ nm⁻¹, κ = 2.15 (the figure shows 1.97). The 2–4 nm pair gives 1.33 and the 4–8 nm pair 2.86. The total rise is only 2.9 m² K GW⁻¹, comparable to a few error bars.

**Strongest reading.** κ of order 2 W m⁻¹ K⁻¹, uncertain by several tens of per cent. Headline is set to no: c-SrTiO3 is the reference series, and the title and conclusions rest on the amorphous value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a,c
- **Would settle it:** Fit uncertainty, or thicker crystalline films.
- **Summary:** The fit gives about 2 but with no uncertainty, and pairs of thicknesses give 1.3 to 2.9.

### C-06: c-SrTiO3 reduction is due to boundary scattering

**Internal evidence.** None beyond the low value. A constant κ is assumed in the series fit, so no thickness dependence of κ is extracted.

**Literature.** Ref. 20 computes thermal conductivity of silicon [C-013]; it does not address SrTiO3. Grain-size-dependent reduction in SrTiO3 films is reported [C-014] (3.7 and 4.9 W m⁻¹ K⁻¹ at about 30 and 88 nm grains).

**Alternatives.** Defects or off-stoichiometry in MBE films grown at 380–490 °C would also lower κ; stoichiometry is not reported.

**Strongest reading.** Boundary scattering is a likely contributor. Headline is set to no: it is a side explanation for the reference series.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4; C-013; C-014
- **Would settle it:** A thickness series reaching the size where κ changes, plus film stoichiometry.
- **Summary:** Size-effect suppression is plausible and known for SrTiO3 films, but the cited paper treats silicon and no test is made here.

### C-07: a-SrTiO3 conductivity about 0.26 W/mK

**Internal evidence.** R(2) = 14.2, R(4) = 21.9 m² K GW⁻¹ (Fig. 3a): κ = 2 nm / 7.7 m² K GW⁻¹ = 0.26. The arithmetic is right. A line through two points has no residual. Propagating the Fig. 2 error bars as independent gives ΔR = 7.7 ± 0.95, so κ ≈ 0.23–0.30; this excludes interlayer and thickness variation. The excluded 8 nm point (27.6) lies about 9.7 below the line (37.3). Including it gives κ ≈ 0.47; the 4–8 nm pair gives 0.67.

**Alternatives.** The 8 nm film is reported as partly crystalline (A-02), a fair reason to exclude it, but S2 is not available and the exclusion leaves no third point. A 1 m² K GW⁻¹ interlayer difference between the 2 and 4 nm films changes κ by about 15%. Film thicknesses appear to be nominal.

**Standard practice.** Three or more amorphous thicknesses, measured d, propagated uncertainty (P-1, P-11).

**Strongest reading.** The 2 and 4 nm films imply an incremental conductivity of about 0.26 W m⁻¹ K⁻¹ if their interfaces are identical and d is as nominal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a,c
- **Would settle it:** Fully amorphous films at three or more measured thicknesses.
- **Summary:** The value is the slope between two films, with no uncertainty and no test of linearity or of common interfaces.

### C-08: Among the lowest values reported

**Check.** Fig. 5 of ref. 21 shows a-GeTe near 0.2 [C-008]; ref. 22 reports 0.23 ± 0.023 [C-009]. Both are below 0.26, so "among the lowest" is fair if the value holds (C-07).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-07
- **Basis:** C-008; C-009; paper: Fig. 3a
- **Would settle it:** As for C-07.
- **Summary:** Both cited values check out; the ranking inherits the unstated uncertainty of the 0.26.

### C-09: Quasi-ballistic transport negligible, shown by linearity

**Internal evidence.** The a-SrTiO3 fit uses the 2 and 4 nm films only (Fig. 3 caption), so no linearity is observed.

**Literature.** Ref. 23 [C-019], opened as its arXiv version, finds thermal resistance nearly linear in thickness for sputtered a-Ge (4–90 nm) and a-Si (3–400 nm), as the paper says. A Publisher's Note exists for the journal article (APL Mater. 10, 069901); it was not read.

**Alternatives.** Short mean free paths in an amorphous oxide make negligible ballistic transport plausible, but that is a prior expectation, not this data.

**Strongest reading.** The assumption is supported by analogy with a-Si and a-Ge films; the a-SrTiO3 data do not test it. Minor: the analogy stands on a verified source and no conclusion changes if the first reason is withdrawn; the two-film weakness of the value itself is counted under C-07 and C-12.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a and caption; C-019
- **Would settle it:** Three or more amorphous thicknesses showing a linear resistance.
- **Summary:** The cited a-Si and a-Ge linearity is real; the a-SrTiO3 half is empty, since two fitted points are linear by construction.

### C-10: Cahill minimum is 0.94 W/mK

**Check.** Recomputed with n = 6.31e28 m⁻³ and 0.7 × (7.9, 4.9, 4.9) km s⁻¹ (velocities assumed by this review): κmin = 0.97, within 3%. The factor 0.7 has no stated source; see C-12 for its effect.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.4 equation
- **Summary:** Recomputation with literature-typical crystalline velocities gives 0.97.

### C-11: Diffuson limit is 0.59 W/mK

**Check.** Same inputs as C-10: κdiff = 0.60 (Debye temperature 490 K). The ratio κdiff/κmin = 0.63 agrees with the "about 37% lower" stated in the introduction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.4 equation
- **Summary:** Recomputation gives 0.60.

### C-12: a-SrTiO3 lies below both minimum-conductivity models

**Internal evidence.** 0.26 against 0.94 and 0.59.

**Alternatives.** The sound-velocity factor does not overturn it: by this review's recomputation even 0.3 × the crystalline velocity gives κmin = 0.46 and κdiff = 0.29. The measurement side is weaker: reaching 0.59 requires the 2–4 nm resistance step to be 3.4 rather than 7.7 m² K GW⁻¹, a 4.3 m² K GW⁻¹ interface mismatch (several nm of SiOx-like material, more than the reported 1–2 nm interlayer). Film density and stoichiometry are not measured; the density range cited [C-003] is from 97–248 nm off-stoichiometric films.

A fit through all three amorphous-series points (κ ≈ 0.47) would still lie below both estimates; only the 4–8 nm pair (0.67), which rests on the partly crystalline film, exceeds κdiff.

**Standard practice.** A claim below accepted minima needs a multi-thickness series with uncertainties (P-5).

**Strongest reading.** An incremental conductivity below both estimates is indicated by the 2 and 4 nm pair; it is not yet established with an error bar.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, Fig. 3a
- **Would settle it:** Multi-thickness a-SrTiO3 series with uncertainty, and measured density and sound velocity.
- **Summary:** The inequality survives the assumed inputs but rests on a two-film slope with untested interface equality.

### C-13: 2 and 4 nm effective values lie below the limits

**Internal evidence.** The paper does not state how the "effective values" for the 2 and 4 nm films are obtained. Read as d·Geff (computed by this review), they are 0.14 and 0.18 W m⁻¹ K⁻¹ for the 2 and 4 nm a films. The numbers are below 0.59. The same quantity is 0.14, 0.24 and 0.44 for the 2, 4 and 8 nm c films, all below 0.59 too. It therefore measures mostly interface resistance at these thicknesses.

**Alternatives.** Interface resistance explains a small d·Geff without any unusual film property.

**Strongest reading.** The stack-level ratio is small; this says nothing by itself about the film against a bulk minimum. The other reading is that the sentence means the 0.26 slope value from these two films, which is C-12. Headline is set to no: an introductory restatement whose conclusion is carried by C-12. Minor: Sec. 2.4 and the Conclusions make the comparison with the slope value only, so clarifying this sentence changes no conclusion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d, Sec. 2.4
- **Would settle it:** Drop the effective-value comparison, or subtract interface resistances measured independently.
- **Summary:** The per-film "effective values" are undefined; read as d·Geff they include both interface resistances, and crystalline films also fall below both limits.

### C-14: Disorder and confinement strongly suppress transport

**Internal evidence.** The a-series slope is about eight times the c-series slope, which supports suppression by disorder.

**Alternatives.** Confinement would make κ depend on thickness; the paper instead argues the resistance is linear and quasi-ballistic effects negligible (C-09). No thick a-SrTiO3 reference exists.

**Strongest reading.** Amorphization strongly lowers the through-film conductivity. A confinement contribution is not shown. Minor: the Abstract and Conclusions (Sec. 3) do not claim a confinement effect, and Sec. 2.4 offers network and density changes instead, so every conclusion stands without it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Sec. 2.4
- **Would settle it:** A thick (tens of nm) amorphous film from the same process.
- **Summary:** The crystalline-amorphous contrast supports a disorder effect; no evidence bears on confinement in the amorphous films.

### C-15: Density ratio 0.75 is at the upper end of measured values

**Check.** Ref. 24 reports 3.70–3.85 g cm⁻³ for as-deposited amorphous layers [C-003]; 3.85/5.13 = 0.75. Those layers were 97–248 nm thick with Sr/Ti of about 1.9 or 0.8, and the source attributes the low density mainly to microporosity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** The source reports these densities; its films are off-stoichiometric, which limits transfer to the present films.

### C-16: Other amorphous materials are not below their limits

**Check.** Table S2 is unavailable. For GeTe, ref. 21 shows data near 0.2 against its plotted κmin of about 0.35, with error bars that reach it [C-008].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.4
- **Would settle it:** Table S2.
- **Summary:** The table is not supplied.

### C-17: Amorphous Si below the Cahill minimum has been reported

**Check.** Ref. 26 abstract [C-004]: down to 0.67 W m⁻¹ K⁻¹ at 300 K, about 33% below the Cahill–Watson–Pohl value, attributed to undercoordinated sites.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** The abstract reports 0.67 W/mK, about 33% below that benchmark.

### C-18: Anharmonicity may explain the low conductivity

**Internal evidence.** None; Sec. 2.4 says "the anharmonicity of a-SrTiO3 was not examined directly in this work".

**Literature.** Ref. 11 gives computed structural changes; the quoted 49% and 28% coordination reductions were not verified (abstract only) [C-005].

**Alternatives.** Lower density and velocity with diffuson-like transport; film porosity or off-stoichiometry.

**Strongest reading.** A stated, untested hypothesis. Minor because the limitation is stated and the conclusions do not rely on it. Headline is set to no for the same reason: it is hedged speculation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.4; C-005
- **Would settle it:** Temperature-dependent κ, vibrational spectroscopy or anharmonic simulations.
- **Summary:** A hypothesis by analogy; the paper states that anharmonicity was not examined.

## Group C summary

- Verdicts: 5 Supported, 9 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
