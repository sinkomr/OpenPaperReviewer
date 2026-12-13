# Group C: Thermal hysteresis

Passages re-read: p. 3; Fig. 1(d) (rendered at 300 dpi); Fig. 3 (250 dpi); Fig. 4(a); Figs. S1, S4, S5.

Values read from the figures (5 mA): rho_bb at 340 K is about 33.5 mΩ cm on warming and about 10 mΩ cm on cooling (Fig. 1(d)); V_abb at 340 K is about -3.25 µV (warming) and -0.7 µV (cooling); V_aaa about -7.3 and -1.5 µV (Fig. 3(c,d)); χabb at 340 K about -0.008 (warming) and -0.075 A V^-2 (cooling) (Fig. 4(a)).

### C-01: Different slopes at 300 K

**Check.** Fig. 3(a,b) shows V_abb at 25 mA^2 of about -3.6 µV (warming) and -1.5 µV (cooling), and V_aaa of about -7.7 and -2.8 µV; V_bbb and V_baa also differ. Shown, with small scatter. (The V_baa warming panel is inconsistent with Figs. 2(b) and 3(d); see B-02.)

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Thermal hysteresis loop in all components

**Claim (verbatim).** "Tracking the temperature dependence [Figs. 3(c) and 3(d)] reveals a clear thermal hysteresis loop in all measured nonlinear voltage components." (p. 3); abstract: "exhibits pronounced thermal hysteresis behaviors"

**Internal evidence.** Fig. 3(c,d) show warming and cooling branches separated between about 200 K and 400 K for all four components, by much more than the point-to-point scatter, and Fig. S1 reproduces the loops at four frequencies. The loops are shown for one thermal cycle per device; the sweep rate, dwell time and lock-in settings are not stated (P-21, P-23), and whether Fig. 2 and Fig. 3 come from the same cycle is not said (P-22). Because the loop is a large, reproducible-across-frequency separation, these gaps do not undermine the observation that the 2ω voltages are hysteretic.

**Literature.** The hysteresis window matches the rho_bb loop (Fig. 1(d)) and the hysteresis of resistivity and CDW gap reported in [C-003].

**Alternatives.** A slow drift or thermal lag would also separate branches; the loop closes and its shape follows rho_bb, which argues against simple lag. Whatever the origin of the 2ω voltage (B-04), the voltage itself is hysteretic.

**Standard practice.** Second cycle, sweep-rate dependence (P-23); optional for the observation.

**Strongest reading.** The second-harmonic voltages are hysteretic between about 200 K and 400 K in one device per current direction.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(c,d), Fig. S1; C-003

### C-03: Symmetry relations preserved throughout the cycle

**Claim (verbatim).** "Throughout the entire thermal cycle, the symmetry-dictated magnitude relations (|V_abb^2ω| ≫ |V_bbb^2ω| and |V_aaa^2ω| ≫ |V_baa^2ω|) are preserved in principle." (p. 3)

**Internal evidence.** Fig. 3(c): at 200 K the cooling branch has V_abb ≈ +0.9 µV and V_bbb ≈ -2.4 µV, and the warming branch V_abb ≈ -1.2 µV and V_bbb ≈ -1.9 µV, so the forbidden component is larger; at 360-380 K on cooling V_abb ≈ -0.65 µV and V_bbb ≈ -0.5 µV, nearly equal. Fig. 3(d): at 300 K on warming V_aaa ≈ -7.7 µV and V_baa ≈ -3.4 µV; at 200 K on cooling V_aaa ≈ -6.8 µV and V_baa ≈ -3.3 µV, ratios of about 2. The relation |allowed| ≫ |forbidden| is not preserved over the cycle; "in principle" does not change what the figure shows.

**Literature.** Not needed.

**Alternatives.** Not applicable: the claim is a description of the paper's own figure.

**Standard practice.** Plotting the ratio of forbidden to allowed components against temperature would have made this visible.

**Strongest reading.** The allowed components exceed the forbidden ones over parts of the cycle (e.g. 260-340 K on warming for both devices); elsewhere they are comparable or smaller.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(c,d)
- **Would settle it:** the ratio |V_bbb/V_abb| and |V_baa/V_aaa| over the cycle with uncertainties, and an explanation of why the forbidden components reach the allowed ones.

### C-04: Hysteresis shows the NLHE is intimately related to the CDW

**Claim (verbatim).** "Such hysteresis behaviors of V2ω(T) undoubtedly indicate that the nonlinear transport phenomena are intimately related to the CDW state, which leads to the hysteresis of ρbb(T) [Fig. 1(d)]." (p. 3)

**Internal evidence.** The V2ω loops (Fig. 3) coincide in temperature with the rho_bb loop (Fig. 1(d)). But for a fixed nonlinear conductivity V2ω scales as rho^3 (Eq. S12), so the rho_bb hysteresis alone produces a V2ω hysteresis. At 340 K the rho ratio (warming/cooling) is about 3.35, giving rho^3 ≈ 37, while the V_abb ratio is about 4.7; the implied χabb ratio is 4.7/37 ≈ 0.13, matching Fig. 4(a) (≈ -0.008 / -0.075 ≈ 0.11). The χ hysteresis is thus opposite in sense to the V2ω hysteresis, and the 4.7 voltage ratio is dominated by the linear resistivity. Any 2ω signal that depends on rho (including a Joule-heating thermoelectric voltage, whose drive scales with I^2 R) would also follow the rho_bb loop. The χ hysteresis itself (Fig. 4(a), Fig. S5) does show that the extracted nonlinear conductivity depends on the hysteretic state, subject to A-05 and B-04.

**Literature.** [C-003] links the rho hysteresis to CDW stacking switching, so "the CDW state, which leads to the hysteresis of ρbb(T)" is supported.

**Alternatives.** (1) rho^3 scaling of an unchanged χ: excluded in part by Fig. 4(a), which shows χ itself changes. (2) Thermoelectric artifact following the rho and Seebeck hysteresis: not excluded (B-04).

**Standard practice.** An independent probe of the CDW state on the same crystal (SHG, diffraction) along the loop (P-7).

**Strongest reading.** The second-harmonic voltages and the extracted χ depend on the hysteretic CDW state of the crystal; the voltage hysteresis is mostly the rho^3 factor, and that the nonlinear signal is an intrinsic property of the CDW, rather than a rho-dependent artifact, is not shown. "Undoubtedly" is not earned.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 1(d), Fig. 3(c), Fig. 4(a), Eq. (S12); C-003
- **Would settle it:** χ(T) on both branches with the heating control of B-04, or an independent CDW-state probe (SHG) tracked along the same loop.

### C-05: Hysteresis convergence confirms intrinsic signal

**Claim (verbatim).** "Moreover, the convergence temperature of the hysteresis is close to that of the linear resistivity, further confirming that the observed nonlinear voltage signals are intrinsic." (p. 3)

**Internal evidence.** rho_bb branches meet at about 200 K (Fig. 1(d)). The V_abb branches cross near 260 K but at 200 K differ in sign (warming ≈ -1.2 µV, cooling ≈ +0.9 µV; Fig. 3(c)); χabb branches meet near 200-250 K but separate again below 160 K, by a factor of about 4.6 at 100 K (Fig. 4(a); Table S1: 54.1 vs 11.15 µm V^-1), where rho_bb shows "no obvious hysteresis" (p. 2). So the convergence is not cleanly shared. More basically, matching hysteresis windows cannot show that a signal is intrinsic: any rho-dependent artifact shares the window (C-04).

**Alternatives.** As in C-04 and B-04.

**Strongest reading.** The nonlinear signals are hysteretic over roughly the same window as rho_bb; this says nothing on whether they are intrinsic.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: Fig. 1(d), Fig. 3(c), Fig. 4(a), Table S1
- **Would settle it:** the heating and control measurements of B-04; the convergence argument cannot settle it.

### C-06: Warming/cooling ratios of 4.7 and 4.9 at 340 K

**Claim (verbatim).** "The ratios V_abb^2ω(warming)/V_abb^2ω(cooling) and V_aaa^2ω(warming)/V_aaa^2ω(cooling) reach their maximum values of approximately 4.7 and 4.9 at 340 K, respectively [Figs. 3(c) and 3(d)]." (p. 3); abstract: "about 4.7 at 340 K"

**Internal evidence.** Recomputed from Fig. 3(c,d): V_abb 340 K ≈ -3.25/-0.7 ≈ 4.6; 360 K ≈ -3.0/-0.65 ≈ 4.6; 320 K ≈ -3.4/-0.85 ≈ 4.0. V_aaa 340 K ≈ -7.3/-1.5 ≈ 4.9; 360 K ≈ -5.5/-1.4 ≈ 3.9. Both values agree with the figure. No uncertainty is given (P-3); the denominator is under 1 µV, so a 0.1 µV error changes the ratio by about 15%. For V_aaa the ratio depends on frequency (Fig. S1(c): about 5 at 13.7 Hz, about 4 at 537.7 Hz), and the frequency of Fig. 3 is not stated; V_abb, the nonlinear Hall component of the abstract, is nearly frequency independent (Fig. S1(a)). One device, one cycle. As shown under C-04, the ratio is a ratio of voltages, dominated by the rho^3 factor; the χ ratio goes the other way.

**Literature.** Not applicable.

**Alternatives.** The value is a direct reading; what it means is judged under C-04 and E-09.

**Standard practice.** A ratio with an uncertainty, at a stated frequency, on more than one cycle.

**Strongest reading.** In this device, at 340 K, the transverse 2ω voltage on warming is about 4.7 times that on cooling.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c,d), Fig. S1(a,c)

### C-07: χ hysteresis similar to V2ω and rho hysteresis

**Claim (verbatim).** "Both χabb and χaaa exhibit pronounced thermal hysteresis behaviors above about 250 K, similar to those hysteresis of V2ω(T) and ρbb(T)." (p. 3)

**Internal evidence.** Fig. 4(a) and Fig. S5 show χabb and χaaa hysteretic above about 250 K, as stated. The hysteresis is opposite in sense to that of V2ω (|χ| larger on cooling, |V2ω| larger on warming; see C-04), and χabb also differs between branches at 100-160 K, outside the rho_bb loop. χ rests on the ρa ≈ ρb assumption (A-05).

**Literature.** Not needed.

**Alternatives.** An anisotropic ρaa hysteresis different from ρbb would change χ (A-05).

**Strongest reading.** χ is hysteretic above about 250 K; it is "similar" to V2ω and rho only in that loops exist, and its sense is reversed relative to V2ω.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a), Fig. S5, Fig. 3(c,d)
- **Would settle it:** χ computed with measured ρaa, plotted alongside V2ω, with the opposite sense of the hysteresis stated.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (E-07, E-09), C-04 (E-01), C-06 (E-09)
- Registry changes made in this phase: none
