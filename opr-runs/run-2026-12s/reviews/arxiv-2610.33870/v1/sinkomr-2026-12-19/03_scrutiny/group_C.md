# Group C: Temperature dependence of the component intensities

### C-01: normalisation of the double integrals

**Claim (verbatim).** "The resulting double-integrated intensity, DI, was corrected for the temperature dependence of the resonator quality factor, Q(T), normalized to its room-temperature value, and multiplied by temperature to account for the Curie-law contribution" (Sec. 2, p. 4)

**Internal evidence.** The equation is DI_corr = DI T Q(297 K)/Q(T). The corrections are large: Q falls from about 4400 to 1300 in the N2 sample (a factor 3.4) and from about 3500 to 1700 by 200 K in the air sample; the factor T spans 5 to 297 K (a factor 59). No test of the assumptions behind them is shown: that the lines are unsaturated at 0.3768 mW at every temperature, that each center obeys a Curie law, and that the cavity stays critically coupled as Q falls. The air sample's Fig. 5 has no point above 200 K, so Q(297 K) for the air normalisation is not shown.

**Literature.** [5] (full text, C-001), on the same material and spectrometer settings, reports that the centers "do not follow Curie law", that the four-component spectrum "shows the saturation behavior" in a power series from 0.015 to 15 mW, and that above 80 K "we were unable to critically couple the cavity" for the H2 sample. The N2 sample here has Q = 1300 at 297 K, near the H2 sample's regime.

**Alternatives.** In the saturated regime the amplitude depends on the microwave field B1, which scales as sqrt(Q) at fixed incident power, so dividing by Q is not the right correction and the spin-lattice relaxation time T1 also shortens on warming; apparent intensity then grows on warming without any change in population (general cw-EPR theory, no source opened: unverified judgement). The nature of the correction matters at the level of the effect: see C-04.

**Standard practice.** Temperature-dependent EPR intensities are normally shown to be power-independent at each temperature, or taken below saturation, and cavity coupling is checked or re-tuned at each temperature (P-24, P-25, P-11).

**Strongest reading.** DI_corr is the double integral normalised by Q(T) and T; it follows spin population only if the three assumptions hold, and for the centers in [5] two of them are reported not to.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, p. 4; Fig. 5, p. 10; C-001
- **Would settle it:** the power dependence (0.01-10 mW) of each component at 5, 20, 50 and 100 K on one of the samples, and DI against T at a power in the linear regime.
- **Summary:** The Q and T normalisation is correct only for unsaturated, Curie-law, critically coupled lines; none is tested and [5] reports saturation and non-Curie behaviour for these centers.

### C-02: shallow-donor and H_i signals quench by about 50 K

**Claim (verbatim).** "The shallow-donor and Hi signals are rapidly quenched below approximately 50 K" (Abstract)

**Check.** Fig. 4a (read at 300 dpi, ± 0.15): the N2 shallow-donor component is 0.5 at 5 K, 0.3 at 15 K, 0.1 at 40 K and about 0 from 50 K. Fig. 4b: the air H_i component is 1.2 at 5 K, 0.7 at 10 K, 0.45-0.55 at 15-20 K, 0.3 at 30 K and 0 from 40 K. Both fall to zero between 40 and 50 K, as the text says ("negligible above ~50 K", "~40-50 K"). The observation concerns the fitted component's amplitude; whether the center is depopulated or its line has broadened out of the fit is a question for D-01. The abstract's "quenched below approximately 50 K" reads the other way round from the text ("negligible above ~50 K"); the intended meaning is clear from the body.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4 shows both fitted components falling to zero by 40-50 K; "below" in the abstract should read "above".

### C-03: Zn_i non-monotonic

**Claim (verbatim).** "the Zni contribution shows a nonmonotonic temperature dependence" (Abstract)

**Check.** N2 (Fig. 4a): 0.3 at 5 K, a maximum of 1.1 at 40-50 K, 0.3 at 120-200 K, about 0 at 297 K, a smooth rise and fall. Air (Fig. 4b): 2.1 (5 K), 1.45 (10 K), 4.35 (15 K), 3.2 (20 K), 3.7 (30 K), 3.45 (40 K), 2.2 (50 K), then 1.2-1.5 from 60 to 200 K. Non-monotonic in both, so the observation holds. In the air sample the jump from 1.45 to 4.35 between 10 and 15 K is far larger than the reading uncertainty (± 0.15) and reverses at 20 K, which points to instability of the decomposition and not to a population change. Fig. 3 shows the air Zn_i component about 1 mT wide at 5 K and about 0.2 mT wide at 50 K, so the fitted component is not the same line shape at the two temperatures (P-23, P-26). The N2 curve is smooth.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both Zn_i curves are non-monotonic; the air curve has unexplained point-to-point jumps and a component that changes width fivefold, so only the broad shape can be trusted.

### C-04: V_O+ persists to room temperature and increases with temperature

**Claim (verbatim).** "the VO+ signal persists up to room temperature and increases with temperature" (Abstract)

**Internal evidence.** Values from Fig. 4 (± 0.15) with Q from Fig. 5 (± 150). Between 5 and 50 K the corrected V_O+ component rises by a factor 3.7 in the N2 sample (1.4 to 5.15) and 7.1 in the air sample (1.15 to 8.2). Undoing the Q factor (DI_corr x Q(T)) leaves factors of 2.3 (N2: 6160 to 13905) and 5.3 (air: 4025 to 21320), so the 5-50 K rise does not depend on the Q correction, though it does depend on C-01's other assumptions. Above 50 K the N2 corrected value is flat between 4.1 and 5.3 from 40 to 200 K and then 8.8 at 297 K. The uncorrected DI x T (in units of the 297 K Q) is 12.9 at 80-100 K, 8.55 at 200 K and 8.8 at 297 K, that is, it falls and then stays level. The 200 to 297 K rise therefore comes from the Q correction: the raw DI drops by a factor 0.69 (0.55-0.87 allowing ± 150 on both Q readings and ± 0.15 on both DI_corr values; Phase 7 recomputation) while the Curie 1/T factor alone gives 0.67. Equivalently the uncorrected DI x T changes by 1.03 (0.85-1.23) from 200 to 297 K, against the 1.74 rise of the corrected value (8.8/5.05), so at least about 70% of the apparent rise is made by the Q correction even at the unfavourable end of the range. For the air sample the corrected value is 8.2 (50 K), 10.05 (120 K), 10.2 (200 K) with no point above 200 K, while Fig. 2b shows a 297 K spectrum near the baseline. "Persists to room temperature" is therefore shown for N2 by one point, and not shown for air in Fig. 4b.

**Literature.** [5] reports no EPR signals above 80 K for the H2 sample (C-001), so no outside benchmark for the high-temperature behaviour exists in the cited material.

**Alternatives.** Saturation relief and T1 shortening (C-01); Q-correction error; a different line (conduction-electron or impurity-band signal) becoming the fitted "V_O+" component at high T, since the V_O+ label is an isotropic line near g = 1.960 (B-04).

**Standard practice.** A rise of a corrected intensity with temperature is credible when it survives a change of the correction and a lower power (P-11, P-24).

**Strongest reading.** In both samples the fitted V_O+ component grows on warming from 5 K to about 50 K and stays non-zero to 200 K (air) and 297 K (N2). A further increase above 50 K is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-01
- **Basis:** paper: Fig. 4, p. 9; Fig. 5, p. 10; Fig. 2, p. 6
- **Would settle it:** the same series at a lower power with the cavity re-tuned at each temperature, and the air point at 297 K.
- **Summary:** The 5-50 K rise survives removing the Q correction; the rise above 100 K in N2 comes from the Q correction, and the air data end at 200 K.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04 (D-01, D-02, F-02)
- Registry changes made in this phase: none
