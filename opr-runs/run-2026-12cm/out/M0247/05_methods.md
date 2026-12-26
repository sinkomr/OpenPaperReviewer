# Methods deep-dive

## Topic 1: Time-resolved BLS detection

**What the paper does.** Integrates BLS intensity over 4.88–5.33 GHz at a probing angle of 11.48° (pp. 2–3).

**What standard practice requires.** To speak of the condensate alone, something that separates it from gas near the bottom; the bottom-band signal is the sum of the two [C-002].

**Assessment.** Sound for the low-energy population, with good dynamic range (about three decades above the floor). Gap: no spectra, linewidth or phase information.

**Claims affected.** E-02, E-03, B-05, E-04.

**What would close it.** Frequency-resolved spectra during and after pulse 2.

## Topic 2: Two-pulse, two-frequency pumping and controls

**What the paper does.** Records pulse 1 alone, pulse 2 alone and both, for three fp2 (Fig. 2); scans P2 at two of them (Fig. 3).

**What standard practice requires.** Single-pulse controls; comparison of frequencies at equal drive relative to threshold [C-003] [C-006].

**Assessment.** The single-pulse controls are sound and carry B-07. Gap: nominal power only; no threshold or absorbed power per frequency; no f⊥ power scan; no variation of delay, pulse-1 power or pulse-2 length.

**Claims affected.** B-08, D-02.

**What would close it.** Threshold and reflected-power measurements at the three frequencies; delay and pulse-1 scans.

## Topic 3: Decay-time extraction

**What the paper does.** Exponential fits on individually chosen intervals; 1σ over repetitions (p. 4, Fig. 3).

**What standard practice requires.** A stated common rule or listed intervals, the repetition count, and a check that the result survives other intervals.

**Assessment.** Gap. Refits of the traces extracted from the figure's vector paths reproduce the reference value (0.122 µs, median over windows), but for 16 GHz traces with a second maximum τ depends on the interval: at 40 dBm, fits of the whole post-maximum decay give 0.18–0.22 µs and fits of its flatter middle stretch 0.25–0.31 µs, against 0.249 µs in Fig. 3c. At 9.864 GHz, 46 dBm, refits give 0.20–0.22 µs against 0.19 µs. The refits use traces as plotted, which may be averaged or smoothed, not the per-repetition data.

**Claims affected.** C-05, C-07; C-06 and C-08 are robust to it.

**What would close it.** Fit intervals, repetitions and per-repetition data.

## Topic 4: Stability and normalization

**What the paper does.** Plots "normalized" intensity; the normalization is not defined.

**What standard practice requires.** Traces that share a drive history should coincide, or the drift should be stated.

**Assessment.** Gap. In Fig. 3, before pulse 2 is applied (4.75–4.98 µs) the median level ranges 0.61–0.94 at 9.864 GHz and 0.62–0.95 at 16 GHz, and the first maxima 2.6–4.0, ordered roughly with P2 (rising in panel a, falling in panel b). The pulse 2 of that period has not yet acted, so something else differs between runs: drift during the sweep is one possibility. τ is insensitive to a scale factor, so no verdict rests on this; comparisons of absolute height between powers carry about 50 % uncertainty.

**Claims affected.** None changed.

**What would close it.** State the normalization and sweep order; interleave reference and two-pulse runs.

## Topic 5: Sample and pumping description

**What the paper does.** Gives thickness, field, antenna width, pulse lengths, delay, repetition period (p. 2).

**What standard practice requires.** Also film parameters (substrate, magnetization, damping) and where the power is referred.

**Assessment.** Adequate for the qualitative results; one film at one field.

**Claims affected.** None.

**What would close it.** State these values.

## Topic 6: Data availability

**What the paper does.** States the data are openly available in a Zenodo record.

**What standard practice requires.** An accessible record or stated access conditions.

**Assessment.** Gap: the record was restricted on 2026-12-26 [C-009].

**Claims affected.** E-05.

**What would close it.** Open the record.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | E-05; C-05; Topic 6 |
| P-2 | Values agree across figures | departs | Topic 3; Topic 4 |
| P-3 | Controls for each effect | departs | B-07 complies; B-08; Topic 2 |
| P-4 | Alternatives tested | departs | B-05, B-08, D-02 |
| P-5 | Processing and fit choices | departs | C-05, C-07; Topic 3 |
| P-6 | Repetitions and selection | not enough detail to tell | C-05, C-07 |
| P-7 | Uncertainties and calibration | departs | C-07, D-02 |
| P-8 | Abstract follows from results | departs | C-07, E-03, E-04 |
| P-9 | Condensate separated from gas | departs | E-02; Topic 1 |
| P-10 | Equal drive across frequencies | departs | D-02; Topic 2 |
| P-11 | Common rule for decay fits | departs | C-05; Topic 3 |

## Effect on verdicts

No verdict changed.
