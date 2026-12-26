# Phase 3: Group A, Device, regime and calibration

### A-01: Heterostructure parameters

**Check.** Stated without transport data; the companion paper on the same device quotes the same values [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 1; C-001
- **Summary:** Same values as the companion paper on the same device.

### A-02: Cavity level spacing

**Check.** h vF / 2L = 4.136e-15 eV s × 2.2e5 m/s / 6.4e-6 m = 1.42e-4 eV. It agrees with the quoted 150 µeV from Fig. S2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2
- **Summary:** hvF/2L recomputes to 142 µeV.

### A-03: Zero-bias Kondo ridge

**Check.** Figs. 1d and S3a show the ridge. Cavity fringes add further horizontal lines, but the ridge stays at zero bias along the valley.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, Fig. S3a
- **Summary:** A zero-bias ridge is visible across the odd valley.

### A-04: Kondo temperature

**Claim (verbatim).** "we can extract the Kondo temperature [5, 6, 17–20] which varies from 850 to 1000 mK in the middle of the line" (p. 2, Fig. S3)

**Internal evidence.** Fig. S3b collapses the zero-bias peaks; the gray errors in S3c are fit errors only. In S3b the curves coincide near the peak and fan out at |eV/√π kTK| above about 1.

**Literature.** The width relation FWHM ≈ 2√π kTK is reported by Kretinin et al. [C-007]. The companion paper says charge fluctuations contribute here because Γ is comparable to U [C-001].

**Alternatives.** A width set partly by charge fluctuations or by the cavity density of states would give a similar peak. The paper does not separate them.

**Standard practice.** No temperature dependence is shown (P-12). Eq. S1, used to turn TK into Γ, assumes U much larger than Γ, which these numbers do not satisfy.

**Strongest reading.** TK is of order 1 K as a width-based estimate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3; C-001; C-007
- **Would settle it:** Temperature dependence of the zero-bias conductance with the cavity open, with a stated systematic uncertainty.
- **Summary:** A line-width estimate near 1 K, without the charge-fluctuation and cavity systematics.

### A-05: Occupancy held along the blue line

**Check.** Fig. S3a shows the zero-bias peak along the whole trajectory, as expected if the valley is followed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3a
- **Summary:** The zero-bias peak persists along the whole line.

### A-06: Asymmetry ratio from conductance

**Claim (verbatim).** "The asymmetry ratio ΓR /ΓL of each configuration is obtained from the zero-bias conductance at the center of the Kondo valley" (p. 3, Fig. 1f)

**Internal evidence.** Re-derived from the Zenodo data [C-008], the ratios are 0.15, 0.28, 0.66, 0.87, 1.21, 2.96, matching the labels within rounding. G/Gmax is 0.959, 0.995 and 0.991 for the third to fifth configurations. A ±2% change in G/Gmax moves the ratio to 0.61–0.74, 0.73–1.00 and 1.00–1.41. No uncertainty is given.

**Literature.** The same inversion is used in the companion paper [C-001].

**Alternatives.** The maximum conductance, 0.745 (2e²/h), is below the unitary value, so other factors set it. The inversion assumes they are constant along the line and that the maximum is the symmetric point; neither is tested.

**Standard practice.** Near a maximum the inversion is ill-conditioned: with G/Gmax = 1 − x², x = (r−1)/(r+1), a 1% error already gives r from 0.82 to 1.22 (P-2).

**Strongest reading.** The first, second and last configurations are clearly asymmetric in the stated direction; the middle three lie nearer symmetry. The points at 0.3 and 0.7, which carry the departure from a step, move little under ±2% (p. 3, Fig. 1f), so the conclusions keep their form and need error bars.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1f; C-008; C-001
- **Would settle it:** An independent determination of the two couplings, with uncertainties, for the three configurations near symmetry.
- **Summary:** Ratios far from 1 are stable; 0.9 and 1.2 are not distinguishable from 1.

### A-07: Probe of a Kondo-regime dot

**Claim (verbatim).** "Here we probe the reflection phase of a GaAs/AlGaAs quantum dot in the Kondo regime by coupling one of its reservoirs to an electronic Fabry–Pérot cavity." (Abstract)

**Internal evidence.** U = 350 µeV (Fig. 1d) and Γ = 320–380 µeV (Fig. S3c) give U/Γ ≈ 0.9–1.1. The paper's simulations use U/Γ = 6.

**Literature.** The companion paper on the same device states Γ ∼ 400 µeV is comparable to U ∼ 500 µeV [C-001]. The sharp π/2 plateau is a local-moment result [C-004, C-002].

**Alternatives.** Strong charge fluctuations (mixed-valence-like behaviour) would broaden the phase evolution; nothing excludes this. The cavity also modulates ΓR and TK as Vcav is swept [C-001], which the analysis treats as fixed.

**Standard practice.** A comparison with local-moment theory normally shows U/Γ well above 1 (P-11). With Eq. S3 at U/Γ = 1.17 the occupation per spin runs only from 0.31 to 0.69 between the two charge-degeneracy points.

**Strongest reading.** The model's 0 and 2π limits do not depend on U/Γ (p. 3, Fig. 4 caption), so this bears on the regime label and the shape, not on those limits. The reflection phase of a strongly hybridised dot with a zero-bias Kondo-type peak is probed through cavity fringes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3c; C-001
- **Would settle it:** Conductance and phase modelled with a finite-U calculation at the measured U and Γ, or a measurement in a configuration with U/Γ of 3 or more.
- **Summary:** The dot shows a zero-bias Kondo peak, but U/Γ is about 1, not the local-moment limit assumed.

### A-08: Data availability

**Check.** The record holds a 47 MB database and a notebook [C-008]. Fig. 3h was reproduced from the database. The Fig. 4a values are typed into the notebook rather than computed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-008
- **Summary:** The record holds the database and notebook; both were downloaded.

## Group A summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06
- Registry changes made in this phase: none
