# Phase 3: Group B, Model calculations

### B-01: Uncorrelated disorder keeps the threshold

**Claim (verbatim).** "strong uncorrelated disorder, despite producing a broad distribution of the local pairing amplitude, preserves the Mattis–Bardeen absorption threshold." (Abstract, p. 1)

**Internal evidence.** Fig. 2(c), blue: absorption starts near ω/Δ0 = 2.0 for ξ_V = 0. Fig. 2 states no amplitude; V = 0.25 of Fig. 1 is assumed. Only one disorder strength is shown. A golden-rule estimate with the paper's own parameters (t = 1, n = 0.5, V = |V_j| = 0.25, Gaussian rms V·√(π/2) = 0.31t, N0 = 0.124 per spin per t, v_F = 2.28 ta/ħ) gives ħ/τ = 2πN0·rms² = 0.076t, mean free path l ≈ 30a, k_F l ≈ 55 and (ħ/τ)/2Δ ≈ 0.24. This is weak scattering by the usual k_F l measure, and l is about the size of the lattice seen in Fig. 1(a) (about 32 sites).

**Literature.** C-001 finds that at strong disorder the gauge-invariant response removes the sharp onset. Ref. [24] (C-005) supports E_G > mean Δ at strong disorder. For comparison with real films, C-007 quotes k_F l ≈ 5.7 for 12 nm sputtered NbN, ten times less than the estimate above (a transport value for 3D films, so only an order-of-magnitude comparison with a 2D lattice).

**Alternatives.** The sharp onset may reflect the weak disorder, the omission of vertex corrections, or both; neither is separated.

**Standard practice.** A statement about "strong" disorder needs a disorder sweep up to the values used in the fit (V_u = 0.5, V_c = 1) and the response method.

**Strongest reading.** In a bare or unspecified BdG response at V = 0.25, a broad P(Δ) from uncorrelated disorder leaves a hard onset near 2E_G ≈ 2Δ.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 2(c); C-001
- **Would settle it:** σ1(ω) for uncorrelated disorder over V = 0.25 to 2, with vertex corrections and lattice-size checks.
- **Summary:** Shown only for weak on-site disorder and a response without stated collective modes.

### B-02: Disorder is strong yet not localizing

**Check.** Fig. 1(e) shows Δ_i/Δ0 from about 0.6 to 1.7. The estimate under B-01 (k_F l ≈ 55) agrees that the system is far from localization. Ref. [26] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a), (e)
- **Summary:** Maps and histogram show inhomogeneity; the mean free path estimate excludes strong localization.

### B-03: Correlations reorganize but keep local statistics

**Claim (verbatim).** "Indeed, the distribution P (∆/∆) is only weakly affected by ξV [Fig. 1(e)], whereas the spatial correlations of ∆j change dramatically [Fig. 1(f)]." (p. 2)

**Internal evidence.** The two histograms in Fig. 1(e) nearly coincide; the curves of Fig. 1(f) widen monotonically with ξ_V. The abscissa label of panel (f) is wrong (B-08) but does not affect this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(e), (f)
- **Summary:** Histograms overlap while the correlation functions separate.

### B-04: Spectral gap falls below mean pairing amplitude

**Claim (verbatim).** "spatial correlations reverse this inequality: as ξV increases, EG decreases substantially while ∆ remains nearly unchanged [Fig. 2(a)]." (p. 2)

**Internal evidence.** Read from Fig. 2(a): E_G/Δ0 1.005 to 0.94, mean Δ/Δ0 1.00 to 0.99 (±0.003). "Substantially" is a 6 percent effect at V = 0.25.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** E_G falls about 6 percent while mean Δ changes about 1 percent.

### B-05: Correlations give weight below 2Δ

**Claim (verbatim).** "In contrast, introducing spatial correlations generates finite optical weight below 2∆ [Fig. 2(c)]." (p. 3)

**Internal evidence.** Red onset near ω/Δ0 = 1.85 (±0.03), matching 2E_G/Δ0 ≈ 1.88 from Fig. 2(a). So the weight below 2 mean Δ is still bounded by a hard threshold at 2E_G. The curve is plotted six times enlarged. How σ1 is computed and broadened is not stated, which limits confidence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)
- **Summary:** The correlated curve starts near 1.85 Δ0, consistent with twice the reduced gap.

### B-06: Inhomogeneity alone is insufficient

**Claim (verbatim).** "we show that superconducting inhomogeneity alone is insufficient to produce subgap absorption and identify spatial correlations of disorder as the key ingredient." (Abstract, p. 1)

**Internal evidence.** The pair of runs at V = 0.25 shows that similar P(Δ) can give different onsets. It is one disorder strength, on a lattice whose size is not stated, with a response method that is not stated.

**Literature.** C-001 finds sub-gap weight from uncorrelated on-site disorder once collective modes are included. C-010 shows that a fluctuating pairing field with a correlation length shorter than ξ gives subgap tail states, exponentially small but not zero.

**Alternatives.** Collective modes, rare-region (optimal-fluctuation) tails, pair breaking: none is computed.

**Standard practice.** A disorder-strength sweep at ξ_V = 0.

**Strongest reading.** Within the mean-field quasiparticle response at weak disorder, a broad P(Δ) without spatial correlation does not move the onset appreciably below 2Δ.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(e), 2(c); C-001, C-010
- **Would settle it:** The sweep described under B-01.
- **Summary:** One weak-disorder example does not exclude other routes from inhomogeneity to subgap weight.

### B-07: Extended weak regions host the low-energy states

**Claim (verbatim).** "Spatially correlated disorder, by contrast, creates extended regions of suppressed superconductivity that host low-energy quasiparticle states enabling optical transitions below the threshold." (Abstract, p. 1)

**Internal evidence.** Maps of Δ_i show patches that grow with ξ_V; E_G falls (Fig. 2(a)) and weight appears below 2 mean Δ (Fig. 2(c)). No local density of states, wavefunction map or size dependence ties the low-energy states or the optical transitions to the patches.

**Alternatives.** States could follow the local potential (density) variation as much as the local Δ; a correlated potential changes both. Δ frozen at its mean with the same V would separate them.

**Standard practice.** Local DOS or |u|²+|v|² of the lowest states overlaid on Δ_i.

**Strongest reading.** Correlated disorder produces extended patches of low Δ and lowers the spectral gap; the link between the two is plausible.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a)-(d), p. 3
- **Would settle it:** Overlay of the lowest BdG eigenstates on Δ_i, and E_G against patch size.
- **Summary:** Extended regions are shown; that the low-energy states live there is argued, not shown.

### B-08: Pairing correlation length in Fig. 1(f)

**Claim (verbatim).** "Solid lines show the Gaussian fit exp(−r2 /ξ∆2 ), where ξ∆ is the pairing correlation length given in the legend box." (Fig. 1 caption, p. 2)

**Internal evidence.** The abscissa is labelled r/ξ0. A curve exp(−x²/w²) is 0.5 at x = 0.83w. The red, green and orange curves pass 0.5 at x ≈ 5.2, 3.8 and 1.95, giving w ≈ 6.2, 4.6 and 2.3, against legend values 1.6, 1.2 and 0.6 (ratios 3.9, 3.8, 3.9). The non-zero data points sit at x = 1, 1.41, 2, 2.24, ..., the distances of a square lattice in units of a. The axis is therefore r/a with ξ0 ≈ 3.8a. A clean-lattice estimate ξ0 = v_F/(πΔ) at U = 2, n = 0.5 (Δ = 0.159t) gives 4.6a, consistent with this.

**Strongest reading.** The legend values are consistent if the axis is read as r/a.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(f)
- **Would settle it:** Relabel the axis and state ξ0 in lattice units.
- **Summary:** Plotted curves imply widths about 3.8 times the legend values on the labelled axis.

### B-09: Dynes-like phenomenology

**Claim (verbatim).** "This picture provides a microscopic rationale for Dynes-like phenomenology [27], commonly used to describe subgap absorption." (p. 3)

**Internal evidence.** No curve compares the model with a Dynes density of states. Averaging local BCS spectra over the P(Δ) of Fig. 1(e), which vanishes below about 0.6Δ0, gives zero weight below twice that minimum, whereas the Dynes form has weight at all energies.

**Alternatives.** Inhomogeneity broadening and lifetime (pair-breaking) broadening are different mechanisms that can look similar over a limited range.

**Standard practice.** A fit of the Dynes form to the model DOS.

**Strongest reading.** A distribution of local gaps can mimic a broadened coherence peak over some range.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 1(e)
- **Would settle it:** Fit Dynes N(E) to the large-ξ_V model DOS.
- **Summary:** No Dynes comparison is made, and averaging a bounded gap distribution leaves a hard minimum gap.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: B-01, B-04, B-05, B-06
- Registry changes made in this phase: none
