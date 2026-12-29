# Group B: extensional birefringence

### B-01: orientation angle

**Check.** Fig. 5c shows this for Solution VI. It is expected by symmetry in uniaxial extension. For other solutions it rests on [40], which reports larger fluctuations for Solution I [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown for VI and consistent with the flow symmetry.

### B-02: proportionality and the SOR

**Claim (verbatim).** "A nearly linear relationship between birefringence and extensional stress was observed during the filament-thinning process, consistent with the stress-optical rule." (Abstract; Sec. III A, Figs. 5c, 6)

**Internal evidence.** Birefringence rises with stress for every solution. It is not proportional to it. In Fig. 6, read at 500 dpi, Solution VI (14 points, 137 to 386 Pa) has delta n/sigma falling from 4.0e-7 to 3.1e-7 Pa^-1 and a log-log slope of 0.73; Solution V (137 to 364 Pa) falls from 3.6e-7 to 2.5e-7, slope 0.65; III and IV have slopes 0.46 and 0.56; II 0.45 (three points, narrow range); I 0.93. Among VII to XVII, XIII falls from about 4.4e-7 to 2.8e-7; the rest bend the same way by eye and were not digitized. The drawn lines have slope 1, and the points cross them from above to below. A free-intercept linear fit to my readings gives slopes of 2.5e-7 (VI) and 1.9e-7 (V), against tabulated C of 3.67e-7 and 3.04e-7. The mean of the point-by-point ratios reproduces the tabulated C (VI 3.66e-7, V 3.04e-7, III 2.06e-7, II 1.40e-7, I 0.58e-7; IV 2.82e-7 against 2.98e-7). So C is a window-averaged ratio, not the slope of the data. Fig. 5c shows the same flattening.

**Literature.** Rothstein (2003) reports strain hardening and failure of the stress-optical rule for CTAB/NaSal in uniaxial extension [C-004, abstract]. [40] discusses that study and argues the rule held here [C-001].

The same group's [40] plots delta n against stress for Solution VI, calls the relation linear although 'both quantities slightly increase', and finds C constant against extension rate [C-001].

**Alternatives.** A constant solvent or instrumental offset would give a straight line with an intercept, which still makes delta n/sigma depend on the window. Saturating orientation or finite extensibility [C-006] would give exactly the observed sublinear curve. An error in sigma = Gamma/R (surface tension not stated) would rescale the stress but not remove curvature unless Gamma varied along the run. None is excluded.

**Standard practice.** The rule needs delta n/sigma independent of stress (P-12). A linear plot with a free intercept, residuals, and delta n/sigma against sigma would show it.

**Strongest reading.** Birefringence increases monotonically, roughly linearly if an intercept is allowed, with stress over a factor of up to 3, and is close to proportional only for Solution I; elsewhere delta n/sigma drifts by up to about a third.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, Fig. 5c; C-004
- **Would settle it:** Plot delta n/sigma_E against sigma_E for each solution, or fit delta n = a + C sigma_E and report a.
- **Summary:** Fig. 6 data are sublinear; delta n/sigma falls by up to about a third within the window.

### B-03: f taken as unity

**Claim (verbatim).** "Therefore, assuming f ≃ 1 in the EC regime, the birefringence can be approximated as δ n ≃ δ n0 , and Eq. (9) becomes" (Sec. III A, p. 7, Eqs. 11, 12)

**Internal evidence.** Eq. 11 puts the mean axis angle into the second Legendre polynomial. By symmetry that axis lies along the flow however weak the alignment, so f computed this way is near 1 even for barely oriented micelles. delta n0 is defined as the value under perfect alignment, a material constant at fixed composition, yet Fig. 6 shows 'delta n0' changing by a factor of about 2 within one run of Solution VI (5.5e-5 to 1.2e-4).

**Literature.** [40] states that the degree of statistical alignment could not be quantitatively evaluated [C-001]. [59] could not be opened [C-009].

**Alternatives.** The paper notes a distribution of orientation angles may exist, but keeps f = 1.

**Standard practice.** Order parameter from an independent measurement or from saturation of delta n at high stress (P-14).

**Strongest reading.** The mean optical axis is aligned with the flow; the degree of order is unknown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, Eq. 11; C-001
- **Would settle it:** Show saturation of delta n at high stress, or measure the order parameter (for example by SAXS or SANS anisotropy).
- **Summary:** Axis angle does not measure degree of order, and delta n0 varies with stress.

### B-04: birefringence rises with concentration

**Claim (verbatim).** "The intrinsic birefringence and stress-optical coefficient increased in magnitude with increasing micellar molar concentration" (Abstract)

**Internal evidence.** This block judges the birefringence; C is judged in C-01. Table II |delta n0| rises from 1.37e-5 to 9.38e-5 over c_V = 0.005 to 0.030 M in I–VI, about in proportion (my log-log exponent 1.04). The values are averages over EC windows that differ between solutions (I 177 to 303 Pa, II 191 to 221 Pa, VI 137 to 386 Pa, read from Fig. 6), and are not intrinsic values (B-03). The averaging does not produce the trend: read from Fig. 6(a) at a common stress of 200 Pa, inside every window, delta n of I to VI rises 7-fold, about in proportion to c_V (exponent 1.05). Solution I has a retardation that [40] puts below the camera's limit [C-001].

**Literature.** [40] reports the same linear trend [C-001].

**Alternatives.** Window choice changes each mean, but not by the factor of 7 seen, and the ordering holds at matched stress.

**Standard practice.** Averaging rule and detection limit should be stated (P-3, P-6).

**Strongest reading.** The measured birefringence, at a common stress or averaged over the window, rises about linearly with c_V; it is not an intrinsic (perfect-alignment) value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II, Fig. 6; C-001
- **Would settle it:** Call it the measured birefringence, or show it saturates.
- **Summary:** Measured birefringence rises with c_V, also at matched stress; it is not an intrinsic value.

### B-05: no ratio dependence of birefringence

**Check.** Table II values for VII–XVII lie between 5.9e-5 and 9.6e-5 with uncertainties up to 2.0e-5. A rise from the lowest ratios is possible but not clear.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No clear trend within the scatter.

### B-06: axis factor in figures

**Claim (verbatim).** "|δn0|×105 [-]" (Fig. 7 (also Figs. 10a, 11a) axis labels)

**Internal evidence.** Fig. 7 plots Solution VI near 0.94 on an axis labelled x 10^5, which would mean 9.4e-6. Table II gives -9.38e-5 and Fig. 6 plots about 1e-4. The factor should be 10^4.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Axis factors must match tables (P-10).

**Strongest reading.** The plotted values are right with a factor 10^4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table II, Figs. 6, 7
- **Would settle it:** Relabel the axes.
- **Summary:** Axis factor is wrong by ten against Table II and Fig. 6.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
