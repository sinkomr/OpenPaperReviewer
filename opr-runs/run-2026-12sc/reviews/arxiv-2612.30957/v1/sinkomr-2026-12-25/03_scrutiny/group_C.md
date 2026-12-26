# Group C: Time-domain measurements

### C-01: number-resolved readout

**Check.** Fig. 3a shows resolved peaks spaced by about χ, matching Table I for device A (-1.16 MHz); I recomputed χ for all three devices from g, detuning and Kt and they agree within a few per cent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peaks are resolved as described.

### C-02: Q above 3.5e6

**Claim (verbatim).** "when operated as bosonic qubits coupled to ancillary transmons, the JJA resonators exhibit quality factors exceeding Q = 3.5 × 10⁶." (Abstract)

**Internal evidence.** Table I gives averages 3.88, 3.97 and 4.47 × 10^6 for three devices; each equals ωJ × T1/e (recomputed). Fig. 3c gives T1/e = 218 µs, and Eq. (5) with its fitted parameters gives P1 ≈ 0.37 there, as it should. Fig. 9 shows 16 h of repeats. The ± values are standard deviations over repeats, so single runs can fall below 3.5 × 10^6 while the averages do not.

**Literature.** Not needed.

**Alternatives.** A total Q includes any coupling or Purcell loss, so it does not overstate the internal value.

**Standard practice.** Q is defined from the 1/e time of a non-exponential decay; the abstract does not say so. Number of repeats for B and C is not given (P-20).

**Strongest reading.** As written, with Q meaning ωJ T1/e averaged over repeats.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 3c, Fig. 9
- **Summary:** Three devices average above 3.5e6 by the stated 1/e definition.

### C-03: decay is not exponential

**Check.** Refitting points digitized from Fig. 3 (my fits): for panel c a single exponential with free amplitude leaves three times the rms residual of two-parameter-rate forms; for panel b, even with a free scale factor, a single rate leaves rms 0.075 against 0.008.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The departure from one rate is clear in both panels.

### C-04: quasiparticle model reproduces both decays

**Claim (verbatim).** "The model reproduces the observed non-exponential decay of both the single-photon Fock-state and the coherent state with similar parameters [Fig.3(b)-(c)]." (Sec. III B)

**Internal evidence.** Eq. (5) matches panel c. Panel b is different: Eqs. (3)-(4) give P0 → 1, and with TR = 403 µs the model P0 at 3.5 ms is at least 0.998 for any λ, but the solid curve and data level off near 0.91. A scale factor or other term must be in the fit and is not stated. With a scale of 0.91 I recover T̃qp ≈ 169 µs and TR ≈ 411 µs, close to the figure. The dashed single-rate curve reaches 1.0, so it appears to lack that factor, which exaggerates its misfit. TR differs between panels (403 ± 5 against 538 ± 31 µs), within the scatter over time of Fig. 9.

**Literature.** Eq. (5) is the form of [C-004].

**Alternatives.** Other forms fit too (C-05).

**Standard practice.** State all fitted parameters (P-26), λ for panel b included.

**Strongest reading.** The model, with an unstated amplitude near 0.91 in panel b, describes both traces with parameters of the same order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Eqs. (3)-(4); C-004
- **Would settle it:** the full fit function and all parameter values for both panels.
- **Summary:** Panel b needs a scale factor the paper does not state.

### C-05: quasiparticles favoured over TLS

**Claim (verbatim).** "The consistency of the fitted parameters across devices and the persistence of non-exponential decay across cooldowns support quasiparticle dynamics over TLS defects as the underlying mechanism." (Sec. III B)

**Internal evidence.** λ, T̃qp and TR agree across three devices within large spreads. No data from more than one cooldown are shown. Refitting digitized Fig. 3c points, a sum of two exponentials fits as well as Eq. (5) (rms 0.0143 and 0.0144), so the curve shape does not select the model. λκqp/κR ≈ 2.4-3.4 (Table I) holds only if the model is assumed.

**Literature.** Long-lived two-level systems also produce non-exponential relaxation that depends on the environment's preparation [C-005]; similar parameters on similarly made devices and recurrence after thermal cycling would not exclude them.

**Alternatives.** Long-lived TLS or other long-lived environment; other slow rate fluctuations. Neither is tested.

**Standard practice.** Vary temperature, preparation history or quasiparticle density; record quantum jumps (P-8, P-25).

**Strongest reading.** The data are consistent with a quasiparticle model. The hedged statements elsewhere ("suggesting a contribution") are consistent with the evidence; preference over TLS is not shown. No conclusion rests on that preference (Secs. I and IV use the hedged form).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III B, Table I, Fig. 3c; C-005
- **Would settle it:** decay shape against temperature and against prior pumping of the environment.
- **Summary:** Neither stated argument distinguishes quasiparticles from long-lived TLS, and no cooldown data are shown.

### C-06: prior attributions of non-exponential decay

**Check.** [C-004] supports the quasiparticle attribution; [C-005] and [C-008] support a TLS one ([C-008] shows decay profiles that are not exponential, with revivals, and assigns them to TLS). In the part of [44] read, TLS are tied to T1 fluctuations and no non-exponential decay is reported [C-007]; this does not affect the sentence, which the other sources carry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004; C-005; C-008
- **Summary:** Both attributions have support in the cited literature; [44] itself concerns rate fluctuations.

### C-07: phase-coherence times of about 100 µs

**Claim (verbatim).** "Further characterization in bosonic-qubit architectures reveals average quality factors exceeding 3.5×10⁶ and phase-coherence times of approximately 100 µs." (Sec. IV; the phase-coherence half)

**Internal evidence.** Table I: T2coh = 103 ± 19 µs (A), 78 ± 9 µs (B), 64 ± 5 µs (C). Fig. 3d gives 97 ± 6 µs, consistent with A. Only one of three devices is near 100 µs; the mean of the three is 82 µs. With T1/e ≈ 180-220 µs, T2 is well below 2T1, so dephasing is substantial; the paper does not discuss its source.

**Literature.** Not needed: the paper's table decides it.

**Alternatives.** Not applicable.

**Standard practice.** Quote the range across devices (P-16).

**Strongest reading.** Phase-coherence times of 64-103 µs, about 100 µs in the best device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 3d
- **Would settle it:** already decided by Table I; quote the range.
- **Summary:** Only device A is near 100 µs; B and C give 78 and 64 µs.

### C-08: cause of the residual vacuum population

**Check.** Fig. 8b shows a vacuum peak of about 0.12 beside a |1> peak of 0.90. With the initial rate from the quasiparticle fit (1/538 + 0.76/141 µs^-1), even the full 1.4 + 6 µs gives only about 5% decay (my estimate). Relaxation can contribute but does not account for all of it; preparation error or background are not examined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b, Fig. 3c
- **Would settle it:** an error budget with transfer fidelity and readout background measured.
- **Summary:** Relaxation explains less than half of the residual by a simple estimate.

### C-09: displacements make approximately coherent states

**Check.** Fig. 7 shows P0-P9 following one Poisson fit with a single scale k; the paper's wording is appropriately qualified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** One-parameter fit describes ten populations.

### C-10: junction capacitance

**Check.** 9.8 × ε0 × (420 nm)² / 2 nm = 7.65 fF, not 8.8 fF. The quoted tan δ bound (1.3 × 10^-4) is what 7.65 fF gives; 8.8 fF would give 1.1 × 10^-4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. D
- **Would settle it:** correct the value or the inputs.
- **Summary:** The stated inputs give 7.7 fF.

### C-11: bound on barrier loss tangent

**Check.** 1/(Q p_J) with Q = 4.47 × 10^6, C_J = 7.65 fF, N = 50, C = 90 fF gives 1.3 × 10^-4, under the stated assumptions of d = 2 nm and εr = 9.8. It uses the best device and a 1/e-based Q, which still bounds the dielectric share.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the inputs as an order-of-magnitude upper bound.

## Group C summary

- Verdicts: 6 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
