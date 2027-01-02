# Group C: anomalous Hall conductivity

### C-01: calculated σxy(E, θ)

**Claim (verbatim).** "The AHC as a function of the canting angle is reported in Fig. 3." (p. 3)

**Internal evidence.** Fig. 3 gives values up to about 2600 Ω⁻¹cm⁻¹. At θ = 0 and −0.1 eV it reads about −1470 ± 50, while Fig. 4b gives about −1680 ± 30 for the same quantity. No k-mesh, broadening, temperature or convergence test is given.

**Literature.** For MnTe, Gonzalez Betancourt et al. calculate about 300 S/cm only deep in the valence band and about 1 S/cm (0.1–10) for EF 20 meV below the edge [C-001].

**Alternatives.** Insufficient k-sampling near small gaps, or a Wannier model that does not keep the symmetries, could give large values; neither is tested.

**Standard practice.** P-14, P-19: not met in the main text.

**Strongest reading.** The paper's model gives these curves; their accuracy cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4b; C-001
- **Would settle it:** the method supplement, convergence tests, and σxy(E) from the DFT-Wannier Hamiltonian alongside the model.
- **Summary:** No method or convergence information, and Figs. 3 and 4b differ at θ = 0.

### C-02: which peak is NL1

**Claim (verbatim).** "A peak at 1.6 eV below the top valence band is associated with NL1, as confirmed by our analysis of the Berry curvature." (p. 3)

**Internal evidence.** Fig. 3 spans −0.54 to +0.04 eV. Its large peak is at about −0.21 eV. It shows nothing at −1.6 eV, nor the "another peak located at 0.9 eV" of the next sentence. NL1 lies at −1.50 to −1.72 eV (Fig. 2), so it cannot be the −0.21 eV peak. The Berry-curvature analysis is not shown.

**Literature.** Not needed.

**Alternatives.** The text may describe an earlier version of Fig. 3 with a wider axis; the paper does not say.

**Standard practice.** P-15, P-16.

**Strongest reading.** A peak may exist at −1.6 eV outside the plotted range. Nothing shown conflicts with it, and nothing shown establishes it or ties it to NL1.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3 text, Fig. 3 axis, Fig. 2 energies
- **Would settle it:** σxy(E) down to −2 eV with the Berry curvature mapped at the peak energies.
- **Summary:** The plotted range and peak position do not contain the peaks the text describes.

### C-03: nodal lines cause the observed AHC

**Claim (verbatim).** "these nodal lines give rise to the large AHC observed experimentally" (Abstract)

**Internal evidence.** Three points, each from the paper's numbers. (1) Energy: σxy is evaluated at −0.1 eV (Fig. 4b), and NL1 lies 1.4–1.6 eV below that. The intrinsic Hall conductivity carries the factor f(εn) − f(εn′) [C-007, Eq. (1.2)], so the coupling between the two crossing bands cancels wherever both are occupied, which is the case at the loops. NL2, at −1.05 to −1.45 eV and absent at θ = 0, is likewise far below. (2) Canting: σ^AM falls from about −1440 to about 0 between θ = 10⁻³ and 10⁻² degrees (Fig. 4b), while NL1 survives to 10–20°. (3) No Berry-curvature map connects σxy to the loops.

**Literature.** The measured σxy in MnTe films is at most about 0.10 S/cm saturated and 0.026 S/cm spontaneous [C-001]; Chen et al. quote about 0.02 S/cm [C-008]. The calculated 1470 S/cm at −0.1 eV is more than 10⁴ times larger. The comparison at −0.1 eV follows the paper's stated "experimental value". At −0.02 eV, the position inferred for the measured films, the θ = 0 curve of Fig. 3 reads about −150 Ω⁻¹cm⁻¹, still about 10³ times the measured value (150/0.10 = 1500). Gonzalez Betancourt et al. find that a calculation with EF about 20 meV below the edge, with broadening, reproduces the measured scale [C-001].

**Alternatives.** The observed AHC follows from Berry curvature of states near the valence-band top [C-001]; weak ferromagnetism and surface states are also discussed in the literature the paper cites. None is excluded.

**Standard practice.** P-12, P-18, P-19: not met.

**Strongest reading.** The model has crossings deep in the valence band, and a large σxy near the band top whose origin is not identified.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1–4; C-001; C-007
- **Would settle it:** a band- and k-resolved Berry curvature decomposition at the experimental EF, compared with the measured σxy.
- **Summary:** Crossings 1.5 eV below the Fermi level cannot produce the Hall response there, and the calculated size is far from experiment.

### C-04: huge AHC up to room temperature

**Claim (verbatim).** "Altermagnetic α-MnTe exhibits huge anomalous Hall conductivity (AHC) up to room-temperature" (Abstract)

**Internal evidence.** No measurement or number is given.

**Literature.** The first observation reports σxy of order 0.01–0.1 S/cm, falling to about zero at 300 K [C-001]; Chen et al. call the experimental signal weak, about 0.02 S/cm [C-008].

**Alternatives.** "Huge" may refer to the calculated value; the sentence states a property of the material.

**Standard practice.** P-14.

**Strongest reading.** A spontaneous AHE is observed below the Néel temperature near 300 K; it is small.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-008
- **Would settle it:** a cited measurement with a large σxy.
- **Summary:** An AHE is observed, but the measured σxy is small, not huge, and nearly zero at 300 K in the source.

### C-05: NL1 dominates, kz = 0 negligible

**Claim (verbatim).** "The largest contribution to the AHC is provided by NL1, whereas the contribution from the kz = 0 plane is negligible" (p. 3)

**Internal evidence.** No kz-resolved or energy-window-resolved figure. Attribution to NL1 at these energies meets the occupation argument of C-03.

**Literature.** None.

**Alternatives.** Curvature elsewhere on the kz = π/c plane, from partly occupied bands near A, could dominate without involving NL1.

**Standard practice.** P-16, P-18.

**Strongest reading.** Possibly a plane-resolved result that is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; C-007
- **Would settle it:** σxy resolved in kz and in k around the loops.
- **Summary:** No decomposition is shown.

### C-06: AHC falls with increasing magnetization

**Claim (verbatim).** "The AHC decreases with increasing net magnetization" (p. 4)

**Internal evidence.** Fig. 4b: σ^AM + σ^FM at −0.1 eV goes from about −1680 (θ = 0) to −1320 (10⁻³°), −650 (10⁻²°) and −140 (10⁻¹°) Ω⁻¹cm⁻¹; above that it stays small but is not monotonic.

**Literature.** Not needed.

**Alternatives.** Numerical effects (C-01).

**Standard practice.** P-19.

**Strongest reading.** In this model |σxy| drops over the first three decades of θ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4b shows the drop within the model, whose accuracy is judged in C-01.

### C-09: the fall is caused by NL1 disappearing

**Claim (verbatim).** "as a result of the disappearance of NL1, which is responsible for the large AHC." (p. 4)

**Internal evidence.** In Fig. 4b the drop is essentially complete by θ = 10⁻¹ degrees, and σ^AM is gone by 10⁻² degrees. NL1 gaps at about 20° (dashed line, Fig. 4b) and survives at 10° (Fig. 2c). The effect precedes its stated cause by a factor of 10² to 10³ in angle.

**Literature.** Not needed.

**Alternatives.** Changes of curvature in small gaps near the band top, or a numerical effect; neither is examined.

**Standard practice.** P-15, P-18.

**Strongest reading.** None for the causal link.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 4b
- **Would settle it:** σxy and the gaps that carry it on a fine θ grid from 10⁻³ to 10⁻¹ degrees.
- **Summary:** The AHC collapses long before NL1 gaps out.

### C-07: altermagnetic against ferromagnetic part

**Claim (verbatim).** "the altermagnetic contribution dominates at small canting angles, while the ferromagnetic contribution becomes sizeable for larger values." (Abstract)

**Internal evidence.** Eq. (1) is the even/odd split in M. Fig. 4b: σ^AM dominates for θ ≤ 10⁻³ degrees. At 10⁻² degrees σ^AM ≈ 0 and σ^FM ≈ −650. "Small" therefore excludes part of the experimental range, including the 0.01° of ref. [50]. A change of the even-in-M part from −1440 to 0 under a canting of order 10⁻⁴ rad is not explained. Decade-spaced points do not locate the crossover.

**Literature.** The even/odd split is that of Šmejkal et al. [C-006].

**Alternatives.** Numerical noise or broadening; not tested.

**Standard practice.** P-15, P-19.

**Strongest reading.** In this model σ^AM dominates only below about 10⁻³ degrees.

**Defence pass.** p. 4 states a range ("σ^AM … dominates at the angles 10⁻⁴–10⁻³"). The abstract and conclusions drop it and say only "small", while p. 2 puts the expected canting at up to 0.03 and Fig. 4b has σ^AM ≈ 0 from 0.01°. The headline statement therefore holds only in the narrower form.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-003; C-006
- **Would settle it:** a fine θ grid with convergence tests.
- **Summary:** Holds only up to about 0.001°; the part vanishes by 0.01°, inside the expected canting range.

### C-08: numerically stable, DFT-accurate method

**Claim (verbatim).** "the method developed here enables numerically stable calculations for magnetic systems with DFT accuracy." (p. 4)

**Internal evidence.** No benchmark against DFT is shown; the description is in the missing supplement and a code with no URL [74].

**Literature.** Ref. [73] was not opened.

**Alternatives.** Not assessable.

**Standard practice.** P-2.

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, ref. [74]
- **Would settle it:** the supplement, the code and a band-by-band comparison with DFT.
- **Summary:** The method and its validation are not available.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: C-06 split into C-06 (the fall) and C-09 (its cause)
