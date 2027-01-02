# Group E: Quantum oscillations and thermal conductivity

### E-01: Single-frequency SdH oscillations

**Check.** Fig. 3D shows oscillations in B∥E and Fig. 9A is fitted by one frequency of 5.3 T. With TD=27 K only a few periods are visible, so close frequencies could not be resolved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Fig. 9A
- **Summary:** One frequency describes the second-derivative signal; the 'most likely' origin is hedged.

### E-02: Cyclotron mass 0.029 m0

**Claim (verbatim).** "The obtained value of the cyclotron effective mass m∗ from fitting the thermal damping term is (0.029+/-0.003) m0" (Results, p20)

**Internal evidence.** Fig. 9 uses m*=0.025 m0, TD=27 K, δ=0.199, which match neither m*=0.029 nor δ=0.130/−0.125 in the text. eτ/m with τ=44 fs and 0.029 m0 gives 0.27 m²/Vs, not 0.35 (which needs 0.022).

**Literature.** None.

**Alternatives.** Fig. 9 may use rounded or refitted values.

**Standard practice.** P-2, P-7.

**Strongest reading.** A mass of roughly 0.02–0.03 m0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7C, Fig. 9, p. 20
- **Would settle it:** One mass used throughout, with the fit field stated.
- **Summary:** The same data are fitted elsewhere with 0.025, and the quoted mobility implies 0.022.

### E-03: Landau-level width 7 meV

**Claim (verbatim).** "From the Heisenberg uncertainty principle ∆E · τq ≥ 2h̄ we obtain the resulting width of the Landau level ∆E = 7 meV." (Results, p20)

**Internal evidence.** 2ħ/τ = 2×6.58×10^-16 eV s / 4.4×10^-14 s = 30 meV. 7 meV corresponds to ħ/2τ = 7.5 meV. For comparison the Landau spacing ħeB/m* at 5 T is about 20 meV.

**Literature.** None.

**Alternatives.** A different relation was used than written.

**Standard practice.** P-7.

**Strongest reading.** Level broadening is comparable to level spacing near 5 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 20
- **Would settle it:** Correct the relation or the number.
- **Summary:** The stated relation with τ = 44 fs gives 30 meV.

### E-04: Maslov indices from fan plots

**Claim (verbatim).** "The obtained Maslov indexes δ are: 0.130 and -0.125 for B ⊥ E (Fig. 8A) and B ∥ E (Fig. 8B), respectively" (Results, p21)

**Internal evidence.** Fig. 8A (B⊥E) indexes extrema from 3.7 T down to 1 T (1/B=1.0). The Dingle factor exp(−14.69 × 0.029 × 27 / B) is 0.045 at 3.7 T and 1×10^-5 at 1 T, if the damping found for B∥E also applies; the B⊥E oscillation signal is not shown. Fig. 8C scatter is 0.08–0.20 with error bars near 0.08 for B⊥E. Which extremum is an integer is not stated.

**Literature.** Index assignment changes the intercept by half a period and depends on resistance versus conductance extrema [C-004].

**Alternatives.** Background-subtraction ripples indexed as oscillations.

**Standard practice.** P-8, P-10.

**Strongest reading.** B⊥E oscillations need a second derivative to be seen (p. 18), and the intercepts repeat across temperatures (Fig. 8C). The high-field extrema extrapolate near zero under the authors' assignment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Fig. 9A, p. 19–21; C-004
- **Would settle it:** Show the subtracted signal with assigned extrema, state the index convention, and fit only where oscillations are resolved.
- **Summary:** Intercepts are shown, but part of the indexed range should be damped away, the signal is not shown and the convention is unstated.

### E-05: Oscillations are not two-dimensional

**Check.** Fig. 10A: F varies only between 4.9 and 6.8 T from −10° to 126°, incompatible with a single 2D sheet.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 10A
- **Summary:** F stays near 5 T at 90° and does not follow 1/cos θ.

### E-06: SdH phase confirms Weyl semimetal

**Claim (verbatim).** "This confirms that our system is a 3D Weyl semimetal." (Results, p21; Conclusions, p27)

**Internal evidence.** The sentence before says δ is obtained 'assuming the Berry phase exactly equals π'; the conclusions then say the π phase was extracted. The intercept fixes only a combination of ΦB and δ. The Fermi surface (k_F≈0.013 Å^-1) is several times the node separation (≤0.004 Å^-1), so the orbit encloses both opposite-chirality nodes and cannot be credited to one Weyl cone.

**Literature.** Son and Spivak treat Fermi surfaces with non-zero Berry flux [C-005]. A shifted intercept also occurs in massive or gapless Dirac narrow-gap semiconductors (general knowledge, not checked).

**Alternatives.** Dirac-like IV–VI bands without Weyl nodes; index-convention offset.

**Standard practice.** P-8, P-11.

**Strongest reading.** Carriers form a 3D pocket whose oscillation phase is compatible with Dirac-like dispersion.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 21, Fig. 8, Fig. 10B, Table I; C-005
- **Would settle it:** An independently determined Berry phase, with E_F below the inter-node barrier, and a trivial control analysed the same way.
- **Summary:** The Berry phase is assumed to be π, and the Fermi surface encloses both nodes.

### E-07: Sign of delta identifies max or min cross-section

**Claim (verbatim).** "the obtained +/− signs indicate the maximum and minimum cross-sections of the Fermi surface, respectively." (Results, p22)

**Internal evidence.** The ±1/8 sign in the Lifshitz–Kosevich sum comes from whether A(k∥B) is a maximum or minimum along the field. For an ellipsoid A(k∥)=A0(1−k∥²/kmax²), a maximum at every orientation. The paper's 'max' and 'min' are extremes over angle (6.8 versus 5.2 T). Fig. 10B shows closed contours with no neck shown.

**Literature.** Wang, Lu and Shen give the sign by carrier type (+ hole, − electron) [C-004].

**Alternatives.** Sign differences from index convention or δ scatter.

**Standard practice.** P-8.

**Strongest reading.** |δ|≈1/8 would indicate a 3D pocket.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10B; C-004
- **Would settle it:** Remove, or show a pocket with a real neck along the field direction.
- **Summary:** Every extremal orbit of a closed convex pocket is a maximum; extremes over field angle are a different thing.

### E-08: Anisotropy 1.3 versus 2.4-3.2 in parents

**Claim (verbatim).** "We determine an anisotropy factor of 1.3 ± 0.2, in contrast to the much larger values of 2.4-3.2" (Conclusions, p27)

**Internal evidence.** 6.8/5.2=1.31. With four L valleys, B along [111] should give a second frequency from the other three (about 25 % higher even at ratio 1.3); heavy damping could hide it. The parent values carry no citation at this place. The computed ratio for x=0.28 is 1.1±0.1.

**Literature.** Burke et al. (ref 75, not opened) is cited for valley geometry.

**Alternatives.** Merged frequencies from several valleys would reduce the apparent ratio.

**Standard practice.** P-8.

**Strongest reading.** The observed frequency varies by about 30 % with angle.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10
- **Would settle it:** Identify which valley each point belongs to and search for the other three.
- **Summary:** The ratio 6.8/5.2 of one branch is measured; the other valleys are not accounted for.

### E-09: nH/nSdH ≈ 6 and ferroelectric distortion

**Claim (verbatim).** "which gives the ratio nH / nSdH ≈ 6, instead of 8 (4 L-valleys x 2 = 8 Weyl cones), pointing to the ferroelectric distortion in one of the four" (Results, p22)

**Internal evidence.** nSdH=1.1×10^17 cm^-3 equals kF³/3π² for F≈7 T, which already counts two states per k (a spin-degenerate pocket); the expected ratio is then 4, not 8 (observed 6.4). Per non-degenerate Weyl cone nSdH would be 5×10^16 and the ratio 13. nH also has no uncertainty.

**Literature.** Refs [3], [48] are cited for a distortion; [C-001] assumes a weak [111] distortion in its calculation.

**Alternatives.** Extra pockets, multi-band Hall density, unequal valleys.

**Standard practice.** P-7, P-5.

**Strongest reading.** Hall and oscillation densities differ by about six.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 22
- **Would settle it:** Direct structural evidence of the distortion and a consistent carrier count.
- **Summary:** The counting is inconsistent and no distortion is measured.

### E-10: Thermal conductivity confirms quantum transport

**Claim (verbatim).** "Quantum transport regime observed in magnetoresistance is also independently confirmed by thermal conductivity measurements." (Abstract, p2)

**Internal evidence.** Fig. 9B: one temperature (6.9 K), one dip clearly above noise; beyond 1/B≈0.35 data and curve disagree in sign in places. Parameters are imposed, so the comparison is not independent for frequency or mass. Field orientation and sample are not stated.

**Literature.** None.

**Alternatives.** A single background-subtraction feature.

**Standard practice.** P-8, P-10.

**Strongest reading.** The thermal conductivity has a field feature near the position of the first resistivity oscillation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9B
- **Would settle it:** Thermal conductivity at several temperatures with its own fan analysis and the raw κ(B).
- **Summary:** One noisy trace shows a dip near 1/B = 0.22; it is compared with a curve using resistivity-derived parameters.

### E-11: Calculated cross-section ratio agrees

**Check.** The difference 0.2 is about 0.9 of the combined 0.22. The Fermi energy used in the calculation and the composition (0.28 versus 0.27) limit how strong a test it is.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 10
- **Summary:** 1.1±0.1 and 1.3±0.2 differ by about one combined uncertainty.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
