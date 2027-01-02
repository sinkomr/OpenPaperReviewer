# Group B: Zero-field spectra and fits

Recomputations in this group use s-wave BTK averaged over the injection angle θ (barrier Z/cos θ, weight cos θ; the two-dimensional form [C-005] describes, and which the paper's α and θ notation on p. 3 points to), with Dynes broadening (E → E + iΓ) and thermal smearing, on spectra and curves digitized from the embedded figure images. The paper does not state the angle average. A first pass of this review used the one-dimensional formula and was wrong about Z; Phase 7 corrected it. My digitization reproduces the paper's RSS ratio in Fig. 3a (8.1).

### B-01: Why the zero-bias conductance falls at low temperature

**Claim (verbatim).** "At a highly transparent interface (Z ≈ 0), Andreev reflection enhances the conductance … As the temperature decreases further, the superconducting gap becomes larger and the quasiparticle density inside the gap decreases, causing a suppression of the zero-bias conductance." (p. 3)

**Internal evidence.** The paper's own fits use Z = 0.51 and 0.36, not Z ≈ 0. The sentence on further cooling continues the Z ≈ 0 case introduced just before it.

**Literature.** In BTK, a transparent interface (Z = 0) gives G(0)/GN = 2 at T = 0 for any gap smaller than or equal to its low-temperature value; a larger gap does not suppress it [C-005]. The suppression needs a barrier: at finite Z the zero-bias value (one-dimensional form, no broadening) is 2(1+Z²)/(1+2Z²)² and the weight sits in peaks near ±Δ that thermal smearing spills into zero bias on warming. The value 2 at Z = 0 is stated in [C-005].

**Alternatives.** Finite Z with thermal and Dynes broadening explains the non-monotonic G0(T).

**Standard practice.** Explanation consistent with the model used (P-10).

**Strongest reading.** The non-monotonic G0(T) can arise within BTK for a junction with a finite barrier.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), p. 3; C-005
- **Would settle it:** a calculated G0(T) curve with the fitted Z and Γ.
- **Summary:** For Z ≈ 0 BTK gives no low-temperature suppression of zero-bias conductance; a finite barrier is needed.

### B-02: Second-derivative structures

**Claim (verbatim).** "The corresponding structures in d2G/dV 2 highlight changes in the spectral curvature and further support the presence of multiple characteristic spectroscopic energy scales." (p. 3)

**Internal evidence.** Fig. 2b has minima near ±0.55 mV and arrowed maxima near ±1.0 and ±1.7 mV, while the arrows in Fig. 2a are near ±0.6 and ±1.25 mV. The fitted gaps are 0.5 and 1.1 meV.

**Literature.** Second-derivative features of a BTK curve are not located at the gap energies in general [C-005].

**Alternatives.** A single broadened s-wave spectrum also has curvature maxima outside its coherence peaks; the structure between 1.0 and 1.7 mV (a second bump in d²G/dV²) is the part a single smooth BTK curve would not give.

**Standard practice.** Show d²G/dV² of the fitted one-gap and two-gap curves beside the data (P-4).

**Strongest reading.** The derivative shows extra structure between about 1 and 1.7 mV, consistent with a shoulder.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b
- **Would settle it:** d²G/dV² of both fitted models overlaid on Fig. 2b.
- **Summary:** There is shoulder structure, but the arrowed positions do not correspond to the fitted gap energies.

### B-03: s-wave has the smallest single-gap residual

**Check.** The Fig. 2c inset gives 5.1, 5.4 and 5.85 (10^-4 Ω^-2) for s, p and d. The statement is as plotted. The differences are 6 % and 15 %, p and d are tried only at α = 0, and their parameters are not given (P-13); the paper itself says this does not fix the pairing symmetry (E-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** As plotted, s-wave has the lowest residual among the three fits tried.

### B-04: Two energy scales near 0.5 and 1.1 meV

**Claim (verbatim).** "two characteristic superconducting energy scales near 0.5 and 1.1 meV" (Abstract)

**Internal evidence.** Shoulders in Fig. 2a and the two-gap fit of Fig. 3a; a second contact gives 0.59 and 1.1 meV (D-01). Fitting the red curve of Fig. 3a with a free baseline shift gives Δl = 1.13, Δs = 0.53 meV, Z = 0.51, Γ = 0.28 meV and w = 0.10 (rms 0.0001, shift −0.016), the stated values. A free fit to the data of Fig. 2a gives Δl = 1.14, Δs = 0.55 meV, Z = 0.50, Γ = 0.29 meV, w = 0.11.

**Literature.** [15] finds 0.2–0.4 and 0.55–0.6 meV [C-002]; [11] finds 0.37 and 1.93 meV [C-003]. The values here differ from both.

**Alternatives.** An anisotropic gap or bulk plus surface response, which the paper names (E-06). The words "energy scales" allow for them.

**Standard practice.** More contacts and a covariance analysis (P-7, P-12). Two contacts are shown.

**Strongest reading.** Two contacts on PdTe are described by BTK with scales of about 0.5–0.6 and 1.1 meV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A two-gap fit reproduces both contacts with scales near 0.5 and 1.1 meV, within the fit model.

### B-05: A single gap is not adequate

**Claim (verbatim).** "that are not adequately described by a single-gap BTK model." (Abstract)

**Internal evidence.** Fig. 3a: the one-gap curve misses the shoulders by up to about 0.025 in G/GN. In my refits of the Fig. 2a data the two-gap model has the lower residual under every constraint set tried. The one-gap to two-gap RSS ratio is 8.8 with the baseline offset free, 9.2 with offset free and amplitude at most 1, 3.0 with amplitude unrestricted (the one-gap fit then needs an amplitude of 2.3), and 1.1 with neither offset nor amplitude (both fits poor, rms about 0.008). A baseline shift is expected when data are normalized at a finite bias where the BTK curve has not yet reached 1.

**Literature.** [15] also finds deviation from one gap [C-002].

**Alternatives.** Anisotropic single gap with other orientations (only α = 0 was tried), or two local contacts of different gaps in one soft junction.

**Standard practice.** State what was free in each fit (P-11); the paper does not.

**Strongest reading.** An isotropic single-gap BTK model fits this spectrum worse than two gaps.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Two gaps fit better than one isotropic gap under all constraint sets tried.

### B-06: Eight-fold lower residual

**Check.** The inset bars give about 5.1 and 0.65, ratio 7.8; the digitized curves give 8.1; my refits with the baseline offset free give 8.8–9.2. The ratio depends on the normalization allowed (3.0 with amplitude unrestricted, 1.1 with no offset; see B-05), which the paper does not state. The unit Ω^-2 on the inset does not match a normalized conductance, a labelling error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ratio of about eight is reproduced when the baseline offset is free, as the plotted curves require.

### B-07: Stated best-fit parameters

**Claim (verbatim).** "The best-fit parameters at T = 0.33 K are ∆l = 1.10 ± 0.04 meV, ∆s = 0.5 ± 0.1 meV, Z = 0.51, Γ = 0.28 meV, and w = 0.1." (p. 3)

**Check.** With angle-averaged BTK, a fit to the red curve of Fig. 3a returns Δl = 1.13, Δs = 0.53 meV, Z = 0.51, Γ = 0.28 meV and w = 0.10 (rms 0.0001) with a constant shift of −0.016, so the stated values regenerate the curve. The paper states neither the angle average nor the shift; with the one-dimensional formula Z would appear wrong. Fig. 3c plots Δs = 0.60 at 0.33 K against 0.5 in the text (within ±0.1), and Δl has ±0.04 in the text and ±0.1 in the figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stated parameters reproduce the plotted curve with angle-averaged BTK and a small baseline shift, neither of which the paper states.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
