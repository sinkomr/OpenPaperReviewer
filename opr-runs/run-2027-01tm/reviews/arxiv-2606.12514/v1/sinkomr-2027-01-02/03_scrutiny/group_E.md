### E-01: Reliable isolation of hidden heavy orbits

**Claim (verbatim).** "The technique allows to reliably isolate weak contributions of heavy orbits that are inaccessible in conventional de Haas–van Alphen frequency spectra because their frequency peaks overlap with much stronger frequency peaks of lighter orbits." (abstract)

**Internal evidence.** No measurement of overlapping frequencies is shown: all harmonics used are separate peaks. Support is a noise-free simulation (SM III) of 0.1 and 10 m_e orbits at 0.02–25 K with no Dingle or spin damping; SM III states this simplification, but the abstract carries the claim without it. With equal Dingle temperature T_D, Eq. (1) of the SM times the damping factor in [C-002] gives, as T → 0, a heavy/light TM amplitude ratio of (m_h/m_l)·exp(−14.69 T_D (m_h − m_l)/B), in K and T. For these masses at 12 T the ratio is 1 at T_D ≈ 0.38 K; at 1 K it is about 5×10⁻⁴. The experiment's ³He cryostat is not shown to reach the 0.02 K of the simulation.

**Literature.** Matin et al. find T_D ≈ 3 K for the light orbits of MoSi2 crystals [C-001].

**Alternatives.** Light orbits with weaker damping would keep dominating at all temperatures.

**Standard practice.** P-19: no damping, noise or finite ΔT in the simulation; no experimental test.

**Strongest reading.** In an idealized simulation without damping or noise, two degenerate orbits of very different mass separate in temperature under TM-dHvA.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: abstract, SM III; C-001; C-002
- **Would settle it:** Demonstrate on a material with a known overlapping heavy and light pair, or simulate with Dingle damping, noise and accessible temperatures.
- **Summary:** Shown only in a damping-free simulation; with modest Dingle damping the quoted example fails.

### E-02: Independence of phase and frequency difference

**Claim (verbatim).** "This TM-dHvA analysis is fully independent of relative phase and small frequency diﬀerences" (SM III B)

**Internal evidence.** SM Fig. 2: at low T the heavy component dominates and a fit gives 9.98 m_e; the residual 0.2 % is attributed to the light orbit. The residual light signal is about 1 % of the heavy one as T → 0 in the damping-free case and its phase still enters at that level.

**Literature.** No outside source needed.

**Alternatives.** With Dingle damping the light residual is not small (E-01).

**Standard practice.** P-19.

**Strongest reading.** In the damping-free example the dependence on phase is very weak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM III B
- **Would settle it:** Vary phase and add damping in the TM simulation.
- **Summary:** "Fully independent" is too strong.

### E-03: Observability below the noise floor

**Claim (verbatim).** "the strong enhancement of the heavy-mass amplitude in TM-dHvA may render oscillations observable, whose amplitude would otherwise be below (i) the absolute noise ﬂoor of a given detection system" (SM IV; main text p. 5)

**Internal evidence.** An argument only. The derivative factor grows with mass, but the signal is reduced by ΔT (A-03) and by Dingle damping, and no noise level of either method is given. SM IV states that a quantitative comparison would not be meaningful, and that the enhancement is limited by the lowest temperature and the Dingle factor. The claim is worded "may", so the gap calls for that caveat where the main text repeats it.

**Literature.** No source cited.

**Alternatives.** A conventional method with a better noise floor could see the orbit first.

**Standard practice.** P-4: no side-by-side measurement.

**Strongest reading.** Under some conditions the derivative could improve contrast between heavy and light signals.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-03
- **Basis:** paper: SM IV, Eqs. (4), (5)
- **Would settle it:** Noise spectra and heavy-orbit signal-to-noise for both methods on one crystal.
- **Summary:** No signal-to-noise evidence for a detection advantage.

### E-04: Isolation demonstrated, not possible conventionally

**Claim (verbatim).** "we demonstrated that TM-dHvA allows for the isolation of orbits with heavy masses from orbits with light masses, which is not possible in conventional dHvA experiments." (Conclusion, p. 5)

**Internal evidence.** The data show that field window and temperature change the relative weights of α harmonics, which are already separate FFT peaks. No pair of overlapping orbits is isolated and no conventional dHvA data are shown. At 12 T and 0.69 K several harmonics contribute together (Fig. 4(c)).

**Literature.** Conventional LK analysis also weights orbits by mass through temperature and field [C-002].

**Alternatives.** Differences in R_T and Dingle damping alone change relative weights with T and B in conventional dHvA.

**Standard practice.** P-4, P-7.

**Strongest reading.** In one MoSi2 crystal, temperature (and more broadly field) changes the relative weight of harmonics with different effective temperature damping.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, Conclusion
- **Would settle it:** Conventional dHvA and TM-dHvA on the same crystal, for a case with overlapping heavy and light peaks.
- **Summary:** Mass-dependent weighting is shown; isolation beyond conventional dHvA is not.

### E-05: Stated mass range of the harmonics

**Claim (verbatim).** "Using a series of harmonics with masses in the range ≈ 0.3 me − 4 me originating from the α orbits in MoSi2" (Conclusion, p. 5)

**Internal evidence.** 13 × 0.362 = 4.7 m_e (α2: 12 × 0.372 = 4.5 m_e). The abstract says 1 m* to 13 m*.

**Literature.** None needed.

**Alternatives.** The temperature data of Fig. 4(f) stop at p = 10 (3.6 m_e), and their 0.25 m_e per index (D-05) would give 3.3 m_e at p = 13; the Conclusion, however, rests on the paper's own assignment p × 0.362 m_e.

**Standard practice.** P-9, P-10.

**Strongest reading.** The harmonics span p m* with p = 1–13, about 0.36–4.7 m_e by the paper's LK assignment.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3–5, abstract
- **Would settle it:** Correct the range.
- **Summary:** Upper limit should be about 4.7 m_e on the paper's own numbers.

### E-06: Mass selectivity not investigated before

**Claim (verbatim).** "While other quantum oscillation measurement techniques exhibit similar ∂RT /∂T dependence in principle [35–38], their cyclotron mass-selective properties have not been investigated." (p. 1)

**Internal evidence.** Asserted.

**Literature.** Mercure et al. used magnetocaloric (dM/dT) oscillations, fitted the derivative of LK, and reported a low-frequency 8(1) m_e orbit under the heading of high-mass detection, noting a signal enhancement for very low frequencies over second-harmonic dHvA [C-003]. Palacio Morales et al. show the derivative dependence and its mass-dependent maximum in thermopower [C-004].

**Alternatives.** Not applicable.

**Standard practice.** P-7.

**Strongest reading.** A systematic demonstration of tuning by both T and B with inductive TM-dHvA may be new; no source checked shows one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-004
- **Would settle it:** Cite and distinguish the earlier use.
- **Summary:** Earlier work already used the derivative dependence to weigh a newly found heavy orbit.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
