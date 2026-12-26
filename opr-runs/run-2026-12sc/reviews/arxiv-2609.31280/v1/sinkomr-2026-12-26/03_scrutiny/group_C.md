# Group C: TLS lifetimes and model

### C-01: 58 % outlive the qubit

**Claim (verbatim).** "we find that 58% of the long-lived TLSs have lifetimes longer than that of the qubit." (p. 4)

**Internal evidence.** Counting Fig. 4e at 300 dpi I find roughly 70–75 points, with a bit more than half below the qubit baseline, which agrees with 58 %. But Fig. 3f holds about 109 counted TLSs, so about a third have no plotted rate. The number excluded is not stated and excluded cases are unlikely to be random: weak or very slow signals fit worst.

**Literature.** No outside source.

**Alternatives.** The 50 % cut can raise or lower the fraction.

**Standard practice.** State exclusions and the fraction under other cuts (P-6).

**Strongest reading.** 58 % of the successfully fitted TLSs outlive the qubit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Figs. 3f, 4e
- **Would settle it:** Give numbers detected, fitted and excluded.
- **Summary:** The statistic applies to the fitted subset, about two thirds of those counted.

### C-02: Γ uniform in frequency

**Check.** Fig. 4e shows no visible trend in the scatter of rates from 3 to 4.5 GHz; above 4.5 GHz the points are fewer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No trend visible; no quantitative test.

### C-03: Rates 1–50 per ms

**Check.** Fig. 4e: the bulk of points lie between about 1 and 30 ms⁻¹, a few near 50.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from the figure.

### C-04: High-rate cutoff

**Claim (verbatim).** "At the high Γ1,Env end, the reduced visibility is explained by strong coupling to the phonon bath [29, 32]" (p. 4)

**Internal evidence.** Visibility falls at high Γ in the simulations of Fig. S5, and fast decay leaving less to return is physically expected. The data also end where the probe can no longer separate the rate from the qubit's own.

**Literature.** Phonon emission as the TLS decay channel is textbook [C-002]; its (Δ0)² dependence also raises the coupling for fast TLSs, so the net effect needs the calculation.

**Alternatives.** Time-resolution and fit cuts also remove fast decays.

**Standard practice.** A forward model including the pipeline.

**Strongest reading.** Fast decay is one expected reason for fewer detections at high rate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5
- **Would settle it:** Pass simulated TLS populations through the same peak finder and fit.
- **Summary:** Plausible mechanism, not separated from analysis limits.

### C-05: Low-rate cutoff

**Claim (verbatim).** "At low Γ1,Env, the reduced counts cannot be explained by this mechanism. Instead, it reflects an intrinsic link between the qubit-TLS coupling" (p. 4)

**Internal evidence.** The paper argues that slow TLSs are missed because small Δ0 gives weak coupling. Its simulation (Fig. S5), which includes the 10 µs pump and a 10–500 µs probe, shows the signal falling towards 1 ms⁻¹, so the mechanism is a credible contributor. Other causes are not excluded: the 50 % fit-error cut, the 1σ threshold and the sparse delay points also remove slow or weak cases. No coupling g of any TLS is extracted.

**Literature.** g ∝ Δ0 and Γ1 ∝ Δ0² are STM relations [C-002, C-010]; dipole orientation and position spread g widely at fixed Δ0.

**Alternatives.** Listed above; none excluded.

**Standard practice.** Extract g and Γ1 per TLS from the time traces and test their correlation (P-13).

**Strongest reading.** Weak coupling of slow TLSs, as the model predicts, contributes to their scarcity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e, Sec. VIII
- **Would settle it:** g against Γ1,TLS for individual TLSs, or detection simulations with the full pipeline.
- **Summary:** Weak coupling is a plausible contributor; that it is the reason is not shown.

### C-06: Coupling–relaxation link

**Claim (verbatim).** "uncovering an intrinsic link between the qubit-TLS coupling and TLS relaxation." (Abstract, p. 1)

**Internal evidence.** No qubit–TLS coupling is measured for any TLS. The link is Eqs. 3 and 4, both containing Δ0, plus the observed scarcity of slow TLSs (C-05).

**Literature.** The joint Δ0 dependence is established STM physics [C-002, C-010], so the paper does not uncover it.

**Alternatives.** The low-rate scarcity has other possible causes (pump duration, delay range, fit cut, threshold).

**Standard practice.** Per-TLS g and Γ1 and their correlation (P-13).

**Strongest reading.** The observed scarcity of slow TLSs is compatible with the known STM link between coupling and relaxation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 3–4, Fig. 4e, Sec. VIII; C-002
- **Would settle it:** Measure g per TLS and plot it against Γ1,TLS.
- **Summary:** A known model relation is applied, not uncovered from data.

### C-07: Model reproduces low-rate suppression

**Claim (verbatim).** "Our model reproduces the suppressed counts at Γ1,TLS ≈ 1 ms−1" (p. 5)

**Internal evidence.** Fig. S5 does show P1,max falling towards 1 ms⁻¹ (to roughly 5–35 % of the peak). It plots a maximum population, not counts, and no count-against-rate model is compared with data. The stated inputs are incomplete: Eq. 4 as printed gives at most ≈0.02 ms⁻¹ at 4.5 GHz (C-08), and the qubit frequency and qubit dephasing are not given. My re-run with rate equations S6–S9, Table S1, resonance, f = 4.5 GHz and the standard relaxation formula [C-002] reproduces the peak positions and approximate heights only if g is about a quarter of Eq. 3 as printed; with the printed g the peaks fall 5–10 times lower in rate.

**Literature.** See [C-002].

**Alternatives.** The data's low-rate fall-off could also come from the analysis (C-05).

**Standard practice.** Code or a full parameter list; a simulated count histogram (P-13).

**Strongest reading.** The model predicts reduced visibility towards 1 ms⁻¹, by an amount that depends on d, T2 and the coupling convention.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5, Eq. 4, Table S1; C-002
- **Would settle it:** State the coupling used, release the code and overlay predicted and measured counts against Γ.
- **Summary:** The simulation shows reduced visibility near 1 ms⁻¹, not suppressed counts compared with data.

### C-08: Relaxation formula

**Claim (verbatim).** "the TLS relaxation rate Γ1,TLS = AΔ0^2 f, A = (1/v^5_ℓ + 2/v^5_t) γ^2/(16π^4ρħ)" (p. 4, Eq. 4)

**Internal evidence.** Eq. 4 (and S14) writes A with 1/(16π⁴ρħ), with Δ0 and f called frequencies.

**Literature.** The paper's cited Ref. [32] gives the rate as (γ²/ρ)(1/c_l⁵ + 2/c_t⁵)(ε³/2πħ⁴)(Δ0/ε)² coth(βε/2) [C-002]. With Δ0 → hΔ0 and ε = hf this is (2π)² γ²Δ0²f/(ρħ) times the velocity sum, larger than the printed form by (2π)⁶ ≈ 6×10⁴.

**Alternatives.** Another unit convention for Δ0 and f could not rescue it: the text defines both as frequencies, and in energies the printed form has wrong units.

**Standard practice.** With Table S1 values the printed formula gives at most 19 s⁻¹ at 4.5 GHz, so no TLS could decay faster than about 50 ms, against the 20 µs–1 ms measured.

**Strongest reading.** The Δ0²f scaling is right; the prefactor is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 4, Table S1; C-002
- **Would settle it:** Correct the prefactor and confirm which form the simulations used.
- **Summary:** The printed prefactor is too small by (2π)^6 against the paper's own cited source.

### C-09: Better T1 exposes more memory

**Claim (verbatim).** "this model predicts that as the qubit T1,q improves, previously unresolved long-lived TLSs can become visible, and give rise to non-Markovian errors" (p. 5)

**Internal evidence.** In Fig. S5 P1,max rises strongly from T1,q = 1 to 100 µs. From 100 to 1000 µs the peak rises only about 10 %, but the slow side, which is what the claim concerns, rises much more: at 1 ms⁻¹ by roughly 1.4–2 times in panels (b)–(d), read from the figure and matched in my re-run (with g as in C-07). The device's T1 is about 100 µs (Fig. 4e).

**Literature.** No outside source.

**Alternatives.** The slow-TLS signals stay small (mostly below the experimental threshold of about 0.08), so how many become detectable is not computed. The claim says "can".

**Standard practice.** A threshold-crossing count would sharpen the prediction (P-4).

**Strongest reading.** As written, for the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S5b–e
- **Would settle it:** A count of TLSs crossing the detection threshold as T1,q grows.
- **Summary:** The paper's model does predict a larger signal from slow TLSs as qubit T1 improves.

### C-10: Three regimes

**Claim (verbatim).** "Model simulations show the existence of three types of dynamics for TLSs within this context: Markovian, resolved non-Markovian, and unresolved non-Markovian." (p. 1)

**Internal evidence.** The regime bands in Fig. 4e have edges near 0.6 and 80 ms⁻¹ that enclose the data; no rule for them is derived, and the balance with g is not mapped.

**Literature.** No outside source.

**Alternatives.** The edges may reflect the measurement window.

**Standard practice.** A regime diagram in g and T1,TLS.

**Strongest reading.** TLSs can be grouped qualitatively into those that decay too fast, detectable ones and those too weakly coupled.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e caption, Sec. VIII
- **Would settle it:** State the boundary criteria and compute them.
- **Summary:** The classification is qualitative; boundaries are not derived from the simulations.

### C-11: Optimal detection window

**Check.** Fig. S5 and my re-run both show a window: fast TLSs lose energy before returning it and slow ones, with small Δ0, couple weakly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A window follows from the rate equations.

## Group C summary

- Verdicts: 4 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-07
- Registry changes made in this phase: none
