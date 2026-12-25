# Group D: Gate dependence

### D-01: Single-gate trends

**Check.** Fig. 3a left shows this. The +5 V setting lies outside the ±4 V range of Fig. 3b–d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Fig. 3a shows +25, +33 and −47% at 3 T for VTG = 0, −4, +5 V.

### D-02: Zero-crossing voltages

**Claim (verbatim).** "The top-gate trace crosses zero near +0.5 V, whereas the bottom-gate trace, with opposite gate dependency, crosses zero near −55 V." (Results, p.9; Fig. 3b)

**Internal evidence.** From a 400 dpi crop: the VTG trace crosses zero at +0.3 ± 0.1 V; the VBG trace (upper axis, ±80 V) at −45 ± 3 V. At −55 V it reads about −10%.

**Strongest reading.** Each gate reverses the sign at one voltage.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Quote the crossings from the data with uncertainties.
- **Summary:** Fig. 3b crosses zero near +0.3 V and −45 V.

### D-03: Fig. 3b confirms the gate dependence

**Claim (verbatim).** "The dependence of the saturated MRRa,c amplitude (at -3 T) on each gate voltage is confirmed in Figure 3b" (Results, p.9; Fig. 3a,b)

**Internal evidence.** Fig. 3a against 3b at ±3 T: zero gates 25 vs 18; VTG = −4 V 33 vs 22; VBG = −80 V −12 vs −30; VBG = +80 V 25 vs 18. Reading error is about ±2. MRRa,c near D = 0 is also 35 (Fig. 1b), 18 (Fig. 4a), 30 (Fig. 4c) and 26 (Fig. 6b). No sweep history, cooldown or temperature explains this. Fig. 4b, computed from the Fig. 3c,d resistance maps (p.11), differs more. With gate zero at D ≈ −0.09 V/nm, n ≈ 0.1×10^12 cm^-2 (parallelogram centre), it reads about +18 at VBG = −45 V, +7 at VTG = +1 V and −21 at VTG = +3.8 V, where Fig. 3b reads 0, −32 and about −38. At (D, n) = (−0.75, 2) it reads about −17, against −53 for the (−0.8, 2) trace of Fig. 4a.

**Alternatives.** Gate hysteresis, charge-trap drift, magnetic history or different temperatures; none is stated.

**Standard practice.** P-10, P-13: repeatability must be shown when the effect sizes compared are of this order.

**Strongest reading.** Fig. 3b confirms the direction of the dependence on each gate seen in Fig. 3a, but not the amplitudes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a; paper: Fig. 3b; paper: Fig. 1b; paper: Fig. 4a
- **Would settle it:** State sweep order and cooldown for each panel and show repeated traces.
- **Summary:** Fig. 3b confirms the trends, but differs by up to 18 points from Fig. 3a and by more from the Fig. 4b map.

### D-04: Opposite slopes identify D

**Claim (verbatim).** "The opposite slopes of the top and bottom gate dependency pinpoint the vertical displacement field (D) across the CrSBr layers as the driving parameter for the MRR sign change." (Results, p.9)

**Internal evidence.** Opposite slopes exclude density alone. The Fig. 4b axes imply 0.00684 V/nm per bottom-gate volt, about 0.20 V/nm per top-gate volt, and D ≈ −0.09 V/nm at zero gates. The Fig. 3b crossings (VBG ≈ −45 V, VTG ≈ +0.3 V) then sit at D ≈ −0.40 and −0.15 V/nm, with n ≈ −3.3 and +0.2×10^12 cm^-2. The map's zero contour also rises with n (about −0.56 to −0.35 V/nm between these densities), so the sign is not set by D alone. At the two crossing points the map itself reads about +18 and +26%, not zero (see D-03).

**Alternatives.** A top-surface-specific response, screening, contact gating by the bottom gate, or hysteresis.

**Standard practice.** P-14: if D alone controls the sign, both single-gate sweeps should cross zero at one D.

**Strongest reading.** A combination of the two gates, with a D-like component, sets the sign.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; paper: Fig. 4b
- **Would settle it:** Show MRR against D for single-gate sweeps and map cuts taken in one measurement run.
- **Summary:** Opposite slopes show a role for D, but the paper's map shows the sign also depends on n and disagrees with the sweeps' crossing points.

### D-05: Bottom gate dominates at 0 T

**Check.** Fig. 3c shows resistance changing mainly with VBG, and Fig. 3d a clear top-gate dependence at −3 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Fig. 3c contours are nearly vertical.

### D-06: Spin filtering blocks top-gate accumulation

**Claim (verbatim).** "The combination of these two effects prevents the top gate from efficiently accumulating charge at the top interface of the CrSBr channel because of the high vertical resistance imposed by spin filtering." (Results, p.9)

**Internal evidence.** Fig. 3c,d show the top gate matters for R only at −3 T. No frequency, sweep-rate or capacitance data test charge accumulation.

**Alternatives.** Top-surface charge may accumulate but not carry current while interlayer resistance is high, so R does not sense it. With R of order 10^7 Ω and gate capacitances of pF order, charging times would be far below the DC sweep time (an estimate by this review).

**Standard practice.** P-6: capacitance or sweep-rate dependence would separate these.

**Strongest reading.** The top gate affects the measured resistance much more once interlayer spin filtering is lifted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** Top-gate to channel capacitance at 0 and 3 T, or a sweep-rate study.
- **Summary:** A vertical resistance delays charging but does not stop static accumulation; an insensitive current path explains the map as well.

### D-07: D order follows MRR; n does not

**Claim (verbatim).** "Consistent with the previous observations, the D values follow the trend of the saturated MRR amplitude, whereas the n values show no clear correlation." (Results, p.10; Fig. 4a)

**Internal evidence.** At 3 T, H∥a for D = 1.2, 0.7, 0.1, 0 gives 50, 57, 49, 53%, so the order is not monotonic. H∥b is monotonic; H∥c nearly so (D = 0 below 0.1).

**Strongest reading.** Sign and large changes follow D across the seven settings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Plot MRR against D and against n for the seven settings.
- **Summary:** Monotonic for H∥b, nearly so for H∥c, not for H∥a.

### D-08: PMR at maximum positive D

**Claim (verbatim).** "At the maximum +D, the saturated PMR reaches ∼ +60% for H ∥ a and ∼ +35% for H ∥ c." (Results, p.10; Fig. 4a)

**Internal evidence.** Fig. 4a: the darkest blue trace (D = 1.2) reads about 50% for H∥a and 33% for H∥c.

**Strongest reading.** PMR up to about 57% for H∥a (at D = 0.7).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Correct the value or the label.
- **Summary:** At D = 1.2 the H∥a value is about 50%; 57% occurs at D = 0.7.

### D-09: NMR at maximum negative D

**Check.** Fig. 4a at D = −1.3 reads about −61, −65 and −66%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** −61, −65, −66%.

### D-10: No D effect for I along b

**Claim (verbatim).** "when I flows along the high-mobility b-axis, D has no clear effect on the MRR" (Results, p.10)

**Internal evidence.** Only Fig. S.9 carries this.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.10
- **Would settle it:** Supply Fig. S.9.
- **Summary:** Fig. S.9 was not supplied.

### D-11: Both n definitions agree

**Claim (verbatim).** "Importantly, both approaches lead to the same overall trends and physical interpretation" (Results, p.11)

**Internal evidence.** The central D-versus-n comparison depends on how n is defined, and the second definition is not shown.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.11
- **Would settle it:** Supply Fig. S.8 and the two coordinate transformations.
- **Summary:** The alternative definition is only in Fig. S.8.

### D-12: D rather than doping governs MRR

**Claim (verbatim).** "reveal that the displacement field, rather than doping, predominantly governs the sign and magnitude of magnetoresistance ratio (MRR)." (Abstract; Fig. 4)

**Internal evidence.** Fig. 4b colour-bar readings (±4): at D ≈ −0.28 V/nm MRR goes from +24% at n = −3 to −6% at n = +3 (×10^12 cm^-2); at D ≈ 0 it goes from +30% at n = 0 to 0% at n = +5.8. So n changes the sign at fixed D. The zero contour runs from about (−5, −0.65) to (6, 0). Across the map, a D sweep at n = 0 spans about 55 points, more than n spans at D = 0 (30), so D is the larger lever within these gate ranges. In field units, 6×10^12 cm^-2 corresponds to e·n/(2ε0) = 0.54 V/nm, comparable with the D range, so the ranking depends on how the two axes are scaled. The n axis also gives the top gate about 8% of its geometric weight (A-02).

Fig. 4a (p.11) also shows H∥c at −12% for (D, n) = (−0.2, 8) against +18% at (0, 0), a large change at small ΔD. In the authors' favour, Figs. 4a and 6b show a larger negative MRR at negative D than the map does, which would widen the D lever; it does not remove the sign change with n.

**Literature.** Dual-gate convention: [C-010]. A published single-gate study explains gate dependence of CrSBr MR through carrier density and mobility [C-005, abstract].

**Alternatives.** n-driven changes; gate-dependent contact resistance; hysteresis between panels (D-03).

**Standard practice.** P-3, P-10, P-14.

**Strongest reading.** Within the measured window, moving along the paper's D axis changes MRRa,c more than moving along its n axis, and both change it, including its sign.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; paper: Fig. 4c; paper: Fig. 3b
- **Would settle it:** Fixed-n, swept-D and fixed-D, swept-n measurements with stated capacitances and measured density.
- **Summary:** D has a large effect, but the paper's own map shows n also reverses the sign, and the weighting of n is not fixed.

### D-13: Line cuts of the map

**Claim (verbatim).** "extracted line cuts of MRR(D) at n = 0 and MRR(n) at D = 0" (Results, p.11; Fig. 4b,c)

**Internal evidence.** Fig. 4c n cut (D = 0): 14% at −6, 30% at 0, 34% at +6. Fig. 4b along D = 0: about +17 to +19% at −6, +30% at 0, 0% or slightly negative at +6. The disagreement at positive n is about 30 points, far above the colour-reading error. The n = 0 cut also crosses zero at −0.43 V/nm against about −0.34 on the map.

**Alternatives.** The n cut may use the field-induced-FM definition of n or another offset; the caption says D = 0 of the same map.

**Standard practice.** P-10, P-11.

**Strongest reading.** The n = 0 cut agrees roughly with the map.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; paper: Fig. 4c
- **Would settle it:** Regenerate both cuts from the plotted array and state the definition of n used.
- **Summary:** The plotted n cut reads +34% at n = +6 where the map at D = 0 reads about zero.

### D-14: D as a control parameter

**Claim (verbatim).** "Our results identify the displacement field as an efficient electrical control parameter of spin transport in CrSBr" (Abstract)

**Internal evidence.** Figs. 4b,c show that at n = 0 the MRR changes from about +30% to −23% along D. This supports D as an effective handle; the stronger claim that it outranks doping is D-12.

**Alternatives.** n contributes too (D-12).

**Standard practice.** P-13: one device.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; paper: Fig. 4c
- **Summary:** Gating along D reverses the MRR sign; this does not require that D be the only parameter.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 3 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-13
- Registry changes made in this phase: none
