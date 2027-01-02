# Phase 3: Group C, Nernst conductivity, angle and scaling

### C-01: ANC maximum

**Claim (verbatim).** "monotonic increase in 𝛼𝑥𝑦 with temperature up to 150K, reaching a maximum value of 1.50 A K-1 m-1" (Results, p.5)

**Internal evidence.** Fig. 2c: 1.59 (140 K), 1.52 (150), 1.61 (160). My recomputation from alpha = sigma_xx S_xy + sigma_xy S_xx at 300 K (rho 112 uohm cm, sigma_xy 490 S/cm, S_xy 1.36, S_xx -5.63) gives 0.93 A/mK, matching the 0.87-0.9 quoted. Error bars omit gradient calibration.

**Literature.** None needed.

**Alternatives.** None beyond B-05.

**Standard practice.** Propagated uncertainty (P-20).

**Strongest reading.** alpha rises to a broad maximum of about 1.5-1.6 A/mK at 140-160 K and falls to 0.9 at 300 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Tabulated values with uncertainties.
- **Summary:** Fig. 2c peaks at about 1.6 A/mK at 140 and 160 K, with a dip at 150 K.

### C-02: Conventional ANC behaviour

**Claim (verbatim).** "In conventional ferromagnetic metals, 𝛼𝑥𝑦 typically decreases with increasing temperature, following the temperature dependence of the magnetization." (Results, p.5)

**Internal evidence.** Eq. 3 gives alpha proportional to T at low temperature, so alpha vanishes at T = 0 and rises first. A fall with temperature can only apply well above that regime.

**Literature.** Ref. [5] (preprint) describes a crossover between T-linear and -T ln T behaviour in Co2MnGa [C-006], not this general rule.

**Alternatives.** Not applicable.

**Standard practice.** A statement limited to the high-temperature side, with a source.

**Strongest reading.** Near T_C, alpha falls with the magnetization.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 1, 3; C-006
- **Would settle it:** A source showing alpha(T) for ordinary ferromagnets.
- **Summary:** By the paper's own Mott relation alpha must rise from zero at low temperature; the blanket statement is not shown.

### C-03: ANC does not track magnetization

**Check.** alpha changes from 0.3 to 1.6 and back to 0.9 A/mK, while ref. [16] Fig. 3b shows saturation magnetization near 700 emu/cm3 at 100 K and 640 at 300 K [C-001]. So alpha is not proportional to M. This does not by itself identify a mechanism (C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-001
- **Summary:** alpha changes several-fold while the out-of-plane saturation magnetization in ref. [16] changes by about 10 %.

### C-04: A distinct Berry-curvature mechanism from alpha(T)

**Claim (verbatim).** "but rather arises from an additional, distinct Berry curvature driven mechanism dominating transverse thermoelectric transport." (Results, p.5)

**Internal evidence.** The rise follows the low-temperature form of Eq. 3 that any metal obeys; the fall is far larger than the change in magnetization (about 10 %, C-03), so thermal broadening or scattering must enter. The paper's calculated intrinsic alpha(T) (Fig. 2e) also rises and falls, which supports a Berry-curvature reading; it does not match at one chemical potential (D-06), and no term is separated from the measurement.

**Literature.** Co2MnGa shows a related crossover that ref. [5] ties to a specific Weyl structure through calculation [C-006].

**Alternatives.** Extrinsic (skew, side-jump) contributions to alpha; temperature-dependent scattering (rho rises about 2.5-fold).

**Standard practice.** Scaling of alpha against conductivity across films of different disorder, or calculated alpha(T) at a fixed chemical potential that matches (D-06).

**Strongest reading.** alpha(T) is not proportional to M(T), and an intrinsic Berry-curvature alpha of similar size and non-monotonic shape follows from the calculation; that a distinct mechanism dominates is not isolated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 2e; paper: Eq. 3
- **Would settle it:** Disorder-varied films to separate intrinsic and extrinsic alpha.
- **Summary:** alpha does not follow M and calculated Berry curvature gives a similar shape, but no distinct dominant mechanism is isolated.

### C-05: S_I reproduces S_xy

**Check.** In Fig. 1f S_I tracks S_xy up to about 160 K, then peaks at 225 K (1.22) and falls to 0.96 at 300 K while S_xy is 1.36. The agreement is in the overall shape and in S_I being the larger term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1f
- **Summary:** S_I follows the rise but peaks earlier and is 0.96 against 1.36 uV/K at 300 K.

### C-06: Seebeck-Hall term small

**Claim (verbatim).** "whereas 𝑆𝐼𝐼 is small and exhibits no systematic correlation with the overall trend" (Results, p.6)

**Internal evidence.** S_II rises monotonically from 0.05 (75 K) to 0.40 +/- 0.08 uV/K (300 K), about 30 % of S_xy. From Fig. S1 values S_II = |S_xx| rho_H/rho_xx = 5.63 x 6.0/112 = 0.30 uV/K, within about one error bar of the plot.

**Literature.** Standard decomposition.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** S_I, and hence alpha, is the larger contribution (70-90 %) at all temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1f
- **Would settle it:** Tabulated S_I, S_II.
- **Summary:** S_II rises steadily to about 0.4 of 1.36 uV/K, so it is the smaller term but neither negligible nor uncorrelated.

### C-07: alpha/T follows -ln T

**Check.** My fit to values read from Fig. 2d (150-300 K) gives slope -1.09 and rms residual 0.017, against 0.028 for a straight line in T (units 10^-2 A m^-1 K^-2). The data are consistent with ln T; the window is only a factor of two in T, and the dashed guide misses the 140 K point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** Data from about 150 to 300 K are well described by A - B ln T.

### C-08: ln T implies broad Berry curvature

**Claim (verbatim).** "The robustness of the −𝑙𝑛𝑇 behaviour over a wide temperature window implies a broad distribution of Berry curvature near the Fermi level." (Results, p.6)

**Internal evidence.** 150-300 K is a factor 2 in T, reaching 0.8 T_C (370 K), so the paper's "well below" T_C does not hold at the upper end. The decline of alpha/T also carries the magnetization and scattering changes.

**Literature.** Ref. [5] links -T ln T to proximity to a quantum Lifshitz transition and supports it with calculations over more than a decade in T [C-006]; no such calculation is fitted here.

**Alternatives.** Linear-in-T and other monotonic forms describe the window nearly as well.

**Standard practice.** More than a decade in T and a fit of the calculated alpha(T) (P-26).

**Strongest reading.** The data are consistent with the -ln T form seen in some topological magnets.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-006
- **Would settle it:** Calculated alpha(T)/T at the fitted chemical potential overlaid on the data.
- **Summary:** A factor-of-two temperature window, near T_C and with falling M, cannot identify a Berry-curvature distribution.

### C-09: Slope 1.03 agrees with intrinsic transport

**Check.** The slope is negative (magnitude about 1.0-1.1 x 10^-2 A m^-1 K^-2 per unit ln T), printed without sign or units, and no theoretical value is stated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** State the predicted coefficient and its source.
- **Summary:** No predicted slope is given, so there is nothing for 1.03 to agree with.

### C-10: alpha/sigma indicates intrinsic origin

**Claim (verbatim).** "This observation strongly suggests that the AHE and ANE in Fe5Si3 are dominated by an intrinsic Berry-curvature-driven mechanism" (Results, p.8)

**Internal evidence.** |alpha/sigma| at 300 K is about 18 uV/K, 0.21 k_B/e.

**Literature.** Ref. [25] finds room-temperature ratios of 0.2-0.9 k_B/e in topological magnets and reads this as intrinsic [C-004]; Fe5Si3 sits at the lower edge. Ref. [16] supports a mainly intrinsic AHE by a resistivity-scaling fit [C-001].

**Alternatives.** Extrinsic ANE contributions that also keep the ratio below k_B/e are not excluded.

**Standard practice.** A scaling test for alpha itself (P-27).

**Strongest reading.** The AHE is mainly intrinsic (ref. [16]) and the ANE magnitude is compatible with an intrinsic origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2f, 2g; C-001; C-004
- **Would settle it:** Nernst and resistivity data on films with different disorder.
- **Summary:** Intrinsic AHE has support in ref. [16]; a ratio below k_B/e does not isolate an intrinsic ANE.

### C-11: 0.56 angle placed at room temperature

**Claim (verbatim).** "together with a giant anomalous Nernst angle of ~ 0.56, reflecting an efficient conversion" (Abstract, p.1)

**Internal evidence.** The abstract sentence places the angle with the room-temperature response. Fig. 3a gives 0.55 at 175 K and 0.24 at 300 K; the introduction says about 0.2 at room temperature. 1.36/5.63 = 0.24; 1.5/5.63 = 0.27.

**Literature.** Not needed.

**Alternatives.** The sentence might be read as two separate statements, but it states room temperature and gives no other temperature.

**Standard practice.** Abstract values carry their temperature (P-10).

**Strongest reading.** The angle reaches about 0.55 at 175 K and is about 0.25 at 300 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a; paper: Introduction p.3
- **Would settle it:** State 175 K in the abstract.
- **Summary:** 0.56 is the 175 K maximum; at room temperature the paper's own value is 0.2-0.25.

### C-12: Angle at 175 K and 300 K

**Claim (verbatim).** "a giant anomalous Nernst angle (θANE ≈ 0.56) is observed at 175 K and remains significant (θANE ≈ 0.2) at room temperature" (Introduction, p.3)

**Internal evidence.** S_xy/|S_xx| from Figs. 1d and 1f gives 0.55 at 175 K and 0.24 at 300 K. The paper calls this tan(theta) in one place and theta in another; the plotted quantity is the ratio. The large value comes from a small |S_xx|.

**Literature.** Not needed for the measured ratio.

**Alternatives.** S_xx and S_xy come from different device geometries (Hall bar and meander); an error in either gradient scale would shift the ratio. Nothing tests this.

**Standard practice.** Uncertainty on the ratio (P-20).

**Strongest reading.** As written, with about 10 % uncertainty from the S_xy disagreement (B-05).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1d, 1f, 3a
- **Summary:** Recomputes: 1.32/2.39 = 0.55 at 175 K and 1.36/5.63 = 0.24 at 300 K.

### C-13: Large angle shows dominant Berry curvature

**Claim (verbatim).** "This unusually large angle highlights the dominant role of Berry curvature near the Fermi level, resulting in a substantial transverse carrier deflection." (Introduction, p.3)

**Internal evidence.** At 175 K |S_xx| is 2.4 uV/K, so S_xy/S_xx is large although S_xy (1.3 uV/K) is moderate. The Hall angle, the direct measure of carrier deflection, is about 0.04-0.055 (Fig. S1).

**Literature.** Not needed.

**Alternatives.** Near-cancellation of electron and hole Seebeck terms (B-02).

**Standard practice.** Judge Berry-curvature strength by alpha or alpha/sigma, not by S_xy/S_xx.

**Strongest reading.** The Nernst-to-Seebeck ratio is large.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1d, 1f, S1
- **Would settle it:** Decompose S_xx into band contributions.
- **Summary:** The ratio is large mainly because |S_xx| is small; the Hall angle is only about 5 %.

### C-14: Angle compared with benchmarks

**Check.** Fig. 3a plots about fifteen materials with no source for any point, so the benchmark values cannot be checked from the paper.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** References for every point.
- **Summary:** The plotted comparison values carry no references.

### C-15: Above the magnetization scaling of ferromagnets

**Check.** With M about 650 emu/cm3 (mu0 M = 0.82 T), S/mu0M = 1.8 uV K^-1 T^-1, above the 0.05-1 range ref. [2] gives for ferromagnetic metals [C-005], by under a factor of two; it is well below Co2MnGa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-005
- **Summary:** 1.5 uV/K at mu0 M of about 0.82 T is about 1.8 uV/K/T, above the 0.05-1 range of ordinary ferromagnets.

### C-16: Source of Fig. 2f,g data

**Check.** Ref. [16] as posted (arXiv:2512.00340) is a Hall-effect paper that never mentions the Nernst effect [C-001], so it cannot be the source of alpha values. Fig. 2g also labels sigma_xy in uohm cm instead of S/cm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Cite the sources of each literature point.
- **Summary:** Ref. [16] contains no Nernst data at all.

## Group C summary

- Verdicts: 4 Supported, 6 Partially Supported, 4 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
