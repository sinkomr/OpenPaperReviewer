# Group B: Cross-talk and annealing of solid neon

Passages re-read: Sec. IV (pp. 4-5), Fig. 3 (page image viewed).

### B-01: Cc drop at the triple point

**Check.** Fig. 3(a) shows a sharp drop of Cc near 24.5 K on cooling and recovery on warming, as expected for freezing of a liquid layer.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Cooling/warming hysteresis above ~13 K

**Check.** In Fig. 3(a) the warming trace (orange) lies below the cooling trace (purple) from ~13 K to the triple point, by up to ~0.02 pF (~1%). The sweep rate (3 K/h) is stated, but hysteresis versus rate is not shown (P-24), so a thermal-lag contribution is not excluded; the irreversibility seen in Fig. 3(b) at fixed T shows a real slow change exists.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: Structural change in the bulk

**Claim (verbatim).** "From the observed behavior we conclude that, at sufficiently high temperatures, some structural changes occur in the bulk solid neon over time." (Sec. IV, pp. 4-5)

**Internal evidence.** Figs. 3(a)-(b): Cc drifts down irreversibly at fixed T above ~13 K and is restored on melting. That shows a slow, irreversible change of the dielectric between the electrodes.

**Literature.** No reference is given for this interpretation. The paper later cites drastic structural changes of noble-gas films below the triple point [10, 35, 36] (records only).

**Alternatives.** (1) Change of film thickness or geometry, for example sublimation and redeposition elsewhere in the cell or filling line: the vapour pressure is mbar-level above 16 K (D-04), so mass transport is possible. (2) Change in film coverage or edge shape over the 0.2 mm gaps, to which Cc between adjacent electrodes is most sensitive. (3) Density change, strain or grain coarsening in the bulk (the claim). Nothing measured separates these; the paper itself says "it is impossible to make any definite conclusion about such possibilities" (Sec. IV, p. 5).

**Standard practice.** A thickness check (Eq. 1 from CBT) before and after anneal would separate (1) from (3) (P-7, P-24). Not reported.

**Strongest reading.** At temperatures above ~13 K the neon dielectric configuration changes slowly and irreversibly; that the change is structural and in the bulk is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)-(b); Sec. IV p. 5
- **Would settle it:** CBT (sample thickness) recorded before and after each anneal alongside Cc.

### B-04: 1.5% decrease over 18 h

**Check.** Fig. 3(b): ~2.043 to ~2.012 pF over 18 h, i.e. ~1.5%, with decreasing slope. Agrees.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: Annealing removes the thermal-history effect almost completely

**Claim (verbatim).** "From this observation we conclude that sufficiently long annealing at high temperature removes the thermal-history effect almost completely." (Sec. IV, p. 5)

**Internal evidence.** Fig. 3(c): trace 1 shows the large hysteresis bump of Fig. 3(a); after an 18 h anneal, trace 2 (cooling to 4.75 K and warming to 18.2 K) shows cooling and warming nearly overlapping; after a further 2 h, trace 3 overlaps even more closely. The ~0.1% drop during the second anneal shows the drift has slowed by more than an order of magnitude.

**Literature.** None cited; annealing of quench-condensed hydrogen films is cited for mobility [24].

**Alternatives.** Hysteresis could be reduced because the slow process has simply run its course at 18.2 K rather than because of "annealing" in a structural sense; that does not affect the claim as written, which concerns the effect on Cc.

**Standard practice.** One sample is shown (P-15). The transport sample used a different protocol (20 K, 36 h) and its Cc(T) curve is not shown. Optional, not required for the claim.

**Strongest reading.** For the sample shown, the thermal-history effect is reduced to near the trace width after ~20 h at 18.2 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c)

### B-06: Annealed Delta Cc/Cc ~ 7e-3 over 1.4-20 K

**Check.** Fig. 3(c) covers only ~5-18 K for traces 2-3, over which Cc rises ~2.003 to ~2.012 pF (~0.5%); extrapolating to 1.4-20 K, 7e-3 is plausible but the curve itself is not shown. For comparison, Delta eps/eps ~ ((eps-1)/eps) Delta rho/rho = 0.196 x 3e-2 ~ 6e-3, so "reasonable agreement" holds as an order of magnitude. The density variation from [28, C-007] was not found in its abstract.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-07: Cross-talk varies substantially with T and is affected by annealing

**Claim (verbatim).** "the capacitive cross-talk for the thickness of solid samples on the order of a millimeter varies substantially with the temperature and is strongly affected by the sample annealing." (Abstract)

**Internal evidence.** Fig. 3: Cc changes by ~1% between cooling and warming, ~1.5% during an 18 h anneal. Its importance follows from the paper's own numbers: the in-phase cross-talk is Vin G Cc/C0 = 10 mV x 10 x 2.0 pF/164.7 pF ~ 1.2 mV, so a 1% change is ~12 uV, comparable to the whole electron signal on neon (Vx <= 45 uV, Fig. 4). "Substantially" is justified relative to the signal, although the paper does not spell out this comparison.

**Literature.** None needed.

**Alternatives.** Covered under B-03; they concern the cause, not the observation.

**Standard practice.** Shown for one 1.23 mm sample; "on the order of a millimeter" generalises from it and from the transport samples, whose Cc data are not shown (P-15).

**Strongest reading.** As written, for the sample shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)-(c)

### B-08: No evidence on surface morphology

**Check.** A bulk interelectrode capacitance cannot resolve surface morphology; the statement is a correct limitation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-07 (cross-talk subtraction underlying D-01)
- Registry changes made in this phase: none
