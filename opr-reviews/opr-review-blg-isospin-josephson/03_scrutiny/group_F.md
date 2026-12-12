# Group F: PIP2 and supporting theory (SI)

Re-read: SI V-VIII, Figs. S4, S6, S8, Eqs. (5)-(16).

### F-01: Anomalous pattern throughout PIP2

**Check.** Fig. S6a shows a central minimum at zero field over n ≈ -5.0 to -4.4 × 10¹¹ cm⁻² at D = -1.0 V/nm, Figs. S4 and S6b-e show the patterns, and Fig. S6f shows finite |µ0Hmin| along the PIP2 band over D ≈ -1.2 to -0.75 V/nm. The SI text a few lines later says "almost the entire PIP2 state", which is what Fig. S6f shows; the difference is wording. The masking criterion for Fig. S6f is not stated (P-10), but the raw patterns in S4 agree.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-02: PIP2 behaviour not easily understood conventionally

**Claim (verbatim).** "This extended anomalous interference pattern in the PIP2 phase is not easily understood within conventional theories of superconductor-ferromagnet hybrid systems, and is explored in further detail in a forthcoming study." (SI V)

**Internal evidence.** No alternative is examined. A persistent central minimum is what a junction with two channels carrying supercurrent of opposite sign gives (e.g. edges or domains with a relative π shift, or a spatially varying exchange field across the 2 µm length); the paper uses non-uniform current to explain other anomalous patterns (E-04). No DF reconstruction is shown for PIP2. The forthcoming study is not available.

**Literature.** none opened beyond C-003, where Q is uniform across the junction.

**Alternatives.** Non-uniform current with a relative π phase between regions; not excluded.

**Standard practice.** Test the ordinary explanation (DF or imaging of J(y) in PIP2) before calling the effect unconventional (P-5, P-28).

**Strongest reading.** The pattern in PIP2 is anomalous over most of the phase; whether it lies outside conventional explanations has not been examined.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI V, Fig. S6
- **Would settle it:** a current-distribution reconstruction in PIP2 showing whether a spatially non-uniform 0/π structure accounts for the pattern.

### F-03: Singlet supercurrent needs two occupied flavors

**Check.** With the SI's boundary condition (an injected singlet becomes a spin-singlet valley-triplet pair, S = iσ2ρ1), each pair needs two distinct flavors, so a single-flavor state cannot absorb it. The statement follows directly from the model and agrees with the absence of supercurrent in IF (B-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-04: Time-reversal-invariant order is invisible to the Josephson current

**Check.** With Θ = iσ2ρ1K, S = iσ2ρ1 and Σ̄(k) = Σ*(-k), S e^{iΣ̄τ} S† = e^{iΣ'τ} with Σ' = ΘΣΘ⁻¹ (k → -k included in Θ). Hence Πθ = e^{iΣ'τθ}e^{-iΣτθ}, which equals 1 when Σ' = Σ. For Σ = ∆IVC ρ1σ0 with real ∆IVC, Θ maps ρ1 to ρ1, so pure IVC is time-reversal-invariant and invisible, as stated. The derivation is sketched, not complete (SI Ref. 7 unpublished), but the step shown is correct within the quasiclassical model.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-05: SCHF reproduces Sym → IF → PIP1

**Claim (verbatim).** "The calculation reproduces the key feature that at high displacement field, BLG undergoes transitions from a symmetric state to IF, and then to PIP1 upon hole doping, as shown in Fig. S8." (SI VIII)

**Internal evidence.** Fig. S8 shows Fermi surfaces at four points for the candidate SP-IVC order: Sym (trigonally warped pockets), IF (one surface) and two PIP1 points (one surface plus six minority pockets). It shows no phase diagram, no energies of competing orders, and not the (n, D) of the points. The method is "symmetry-restricted": the order is seeded, so the sequence shown is that of one order family, not a ground-state comparison (P-20). Code is not available.

**Literature.** SI refs [13] (= [55], C-002) and [14] supply the method and parameters; [55] reports full HF phase diagrams with competing orders.

**Alternatives.** n/a for a calculation; the point is what it shows.

**Standard practice.** Show the calculated phase diagram or energy differences between candidate orders, with the (n, D) of each panel.

**Strongest reading.** Within the SP-IVC-restricted SCHF, the Fermi-surface topology evolves from symmetric to IF-like to PIP1-like with hole doping at high D.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; SI VIII
- **Would settle it:** the calculated phase diagram (energies of SP-IVC, SVP, FVP, FSP and symmetric states versus n at fixed D).

## Group F summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-03 (B-03), F-04 (D-01)
- Registry changes made in this phase: none
