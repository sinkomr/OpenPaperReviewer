# Group E: Commensurate phase and high temperature

### E-01: AF2 unresolved at 275 K

**Claim (verbatim).** "At Tt = 275 K, the AF2 is no longer statistically resolvable" (Sec. IV B 3, p.7)

**Internal evidence.** F = (6.5/3)/(41344.4/40928) = 2.14, as quoted. The wording is "no longer statistically resolvable", which is what was shown. AF3 at 275 K (145 MHz) lies between the 250 K values of AF2 (135 MHz) and AF3 (160 MHz), so which of the two lines survives is a labelling choice.

**Literature.** Not applicable.

**Alternatives.** Merging of two close lines.

**Standard practice.** P-13.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1
- **Summary:** At 275 K the F-test gives p = 0.092 for a third component of 0.0012(9).

### E-02: Missing fraction of about 20%

**Claim (verbatim).** "a persistent missing fraction in the initial asymmetry indicates that a subset of implanted muons, corresponding to roughly 20% of the sample-related asymmetry" (Abstract; Sec. VI)

**Internal evidence.** With A0 = 0.238 (measured above TN) and ABG = 0.033, missing fraction = 1 − (Atot − 0.033)/0.205. Atot = 0.205, 0.207, 0.198, 0.197, 0.198, 0.192 at 275-400 K gives 16, 15, 20, 20, 20, 22%. With A0 = 0.25 as quoted elsewhere it is 21-27%. Using the TF baseline at 400 K (0.045) instead raises the 400 K value to about 24%. "Roughly 20%" holds across these choices. The tied tail (C-01) and α fixed at 450 K are not varied.

**Literature.** Not applicable.

**Alternatives.** α drift with temperature (the paper raises it for smaller effects).

**Standard practice.** P-3, P-16.

**Strongest reading.** As written, as a fitted asymmetry deficit of roughly 15-25%.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c, Fig. 3b
- **Summary:** Fig. 5c and the stated background give 15-22% missing between 275 and 400 K.

### E-03: Ultrafast depolarization

**Claim (verbatim).** "a subset of implanted muons ... undergoes unresolved ultrafast depolarization." (Abstract; Sec. V, VI)

**Internal evidence.** Between 275 and 400 K the resolved sample signal is 0.16-0.175 against 0.205 expected, and the tail is 0.053-0.058 against 0.068 (one third of 0.205). If the missing muons saw very large or very broad static fields, their longitudinal third would remain and be counted in the long-time level. The fit ties the tail to one third of the resolved signal (C-01), so by construction the missing muons lose their tail too; with reduced χ² near 1 the long-time data evidently accept that level. The 5 K TF spectrum (initial value about 0.068, background 0.033) points the same way for low temperature. So either the deficit includes loss of longitudinal polarization, which needs fluctuations or another process, or A0, α or the background are off. The paper discusses only transverse-type static explanations (domain walls, strain, sites).

**Literature.** Powder one-third tail for static fields [C-012].

**Alternatives.** Fast fluctuations; muonium-like formation; detection loss; wrong A0 or α; pellet texture changing the tail fraction.

**Standard practice.** P-5, P-16.

**Strongest reading.** Roughly a fifth of the expected sample asymmetry is not accounted for by the fit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 5b, 5c; C-012
- **Would settle it:** Free-tail ZF fits, longitudinal-field decoupling, α checks against temperature, and a reference measurement of A0 on the same mount.
- **Summary:** A deficit is seen, but it also removes the longitudinal third, which static broad fields cannot do, so the mechanism is open.

### E-04: Domain-wall origin

**Claim (verbatim).** "Muons stopping in or near such domain-wall regions could therefore experience a broad distribution of local fields, producing relaxation that is too fast to resolve in the present time window." (Sec. V, p.8)

**Internal evidence.** No domain size or wall width is measured. A muon share of about 20% would require walls occupying about a fifth of the volume if walls were the only source; with walls of order 100 nm [not measured here] this needs domains below about a micrometre. The longitudinal-third argument (E-03) also applies. The paper states the interpretation is tentative and lists other sources.

**Literature.** Cederholm et al. discuss magnetic domains in the triangular phase, not a muon depolarization [C-004].

**Alternatives.** As E-03.

**Standard practice.** P-5.

**Strongest reading.** A possibility to be tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V; C-012
- **Would settle it:** SANS or magnetic imaging with longitudinal-field μSR, as the paper proposes.
- **Summary:** No measurement links the deficit to domain walls; the paper calls this tentative.

### E-05: Paramagnetic recovery

**Check.** Fig. 5b, 5c: at 450 K the KT amplitude equals Atot = 0.238, the value the TF data give above TN. At 420 K, just above the 418 K midpoint, a third of the signal is still non-KT. "Complete" refers to 450 K; the nominal 0.25 is slightly higher.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Above TN the Kubo-Toyabe term carries the full measured asymmetry.

### E-06: Rates rise below TN

**Check.** Fig. 5: λAF1 35, 46, 68 μs−1 and λtail 0.89, 0.89, 1.04 μs−1 at 350, 375, 400 K. At 420 K the ordered terms are gone.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** λtail rises to about 1.0 μs−1 and λAF1 to 68 μs−1 at 400 K.

### E-07: AF3 significant at 375 K

**Claim (verbatim).** "AAF3 remains statistically significant at 375 K but is no longer independently resolved at 400 K" (Sec. IV B 3, p.7)

**Internal evidence.** Table S1: F = 3.71, p = 0.011, unconstrained AAF3 = 0.034(22), which is 1.5 standard errors. Fig. 5a at 375 K: 0.0009 ± 0.0003 with λAF3 = 0. The F-test therefore supports a different fit from the one plotted.

**Literature.** Not applicable.

**Alternatives.** A later constraint on λAF3 or the frequency in the final fit.

**Standard practice.** P-12, P-13.

**Strongest reading.** An added component improves the 375 K fit at the 1% level; its amplitude is very uncertain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1, Fig. 5a
- **Would settle it:** Say which fit is final and give the same values in both places.
- **Summary:** Table S1 has p = 0.011 at 375 K, but for an amplitude of 0.034(22) that Fig. 5a shows as 0.0009(3).

### E-08: Site-population shift above 325 K

**Claim (verbatim).** "we observe temperature-driven shifts in muon site populations above 325 K." (Abstract; Sec. V, VI)

**Internal evidence.** Fig. 5a: AAF3 = 0.029 (275 K), 0.028 (300 K), 0.0165 (325 K), 0.0019 ± 0.0011 (350 K), 0.0009 (375 K), while AAF1 rises 0.075→0.094. Table S1 reports, for the unconstrained two-frequency fits, AAF3 = 0.039(12) at 350 K and 0.034(22) at 375 K. The two sets differ by about 3 and 1.5 standard errors, and under the Table S1 values AF3 does not fall at all. Table S1 does not give AF1 for those fits, so the reported shift of weight towards AF1 cannot be checked there. The fitted λAF3 in Fig. 5a drops to 1.7 and 0 μs−1 as the amplitude vanishes, a sign of an ill-conditioned component. The text elsewhere says AF3 remains significant at 375 K. Site assignments for AF1 and AF3 are not established (D-02).

**Literature.** Not applicable.

**Alternatives.** Fit degeneracy between two components with different rates; different constraints in the two analyses. The authors could reply that Fig. 5a is the adopted model and Table S1 a test with the added amplitude left free (Appendix A), and that the Fourier map (Fig. S1) shows one dominant band at 350-400 K. The paper states no constraint that differs between the two, relies on the Table S1 test to call AF3 significant at 375 K, and gives no quantitative split from the Fourier map.

**Standard practice.** P-8, P-12: the feature does not survive the authors’ own alternative fit.

**Strongest reading.** How the oscillating signal divides between two components above 325 K depends on the fit.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, Table S1
- **Would settle it:** Refit 300-400 K with all amplitudes, rates and phases treated the same way, show both solutions and their χ², and repeat with high statistics.
- **Summary:** The fall of AF3 appears only in Fig. 5a; Table S1 fits of the same temperatures give AF3 = 0.039(12) and 0.034(22), no smaller than at 275-300 K.

### E-09: Thermal-expansion cause

**Claim (verbatim).** "This may arise from thermal expansion of the unit cell changing the electrostatic landscape and making one muon site more favorable." (Sec. IV B 3, p.7; Sec. V)

**Internal evidence.** No calculation or lattice data. The effect to be explained is itself fit dependent (E-08).

**Literature.** None cited.

**Alternatives.** Fit degeneracy; muon diffusion at high temperature.

**Standard practice.** P-5.

**Strongest reading.** A possibility to be tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-08
- **Basis:** paper: Sec. V
- **Would settle it:** DFT site calculations with temperature-dependent lattice parameters, as the paper proposes.
- **Summary:** No site-energy or structural calculation supports thermal expansion as the cause; it is stated as tentative.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
