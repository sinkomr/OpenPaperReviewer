# Group B: The δ-axis protocol

### B-01: Maxwell relation on the δ-axis

**Check.** Supplementary Note 5 (p. 30): dΦ = −S dT_e + N_L dε_L + N_R dε_R. For dε_L = dε_R = dδ this is −S dT_e + N_tot dδ, and equality of the mixed second derivatives gives (∂S/∂δ)|T = −(∂N_tot/∂T)|δ (Eq. S9 = Eq. (2)). The step is standard thermodynamics (the same construction as in refs. 4, 8) and the lever-arm bookkeeping reproduces Table S1 (α_δ and α_ε recomputed for all six rows from Eqs. S2, S3 agree to rounding). The derivation assumes equal reservoir temperatures and fixed reservoir chemical potential (A-03, A-04) and equilibrium of the dots with the reservoirs (Methods p. 12). The statement that Eq. (2) is independent of the lever arms is correct for the entropy, because S = kB ∫ ∂N_tot/∂θ dV in Eq. (3) involves only the measured broadening change.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A sound derivation under stated assumptions; the lever-arm algebra checks.

### B-02: Entropy "correctly probed with only a single charge sensor"

**Claim (verbatim).** "By shifting both dot levels together at fixed detuning, the entropy is correctly probed with only a single charge sensor." (Abstract, p. 1)

**Internal evidence.** The argument (p. 6) is that along the δ-axis "the fixed detuning keeps the relative charge distribution between the two QDs unchanged for a given N_tot and T_e", so "the CS signal therefore directly tracks changes in the total occupation". That holds at fixed T_e, but Eq. (2) needs the T_e derivative. For a sensor signal G = −g_L N_L − g_R N_R the temperature derivative is −(g_L+g_R)/2 · ∂N_tot/∂T − (g_L−g_R)/2 · ∂(N_L − N_R)/∂T, and at fixed N_tot and detuning N_L − N_R still changes with T_e for |ε| within a few k_B T_e (N_L = ½[1 + (ε/Ω) tanh(Ω/2k_B T_e)] for N_tot = 1). The numerical test in Fig. 2 uses g_R = g_L = 0.02 e²/h and γ_R = γ_L (Methods p. 13), where the second term vanishes. Supplementary Note 3 (p. 28) says "our CS has a slightly different sensitivity to the L-QD and R-QD", with no number (Q-7). Along ε = 0 and for far-detuned transitions (Fig. 3, Fig. S5) the extra term is absent; it matters for the ε-resolved cuts of Fig. 5.

**Calculation (reviewer).** Two-site Hubbard model with the Methods parameters (E_C = 3 meV, E_Cm = 0.3 meV, N_tot ≤ 2), t_c = 6.9 µeV, T_e = 230 and 480 mK; entropy from the finite difference of N_eff = −G/g_ref along the δ-axis, read at the minimum of the N_tot = 1 region as in Fig. 5. With g_L = g_R it reproduces the temperature-averaged Gibbs entropy (Ω = exp(ΔS/k_B): 2.400 against 2.405 at ε = 100 µeV; 4.085 against 4.088 at ε = 0). With g_L/g_R = 1.2 and g_ref = (g_L+g_R)/2: at ε = 50 µeV Ω = 2.64 against 3.16 (−0.18 k_B); at 250 µeV 2.14 against 2.02 (+0.06 k_B); ε = 0 unchanged. With g_L/g_R = 1.5 at ε = 50 µeV, Ω = 2.00 (−0.46 k_B). Normalising by one dot's step height instead moves the ε = 0 value from 4.09 to 4.70 (+0.14 k_B). Ref. 23 uses I_R,0 = 1.7 × I_L,0 in a simulation "similar to the experiments" [C-001]. A Phase 7 reading of the two single-electron steps in Fig. S5(a) (Fig. 3 setting; linear background and sensor assumed) gives about 0.011 and 0.015 e²/h, a ratio of about 1.35, inside the range assumed (1.2, 1.5); the ratio at the Fig. 5 settings is not shown.

**Alternatives.** The asymmetry may be small at the Fig. 5 settings; not shown.

**Standard practice.** Test with the measured ratio (P-24).

**Strongest reading.** With one sensor, the δ-axis protocol returns the correct entropy change when the sensor responds equally to both dots and along traces where N_L − N_R does not vary with temperature (ε = 0; far-detuned transitions normalised individually). The integer-degeneracy values of Figs. 3, 4(c), 4(i) (within about 0.1 k_B) agree. For ε-resolved cuts with unequal sensitivities correctness is not shown; the abstract states no condition.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6; Fig. 2 and Methods p. 13 (g_L = g_R); Supplementary Note 3, p. 28; Fig. S5(a), p. 31; C-001
- **Would settle it:** the measured g_L/g_R for each gate setting, and the Fig. 2 simulation and the Fig. 5 extraction repeated with it.
- **Summary:** Shown only for equal sensor sensitivities; unequal sensitivity biases ε-resolved entropies by 0.1–0.5 k_B in a calculation.

### B-03: Numerical validation of the protocol

**Check.** Fig. 2 (p. 18) compares the Gibbs entropy map with the map extracted along δ-axis trajectories (agreement) and along V_LP trajectories (spurious lines from the ETP and HTP). I reproduced the first with the Methods Hamiltonian and parameters (B-02 calculation, equal sensitivities): the δ-axis extraction equals the temperature-averaged Gibbs entropy to better than 0.01 in Ω. The scope of the test is one parameter set: weak coupling (t_c = 6.5 µeV), equal sensitivities, T_e = 100 and 200 mK, and a Gibbs map whose temperature is not stated (immaterial at weak coupling, where the plateau values do not depend on T). It does not test large t_c or unequal sensitivity (B-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced; the test covers one parameter set with equal sensitivities.

### B-04: Description of ref. 23

**Claim (verbatim).** "A recent report23 extended the approach to a DQD, but the inferred entropy exhibits clear discrepancies with the theoretically expected values in parts of the charge stability diagram, highlighting how this mismatch limits the direct extension of the SQD measurement scheme to larger QD systems." (p. 3)

**Internal evidence.** Asserted by citation only.

**Literature.** C-001 (Kealhofer et al., read in full): in the measurement near the (1,1), (2,0), (2,1) triple point with one lead heated, "a triangular feature appears" that "defy" the entropy interpretation; it is explained as "a manifestation of Pauli blockade", "a nonequilibrium phenomenon, beyond the equilibrium thermodynamics that give the Maxwell relation"; the ingredients are "a slow relaxation rate … and the detector's differing sensitivities to charge on the left versus right dot"; and "When both leads are heated, the triangle disappears", for all tunnel couplings measured. The discrepancy is therefore real, but its stated cause is non-equilibrium relaxation, not a mismatch between the variable in the Maxwell relation and the sensor signal (that is this paper's own diagnosis), and it is absent when both leads are heated, as here.

**Alternatives.** Both readings can hold together (unequal sensitivities appear in both).

**Strongest reading.** Ref. 23 reports discrepancies in part of the stability diagram; it attributes them to Pauli-blockade non-equilibrium plus unequal detector sensitivity and removes them by heating both leads.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** a statement of the cause of the ref. 23 discrepancy as ref. 23 gives it.
- **Summary:** The discrepancy exists in ref. 23, but that paper blames non-equilibrium relaxation and heating one lead only.

### B-05: Measurement of the total entropy of a two-site Hubbard molecule

**Claim (verbatim).** "measure the total entropy of a tunable two-site Hubbard molecule realized in a GaAs double dot" (Abstract, p. 1)

**Internal evidence.** Figs. 3, 4 and 5 give ΔS relative to the empty (0,0) state, whose entropy is zero (ground state not degenerate), for t_c from about 6.5 µeV to the merged-dot limit. The plateau and peak values match integer degeneracies to about 0.05–0.1 in ln Ω (Fig. 3(d): ln 3.0, 1.9, 5.8, 4.0; Fig. 4(c): ln 5.0, 8.0, 4.0; Fig. 4(i): ln 3.0, 2.0), which also bounds the systematic scale (Fig. S6 shows a 4-state plateau at ln 4.45, about 0.1 kB high). The model has one orbital per dot and N_tot ≤ 2, which is justified in A-08. Measured on one device.

**Literature.** Refs. 4, 5, 23 give the single-dot and double-dot baselines [C-001, C-003].

**Alternatives.** Systematic offsets of about 0.1 kB and the sensor-sensitivity effect (B-02) limit accuracy in the ε-resolved data; the claim is about measuring the entropy, not about an accuracy.

**Standard practice.** Benchmark against known degeneracies (done: Fig. 3, 4(c), 4(i)).

**Strongest reading.** Total entropy changes of a DQD relative to the empty state were measured at three t_c settings with an accuracy of about 0.1 kB at integer-degeneracy points, plus ε-resolved cuts at four more t_c values with larger scatter.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Entropy changes of a DQD were measured and match integer degeneracies to about 0.1 kB.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
