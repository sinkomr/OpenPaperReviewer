# Group C: Temperature dependence and gap

### C-01: linear rise up to T of order the gap

**Claim (verbatim).** "In the low temperature regime where T ≤ … , ΔΓ increases linearly with T as quasiparticles continue to populate available states in the edge channels." (p. 5)

**Internal evidence.** The crossover is at T ≈ εΔ, and εΔ = 4 meV is 46 K. Fig. 3C, 45° (±0.7 Hz): 5 K 6, 10 K 9.5, 15 K 11, 20 K 16, 30 K 18, 40 K 21 Hz. The slope falls from about 0.6-0.8 Hz/K below 20 K to about 0.25 Hz/K between 20 and 40 K. The 40° data peak at 15 K and vanish by 30 K with the same quoted εΔ.

**Literature.** No outside source needed.

**Alternatives.** Reading error is far smaller than the departure from a line.

**Standard practice.** A linear regime is normally shown with a fit and range.

**Strongest reading.** ΔΓ is roughly linear up to about 20 K (45°, 43°) and strongly sublinear above.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3C, Fig. 3D
- **Would settle it:** State the fitted linear range and reconcile it with εΔ.
- **Summary:** The data bend over far below εΔ/kB ≈ 46 K.

### C-02: high-temperature decrease mechanism

**Claim (verbatim).** "Thus, scattering between the edge modes, due to interaction with bulk quasiparticles, or fluctuations of the bulk superconducting order, leads to relaxation of the current and broadening of the associated spectral function, resulting in decrease of ∆Γ down to zero around the Tc." (p. 5)

**Internal evidence.** No independent measurement of scattering or linewidth is shown. The text says the modes 'disperse chirally' yet 'carry opposite currents'.

**Literature.** Can et al. give two chiral edge modes per layer of one Chern sign [C-002]. Bogoliubov states' charge current need not follow their group velocity [C-004], so the paper's 'opposite currents' is possible; it is not demonstrated.

**Alternatives.** Gap closing alone, a change in the edge quasiparticle density, or healing of a disorder-related source.

**Standard practice.** The mechanism would need a predicted, fitted scattering rate with its parameters.

**Strongest reading.** ΔΓ falls above about 50 K (45°, 43°).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 3C; C-002
- **Would settle it:** The SM S5 model with its scattering rate and parameters, checked against an independent observable.
- **Summary:** The proposed scattering mechanism has no independent test, fitted rate or disclosed parameters.

### C-03: theory fits the temperature data

**Claim (verbatim).** "Our experimental results can be fitted well to the theoretical model" (p. 5)

**Internal evidence.** Below 50 K the curves follow most points. Above, they miss: 45° at 75 K data 8.5 Hz, curve about 2.5; at 81 K 6 against about 0. 43° at 55 K data 17.5, curve about 26. At 15 K all curves lie 2-4 Hz high.

**Literature.** No outside source needed.

**Alternatives.** The misses are many times the point scatter seen at low T.

**Standard practice.** Fit quality is normally given with residuals, free parameters and uncertainties (P-2), none of which are shown.

**Strongest reading.** A model curve reproduces the low and intermediate temperature trend.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3C
- **Would settle it:** Residuals, parameter list and uncertainties of the fit.
- **Summary:** Good below 50 K, but large systematic misses above.

### C-04: gap of about 4 meV

**Claim (verbatim).** "Our experimental results can be fitted well to the theoretical model, from which … is obtained to be ~4 meV at 0 K" (Abstract; p. 5; Fig. 3D)

**Internal evidence.** One value, 'about 4 meV', with no uncertainty. The model, its free parameters and normalization are in the missing Supplement. The paper says the low-temperature rise 'is governed by the zero-temperature topological gap' (p. 5).

**Literature.** For a thermally excited gapless channel with hf ≪ kB T ≪ gap, noise is proportional to T with a coefficient set by the edge states' velocity, current and spatial extent, not directly by the bulk gap (reasoning of this review). Any dependence on εΔ through those quantities is model-specific and not disclosed.

**Alternatives.** The bend away from linearity starts near 20 K (C-01), well below 46 K, and the curves miss the collapse (C-03); a disorder or scattering scale could do the same. The 40° data collapse near 30 K with the same 4 meV.

**Standard practice.** A spectroscopic gap needs an identified source (B-06), a disclosed model, an uncertainty and preferably an activated signature (P-4, P-9).

**Strongest reading.** The data set a temperature scale for how edge noise varies; they do not measure a band gap.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Fig. 3C, D; p. 5
- **Would settle it:** An independent gap measurement (tunnelling or thermal activation) on the same device, or the full fit showing how strongly Γ(T) constrains εΔ.
- **Summary:** One value with no uncertainty, from an undisclosed fit to noise of unidentified origin; the data shown do not demonstrably constrain it.

### C-05: agreement with earlier gap calculations

**Claim (verbatim).** "in qualitative agreement with previous theoretical calculations" (p. 5)

**Internal evidence.** No theoretical number is quoted in the main text.

**Literature.** Can et al. quote a minimum gap up to 20 meV near 45° in a continuum model of two monolayers [C-002]; flakes of 10 and 30 nm are a different geometry.

**Alternatives.** A meV-scale agreement does not select the interpretation.

**Standard practice.** A comparison would state the predicted value and its parameters.

**Strongest reading.** A few meV is within the broad range of predictions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** C-002
- **Would settle it:** State the calculated value and its inputs.
- **Summary:** Only the order of magnitude can be compared; [7] gives up to about 20 meV for monolayers.

### C-06: pristine T² dependence

**Claim (verbatim).** "It is worth mentioning that NV spin relaxation rate measured in a pristine BSCCO sample area shows a characteristic ~T2 dependence, consistent with the model of quasiparticle-induced magnetic noise for a nodal d-wave superconductor" (p. 5)

**Internal evidence.** No pristine Γ(T) is shown.

**Literature.** Liu et al. report a T² law in a 200 nm BSCCO film [C-008], so the statement is plausible.

**Alternatives.** The NV's intrinsic T1 has its own temperature dependence; its subtraction is not shown.

**Standard practice.** Show the data with the intrinsic rate (P-16).

**Strongest reading.** None from the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; SM S7 not supplied
- **Would settle it:** SM S7 data with the intrinsic NV rate.
- **Summary:** The data are only in the Supplement.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
