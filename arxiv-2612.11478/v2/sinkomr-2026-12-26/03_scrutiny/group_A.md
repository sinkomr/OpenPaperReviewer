# Scrutiny: group A

### A-01: Heaviest stable alkali Fermi polaron

**Check.** Caesium is the heaviest stable alkali and lithium-6 the lightest stable fermionic alkali; 132.9/6.02 = 22.1. The claim is restricted to alkali mixtures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the atomic masses.

### A-02: Sample parameters

**Check.** Recomputed: hbar/(h x 32 kHz) = 4.97 us; TF = 1.54 uK; T/TF = 0.29/1.56 = 0.19; kF = 1/(3040 a0) gives EF/h = 32.5 kHz. The 12.5% EF uncertainty follows from 6% on kF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Quoted values are mutually consistent.

### A-03: Pulses short compared with tauF

**Check.** 661 ns is 0.13 tauF and hbar Omega0 is 13-16 EF, so interaction during pulses is a small correction to the dynamics at t of several tauF. The paper does not say how t is defined relative to pulse edges or centres; this matters at the first points (0.41 tauF).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Pulse time is small; time origin not stated.

### A-04: Reference state weakly interacting

**Check.** a = -41 a0 with kF = 1/(3040 a0) gives kF a = -0.013, negligible against the interacting state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** kF a of the reference state is about -0.01.

### A-05: Coherence time exceeds polaron timescales

**Check.** tau_ref = 88 tauF (App. B) against dynamics over 1-20 tauF. The same envelope is applied to the theory curves.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ratio of stated timescales supports it.

### A-06: Spin-echo coherence time

**Claim (verbatim).** "For the spin-echo measurement, we find essentially no decay in the measurement range up to t ≤ 70 τF , consistent with a decay timescale of τref, e = 630(70) τF ." (App. B)

**Internal evidence.** Asserted in App. B; no bare-atom spin-echo data are shown. With tau = 630 tauF the contrast falls by 1 - exp(-70/630) = 10% over the range, which is a small decay rather than none. A time constant nine times the measured range depends strongly on the contrast noise and on whether a linear drift is allowed.

**Literature.** No outside reference is given.

**Alternatives.** A plateau with shot-to-shot amplitude noise would give the same "no decay" statement with a much weaker lower bound on the time constant.

**Standard practice.** The decay data, the fit and the number of points would normally be shown (P-4, P-11).

**Strongest reading.** The echo keeps most of its contrast to 70 tauF without the bath.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B
- **Would settle it:** A plot of the bare-Cs echo contrast against time with its fit.
- **Summary:** Data behind the 630(70) tauF value are not shown.

### A-07: Access to formation and dephasing regimes

**Claim (verbatim).** "allowing us to access distinct dynamical regimes from polaron formation dynamics to its longtime thermal dephasing." (abstract)

**Internal evidence.** Figs. 3-5 show data from 0.4 tauF to about 70-85 tauF: the initial decay, oscillation for repulsive interactions and long-time decay of the echo. Near resonance the late-time data are few and noisy (Fig. 5).

**Literature.** Cetina et al. observed the same regimes for K-Li [C-001].

**Alternatives.** None changes the statement that these time ranges were measured.

**Standard practice.** Time resolution of about 0.4 tauF gives only two or three points below tauF (P-8).

**Strongest reading.** The data span times below tauF to times well beyond TF/T tauF.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3-5; C-001
- **Summary:** The measured time range covers both regimes.

### A-08: Uncertainty on 1/a

**Claim (verbatim).** "Overall, the relative uncertainty on 1/a is negligibly small." (ref. [34] footnote)

**Internal evidence.** Footnote [34] calls the relative uncertainty on 1/a negligible. The paper quotes 1/(kF a) = -0.01(4) and +0.01(4): an uncertainty several times the value. Across the data the errors, 0.04-0.07, fit an absolute term of about 0.04 combined with 6% from kF: sqrt(0.04^2 + (0.06 x 1.08)^2) = 0.076, against 0.07 quoted at -1.08. So a term in 1/a of order 0.04 kF is being carried.

**Literature.** The paper cites [29] for this. [29] gives an uncertainty of about 0.05 on 1/(kF a) from magnetic field and resonance position, before the kF contribution [C-003].

**Alternatives.** The footnote may mean that the 1/a term is small compared with the kF term far from resonance. That does not hold near resonance.

**Standard practice.** State the absolute uncertainty on 1/a (P-9).

**Strongest reading.** Far from resonance the kF contribution is comparable to or larger than the field contribution.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3, 5 labels; C-003
- **Would settle it:** A stated error budget for 1/(kF a).
- **Summary:** Quoted errors and paper I show a non-negligible uncertainty near resonance.

## Group A summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05
- Registry changes made in this phase: none
