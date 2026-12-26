# Group C: Sweep-rate kinetics and scaling

### C-01: dip shifts with rate

**Check.** Fig. 3 shows minima at three positions and Fig. 4 a monotonic rise of B_min with V over 15 rates. Fig. 3 gives no rates.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs. 3 and 4 show the minimum moving to higher field at faster sweeps.

### C-02: lag vanishes at 1 G/s

**Claim (verbatim).** "This dynamic lag completely vanishes under slow, near-equilibrium scans V = dB/dt = 1 G/s." (Sec. III)

**Internal evidence.** Fig. 4 plots B_min = 0.57 G at V = 1 G/s, on the fitted power law, and Fig. 3's red trace has a minimum at 0.6 G. A power law gives no rate at which the shift is zero.

**Literature.** Not applicable.

**Alternatives.** The 0.6 G feature is smaller than the 1 G modulation amplitude, so its position is poorly defined; that would not show it to vanish either.

**Standard practice.** Show the slowest-rate trace with the field resolution (P-11).

**Strongest reading.** At 1 G/s the minimum sits within about 1 G of zero.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; Fig. 3
- **Would settle it:** Forward and backward traces at 1 G/s over 0-10 G.
- **Summary:** The paper's own 1 G/s point has a nonzero B_min that follows the power law.

### C-03: power-law fit

**Claim (verbatim).** "reveals a power-law scaling Bmin = 0.581 V0.734 with a critical exponent β = 0.73 ± 0.02 (R2 = 0.9918 across N = 15 sweep rates)" (Abstract)

**Internal evidence.** Digitizing Fig. 4 and refitting gives slope 0.7355, standard error 0.019 (one sigma), intercept -0.543 and R² = 0.9917, matching the paper. e^-0.5426 = 0.581. The 95 % interval with 13 degrees of freedom is about ±0.04; the paper does not say what ±0.02 means. The data cover V = 1-70 G/s, 1.8 decades. The points at 50-70 G/s scatter most (B_min = 9.5, 9.8, 15.1 G). How B_min was located is not described, and the smallest values are below the modulation amplitude. "Critical exponent" is an interpretation, judged in C-05 and C-09.

**Literature.** Not applicable.

**Alternatives.** An instrumental rate dependence (A-03) would also give a smooth law.

**Standard practice.** Error bars on B_min and the extraction procedure (P-2, P-3).

**Strongest reading.** As a description of the plotted points: B_min ∝ V^(0.73 ± 0.02, one sigma).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** An independent refit of the digitized Fig. 4 reproduces the exponent, prefactor and R².

### C-04: theoretical exponent 3/4

**Claim (verbatim).** "In two spatial dimensions (d = 2) with nonconserved, overdamped spin dynamics (Model A / quenched Edwards–Wilkinson depinning universality class), zν = 1/3, giving the exact theoretical exponent β = 1/(1 + 1/3) = 3/4 = 0.75" (Sec. IV.A)

**Internal evidence.** No derivation of zν = 1/3 is given. The algebra β = 1/(1+zν) is right.

**Literature.** Model A (thermal relaxation near a critical point) and quenched Edwards-Wilkinson depinning (a driven interface at zero temperature) are different classes. For 2D depinning, simulations tabulated by Le Doussal et al. give z = 1.56 ± 0.06 and ν = 0.77 ± 0.04 [C-001], so zν = 1.20 ± 0.08 and β = 0.45 ± 0.02. For the 2D Ising Model A, z = 2.1665 [C-002]; with ν = 1 (Onsager's value, recalled, not checked) β = 0.32. A search of Bray [C-003], Zurek [C-005] and Polkovnikov [C-004] found no statement that 2D depinning has zν = 1/3 or β = 3/4; Hohenberg and Halperin was read only as an abstract [C-006], which is about critical dynamics.

**Alternatives.** Three numbers near 3/4 are other quantities than β in Eq. (3): the roughness exponent of the 2D quenched Edwards-Wilkinson interface, 0.753 [C-016]; an autocorrelation exponent of 2D nonconserved coarsening, "≃ 0.75", in Bray [C-003]; and a δ^(3/4) defect density for a three-dimensional quantum transition in Polkovnikov [C-004]. The 2D velocity-force exponent is 0.64 ± 0.02 [C-001].

**Standard practice.** Name the class and quote its published z and ν (P-19).

**Strongest reading.** The ansatz of Eq. (3) would give 0.73 for zν ≈ 0.37; no class named in the paper has that value.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** A published calculation giving zν = 1/3 for a stated 2D model.
- **Summary:** Published exponents for the named 2D classes give β near 0.45 or 0.32, not 0.75.

### C-05: confirmation of 2D universality

**Claim (verbatim).** "Our experimental exponent β = 0.73 ± 0.02 (R2 = 0.9918) provides direct experimental confirmation of 2D overdamped nonequilibrium scaling at the Bi/Bi2O3 boundary." (Sec. IV.A)

**Internal evidence.** Rests on agreement with 0.75, which fails (C-04). The measured 0.73 is more than ten standard errors from 0.45. No dimensionality is varied, no data collapse or second exponent is measured.

**Literature.** [C-001] [C-002].

**Alternatives.** A power law can come from instrumental lag, from a distribution of activation barriers or from other dynamics; none is tested.

**Standard practice.** Several exponents, a scaling collapse, temperature or geometry dependence (P-7, P-9).

**Strongest reading.** B_min follows a sublinear power law in V.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Sec. IV.A; C-001
- **Would settle it:** A correct prediction plus a second, independent exponent and controls excluding instrumental lag.
- **Summary:** The comparison value is wrong and one exponent alone cannot identify a universality class.

### C-06: relaxation time 0.18-0.21 s

**Claim (verbatim).** "yields a macroscopic collective depinning relaxation timescale τrel ≈ 0.18–0.21 s." (Abstract)

**Internal evidence.** τ = B_min/V. From Fig. 4: 0.57 s at 1 G/s, 0.40 s at 5 G/s, 0.32 s at 10 G/s, 0.29 s at 20 G/s, 0.19 s at 50 G/s, 0.16 s at 63 G/s, 0.22 s at 70 G/s. With B_min ∝ V^0.73, τ ∝ V^-0.27, so no single value exists. The range 0.18-0.21 s follows from putting B_min = 10 and 15 G into Eq. (2) (V = 48 and 84 G/s; the latter is beyond the data).

The paper defines τ_rel as B_min/V "at the observed dip positions (Bmin ≈ 10–15 G)" (Sec. III, p. 5) and writes it as field dependent, τ_rel(B) ∝ B^(-zν) (Sec. IV.A). The range is therefore right at those fields, which the three fastest points approach or reach (0.16-0.22 s). The abstract and conclusion 4 give it without that condition.

**Literature.** Not applicable.

**Alternatives.** A field lag of a few gauss (A-03) would produce apparent times of this order.

**Standard practice.** Quote τ with its field or rate and its uncertainty (P-3, P-4).

**Strongest reading.** At the three fastest rates (50-70 G/s) the ratio B_min/V is 0.16-0.22 s; over all rates it falls from about 0.6 s to 0.16 s. Whether the ratio is a collective depinning time is judged in C-08 and C-09.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; Eq. (2)
- **Would settle it:** A field-step measurement of the absorption against time.
- **Summary:** 0.18-0.21 s describes only the fastest sweeps (10-15 G); B_min/V varies from 0.57 to 0.16 s across the plotted rates.

### C-07: orders of magnitude against T1

**Claim (verbatim).** "is eight to ten orders of magnitude slower than single-spin paramagnetic relaxation (T1 ~ 10−9–10−6 s)" (Sec. IV.A)

**Internal evidence.** 0.2 s / 10^-6 s = 2×10^5 and 0.2 s / 10^-9 s = 2×10^8: 5.3 to 8.3 orders.

**Literature.** T1 range is not sourced.

**Alternatives.** Not applicable.

**Standard practice.** Recompute (P-12).

**Strongest reading.** About five to eight orders slower.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.A
- **Would settle it:** Correct the figure.
- **Summary:** The paper's own numbers give 5.3 to 8.3 orders, not eight to ten.

### C-08: cooperative patches

**Claim (verbatim).** "demonstrating that the forward-scan LFMA dip probes the cooperative reorganization of coupled 2D interfacial spin patches rather than isolated point defects." (Sec. IV.A)

**Internal evidence.** Rests only on the size of B_min/V (C-06).

**Literature.** None cited.

**Alternatives.** Slow instrumental response, bulk domain processes, or slow defects would also give times far above T1. A long time does not show two-dimensionality.

**Standard practice.** A dependence on concentration, area or temperature (P-7).

**Strongest reading.** If the ratio reflects the sample, it is much slower than typical single-spin T1.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: Sec. IV.A
- **Would settle it:** Vary interface area and temperature.
- **Summary:** A long apparent time does not show cooperative or two-dimensional dynamics.

### C-09: depinning transition

**Claim (verbatim).** "This scan-direction asymmetry demonstrates that the LFMA dip arises from a nonequilibrium depinning transition triggered specifically when the interfacial spin ensemble is driven away from its zero-field pinned state." (Sec. III)

**Internal evidence.** The asymmetry (B-05) and rate shift (C-01). No magnetization, domain or threshold measurement. No critical threshold is identified, which a depinning transition has.

**Literature.** Low-field absorption with hysteresis is reported in other materials without a depinning transition [C-011].

**Alternatives.** A transient at the start of the forward sweep, which begins at rest at 0 G (the minimum occurs about 0.16-0.57 s after the start, from Fig. 4; a hypothesis); magnet lag and remanence (Fig. 2 offset, A-03); ordinary magnetization hysteresis or domain processes; field-dependent loss in metallic Bi [C-009]; spin-dependent conductivity [C-010]. None is tested.

**Standard practice.** Controls, temperature dependence, a threshold and scaling collapse, magnetometry (P-6, P-7, P-9).

**Strongest reading.** The low-field signal depends on scan direction and rate.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: Sec. III; Fig. 2
- **Would settle it:** The rate series on unoxidized Bi and a standard sample, then magnetometry relaxation on the oxidized crystal.
- **Summary:** Hysteresis and rate dependence have ordinary explanations that are not tested; no depinning threshold is shown.

### C-10: why the backward scan has no dip

**Claim (verbatim).** "On the backward scan (7000 G → 0), the interfacial moments arrive at low field already aligned by the high-field sweep and relax adiabatically without crossing a zero-field depinning barrier" (Sec. IV.A)

**Internal evidence.** Asserted; alignment is not measured.

**Literature.** None.

**Alternatives.** As in C-09. A sweep stopping at zero also never reaches reversed fields.

**Standard practice.** A full loop through negative fields (P-7).

**Strongest reading.** A hypothesis consistent with the traces.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-09
- **Basis:** paper: Sec. IV.A
- **Would settle it:** Scans from -500 to +500 G in both directions.
- **Summary:** An untested explanation.

### C-11: Eq. (3)

**Check.** Setting τ0 (B/B0)^(-zν) = B/V gives B = (τ0 B0^(zν) V)^(1/(1+zν)), which is Eq. (3) with zν = (1-β)/β; c_β is an unexplained constant and the subscripts are mistypeset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The algebra from the stated ansatz is correct.

### C-12: temperature invariance

**Claim (verbatim).** "thermal fluctuations renormalize the nonuniversal relaxation prefactor A(T) [via τ0(T)] while leaving the universal dynamic exponent β = 0.73 ± 0.02 invariant across the pinned interfacial regime" (Sec. IV.A)

**Internal evidence.** Only 295 K was measured.

**Literature.** None cited.

**Alternatives.** Thermal creep changes the form of the velocity law in driven disordered systems (recalled, not checked).

**Standard practice.** A temperature series (P-9).

**Strongest reading.** A prediction to be tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Sec. IV.A
- **Would settle it:** Rate series at several temperatures.
- **Summary:** No temperature data support the stated invariance.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 5 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-09
- Registry changes made in this phase: none
