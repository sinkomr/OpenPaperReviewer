# Group B: Cross-talk and annealing

### B-01: Cross-talk varies with T and annealing

**Claim (verbatim).** "the capacitive cross-talk for the thickness of solid samples on the order of a millimeter varies substantially with the temperature and is strongly affected by the sample annealing" (Abstract; Sec. IV, p. 5, Fig. 3)

**Internal evidence.** Fig. 3(a) (d = 1.23 mm): on the first cooling and warming the cross-talk capacitance Cc differs by up to about 0.012 pF (0.6%) between cooling and warming near 18 to 22 K and falls sharply at the triple point; Fig. 3(b): Cc drops from 2.043 to 2.012 pF in 18 h at 18.2 K (1.5%, recomputed); Fig. 3(c): after annealing the traces lie 0.036 pF (1.8%) lower and the thermal-history hysteresis is much smaller. Against the relevant scale this is large: the electron signal at 16 to 20 K is about 3e-4 of the cross-talk (1.17 mV, computed from the stated values), so changes of 1e-3 to 1e-2 in Cc matter.

**Literature.** Cited densities [27, 28] concern the size of the effect (B-04), not this observation. Annealing of neon films changing their dielectric and morphological state is consistent with [10] (C-002, thin films at 12 K).

**Alternatives.** Thermal contraction of the sample or the cell, pressure and gas-density changes in the capillary, and bridge drift could contribute; the paper gives the cross-talk by a bridge with no drift test. The effect is large and reproducible in form between traces, so a gross artefact is unlikely.

**Standard practice.** Show the effect on more than one sample (P-19); one sample is shown.

**Strongest reading.** For one 1.23 mm neon sample, Cc changes by 0.6 to 1.5% with thermal history and annealing, in the way the abstract says.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)-(c), p. 5
- **Summary:** Fig. 3 shows the stated changes in Cc for one sample; "strongly" is relative to the tiny electron signal.

### B-02: 1.5% drop in 18 h

**Check.** Fig. 3(b) read at 300 dpi: 2.043 pF at t = 0 and 2.012 pF at t = 18 h (reading uncertainty about 0.001 pF), a drop of 1.5%; the slope is still negative at 18 h, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the figure gives 1.5% as stated, with a decaying rate.

### B-03: Annealing removes thermal history "almost completely"

**Claim (verbatim).** "we conclude that sufficiently long annealing at high temperature removes the thermal-history effect almost completely" (Sec. IV, p. 5)

**Internal evidence.** Fig. 3(c): trace 1 differs from the later traces by up to 0.055 pF (2.7%) near 22 K; traces 2 and 3 are nearly flat and smooth. The second anneal (2 h) still lowers Cc by 0.003 pF (0.15%) and trace 3 lies 0.004 pF (0.2%) below trace 2 at 5 K, so reproducibility between cycles after annealing is about 1e-3, not 1e-4. The traces plotted for 2 and 3 are not separated into cooling and warming, so the remaining hysteresis cannot be read off.

**Alternatives.** A continuing slow relaxation (still seen after 2 h) rather than a removed history effect. The text itself says the underlying cause is not identified.

**Standard practice.** Report the residual cooling-warming difference as a number (P-3, P-25). Not done.

**Strongest reading.** Annealing reduces the thermal-history effect by about an order of magnitude and leaves a residual of the order of 1e-3 in Cc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), p. 5
- **Would settle it:** the residual cooling-warming and cycle-to-cycle difference of Cc after annealing, as a number
- **Summary:** the effect is much reduced, but a residual of about 1e-3 remains, so "almost completely" is loose.

### B-04: ΔCc/Cc of 7e-3 matches the density variation

**Claim (verbatim).** "the measured capacitance Cc is found to vary by about ∆Cc /Cc ≈ 7 × 10−3 in the temperature range from 1.4 to 20 K, which is in reasonable agreement with the corresponding variation of the density ρ of solid neon" (Sec. IV, p. 5)

**Internal evidence.** Fig. 3(c) shows only 4.75 to 18.2 K: Cc rises 2.003 to 2.010 pF (trace 2, 0.35%) and 1.999 to 2.007 pF (trace 3, 0.40%) over that range, about half of the quoted 7e-3; the data below 4.75 K and up to 20 K are not shown. The paper gives no model linking Delta rho/rho = 3e-2 to Delta Cc/Cc. For helium it quotes 1e-3 for 6e-3 (a ratio of 0.17); for neon 7e-3 for 3e-2 (0.23). A Clausius-Mossotti estimate (eps = 1.244, 3% density change) gives Delta eps/eps = 0.6%, the right order. So "reasonable agreement" is plausible in order of magnitude but the 7e-3 is not seen in the figure.

**Literature.** [28] opened as a record only (title "Thermal and elastic properties of solid neon", matches); the 3e-2 is not checked (C-009, metadata).

**Alternatives.** The 7e-3 could be taken on a different sample not shown.

**Standard practice.** Show the data behind a quoted number (P-17).

**Strongest reading.** Cc changes by about 0.4% between 4.75 and 18 K, of the order expected from the density change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), p. 5
- **Would settle it:** the Cc(T) trace of the annealed transport sample from 1.4 to 20 K
- **Summary:** the figure shows about 0.4% over 4.75 to 18 K, not the quoted 0.7% over 1.4 to 20 K.

### B-05: Steady cross-talk after the 36 h anneal

**Claim (verbatim).** "This particular sample was annealed at T = 20 K for 36 hours until the measured capacitance Cc reached a steady value to ensure a time-independent cross-talk signal at a fixed temperature in the range from 1.4 to 20 K." (Sec. V, p. 6)

**Internal evidence.** Asserted for the transport sample (d = 0.78 mm); Fig. 3 shows a different sample, thickness and anneal temperature. The precision needed is high: cross-talk 1.17 mV; the electron signal at 20 K is about 0.33 µV (R about 14 MΩ, Eq. 3), 2.8e-4 of it. Residual changes of 1e-3 in Cc (B-03) correspond to 1.2 µV. Evidence that the subtraction works to about 1e-4: the R(T) curve in Fig. 5 is smooth, and the point-to-point scatter of R at 19 to 20 K is about ±15% (inset), equal to about 0.1 to 0.15 µV in Vx. A constant systematic of 0.1 µV would change R(20 K) by about 15%, which would alter the fitted slope and density by tens of percent, not by the factor of 100 at issue in D-06.

**Alternatives.** The reference sweep and the electron sweep differ in thermal history, bias and the presence of charge; a drift between them would be misread as electron response.

**Standard practice.** Show the cross-talk reference before and after the electron run, with its reproducibility (P-8, P-9, P-25).

**Strongest reading.** The subtraction is good to about 0.1 to 0.15 µV (random part), but its systematic part is not bounded by any data shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V p. 6; Fig. 3(c); Fig. 5 inset
- **Would settle it:** the cross-talk trace taken before and after the electron sweep, subtracted, as a number in µV
- **Summary:** steadiness is asserted, not shown for this sample; the smooth data bound the random part only.

### B-06: No evidence that annealing improves surface morphology

**Check.** The paper states this itself (Sec. IV) and Fig. 3 contains no morphological probe; the title's "annealed" refers to the cross-talk preparation, and no un-annealed electron measurement is shown. This is a correct, stated limitation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the paper's own limitation, consistent with its data.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05 (for D-01, D-02)
- Registry changes made in this phase: none
