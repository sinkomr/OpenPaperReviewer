# Group A: Devices and zero-field transport

### A-01: Replication across devices

**Claim (verbatim).** "The principal observations reported here were reproduced across multiple additional devices with different twist angles and geometries (see Supplementary Information)" (Sec. II.A, p. 3)

**Internal evidence.** SI D shows zero-field I_c for four devices. High-field data exist for GH1 and GH2 only; p. 33 says no high-field superconductivity and no clear Fabry-Pérot oscillations were seen in GH3 and GH4.

**Literature.** None cited.

**Alternatives.** Device-specific disorder or edge paths cannot be excluded with two devices.

**Standard practice.** Two devices is usual for a first report; the sentence should say which observations each reproduces.

**Strongest reading.** Zero-field proximity effect in four devices; the high-field effect in two (GH1, GH2), the second with smaller and partly resistive signals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 33; paper: Fig. S13
- **Would settle it:** A table of which observation appears in which device.
- **Summary:** High-field effects are shown in one additional device, GH2; GH3 and GH4 show none.

### A-02: Zero resistance at all densities

**Claim (verbatim).** "robust zero-resistance state, demonstrating the Josephson effect across the entire accessible density range" (Sec. II.A, p. 3)

**Internal evidence.** Fig. 1d shows I_c indistinguishable from zero for n/n_s from about −1.1 to −0.95 and at the main Dirac point; elsewhere dV/dI vanishes at zero bias (Figs. 1e, S4).

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Stating the excluded windows would suffice.

**Strongest reading.** Zero resistance across the range except narrow windows at the hole-side satellite point and neutrality.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d,e
- **Would settle it:** The dV/dI line cut at n/n_s = -1.
- **Summary:** I_c falls to about zero near n/n_s = -1 and at neutrality.

### A-03: Uniform supercurrent at low field

**Check.** Fig. S9 shows the pattern and a Dynes-Fulton inversion close to uniform. Recomputed period φ0/(W(L+L_s)) = 2.07e-15 Wb/(1.5 µm × 0.65 µm) = 2.12 mT, against 2.2 ± 0.3 mT measured. This holds near zero field at n/n_s ≈ 1.6 only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Pattern and inverted J_c(x) match a uniform slit; period agrees with geometry.

### A-04: Fabry-Pérot in the Dirac cone and minibands

**Claim (verbatim).** "we also observe a second set of oscillations in the moiré minibands at n/ns < −1" (Sec. II.A, p. 3; Fig. 1c)

**Internal evidence.** Maxima in I_c are visible in the raw map (Fig. S6a) and a bias-voltage checkerboard appears in the normal state (Fig. S7a). The Dirac-cone set (Fig. S6b,d) follows √n. The smoothing and fifth-degree background are stated; raw and smoothed traces overlay (Fig. S5).

**Literature.** Cited for normal-state Fabry-Pérot in moiré graphene [31-34]; not needed for the observation.

**Alternatives.** Mesoscopic conductance fluctuations: the regular spacing and checkerboard argue against them.

**Standard practice.** Adequate. The smoothing window is not stated.

**Strongest reading.** Fabry-Pérot oscillations of I_c on both sides of n/n_s = -1 on the hole side of GH1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S6, S7
- **Summary:** Oscillations appear in the supercurrent and in normal-state bias spectroscopy.

### A-05: Miniband Fermi velocity

**Claim (verbatim).** "reveals a reduced miniband Fermi velocity, vF ∼ 0.5 × 106 m/s compared to vF ∼ 0.8 × 106 m/s in the main Dirac cone" (Sec. II.A, p. 3)

**Internal evidence.** SI C (p. 26) gives v_F = 0.7 ± 0.1 (Dirac cone) and 0.5 ± 0.1 ×10⁶ m/s (minibands) from Eq. (4). The text quotes 0.8, which is the value used as model input (p. 47). The SI states the miniband fit is less justified because the dispersion is not linear.

**Literature.** None opened.

**Alternatives.** The cavity length, from the same data, carries 30% uncertainty (180 ± 54 nm) and enters v_F linearly.

**Standard practice.** Quote the measured values with uncertainties.

**Strongest reading.** A lower effective v_F in the hole minibands than in the Dirac cone, with overlapping uncertainties near the 1σ to 2σ level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI C, p. 26
- **Would settle it:** Quote 0.7 ± 0.1 in the text or show the data giving 0.8.
- **Summary:** SI gives 0.7 ± 0.1 for the Dirac cone, not 0.8, and calls the miniband analysis less justified.

### A-06: Long-ballistic regime

**Claim (verbatim).** "our JJs belong to the long-ballistic regime by studying the temperature dependence of Ic" (Sec. II.A, p. 4; SI D, pp. 27-28)

**Internal evidence.** Fig. S8c: δE rises only 1.6× (0.197 to 0.314 meV) while 1/L rises 3×; the dashed line has an intercept of about 0.14 meV at 1/L = 0. With the paper's δE = ħv_F/2πL, v_F = 2πLδE/ħ is 0.60, 0.76, 1.00 and 1.13 ×10⁶ m/s for GH1 to GH4: not one velocity, and the longest device exceeds the model's own v_F = 0.8×10⁶ m/s. The text also puts E_Th (1.6-2.6 meV) on the order of Δ = 1.4 meV and invokes a short-junction limit (p. 6).

**Literature.** Borzenets et al. use the same formula and report δE suppressed below ħv_F/2πL in shorter junctions where L is comparable to ξ, approaching it only in long ones [C-004].

**Alternatives.** Intermediate-length behaviour; heating or a fit range that changes with device (fits start near 1.2 K for some GH1 traces); contact-induced extra length.

**Standard practice.** A long-junction claim needs δE ∝ 1/L through the origin, or a model with ξ.

**Strongest reading.** The junctions show ballistic signatures (Fabry-Pérot) and I_c R_N roughly ∝ 1/L; they are not shown to be in the long limit. No headline conclusion needs the long limit: the abstract claims ballistic junctions (shown by Fabry-Pérot, p. 3), and the high-field argument uses E_Th of the order of Δ and a short-junction criterion (p. 6). Narrowing the sentence to an intermediate regime leaves those conclusions standing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8c; C-004
- **Would settle it:** Fit δE = ħv_F/[2π(L+ξ)] or a numerical short-to-long model to all four devices and report ξ and v_F.
- **Summary:** δE is far from proportional to 1/L; the data fit an intermediate regime, not the long limit.

### A-07: v_F from the thermal decay

**Claim (verbatim).** "giving vF ≈ (0.34 ± 0.05) × 106 m/s. This value is in good agreement with vF ≈ (0.5 ± 0.1) × 106 m/s reported in previous experiments" (SI D, p. 28)

**Internal evidence.** Slope (0.317−0.176 meV)/4 µm⁻¹ = 0.035 meV µm gives 2π×slope/ħ = 0.34×10⁶ m/s, reproducing the quoted number. The formula δE = ħv_F/2πL has no intercept; applied to GH1 itself it gives 0.60×10⁶ m/s. The fit is described as at n/n_s ≈ 1.3 although GH2's traces go to 1.2 only.

**Literature.** The comparison values [17-19] were not opened; the verdict does not rest on them.

**Alternatives.** The intercept may absorb a coherence-length or contact term that the model omits.

**Standard practice.** State the fit function, including any intercept.

**Strongest reading.** δE decreases with L; no Fermi velocity follows without a model for the intercept.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S8c
- **Would settle it:** The fit of A-06.
- **Summary:** The value is the slope of a line with a large intercept; the individual points give 0.6 to 1.1 ×10⁶ m/s.

### A-08: First ballistic Josephson effect across minibands

**Claim (verbatim).** "To our knowledge, this constitutes the first realization of a ballistic Josephson effect across the moiré minibands of graphene/hBN" (Sec. II.A, p. 4)

**Internal evidence.** Stated as the authors' knowledge.

**Literature.** Indolese et al. report a graphene/hBN superlattice junction in the long, diffusive regime [C-006]. A web search found no earlier ballistic report; it cannot prove there is none.

**Alternatives.** Not applicable.

**Standard practice.** Adequate.

**Strongest reading.** No earlier ballistic report was found.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006
- **Summary:** The closest prior work found studied a long diffusive junction.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
