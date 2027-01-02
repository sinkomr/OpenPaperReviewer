# Group E: heat Coulomb blockade

Blockade estimates use the heat-flow expression for N ballistic channels on an island with E_C = e²/2C, as written in [C-001] (Eqs. 3, 4) and following [C-002]: J = (Nκ0/2)(T_M² − T0²) + (N²E_C²/π²h)[I(x0) − I(x_M)], x = N E_C/(π k_B T), I(x) = ½[ln(x/2π) − π/x − ψ(x/2π)]. I fitted this over the paper's window. "Deficit" is N minus the fitted slope.

### E-01: no blockade observed

**Claim (verbatim).** "Notably, we do not observe the effect of heat Coulomb blockade (HCB), which would reduce the measured GQ by one ballistic channel" (p. 6; Conclusion: "free from heat Coulomb blockade")

**Internal evidence.** At the paper's window, slopes for |t| ≤ 4 equal 2|t|, not 2|t| − 1. For the three |t| = 4 states of Device 1 the difference from 7 is about one channel, far above fit errors. This is the main evidence. But the same windows sit beside an upturn showing extra cooling (C-01). Refitting **all** plotted points with y = a x + b(T_M^p − T0^p) + c, fixing a and scanning p from 3 to 7, a = 2|t| − 1 fits with equal or lower rms than a = 2|t| for all 15 states (p ≈ 4.5–6; a = 2|t| runs to the scan end, p = 7, and needs p ≈ 7–12 if the scan is extended). The fits include a free offset; without it 2|t| is slightly better (by up to 4%) for three |t| = 2 states and 2|t| − 1 for the other 12. One phonon term shared by all |t| ≤ 4 states of a device, without offset, also gives slightly lower rms for 2|t| − 1 (7.2 against 7.6×10⁻⁴ K² in Device 1, 10.0 against 10.2 in Device 2; p ≈ 4.5–5 against 7.5–8). The rms differences are modest (for example 3.4 against 4.1×10⁻⁴ K² for (−2,2)), so this does not show blockade is present; it shows the base-temperature curves do not exclude it. With a free and p = 5, a = 3.3 for (−2,0) and 7.3 for (−4,0).

**Literature.** The one prior moiré measurement found one channel suppressed in all states [C-001]. Blockade removes exactly one channel only for T ≪ N E_C/πk_B, with a crossover otherwise [C-002].

**Alternatives.** Partial blockade plus phonon cooling giving near-integer slopes by compensation.

**Standard practice.** P-8, P-19, P-20: bound phonon loss independently, fit the blockade formula. The authors' best reply, that three |t| = 4 states give 8 and not 7, holds in the fit window but assumes no phonon loss inside it.

**Strongest reading.** In the chosen window no deficit appears for |t| ≤ 4. The flat bath-temperature series (E-03) favours this reading, but it has its own inconsistency.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Figs. 2c, 3d, Supp. Note 3; C-001; C-002
- **Would settle it:** a measured E_C and a phonon term pinned independently of the channel count (subtracting two channel numbers would cancel a full one-channel blockade along with the phonons)
- **Summary:** No deficit in the chosen window, but the full curves do not exclude one suppressed channel.

### E-02: large capacitance explains the absence

**Claim (verbatim).** "This absence of HCB arises from the large capacitance between the FR and the graphite back gate due to the very thin hBN dielectric (see Supplementary Fig. 2)." (p. 6)

**Internal evidence.** Supp. Note 3 gives C ≈ 40 fF (I get 34–46 fF for 9 µm², 7 nm, ε = 3–4), so E_C/k_B ≈ 23 mK. With this value the expected deficit in the window at T0 = 37 mK is 0.24 (N = 4), 0.40 (N = 8), 0.61 (N = 16). The observed deficit at N = 4–8 is about 0 (−0.1 to 0.1). To bring it to ≲0.1 at N = 8 needs C ≳ 200 fF, about five times the estimate. A deficit of 0.24–0.40 is 5–6% of G_Q, about what a 2–2.5% error in voltage gain would produce, and the paper states no gain uncertainty; the mismatch is firm only if calibration is better than that. The Note itself says the estimate predicts blockade above t > 3 and offers a larger real capacitance as a possibility; the main text (p. 6) states that explanation as fact.

**Literature.** The crossover formula [C-001, C-002].

**Alternatives.** Compensation by phonon cooling (E-01); extra capacitance.

**Standard practice.** Measure E_C (Coulomb diamonds, or a fit at low channel number) (P-21).

**Strongest reading.** A thin dielectric raises C and weakens blockade.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Supp. Note 3, Supp. Table 2; C-002
- **Would settle it:** a measured E_C
- **Summary:** The paper's own capacitance predicts a visible deficit that is not seen.

### E-03: bath-temperature series

**Claim (verbatim).** "we measure GQ for the (−4, 0) state in Device 1 as a function of bath temperature, and find that it remains nearly constant up to 50 mK, as shown in Figure 2(e)." (p. 6)

**Internal evidence.** Fig. 2e shows four values near 8.0 (50 mK: about 7.95 ± 0.2). Their raw data and windows are not shown. Bath 50 mK means T0 = 56 mK (Supp. Table 1). A single heat-balance function J = F(T_M) − F(T0) fitted to the Fig. 2c data (which reach 84 mK) predicts, for the same width of window, slopes of about 8.2, 8.3, 8.6–8.7 and 9.1–9.2 at T0 = 37.6, 41.4, 47.8 and 56.1 mK. The reported value at the top is lower by about 1.2, several error bars. With a narrower window that stops near 62 mK at every temperature, the prediction at 56 mK is about 8.5–8.6 and the gap about 0.5. The test is also weak: with the paper's C = 40 fF the predicted deficit at N = 8 only changes from 0.40 to 0.33 between T0 = 37.6 and 56.1 mK, so a flat series at this precision would not exclude blockade. Either the windows differ, the conditions changed, or something in the analysis is not described. I cannot tell which.

**Literature.** None.

**Alternatives.** Fit windows that shrink with T0; recalibrated gain.

**Standard practice.** P-8, P-12.

**Strongest reading.** Four values fitted by an unstated procedure agree near 8.0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,e; Supp. Table 1
- **Would settle it:** the T_M(J_Q) data and fit window at each bath temperature
- **Summary:** The flat series is hard to reconcile with the base-temperature curve and barely tests blockade.

### E-04: expected onset

**Claim (verbatim).** "From this estimation, for our devices, the effect of HCB is expected above t > 3 since our electron temperature was ∼ 37mK and ∼ 45mK for device 1 and device 2, respectively." (Supp. Note 3)

**Internal evidence.** The table's T_CB = N e²/(2πk_B C) recomputes (7.4 mK per channel). Comparing T_CB with T0 treats the crossover as sharp.

**Literature.** The crossover is gradual [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Evaluate the formula (P-20): with this C the deficit is already 0.24 at t = 2.

**Strongest reading.** Blockade should be strongest for large |t|.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Table 2; C-002
- **Would settle it:** the evaluated formula alongside the data
- **Summary:** T_CB values are right, but partial blockade is expected below t = 4 as well.

### E-05: blockade explains |t| = 6, 8

**Claim (verbatim).** "For higher Chern numbers (|t| = 6 and 8), [...] most likely due to heat Coulomb blockade effect" (p. 9)

**Internal evidence.** Deficits are 0.58 ± 0.17 (N = 12) and 1.17 ± 0.23 (N = 16). The capacitance needed to hide blockade at N ≤ 8 (E-02, ≥200 fF) allows at most about 0.2 at N = 16. With 40 fF the prediction is 0.52 and 0.61: nearer, but then N = 4–8 should show 0.24–0.40. I found no single C that gives both. The (−8,0) deficit also exceeds the one-channel maximum, within its error; the text suggests fit uncertainty.

**Literature.** [C-002].

**Alternatives.** Gain error at low resistance (1% in voltage gain moves a slope of 16 by about 0.4).

**Standard practice.** P-20, P-21.

**Strongest reading.** Some shortfall is seen at large N; its cause is open. The paper hedges ("most likely", and p. 9 allows measurement uncertainty for N > 10), and no headline claim rests on this attribution, so stating the cause as unknown is a correction that leaves the conclusions as they are.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 13, Supp. Note 3; C-002
- **Would settle it:** measured E_C and the formula fitted to all N together
- **Summary:** No one capacitance gives no deficit at N ≤ 8 and the observed deficits at N = 12 and 16.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
