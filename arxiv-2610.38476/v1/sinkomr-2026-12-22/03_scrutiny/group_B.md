# Group B: SGM maps

### B-01: intersecting circular fringes

**Claim (verbatim).** "we also observe multiple circular fringes that intersect each other." (p.3)

**Internal evidence.** Arc-shaped fringes are visible in Fig. 1c and 1e above pixel noise, and more clearly in the lock-in maps (Fig. 3c-f, S2c). The lock-in map taken in a separate run correlates with the DC map after alignment (Fig. S2).

**Literature.** Not needed.

**Alternatives.** Drift or telegraph noise would not repeat between runs; Fig. S2 argues against it. Topography is flat by design (p.10).

**Standard practice.** A map with the tip grounded or retracted is not shown (P-3); the Vtip dependence partly serves.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1c, 1e, 3c-f, S2
- **Summary:** Fringes are visible in two acquisition modes.

### B-02: Isw reduction maximal at junction centre

**Check.** Fig. 1c and 1f show the broad minimum near x = 0, y = 0 for Vtip = +10 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible directly in the map and line cut.

### B-03: 32 nA difference between two curves

**Claim (verbatim).** "A difference of ∆Isw = 32 nA is observed between the two curves." (p.4)

**Internal evidence.** 225 - 193 = 32 nA for two single V-I curves (Fig. 1d). The points are 0.33 µm apart on a background that rises away from the centre (Fig. 1f). In the line-averaged cut the values there are about 215 and 195 nA (read at 600 dpi, ± 5 nA), a difference of about 20 nA that still includes the background slope. Single switching events scatter; no repeat statistics are given (P-2).

**Literature.** Not needed.

**Alternatives.** Background slope and switching noise account for part of the 32 nA.

**Standard practice.** Fringe amplitude is normally quoted after background removal with its scatter.

**Strongest reading.** Two single curves differ by 32 nA; the fringe contrast itself is smaller.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, 1f
- **Would settle it:** background-subtracted fringe amplitude with repeated sweeps.
- **Summary:** The difference is real for two curves but is not the fringe amplitude.

### B-04: conductance map has the same pattern as Isw

**Check.** Figs. 1c, 1e and the paired cuts in 1f show the same arcs and extrema. Both come from the same V-I curves, so alignment is automatic; no correlation coefficient is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two maps visibly share arcs and background.

### B-05: Isw·Rn constant, also observed here

**Claim (verbatim).** "the Isw · Rn product is observed to be constant and independent of back-gate voltage [40, 41]. This direct link is also observed here" (p.4)

**Internal evidence.** No product is plotted. From Fig. 1d, taking R = 1/G: 225 nA × 234 Ω = 52.7 µV and 193 nA × 242 Ω = 46.8 µV, a 12 % difference. Fig. 1f shows correlation, not constancy.

**Literature.** Ref. [41] says IcRn is nearly constant away from the neutrality point, but also that it oscillates with the Fabry-Pérot resonances because Ic oscillates about three times more strongly than Rn [C-002]. Ref. [40] shows that Ic and G oscillate together; no statement on the product was found in it [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Plot Isw/G against position (P-8).

**Strongest reading.** Isw and G are positively correlated, with fringes at the same places.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d; C-002
- **Would settle it:** a map of Isw/G.
- **Summary:** Correlation holds; a constant product is not shown and the cited source reports it oscillating.

### B-06: lock-in and DC-fit extrema line up

**Check.** After a shift of (-500, -180) nm the cuts in Fig. S2f share the broad shape and most marked extrema. The maximum correlation is only about 0.5 (Fig. S2d), includes the smooth background, and the extrema were marked by eye (P-5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fringe positions agree qualitatively after alignment.

### B-07: the two conductance measurements give consistent results

**Claim (verbatim).** "Here we demonstrate that measurements of the junction conductance G performed either by extracting this value from DC bias measurements … or by measuring it with a lock-in amplifier give consistent results, and can therefore be considered equivalent." (p.10-11)

**Internal evidence.** The values do not agree. At the same nominal VBG = -20 V and Vtip = 10 V, the DC fit gives 105-115 e²/h (Figs. 1e, S2a, S2f) and the lock-in gives 72-80 e²/h (Figs. S2c, S2f, 3f): the DC values are about 45 % higher. The colour scales and axes are printed; reading uncertainty is about 2 e²/h. The text notes that G from the fit is enhanced by excess current (p.4), which fits, but then the two are different quantities.

**Literature.** Not needed.

**Alternatives.** The gap is expected from a linear fit at 300-400 nA with an offset versus a differential measurement at 2 µA, or from a different thermal cycle; neither is quantified.

**Standard practice.** State both values and the reason for the offset (P-7).

**Strongest reading.** The two methods show fringes at about the same positions; their absolute values differ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1e, 3f, S2a, S2c, S2f
- **Would settle it:** dV/dI and V/I from one sweep at the same bias.
- **Summary:** The absolute conductances differ by about 45 %; only the pattern agrees.

### B-08: circular fringes at negative tip bias

**Claim (verbatim).** "similarly to Fig. 1c of the main text, circular fringes of approximately constant switching current are present, superimposed to the global background modulation." (p.10)

**Internal evidence.** Fig. S1 is a 6 × 1.2 µm strip with noisy pixels and one bright row near y = 0.5 µm. The enhancement toward the centre is clear. Some slanted structure can be seen, but circularity cannot be judged over 1.2 µm (crop at 400 dpi).

**Literature.** Not needed.

**Alternatives.** Row-to-row switching noise.

**Standard practice.** A full map (P-3). The lock-in maps at -10 V (Fig. 3c) do show arcs.

**Strongest reading.** Background enhancement is seen; fringes at negative bias are shown by Fig. 3c,d for G, not clearly by Fig. S1 for Isw.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1
- **Would settle it:** a full-area Isw map at -10 V.
- **Summary:** Fig. S1 does not show circular Isw fringes clearly.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
