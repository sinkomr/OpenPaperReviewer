# Group D: Variance and compressibility

### D-01: Low variance at high atom number and near 10

**Claim (verbatim).** "Both systems have a low variance for atom numbers greater than 20, but J⊥ /J∥ = 27 has an additional region of low variance, indicating half filling, around 9-12 atoms" (p. 4, Fig. 4(a))

**Internal evidence.** In Fig. 4(a), rows above 20 atoms are low (about 0.05-0.1) only for ε_j below a few J∥ and are about 0.2-0.25 for ε_j of 10-40 J∥. The intermediate region at 9-12 atoms is visible in the upper panel.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** The sentence may intend the trap centre only.

**Standard practice.** State the offset range (P-6).

**Strongest reading.** Near the trap centre the variance is low above 20 atoms, and J⊥/J∥ = 27 shows a second, weaker minimum at 9-12 atoms.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** Line cuts of Var(R) at fixed ε_j.
- **Summary:** Above 20 atoms the variance is low only at the smallest offsets; elsewhere it is near the maximum.

### D-02: Parameters of the density fit

**Claim (verbatim).** "The next step is to fit this density to determine the global chemical potential, µ, and temperature, T , for each atom number." (Sec. A V)

**Internal evidence.** Fig. S2(a) shows one good fit (8 atoms, T/J∥ = 7.9(2)). Fig. S2(b) gives only μ. No fit quality or T is given for the other atom numbers or for J⊥/J∥ = 1, where J∥ = J⊥ and the zero-tunnelling model is applied without comment. The model as written counts atoms per rung; the images count parity, which drops doubly occupied sites, and the text does not say whether the fitted occupation is parity-projected.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** At kBT well above J∥ the zero-tunnelling model may be adequate even for J⊥/J∥ = 1.

**Standard practice.** Report fitted parameters and the forward model including detection (P-5, P-10).

**Strongest reading.** An isolated-rung grand-canonical model fits the shown density profile and is used to assign μ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. A V; paper: Fig. S2
- **Would settle it:** T and fit residuals for every set, and the parity-projected occupation formula.
- **Summary:** One fit is shown; T for other sets and for J⊥/J∥ = 1, and the treatment of parity projection, are not stated.

### D-03: Compressibility as plotted

**Claim (verbatim).** "These datasets are then subsequently binned and differentiated with respect to µloc to determine the compressibility shown in Figs. 4(b) and 4(c)." (Sec. A V)

**Internal evidence.** The text defines κ = (1/n²) ∂n/∂μ with n the site density, and Fig. 4(b) plots κn² = ∂n/∂μ. Fig. S2(c) rises from n ≈ 0.02 to 0.80 between μ = -58 and 18 J∥, but the area under Fig. 4(b, upper) is about 1.6. Local slopes: S2(c) is about 0.011-0.016 per J∥ between -26 and 18 J∥; Fig. 4(b) reads 0.021-0.028. In the lower panel, S2(d) rises by about 0.9 while the area under the curve is about 1.8. The reference to a Fig. 4(c) is also wrong: there is none.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Fig. 4(b) may plot the derivative of atoms per rung (2n). The axis and text do not say so.

**Standard practice.** A derivative should integrate back to the density it came from (P-14).

**Strongest reading.** Fig. 4(b) shows the μ dependence of dn/dμ up to an overall factor of about 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); paper: Fig. S2(c); paper: Fig. S2(d)
- **Would settle it:** State the definition used, or rescale the axis.
- **Summary:** Fig. 4(b) is about twice the slope of the densities plotted in Fig. S2(c,d).

### D-04: Reduced compressibility at half filling

**Claim (verbatim).** "observe a reduced compressibility of the RMI close to µloc ≃ 0, at half filling (n = 0.5)" (p. 4, Fig. 4(b))

**Internal evidence.** Fig. 4(b, upper): maxima about 0.027 at μ ≈ -28 J∥ and 0.028 at +18 J∥, minimum 0.021 at about -9 J∥ (read ±0.001), a dip of about 23% and several error bars deep. The slopes of Fig. S2(c) show the same dip. The RMI shading is centred near -7 J∥, where the n = 0.5 guide line of Fig. S2(c) also crosses, so the dip is at half filling; "µloc ≃ 0" is loose by about 8 J∥.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** An isolated-rung estimate by this review (U = 109.6 J∥, J⊥ = 26.8 J∥) gives a dip in dn/dμ of about 20% at T = 7.9 J∥ and none at 12 J∥. This bears on the temperature (B-03), not on the measured reduction.

**Standard practice.** Quote the position and depth of the dip with uncertainties (P-4). Optional here.

**Strongest reading.** As written, with the dip centred near μ_loc ≈ -8 J∥.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); paper: Fig. S2(c)
- **Summary:** A dip of about 23% sits at half filling, near μ ≈ -8 J∥ rather than exactly 0.

### D-05: Incompressibility compared with the Mott insulator

**Claim (verbatim).** "we extracted the compressibility of the RMI and directly compared it with the Mott insulator, providing further evidence of its incompressible nature at fractional filling." (Conclusions, p. 5)

**Internal evidence.** The RMI minimum (0.021) is about 78% of the neighbouring maxima. For J⊥/J∥ = 1 the data on the Mott side stop at μ = 18 J∥, n ≈ 0.9, where the value is still about 0.026, above the RMI minimum. No Mott plateau is reached, so the two insulators are not compared in the incompressible regime. The upper panel does differ clearly from the lower one, which has a maximum where the upper has a dip.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** A thermal gas of isolated rungs shows a shallow dip from the level structure alone; this is the finite-temperature precursor of the RMI, not incompressibility in the zero-temperature sense.

**Standard practice.** Incompressibility is usually shown by a density plateau or a strong suppression relative to the compressible background (P-15).

**Strongest reading.** The compressibility of the strongly rung-coupled ladder is reduced near half filling, unlike the J⊥/J∥ = 1 ladder, consistent with a finite-temperature RMI precursor.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); paper: Fig. S2(d)
- **Would settle it:** Data at lower T showing a plateau in n(μ), or Mott-side data extending to larger μ.
- **Summary:** The RMI dip is shallow, and the J⊥/J∥ = 1 data never reach a compressibility below the RMI minimum on the Mott side.

### D-06: Behaviour of the weakly coupled ladder

**Check.** Fig. 4(b, lower) peaks at about -1 J∥ and falls on both sides. The overall scale carries the factor of D-03, which does not change the shape.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Summary:** The lower panel peaks near μ = -1 J∥ and falls on both sides.

### D-07: Similarity to earlier observations

**Claim (verbatim).** "similar to previous observations in the finite-temperature regime [36]" (p. 4)

**Internal evidence.** The paper gives no figure or number for the comparison.

**Literature.** [36] [C-002] (read as arXiv:1006.3799v2) reports parity-projected density and variance profiles of 2D Mott insulators, temperatures from them, and melting from incompressible to compressible with temperature. It was searched for a compressibility derivative and none was found.

**Alternatives.** The authors may mean the density profiles from which such a derivative could be taken.

**Standard practice.** Cite the specific curve compared (P-10).

**Strongest reading.** Ref. [36] observed finite-temperature Mott density profiles of the kind that imply such behaviour.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Name the figure of [36] meant.
- **Summary:** Ref. [36] shows in-trap density profiles and Mott melting, not a compressibility versus chemical potential for this regime.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
