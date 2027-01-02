# Group B: temperature dependence

Fits by the reviewer use the Fig. 2 marker coordinates read from the PDF vector graphics, weighted by the plotted error bars, with the frequency offset free in every model. χ² is used only to compare models on the same points.

| Model (Fig. 2B points, 29, 9–37 mK) | χ² |
|---|---|
| linear in T | 37 |
| T² | 6.8 |
| free power, n = 2.50 (range 2.23–2.78) | 3.5 |
| one exponential, Δ free (0.6–0.9 kTc, three prefactors) | 7.0–9.3 |
| two exponentials (0.21 and 1.33 kTc) | 2.1 |
| one exponential, Δ fixed at 1.76 kTc (three prefactors) | 75–104 |

### B-01: no saturation down to 9 mK

**Check.** Fig. 2A falls steadily; the last three points below 12 mK are within their error bars of one another, so the trend is resolved to about 12 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2A, 2C
- **Would settle it:** longer averaging at 9–15 mK.
- **Summary:** Non-saturation is resolved to about 12 mK.

### B-02: power-law temperature dependence

**Claim (verbatim).** "The high precision of this technique allows us to observe power-law temperature dependence of λ" (abstract)

**Internal evidence.** Established: λ² changes measurably from 10 to 40 mK, and a single isotropic BCS gap (Δ = 1.76 kTc, Tc = 110 mK inferred from Fig. 2) does not describe it (χ² = 75–104 against about 6.5). Not established: a power law in particular. Two activated terms fit the same points better than T² (2.1), and over all 41 points to 58 mK (beyond the paper's 40 mK window) they give χ² = 4 against about 230–250 for T² and 18 for a free power (n = 3.4).

**Literature.** s± pairing with interband scattering gives T^n with n near 1.6–2 [C-011]. MoTe2 µSR data under pressure were described by two s-wave gaps [C-009]. A resonator on Si also has a two-level-system (TLS) shift [C-003]; it is quadratic in T only for T ≪ hf/2πk ≈ 27 mK, and has a similar shape over this window.

**Alternatives.** (1) Small or multiple gaps: not excluded (fits above; these are phenomenological forms, not gap-equation solutions). (2) TLS: one amplitude fits Fig. 2B as well as T² (χ² about 6), but needs Fδ ≈ 1.3×10⁻⁴. The Al control, flat to about 1 kHz from 19 to 200 mK where that amplitude would move it by about 30 kHz, argues against a shift that large in a bare resonator. The MoTe2/NbN structure has its own interfaces and is untested. (3) Probe current: A-05.

**Standard practice.** Fit with f(0) free against competing forms (P-21); reference-resonator subtraction (P-19), which the method paper used for NbSe2 [C-005].

**Strongest reading.** A non-saturating temperature dependence, incompatible with one isotropic BCS gap if the whole shift comes from MoTe2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 5; C-003; C-011
- **Would settle it:** data to lower T/Tc (a higher-Tc device or lower temperature), a reference resonator, and power dependence of the sweep.
- **Summary:** Data reject a single BCS gap but do not single out a power law.

### B-03: quadratic scaling describes the data best

**Claim (verbatim).** "we plot δfres against (T /Tc )n for different n, and find that the data are best described by quadratic scaling" (p.3)

**Internal evidence.** T² beats linear clearly (χ² 6.8 against 37). With n free the best value is 2.5 (2.23–2.78), with χ² = 3.5; n = 2 is worse by about 3 in χ². The comparison over different n is not shown beyond linear and quadratic (Fig. 8).

**Alternatives.** See B-02.

**Standard practice.** P-9, P-21.

**Strongest reading.** Among integer powers, 2 is preferred over 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2B, 8
- **Would settle it:** the χ² of a fit with n and f(0) both free.
- **Summary:** T² beats T but is not the best exponent.

### B-04: exponential would drift more than linear

**Claim (verbatim).** "Exponential fitting would produce an even more pronounced systematic drift of the error as a function of temperature." (SI B)

**Internal evidence.** No exponential fit is shown. With the gap fixed at the BCS value, the conventional case the paper has in mind (p.3), the statement holds: χ² = 75–104 against 37 for linear on the Fig. 2B points. With the gap free it fails: a single activated form gives χ² = 7.0–9.3 (gap 0.6–0.9 kTc) and a sum of two gives 2.1.

**Literature.** Multiple gaps in MoTe2 give small activation energies [C-009].

**Alternatives.** Not applicable.

**Standard practice.** P-21.

**Strongest reading.** A single BCS-size gap fits much worse than a straight line; smaller or multiple gaps are not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B, p.3
- **Would settle it:** the authors' exponential and multi-gap fits with residuals.
- **Summary:** True for a BCS-size gap, not for free or multiple gaps, which fit far better than linear.

### B-05: n = 2.12 ± 0.15

**Claim (verbatim).** "the best fit yields n = 2.12 ± 0.15." (p.3)

**Internal evidence.** The log-log slope is taken after subtracting an f(0) from a quadratic fit (SI B), so the exponent is conditioned on the form being tested. A slope weighted by the error bars reproduces the value (2.11 on the Fig. 2C points); an unweighted one gives 1.9. In the weighted case, shifting f(0) by ±0.5 kHz on the Fig. 2B points gives 1.87–2.25, and ±1 kHz gives 1.7–2.5. Fitting f(0) and n together gives 2.50 (2.23–2.78) below Tc/3, and 3.4 over all points. Fig. 5 plots the same 41 KI23 points with a zero 2.64 fH higher (same offset at every point); its slope below 40 mK is about 1.25.

**Alternatives.** The Fig. 5 zero may be an arbitrary reference; the paper does not say.

**Standard practice.** P-4, P-9, P-14.

**Strongest reading.** n roughly 2 to 2.8 for T < Tc/3, given that f(0) is fitted and the data follow a power law.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2B, 2C, 5; SI B
- **Would settle it:** a joint fit of f(0), amplitude and n, with the covariance, over stated windows.
- **Summary:** The value is reproduced only with f(0) fixed from a quadratic fit; fitting f(0) and n together gives 2.5 (2.2–2.8).

### B-06: four samples reproduce T²

**Claim (verbatim).** "We perform fine temperature scans of four MoTe2 samples that reproduce the T 2 scaling" (p.3)

**Internal evidence.** Table II gives n = 1.84–1.99 from Fig. 9, whose windows cover about a factor of two in T (within 11–33 mK) and differ between devices, although Fig. 5 shows data from about 10 to 49–58 mK. The error bars in Fig. 9 are large, yet KI18 is quoted to ±0.04. The same f(0) procedure applies (B-08). With the Fig. 5 zeros, which may be arbitrary references, the slopes below 40 mK are 1.15–1.58.

**Standard practice.** P-9, P-17: a stated window rule and f(0) uncertainty.

**Strongest reading.** Four devices show non-saturating shifts that are compatible with T² under the chosen f(0) and window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II, Figs. 5, 9
- **Would settle it:** joint fits for each device over a common window.
- **Summary:** Reproducibility of non-saturation is shown; reproducibility of exponent 2 is conditional.

### B-07: reproducible non-saturating L_K in Fig. 5

**Check.** All four devices in Fig. 5 fall monotonically to about 9–11 mK, on linear axes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Four devices show L_K still changing at the lowest temperatures.

### B-08: scaling robust to changes in f(0)

**Claim (verbatim).** "we confirm that the scaling behavior of the stiffness remains robust to modest changes in this estimate." (SI B)

**Internal evidence.** No test is shown. The reviewer's test: the quadratic fit fixes f(0) to about ±0.3 kHz. A slope weighted by the error bars moves from 2.05 to 1.95–2.16 for that shift and to 1.87–2.25 for ±0.5 kHz; ±1 kHz gives 1.7–2.5. Unweighted slopes move more (1.69–2.26 for ±0.5 kHz).

**Alternatives.** "Modest" is not defined in the paper.

**Standard practice.** P-9.

**Strongest reading.** A near-quadratic slope survives shifts of the size of the f(0) fit uncertainty, not much larger ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B, SI B
- **Would settle it:** a table of n against assumed f(0).
- **Summary:** Holds for shifts of about the f(0) fit uncertainty; the test and its range are not shown.

## Group B summary

- Verdicts: 1 Supported, 7 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
