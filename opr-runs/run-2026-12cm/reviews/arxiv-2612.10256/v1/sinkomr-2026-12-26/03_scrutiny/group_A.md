# Group A: Device, calibration and intralayer states

### A-01: spacer suppresses tunneling

**Check.** Ma et al. [C-008] use 5-6 hBN layers to reach the low-tunneling regime; 3.4 nm (about 10 layers) is thicker. This concerns equilibrium (gate) charge separation, not photo-excited carriers (see D-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A thicker spacer than the cited low-tunneling design.

### A-02: type-I alignment of MoSe2/WS2

**Claim (verbatim).** "The MoSe2/WS2 moiré heterobilayer has a type-I band alignment, with both the conduction and valence band edges located in the MoSe2 layer [48,49]." (p. 4)

**Internal evidence.** Not tested in the paper.

**Literature.** Kistner-Morris et al. [C-007] find type-I at zero field and report that a strong interlayer field switches the alignment to type-II, at a critical value near 0.15 V/nm in their device. [49] was not opened.

**Alternatives.** The paper's field reaches -0.16 V/nm. Whether that polarity and magnitude approach the transition here is unknown; sign conventions and field definitions differ between devices.

**Standard practice.** Quoting a zero-field alignment for a field-swept experiment normally needs the field range stated (P-3).

**Strongest reading.** Type-I at low and moderate field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; paper: Fig. 3(i)
- **Would settle it:** a WS2 exciton or interlayer-emission check over the field range used.
- **Summary:** The cited work shows the alignment is field-tunable near the largest fields used.

### A-03: two moiré-density estimates

**Claim (verbatim).** "These two methods provide comparable estimates of the moiré density." (SM Note 2)

**Internal evidence.** Landau levels: 9 T x e/h = 2.18e11 cm^-2 per level, over 0.18 V, times 2.20 V = 2.66e12 cm^-2 (matches 2.7e12). Geometry: 3.1 x 8.854e-12 x (1/21.9 nm + 1/20.5 nm)/e x 2.20 V = 3.56e12 cm^-2 (matches). The ratio is 1.32. The spacing of the 1/3, 2/3 and 1 ridges on the Fig. 3(i) axis (about 1.09e12 cm^-2 per third, ±0.05e12) implies about 3.3e12, a third value. The 0.18 V spacing has no uncertainty.

**Literature.** None needed.

**Alternatives.** Contact resistance, quantum capacitance, an error in an hBN thickness or dielectric constant, or a different spot could explain the gap; none is examined.

**Standard practice.** One calibration, with uncertainty, applied to all axes (P-2, P-3). The axes of Figs. 3(i), 4(c), S5 use the geometric capacitance while Notes 10 and 14 quote 2.7e12.

**Strongest reading.** The two estimates agree to about 30%. Filling labels come from the observed 2s features, so they do not depend on either.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM Note 2; Fig. 3(i)
- **Would settle it:** an uncertainty for each method and a statement of which calibrates each axis.
- **Summary:** The estimates differ by 32% and the plot axes use the larger one.

### A-04: intralayer correlated states

**Claim (verbatim).** "At least five correlated insulating states can be identified [black dashed lines in Fig. 2(e)], including the Mott insulator (𝜈m = 1) and generalized Wigner crystal states (𝜈m = 1/4, 1/3, 1/2, and 2/3), consistent with previous studies [6,41,54]." (p. 5)

**Internal evidence.** Fig. 2(e) shows 2s features at five positions; raw data in Fig. S4(c); repeated in Figs. S9 and S2(b). The 1/4 and 1/2 features are weak but recur.

**Literature.** 2s sensing of such states is established [C-003]; 1/3, 2/3, 1/2 and 1 are reported in a comparable sensor geometry [C-002].

**Alternatives.** Gate-dependent artefacts would not sit at commensurate ratios in several data sets.

**Standard practice.** Method and controls are standard (P-8).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Five commensurate 2s features appear reproducibly.

### A-05: assigning nu_m = 1

**Check.** Placing nu = 1 at the turnover of the moiré trion strength is a usual rule, and it agrees with the 2s ladder in Fig. 2(e). The voltage has no stated uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the 2s filling ladder.

### A-06: WSe2 neutral at -85.3 mV/nm

**Check.** At low and moderate filling Fig. 2(d) shows no WSe2 trion. The same paragraph adds that trions appear at higher doping, and Fig. 2(d) labels negative trions at the top, so neutrality holds only up to about nu_m = 1. The paper says so itself.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 2(d)
- **Would settle it:** the gate range over which the statement is meant.
- **Summary:** Holds only below the gate value where WSe2 starts to dope.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
