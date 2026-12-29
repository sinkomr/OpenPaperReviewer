# Group C: Switching and switching energy

### C-01: Room-temperature switching

**Claim (verbatim).** "We establish room-temperature ferroelectric switching using operando transmission electron microscopy and Kelvin probe force microscopy" (Abstract)

**Internal evidence.** Operando DF-TEM shows field-driven wall motion in T1-T3 with hysteresis in T2 and T3 (Figs. 2, 3). KPFM (Fig. 1h) shows two potential levels at zero bias; no switching is done by KPFM.

**Literature.** Sliding switching by wall motion is the known mechanism in bilayer hBN [C-007] and 3R TMD bilayers [C-004].

**Alternatives.** Electron-beam charging could move walls, but the voltage dependence reverses with sweep direction and the MM region responds as expected.

**Standard practice.** Polar domains (KPFM) plus field-driven hysteretic area change (TEM) is a normal demonstration (P-11).

**Strongest reading.** Together the two methods establish switchable polarization at room temperature; the switching itself is shown by TEM only.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1h, 2c-e, 3b
- **Summary:** TEM shows the switching and KPFM the polarity.

### C-02: T1 nearly hysteresis-free

**Check.** Fig. 2b forward and backward points overlap within symbol size. Elastic restoring of an anchored wall network explains a reversible response, and 'suggesting weak pinning' is worded accordingly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Curves overlap; interpretation is modest.

### C-03: Graphite pinning explains T1 asymmetry

**Claim (verbatim).** "At large negative voltages, the Fermi level of graphite approaches the conduction band edge of MoS2 and becomes approximately pinned there" (pp. 23-24)

**Internal evidence.** ΔA saturates near -0.38 below about -2 V but keeps rising to +0.70 at +9 V (Fig. 2b). No measurement of doping or field in MoS2 is given.

**Literature.** The cited work reports asymmetric screening in MoS2/graphene-type stacks under gate bias [C-014, abstract only]; it does not study this device.

**Alternatives.** Unequal ΔA limits also appear in the T3 MM region, which has bottom hBN and a symmetric ±15 V sweep (Fig. 3b: about -0.57 to +0.81), so pinning sites or network geometry could produce the T1 asymmetry.

**Standard practice.** A test would compare devices with and without the bottom contact (P-7).

**Strongest reading.** Graphite contact is a possible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3b; C-014
- **Would settle it:** A T1-type device with bottom hBN measured over the same range.
- **Summary:** Plausible but untested; unequal domain-area limits also occur without the contact.

### C-04: Ferroelectric with hysteresis

**Claim (verbatim).** "the MoS2/hBN/MoS2 heterostructure is ferroelectric at room temperature, exhibiting electric-field-driven polarization switching with hysteresis" (p. 6; Figs. 2c-e, 3)

**Internal evidence.** T2 MBM at 0 V differs by ΔA of about 0.4 between branches; images at 0 V differ with history (Fig. 2d). T3 MBM regions show closed loops.

**Literature.** Pinning-controlled hysteresis matches conventional sliding ferroelectrics [C-007].

**Alternatives.** Slow relaxation rather than remanence cannot be fully excluded because sweep rate and dwell are not given; the closed loops in T3 to ±15 V argue for stable branches.

**Standard practice.** Hysteresis is partial (ΔA never reaches ±1 in MBM) and is absent in T1; the text says it depends on pinning.

**Strongest reading.** Field-driven, history-dependent switching of part of the area at room temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c-e, 3b
- **Summary:** Hysteresis in two devices.

### C-05: Switching-energy values

**Claim (verbatim).** "we estimate ΔUswitch = 0.2 and 0.02 fJ/µm2 for MM and MBM" (p. 7; Methods; Fig. 3b caption)

**Internal evidence.** Recomputed for T2: 2ε0 x 0.85 V x 0.056 V / 4.35e-9 m = 1.9e-4 J/m² = 0.19 fJ/µm² (MM); 2ε0 x 0.33 x 0.015 / 4.49e-9 = 0.020 (MBM), taking d_FE = 1.24 and 1.57 nm (assumed; not stated). The ΔV_P values come from the KPFM sample K1 (Fig. 1g,h), not from T2 or T3. T3 half-widths digitized from Fig. 3b (8.9, 3.8, 1.85 V) give 0.76, 0.086, 0.042, matching 0.8, 0.09, 0.04.

**Literature.** ε_hBN is attributed to a graphene-sensor study that does not print the value [C-010]; ε_MoS2 to a calculation read only as an abstract [C-011].

**Alternatives.** T2 loops are asymmetric (-5.5 to +1 V) and MM is not saturated on the positive side, so its V_c is that of a minor loop. MBM_I and MBM_II take the same ΔV_P, although the theory the paper cites finds 0.50 against 0.30 pC/m for the two hBN orientations in its strained cell [C-001].

**Standard practice.** No uncertainties (P-3). ε_FE enters at about 4% (MM) to 7% (MBM) of the series term; ε_hBN scales both values together and largely cancels in the ratio.

**Strongest reading.** The arithmetic reproduces; values are single-loop estimates good to perhaps a factor of 1.5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods; Figs. 2e, 3b; C-001
- **Would settle it:** Saturated, symmetric loops and a measured ΔV_P for each hBN orientation.
- **Summary:** Numbers reproduce but carry unstated uncertainty and an assumed ΔV_P.

### C-06: Order-of-magnitude lower switching energy

**Claim (verbatim).** "an order-of-magnitude reduction in both the stacking-energy barrier and the switching energy" (Abstract; p. 7)

**Internal evidence.** Ratios: T2 0.19/0.020 = 9.7; T3 0.76/0.086 = 8.8 and 0.76/0.042 = 18. ΔU = 2P E_c splits the T2 factor into ΔV_P 56/15 = 3.7 (from sample K1) and V_c 0.85/0.33 = 2.6. T3 V_c factors are about 2.3 (MBM_I) and 4.8 (MBM_II); its MM half-width is set largely by one jump between +13 and +15 V.

**Literature.** The cited prediction is that the required voltage falls about tenfold [C-002]; the measured voltage falls less.

**Alternatives.** V_c is set by wall pinning and geometry: it is zero in T1 (Fig. 2b) and differs twofold between MBM_I and MBM_II. MM and MBM regions have very different domain sizes (Fig. 3a). Smaller P does lower ΔU by the paper's definition, so the ratio itself stands for these regions.

**Standard practice.** A comparison of switching energy would use saturated loops, matched domain geometry and several devices (P-6, P-16, P-19). The paper notes on p. 7 that the value depends on pinning; the abstract states the factor without that limit.

**Strongest reading.** In the two devices compared, the product 2P E_c is about ten times lower in MBM, with the coercive voltage itself only 2 to 5 times lower and the rest due to 3.7 times less polarization.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods; Figs. 2b, 2e, 3b; C-002
- **Would settle it:** Loops on several MM and MBM devices with matched twist and size, reporting V_c and ΔV_P separately.
- **Summary:** The ratio reproduces, but combines lower polarization with a 2-5x lower, pinning-dependent coercive voltage from few loops.

### C-07: Attribution to superlubricity

**Claim (verbatim).** "demonstrates the effectiveness of structural superlubricity in reducing the energy required for ferroelectric switching" (p. 7)

**Internal evidence.** Offered evidence: lower ΔU in T2 and T3 and the barrier estimate from T1 wall widths.

**Literature.** Conventional sliding ferroelectrics switch far below the rigid-sliding field through wall motion, [C-001, introduction], limited by pinning [C-007].

**Alternatives.** Of the factor of about ten, 3.7 is lower polarization, which follows from separating the layers and not from low sliding resistance. The remaining 2 to 5 in V_c could come from fewer or weaker pinning sites, or different domain geometry, in the MBM regions. No spacer that separates the layers while staying commensurate is measured, and no friction or wall mobility is measured.

**Standard practice.** A causal claim needs a control isolating incommensurability, or wall-velocity or depinning-field statistics at matched geometry (P-6, P-7).

**Strongest reading.** Lower coercive voltage is consistent with a lower barrier; the data do not isolate it as the cause of a tenfold energy saving.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 6-7; Figs. 2b, 2e, 3a,b
- **Would settle it:** Depinning fields of single walls of matched length in MM and MBM, over several devices.
- **Summary:** Polarization loss and pinning differences are not separated from superlubricity.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06
- Registry changes made in this phase: none
