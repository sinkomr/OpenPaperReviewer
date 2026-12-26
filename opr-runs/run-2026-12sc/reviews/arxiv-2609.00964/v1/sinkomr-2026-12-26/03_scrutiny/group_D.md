# Group D: temperature dependence and superfluid density

### D-01: shape of f(T) in device D

**Claim (verbatim).** "the resonance frequency decreasing approximately linearly from the lowest temperatures and a more pronounced drop above 0.5 K" (p. 5)

**Internal evidence.** Fig. 4d points digitized from a 600 dpi crop (33 points, 0.04-0.30 K) and fitted to c0 + c1 T^n with equal weights: n = 1.26, 95 % interval 1.02-1.52; slope of the straight-line fit -6.6e-4 per K; scatter 0.09e-4. T² gives a visibly worse fit (rms 0.11e-4 against 0.085e-4). Using only T ≤ 0.15 K the exponent is unconstrained (0.2-1.7). Fig. 4c shows the faster fall at higher T.

**Strongest reading.** As written, for this device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Summary:** Digitized data are close to linear from 40 to 300 mK and steepen above.

### D-02: repeated sweep

**Claim (verbatim).** "Repeated temperature sweep shows consistent linear behavior." (Fig. S7a caption)

**Internal evidence.** Fig. S7a overlays two sweeps to 1 K on an axis spanning 5e-3. They agree in shape; they differ by up to about 0.2e-3 near 0.9 K. The linear region is only 2e-4 deep and cannot be seen at this scale, and the curve shown is not linear over 0-1 K.

**Strongest reading.** Two sweeps of the same device agree in overall shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7a
- **Would settle it:** both sweeps plotted on the Fig. 4d scale.
- **Summary:** Overall repeatability shown; low-temperature linearity of the second sweep is not resolved.

### D-03: superfluid-density extraction

**Claim (verbatim).** "We extract the superfluid density ns (T ) from the resonance frequency shift via the kinetic inductance Lk" (p. 6)

**Internal evidence.** Eq. (30) needs lZ0/(vp Lk0). Lk0, Z0 and l are never given, nor how Lk0 was obtained. Working backwards from the Fig. 4d inset (ns falls by 0.018 when Δf/f0 = -1.8e-4) gives lZ0/(vp Lk0) ≈ 100, and with Z0 = 50 Ω and the reference length, Lk0 ≈ 25 pH. That Lk0 with Ceff = 8.68 pF predicts about 5.03 GHz against 5.141 measured; matching the frequency would need negative Lk (about -30 pH) under the same assumptions. The text says Lk comes "from the resonance condition using an effective capacitance", which these numbers do not permit.

**Literature.** Resonator extraction of kinetic inductance is established when participation is calibrated [C-007].

**Alternatives.** Different Z0 or length for the hybrid line would change Lk0 and hence the normalization.

**Standard practice.** A participation ratio measured or computed, with its uncertainty, and a self-consistent frequency check (P-12).

**Strongest reading.** For small shifts ns(T)/ns(0) is proportional to Δf up to an unknown constant. The shape follows; the values do not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 27-30, Table S1, Fig. 4d inset
- **Would settle it:** Lk0, Z0, l and their derivation, reproducing 5.1412 GHz.
- **Summary:** Normalization constant not given and not recoverable consistently from the listed values.

### D-04: linear low-temperature superfluid density

**Claim (verbatim).** "the temperature-dependent superfluid density exhibits linear behavior at low temperatures" (Abstract)

**Internal evidence.** The inset tracks Δf, so it inherits the D-01 result: close to linear from 40 to 300 mK (exponent 1.26, 1.02-1.52). The absolute scale is unverified (D-03). The window is 0.26 K wide, about 0.06 Tc if Tc were 4.5 K, and device D's Tc was not measured. Point errors and thermometry are not discussed. Only one device (D) shows it. A-C, fitted with TLS plus an activated quasiparticle term, show no linear decrease; their TLS upshift could hide a weak one, and the paper does not test this (P-11).

**Literature.** Other probes of CsV3Sb5 report exponential or anisotropic-full-gap behaviour below similar temperatures [C-003], [C-004], [C-005], [C-001].

**Alternatives.** Heating at the unstated drive power (P-13); a damaged or proximitized surface layer with a small gap facing the capacitor; residual TLS; substrate or cap contributions that the flake-free reference, with a different termination, does not sample. None is excluded by measurement (P-4, P-5).

**Standard practice.** At least a second device, a power series, and a fitted exponent with uncertainty.

**Strongest reading.** In one device the frequency, and hence the inferred relative superfluid density, is approximately linear between 40 and 300 mK.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d, Fig. S5, SM VIII
- **Would settle it:** a second large-overlap device and a power series with fitted exponents.
- **Summary:** Near-linear in one device over 40-300 mK; scale uncalibrated and not reproduced elsewhere.

### D-05: 0.3 meV scale

**Claim (verbatim).** "At higher temperatures, the response can be described by an effective energy scale of approximately 0.3 meV." (p. 5)

**Internal evidence.** No function or fit is shown. A check with sqrt(2πΔ/kT)·exp(-Δ/kT), Δ = 0.3 meV (3.5 K), against Fig. 4c values: the ratio data/model is roughly constant (33-43) from 0.7 to 1.2 K and about 300 at 0.4 K (ratios of data in units of 10⁻³ to the model).

**Strongest reading.** An activated form with about this scale follows the growth between 0.7 and 1.2 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** the fit function, range and uncertainty.
- **Summary:** Plausible over 0.7-1.2 K; no fit is presented.

### D-06: measured slope 0.04 per K

**Claim (verbatim).** "the experimentally extracted superfluid density at low temperatures exhibits" ns(T)/ns(0) ≈ 1 - 0.04 T (Eq. 33)

**Internal evidence.** The Fig. 4d inset falls from 1.000 at 0.04 K to 0.982 ± 0.001 at 0.30 K: 0.069 per K, not 0.04 (P-9). No uncertainty or fit range is given. In this phase-7 check, a line with free intercept over windows ending at 0.1 to 0.3 K gives 0.055-0.066 per K. A line forced through ns = 1 at T = 0, although the data are normalized at 40 mK, gives 0.03-0.05 (0.052 over the full range), which may be where 0.04 came from; it does not follow the plotted points.

**Strongest reading.** The slope from the plotted data is about 0.07 per K, within the unverified normalization of D-03.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d inset against Eq. 33
- **Would settle it:** the fit and its range.
- **Summary:** Eq. 33 gives 0.04 per K; the paper's plotted data give about 0.07.

### D-07: agreement with literature slopes

**Claim (verbatim).** "The extracted slope lies near the lower bound of values obtained from previous experimental estimates" (p. 6)

**Internal evidence.** Eq. (32) gives 0.067 to 5.534 per K. The stated 0.04 lies below that range; 0.069 sits at its lower edge. Evaluating Eq. (31) with vF = 2.6 eV·Å, vΔ = 2.3 meV·Å, n/d = 1e9 m⁻¹: λ0 = 58 nm gives 0.067; 195 nm, 0.76; 258 nm, 1.3; 387 nm, 3.0; 460 nm, 4.2.

**Literature.** The 58 nm in Table S2 ("calculation") is not an experimental estimate. Its source computes it from DFT and states that the DFT value is about 4 to 8 times smaller than the measured λ(0) [C-001]. Measured values are 195-390 nm [C-005] and 387 nm [C-004].

**Alternatives.** A node on a band carrying little superfluid weight could give a small slope; the single-band formula does not test that.

**Strongest reading.** With measured penetration depths the paper's own formula predicts 0.8 to 4 per K, about 11 to 60 times the plotted 0.07 per K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 31-33, Table S2; C-001; C-005
- **Would settle it:** the predicted slope from measured λ(0) only, with a multiband weighting.
- **Summary:** The lower bound comes from a DFT value; measured λ(0) predicts slopes over ten times larger.

### D-08: Qi decreases linearly

**Claim (verbatim).** "Qi exhibits an approximately linear decrease over the measured temperature range" (SM VI)

**Internal evidence.** Fig. S6: scattered between about 2450 and 2900 below 0.3 K with no clear trend under 0.2 K, then a roughly linear fall to 1020 at 1.2 K.

**Strongest reading.** Qi falls roughly linearly above about 0.3 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6
- **Would settle it:** a fit with stated range.
- **Summary:** Linear only above about 0.3 K.

### D-09: Qi as support for nodes

**Claim (verbatim).** "the approximately linear decrease of Qi with temperature is qualitatively consistent with the presence of thermally excited low-energy quasiparticles expected for a nodal superconducting state" (SM VI)

**Internal evidence.** No model of loss against temperature is given. The loss 1/Qi rises from about 3.5e-4 to 9.8e-4 and is not linear in T. The paper calls Qi a less direct probe.

**Alternatives.** Activated quasiparticles with a small gap, heating, interface loss.

**Strongest reading.** Loss increases with temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6
- **Would settle it:** a two-fluid or Mattis-Bardeen calculation of 1/Qi for the candidate gaps.
- **Summary:** A rising loss does not discriminate between gap structures.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
