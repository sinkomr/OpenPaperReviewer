# Group F: Operating windows and temperature

Passages re-read: Sec. 3.4 (pp. 7–8), Fig. 7 (rendered at 100 dpi), Sec. 4, Fig. 3(b), Table 1; Ref. [26] (C-005).

### F-01: Ic*, ΔI_S–D and ΔI_S–N at 3 K

**Check.** Fig. 7(b) at 3 K: Ic^high ≈1.8, Ic* ≈1.05, Ic^low ≈0.25 mA; Fig. 7(a) shows the dissipative branch jumping near 1.05 mA and the other branch switching near 1.8 mA. 1.8 − 0.25 = 1.55 and 1.8 − 1.05 = 0.75 mA; η* = 0.75/2.85 = 26%, matching "about 25%". Consistent with Fig. 5 and Fig. 6(h).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-02: η nearly constant, η* falls with temperature (W–N(28)/FePt)

**Claim (verbatim).** "From 3 to 3.85 K, the ratio Ic^high/Ic^low varies little, and η stays near 75–80% [Fig. 7(c)]. Over the same range, Ic*/Ic^high increases and η* falls from about 25% to about 7%." (Sec. 3.4, p. 8)

**Internal evidence.** Fig. 7(c): η at five temperatures lies between ≈74% and ≈77%; η* falls from ≈26% (3 K) to ≈7% (3.75 and 3.85 K). Fig. 7(b): Ic^high/Ic^low ≈7.2 at 3 K and ≈7–8 at 3.85 K; Ic* approaches Ic^high (≈0.55 vs 0.62 mA at 3.75 K). Recomputed values agree. One device, five temperatures, no error bars in Fig. 7 (P-3).

**Literature.** Not needed.

**Alternatives.** Temperature error in the cryocooler (P-25) would shift the axis but not the trends. Heating at the switching currents (Q-11) could lower Ic* and Ic^high together; this would change the switching-based numbers but is not shown to matter or not to matter.

**Standard practice.** Adequate for a trend on one device; uncertainties on η, η* would be good to have.

**Strongest reading.** As written, for W–N(28)/FePt.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-03: Temperature behaviour observed in all three bilayers

**Claim (verbatim).** "Increasing temperature provides an additional means of reducing the operating-current scale while preserving a nearly constant conventional diode efficiency. This behavior is observed across the three W–N/FePt bilayers and is illustrated for W–N(28)/FePt in Fig. 7." (Sec. 4, p. 9)

**Internal evidence.** Only W–N(28)/FePt temperature data are shown (Fig. 7). For W–N(18)/FePt and W–N(24)/FePt, Sec. 3.4 itself presents nothing; the generalisation appears first in the conclusions (P-6).

**Literature.** Not needed.

**Alternatives.** The thinnest bilayer has a broadened transition (Fig. 3(b)), so constancy of η with temperature there is not self-evident.

**Standard practice.** Data for each sample a conclusion names (P-13).

**Strongest reading.** For W–N(28)/FePt, η stays at 75–80% from 3 to 3.85 K while the currents fall (F-02). The other two are asserted.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Sec. 4 p. 9
- **Would settle it:** Ic^high, Ic^low and η vs temperature for W–N(18)/FePt and W–N(24)/FePt.

### F-04: Thickness trend reflects cross section and Tc suppression

**Claim (verbatim).** "This trend reflects the combined influence of the increasing superconducting cross section and the thickness-dependent suppression of Tc in the bilayers." (Sec. 4, p. 9)

**Internal evidence.** The trend is a 5.1× rise of Ic^high (0.35 → 1.8 mA) and 5.2× of the window for a 1.56× rise in thickness (E-07). Cross section alone gives 1.56×. Using the paper's own depairing scaling, Idep(3 K) ∝ (1 − (3 K/Tc)²)^3/2, the bilayer Tc values (≈4.05, 4.2, 4.25–4.3 K, C-05) add a factor of ≈1.2. With the single-layer Idep(0) values (Table 1) and the bilayer Tc, a Tc-corrected Idep(3 K) is ≈1.5, 2.4 and 3.2 mA (reviewer's estimate, using single-layer ρN and D), i.e. a factor of ≈2.1 across the series. Ic^high is then ≈23%, 40% and 56% of this scale. The two factors the paper names go in the right direction but account for less than half of the observed increase on this estimate; the rest — the fraction of the depairing current reached rising with thickness — is not discussed. The paper's own Sec. 3.3 wording, "accompanies", is weaker and fits the data.

**Literature.** The depairing scaling is from C-005; using it for proximity-coupled bilayers assumes the single-layer gap and diffusion constant, which is an approximation.

**Alternatives.** Thickness-dependent vortex pinning or edge-barrier strength, the broadened transition of the 18-nm bilayer, and a stronger proximity suppression of the gap than of Tc would all add to the trend. None is tested.

**Standard practice.** A quantitative comparison of the scaling with the named factors (P-29).

**Strongest reading.** Thicker W–N gives larger operating currents, and both the larger cross section and the smaller Tc suppression contribute; they do not account for the full fivefold increase on the paper's own depairing scaling.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); Fig. 6; Table 1; C-005
- **Would settle it:** Ic^high and the window normalised by a bilayer-specific depairing current (from bilayer Tc and Hc2), across the three thicknesses.

### F-05: Larkin–Ovchinnikov or thermal origin of Ic*

**Claim (verbatim).** "One possible origin of the abrupt switching at Ic* is a Larkin–Ovchinnikov-type flux-flow instability [27]. ... The observed voltage jump is also compatible with a thermal contribution." (Sec. 3.4, p. 8)

**Internal evidence.** Fig. 7(a) shows a flux-flow-like branch ending in a jump, which is the phenomenology of both mechanisms. The paper does not estimate the critical vortex velocity at Ic* or vary the pulse width, so neither mechanism is tested and the statement cannot fail as written.

**Literature.** [27] was not opened (no identifier); the citation is background.

**Alternatives.** The paper itself names the main alternative (heating).

**Standard practice.** A critical-velocity estimate v* = V*/(BL) using the stray-field scale, and its temperature dependence, or a pulse-length dependence, distinguish the two.

**Strongest reading.** The switching at Ic* follows a flux-flow branch; its mechanism is open.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a); Sec. 3.4 p. 8
- **Would settle it:** a critical vortex-velocity analysis of the jump and its dependence on pulse length and temperature (this would make the statement testable).

### F-06: Output voltage tunable by bridge length

**Check.** In the normal or high-resistance state the voltage at fixed current scales with length for fixed cross section (R = ρL/(wd), with the FePt shunt in parallel scaling the same way), so the "in principle" statement is ordinary. It assumes the whole bridge switches, which is not shown, and no second length was measured; the claim is worded as a possibility.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group F summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-02 (G-07)
- Registry changes made in this phase: none
