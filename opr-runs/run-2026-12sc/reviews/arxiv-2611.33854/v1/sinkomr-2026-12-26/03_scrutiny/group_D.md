# Group D: Thermal cycles

### D-01: Reproducible across four cycles

**Claim (verbatim).** "the cumulative distribution of Q pooled over the sweep is reproducible across four thermal cycles spanning 326 days, up to the reshuffling of strongly coupled TLSs" (Abstract)

**Internal evidence.** TC#1–TC#3 medians lie in 1.13–1.25 M (10 %). All four TC#4 medians are about 1.41 M. Read from Fig. 3b,c, TC#4 exceeds TC#3 by 0.24, 0.22, 0.20, 0.21 and 0.29 M at CDF levels 0.10, 0.25, 0.50, 0.75 and 0.90 (±0.04): the whole distribution is shifted, including the top. KS D is 0.13 between these cycles against 0.03 within each. TC#4 was measured in a different refrigerator (p. 3); TC#2 to TC#3 reached only 3.6 K.

**Literature.** Ref. 12 reports rearrangement of strong-TLS frequencies on thermal cycling with roughly unchanged spectral density [C-006]. That supports reshuffling, not an offset of the whole distribution.

**Alternatives.** (i) A different setup (filtering, shielding, readout, radiation, temperature) in TC#4: nothing excludes it. (ii) Absence of the widest TLS resonances: lifts low Q; whether it also explains the upper quantiles depends on how large a part of the band they affect (D-06). (iii) A change of the device surface over 326 days: not tested.

**Standard practice.** A claim of reproducibility across cycles normally separates the setup change from the cycle (P-9, P-11): a cycle repeated in the original refrigerator, or a reference device in both. One qubit is studied (P-16).

**Reply considered (defence pass).** The claim itself excepts the reshuffling of strongly coupled TLSs; TC#3 loses 30 % of points to χ²r < 2 against 8 % in TC#4 (Table S1); and above about 4.5 GHz the windowed D between one TC#3 and one TC#4 sweep is only 0.04–0.08 (Fig. S4a), which a uniform offset from the new refrigerator would not give. This keeps reshuffling plausible. It does not isolate it: a frequency-dependent setup change is still possible, and the stricter cut removes points unequally (D-05).

**Strongest reading.** For one qubit, the CDFs of TC#1–TC#3 (spanning one warm-up to room temperature and one partial warm-up to 3.6 K) agree closely, with medians within 10 %. TC#4 differs by about 0.2 M at all quantiles for a cause the data do not identify.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; p. 3; Table S2; C-006
- **Would settle it:** A further cycle of the same qubit back in the first refrigerator, or a reference qubit carried through both.
- **Summary:** TC#1–3 agree; TC#4 is offset at every quantile and confounded with a refrigerator change.

### D-02: Tight overlap at high and low Q, TC#1–3

**Check.** The main panel of Fig. 3b shows close overlap. In the log-log inset the TC#1 and TC#2 tails lie about a factor of 2 above TC#3 near Q = 0.01 M (read, ±30 %), so overlap at low Q is not tight.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b inset
- **Would settle it:** D restricted to the tail, or the tail fractions per cycle.
- **Summary:** Bulk overlaps; the low-Q tails differ by about a factor of two.

### D-03: Median spreads across cycles

**Check.** (1.25 − 1.13)/1.19 = 10 %; (1.43 − 1.13)/1.25 = 24 %; TC#4 minus TC#3 about 1.41 − 1.20 = 0.21 M. Figs. 3c and Table S2 agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values recompute from Fig. 3c and Table S2.

### D-04: Stricter cut narrows the spread

**Check.** Tables S1–S2: spread 24 % to 12 %. The cut removes 30 % of points in TC#2 and TC#3, far more than the visible resonance neighbourhoods alone; see D-05 and D-06 for what the narrowing means.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The numbers are as tabulated.

### D-05: Not an artefact of the filter

**Claim (verbatim).** "The stationarity of Fig. 3 is therefore not an artifact of the fit quality filter" (Sec. S2)

**Internal evidence.** Within-cycle D is 0.03 under both cuts and the TC#1–TC#3 spread is 10 % or 8 % (Table S2). The TC#3–TC#4 offset shrinks from 0.21 to 0.06 M and D from 0.13 to 0.06. The cut removes 30 % of TC#3 and 8 % of TC#4 points, preferentially low ones (B-04). From curves digitised from Fig. 3b, deleting exactly the lowest 30 % and 8 % would give medians of 1.48 M in both cycles (rises of about 0.27 and 0.07 M, close to the tabulated 0.23 and 0.07 M). This is the limiting case, but it shows that unequal removal of low points can produce the convergence by itself, so the convergence does not show that the two cycles share a baseline.

**Literature.** None needed.

**Alternatives.** The cut may also remove genuine resonance-affected points; it cannot show that what remains is an unbiased sample of the baseline.

**Standard practice.** Robustness is normally tested with a selection independent of the value compared, for example removing the same frequency intervals from all sweeps (P-15).

**Strongest reading.** Within-cycle and TC#1–TC#3 agreement do not depend on the choice between the two cuts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Tables S1, S2; Fig. S2
- **Would settle it:** Repeating Table S2 after masking identical frequency intervals in all sweeps instead of cutting on χ²r.
- **Summary:** Agreement within cycles 1–3 survives; convergence with cycle 4 can arise from unequal truncation.

### D-06: Disagreement confined to TLS neighbourhood

**Claim (verbatim).** "The disagreement is therefore confined to the neighborhood of the strongly coupled TLS, and away from it the Q baseline is unchanged across the two thermal cycles." (Sec. S4)

**Internal evidence.** Evidence is one TC#3 sweep against one TC#4 sweep (full-band D = 0.11) and one comparison window chosen for small D (4.48–4.98 GHz, D = 0.04, D/σ0 = 0.7). The plotted D curve reads about 0.17 for the window centred near 4.57 GHz, where the TC#3 sweep shows only narrow dips; with about 540 points per window per sweep, σ0 ≈ 0.061, so this is 2.8 σ0, above the Kolmogorov 95 % value of 1.36 σ0 (independent points assumed). The value of about 0.2 near 3.05 GHz is not counted against the claim, because that window contains a strong TC#3 resonance near 3.17 GHz. In favour of the claim, windows centred from 4.75 to 5.15 GHz read 0.04–0.08, and Fig. S4c shows no visible offset. Separately, the cycle-level curves of Fig. 3b imply a large affected fraction: if TC#4 were the baseline F4 and a fraction f of TC#3 points were depressed, and the affected frequencies were a typical sample of that baseline, then F3 − F4 ≤ f(1 − F4); at Q = 2.08 M, F3 = 0.90 and F4 = 0.82, so f ≥ 0.45 (0.35–0.53 for ±0.01 in each reading). If the resonances fell preferentially on high-baseline frequencies, a smaller f would do (the floor is then F3 − F4 = 0.08). Table S1 gives 30 % of TC#3 fits with χ²r ≥ 2, so a large affected part is not excluded, but it is then more than a few neighbourhoods.

**Literature.** No outside source bears on it.

**Alternatives.** A setup-wide change between refrigerators, plus the local resonance, would give the same picture: a large local D and smaller differences elsewhere. A D of 0.05 allows a median shift of roughly 0.1 M, so small windows' D does not exclude an offset.

**Standard practice.** Windows would be fixed in advance or all reported with a null level, over all TC#3 × TC#4 pairs, with signed quantile differences (P-8, P-17).

**Reply considered (defence pass).** The agreement of the upper part of the band is real evidence against a uniform offset. It covers one pair of sweeps and part of the band, while the text and the conclusion state it for everything away from the resonances.

**Strongest reading.** In the upper part of the band, for example 4.48–4.98 GHz, the two sweeps agree within sampling. The largest disagreement is at that resonance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4; Fig. 3b,c
- **Would settle it:** Median Q per frequency window for every TC#3 and TC#4 sweep, plotted as a signed difference with the within-cycle spread.
- **Summary:** The upper band agrees for one sweep pair; an unchanged baseline everywhere away from resonances is not shown.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
