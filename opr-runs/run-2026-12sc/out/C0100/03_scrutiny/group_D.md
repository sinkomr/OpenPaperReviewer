# Phase 3: Group D, Transport and superconductivity

### D-01: Thickness before and after ALE

**Claim (verbatim).** "the TLE-grown Nb film that was etched from 22.5 to 18.5 nm by ALE" (Sec. III.C)

**Internal evidence.** The only thickness method described is ellipsometry with a SiO2/Si substrate model; the TLE films are on sapphire. The 22.5 nm equals the XRR total in the TLE paper, which is 19.77 nm Nb plus 2.70 nm Nb2O5 [C-002]. How 18.5 nm was obtained is not stated.

**Literature.** [C-002] defines film thickness as including the oxide.

**Alternatives.** 18.5 nm inferred from an assumed etch per cycle; oxide/fluoride overlayer of 4–6 nm (A-10) included, leaving much less than 18.5 nm of metal.

**Standard practice.** P-2, P-11 not met.

**Defence.** The 22.5 nm can be taken from the film-growth paper's XRR (ref. 17), and the Fig. 4 caption says 5 cycles remove 4 nm. Neither says how the 4 nm was measured on the sapphire chip.

**Strongest reading.** About 4 nm of total thickness is said to have been removed; metal thickness after ALE is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II, III.C; C-002
- **Would settle it:** XRR of the measured chip before and after ALE, giving metal and overlayer thickness separately.
- **Summary:** No measurement method is given for the sapphire film's thickness, on which resistivities and the Tc comparison rest.

### D-02: Tc values

**Claim (verbatim).** "The Tc of the as-grown is 9.24 K and 9.01 K after ALE." (Fig. 5 caption; Table II)

**Internal evidence.** Fig. 5b shows sharp transitions at the quoted temperatures. The as-grown values (9.24 K, 29 mK, 21.6, 5.71) are identical to sample A of the TLE paper [C-002], so they appear to be that measurement.

**Literature.** [C-002].

**Alternatives.** Thermometry offsets between cooldowns are far below 0.23 K.

**Standard practice.** P-7: one chip each.

**Strongest reading.** Midpoint Tc of 9.24 and 9.01 K for the two chips.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5, Table II; C-002
- **Summary:** Transitions are directly shown.

### D-03: RRR as defined

**Claim (verbatim).** "resistivity at 300 K and 20 K, and residual resistance ratio (RRR = ρ300K/ρ20K)." (Sec. III.C, Table II (RRR 5.71 and 5.02))

**Internal evidence.** 21.6/3.89 = 5.55, not 5.71; 16.6/3.40 = 4.88, not 5.02. The tabulated values match ρ300 divided by the 10 K plateau of Fig. 5b (3.78 and 3.31): 5.71 and 5.02. The TLE paper defines RRR with 10 K [C-002].

**Literature.** [C-002].

**Alternatives.** None.

**Standard practice.** P-6 not met.

**Strongest reading.** The RRR values are ρ300/ρ10K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II, Fig. 5b; C-002
- **Would settle it:** Correct the definition or the values.
- **Summary:** Table II RRR values do not equal ρ300/ρ20K.

### D-04: Lower room-temperature resistivity

**Claim (verbatim).** "Surprisingly, the room temperature resistivity is lower after ALE" (Sec. III.C, Table II)

**Internal evidence.** Implied sheet resistance ρ/t: at 300 K 9.60 Ω/sq before and 8.97 after, so the thinned film conducts better; at 20 K 1.73 and 1.84. The temperature-dependent part ρ300 − ρ20 falls from 17.7 to 13.2 µΩ·cm, below the 15.2 µΩ·cm total bulk resistivity of Nb at 273 K quoted in the TLE paper [C-002]. RRR falls (5.71 to 5.02); with an unchanged phonon term of 17.7 it would imply ρ20 about 4.4 and ρ300 about 22 µΩ·cm, higher than before, not lower.

**Literature.** Thinning raises ρ in sputtered Nb films [C-001]; [C-005] is cited as not explaining the result.

**Alternatives.** The film-growth paper scales its four-probe curve to ρ300 = (van der Pauw sheet resistance) × (XRR total thickness) [C-002]; this paper's "first at 300 K using the Van der Pauw method" suggests, but does not state, the same. If so, four-point geometry cancels and the measured 300 K sheet resistance is ρ/t with the t used, so it fell from 9.60 to 8.97 Ω/sq whatever the true thickness. Choosing another true thickness cannot remove that: even with all 19.77 nm of the as-grown Nb [C-002] conducting, ρ300 − ρ20 of the ALE chip would be at most about 14.1 µΩ·cm. What could remove it: a thickness in the conversion other than the quoted one (for example metal only for one chip, total for the other), a van der Pauw error, or a real difference between the two pieces (the film was grown without substrate rotation [C-002]). None can be tested from the paper.

**Defence.** The paper reports the decrease as surprising and unexplained, and claims no benefit from it. It still uses the data to say resistivity is not disrupted (Sec. IV), so the gap is not only a stated caveat.

**Standard practice.** P-11 not met: no conversion procedure, no repeat, no uncertainty.

**Strongest reading.** The reported numbers differ; a real decrease of resistivity is not established, and the conversion or the chip comparison needs checking.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II, Fig. 5; C-002
- **Would settle it:** Sheet resistance by van der Pauw on one chip with the same contacts before and after ALE, plus XRR thickness.
- **Summary:** Implied sheet resistance and phonon resistivity are physically implausible for a thinned Nb film.

### D-05: Fractional changes

**Claim (verbatim).** "While the Nb film thickness is reduced by 15% from ALE, the Tc is retained within ∼2.6% of the as-grown film." (Sec. III.C)

**Internal evidence.** 4.0/22.5 = 17.8%, not 15%. (9.24 − 9.01)/9.24 = 2.49%, stated as about 2.6%.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** P-6.

**Strongest reading.** Total thickness fell about 18% and Tc about 2.5%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.C, Table II
- **Would settle it:** Correct the percentages.
- **Summary:** 15% does not follow from 22.5 and 18.5 nm.

### D-06: Tc change within the thickness expectation

**Claim (verbatim).** "The superconducting transition temperature of the ALE-treated films is maintained up to the expected decrease associated with reduced film thickness." (Abstract; Sec. V)

**Internal evidence.** Tc falls 0.23 K (Fig. 5), within the quoted 0.2–0.4 K. But the expectation comes from sputtered films with much lower Tc (D-07), thickness includes oxide and the ALE value has no stated measurement (D-01), and there is one chip pair. In the TLE paper two nominally identical runs give 9.24 and 9.05 K, and one film fell from 9.05 to 8.78 K on storage [C-002].

**Literature.** Pinto et al. show Tc falling as thickness is reduced [C-001]. Ref. 17 has no thickness series at this scale in its own data [C-002].

**Defence.** The two pieces come from the same grown film, and the sapphire films of ref. 8 alone give a similar slope (7.31, 7.91, 8.11 K at 13.5, 19.5, 22.5 nm, roughly 0.3 K over 4 nm) [C-001]. This supports compatibility, not attribution: there is still one pair and no unetched control of the final thickness.

**Alternatives.** Aging or air exposure between measurements; chip-to-chip variation; thinning; process damage. The data do not separate these.

**Standard practice.** P-3: no unetched chip re-measured at the same time; no thickness series.

**Strongest reading.** Tc stayed above 9 K, falling by 0.23 K in one chip pair, no more than published thinning trends would give.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Table II; C-001; C-002
- **Would settle it:** Tc of several chips at several ALE cycle numbers against unetched TLE films of matched metal thickness, measured with the same aging.
- **Summary:** The size of the drop is compatible with thinning, but the expected value is borrowed and the thickness is not established.

### D-07: Expected drop from ref. 8

**Claim (verbatim).** "based on thickness dependence reported in ref.8 a decrease in Tc of ∼0.2–0.4 K is expected for a thickness change from 22.5–18.5 nm" (Sec. III.C)

**Internal evidence.** Pinto Table I (sputtered, SiO2 and sapphire): 19.5 nm films 7.5–7.9 K, 22.5 nm 7.9–8.1 K, 25 nm 8.40 K [C-001], a slope of order 0.1 K/nm, so 0.2–0.4 K for 4 nm is a fair reading of that series.

**Literature.** [C-001].

**Alternatives.** TLE films, with near-bulk Tc at 22 nm, need not follow the same curve.

**Standard practice.** P-3.

**Strongest reading.** For Nb films like those of ref. 8, 4 nm of thinning near 20 nm lowers Tc by a few tenths of a kelvin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Sec. III.C
- **Would settle it:** A thickness series of TLE films.
- **Summary:** The number is fair for ref. 8's films; transfer to TLE films is untested.

### D-08: Some disorder introduced

**Claim (verbatim).** "The RRR is slightly decreased and the superconducting transition width is broadened after ALE, however, suggesting that some disorder is introduced from the process" (Sec. III.C)

**Internal evidence.** RRR falls 5.71 to 5.02 and ΔTc rises 28.7 to 38.3 mK. Thinning alone lowers RRR through surface scattering [C-001]. Two nominally identical TLE runs differ by 12 mK in width, as much as the change here, and by 0.27 in RRR, less than half the change here (29 vs 41 mK, 5.71 vs 5.44) [C-002].

**Literature.** [C-001], [C-002].

**Alternatives.** Thinning; chip variation.

**Standard practice.** P-7: one pair.

**Strongest reading.** RRR is lower and the transition broader after ALE; the cause is not isolated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II; C-001; C-002
- **Would settle it:** Compare with unetched film of the same final metal thickness.
- **Summary:** Changes are real in this pair but thinning or variation can explain them.

### D-09: No degradation of DC properties

**Claim (verbatim).** "We have demonstrated an ALE process for Nb that enables etching with sub-nanometer precision and surface smoothing without degrading the DC superconducting or electrical properties of the material." (Sec. V)

**Internal evidence.** Tc −0.23 K, ΔTc +33%, RRR −12% (Table II). The resistivity comparison is unreliable (D-04). The text itself says some disorder is introduced.

**Literature.** None.

**Defence.** The authors could say "without degrading" means without significant degradation, the wording of the Fig. 5 caption and Sec. III.C, which also admit some disorder. No uncertainty or replicate defines what is significant, and Sec. V drops the qualifier.

**Alternatives.** Degradation hidden by a scale error in ρ.

**Standard practice.** P-5: one chip pair, no uncertainties.

**Strongest reading.** Superconductivity survives ALE with Tc above 9 K and modest changes in RRR and width.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II, Sec. III.C
- **Would settle it:** Replicated before/after measurements on the same chips with XRR thickness.
- **Summary:** RRR and transition width got worse by the paper's own table.

### D-10: Overlayer does not disrupt Tc or resistivity

**Claim (verbatim).** "Our DC electrical data indicate that it does not disrupt Tc or normal-state resistivity for ∼20 nm-thick Nb films" (Sec. IV (oxyfluoride layer))

**Internal evidence.** Tc: one pair, small drop. Resistivity: see D-04. XPS was on sputtered films, transport on TLE films.

**Literature.** None.

**Alternatives.** A conducting or insulating overlayer changes the effective metal thickness.

**Standard practice.** P-5, P-11.

**Strongest reading.** A ~20 nm film with the ALE surface still superconducts above 9 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II, Sec. II
- **Would settle it:** Same-chip sheet resistance before and after ALE and XPS on the measured film.
- **Summary:** Holds roughly for Tc; the resistivity evidence cannot carry it.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines in the registry
- Registry changes made in this phase: none
