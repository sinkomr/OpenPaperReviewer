# Group C

### C-01: compiled dataset

**Internal evidence.** Fig. 9(a) shows roughly 40-50 markers, some overlapping. This work shows five layers (M1-M5). The source of the other points is not stated. An earlier abstract reports layer mapping of six chips, 28-3 nm [C-007], but the paper does not say these are the data. Points near w = 10 µm or f = 0.8 are unlike M1-M5.
**Alternatives.** Repeated points from one layer would reduce the independent count.
**Standard practice.** A data table (P-1, P-9).
**Strongest reading.** More than 40 values were plotted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9(a); paper: Sec. III; C-007
- **Would settle it:** A table of w, f, κ, uncertainty, chip, layer and source for every point.
- **Summary:** The count is plausible from Fig. 9(a), but no point has a stated source, node or uncertainty.

### C-02: structure-to-κ law

**Internal evidence.** At f = 0.2-0.35 the contours 0.3, 1, 3, 10 lie near w = 33, 66, 125, 250 nm. Marker colours, decoded with the colour bar's ×4 (reviewer, about ±20%), give about 1.1-1.6 W/m-K at w = 23-40 nm where the model gives 0.16-0.41; about 1.0-1.3 at 170-180 nm where it gives about 5; and about 16 at 10 µm, a point that lies above the 100 contour. Of 28 sampled markers, 15 differ by more than a factor 2 and one more by 2.0 (table in 05_methods.md). The contour colours match the colour bar only with the ×4, and marker size, which the text says encodes κ, also puts the 10 µm points far below the 1-3 µm ones. Data stay near 0.5-1.8 W/m-K from 23 to 180 nm while the model changes about 30-fold. The defence that the trend holds on a logarithmic scale fails below 200 nm, where data are nearly flat.
**Physical limits.** The expression tends to zero as w falls, and at f = 1 and w = 50 nm, with no Cu/dielectric interface, gives about 0.6 W/m-K (Fig. 9c). Its lowest curve there, 0.14 W/m-K, is below what insulating inclusions in a 0.95 W/m-K matrix give (about 0.5 at f = 0.3, Maxwell-Garnett).
**Reproducibility.** B, κ_die and κ_Cu are not printed; no residuals or held-out test. A reviewer value B = 2.56e4 nm (κ_Cu = 401, κ_die = 0.95) reproduces the contours.
**Alternatives.** A fit dominated by the high-κ points would explain the low-κ misfit.
**Strongest reading.** Wide Cu-rich layers have far higher κ than narrow Cu-poor ones; the fitted law is not established.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 9(a-c); paper: Sec. III equation
- **Would settle it:** Predicted against measured κ for every point, with residuals, and a test on chips left out of the fit.
- **Summary:** In Fig. 9(a) the model contours miss many plotted values by factors of several, and data barely follow the predicted linewidth trend.

### C-03: model agrees with data

**Check.** Markers and contours share one figure and their colours disagree at small w, at 100-200 nm and at 10 µm (C-02). The high-f points near 1-3 µm agree within about a factor 2. No parity plot or error measure is given (P-8).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 9(a)
- **Would settle it:** A parity plot with an error metric.
- **Summary:** The figure offered as agreement shows mismatches of up to about an order of magnitude.

### C-04: meaning of w0

**Internal evidence.** w0 of about 120 nm is a parameter of an assumed interpolation (1+w/w0)^-1, with no derivation, uncertainty or test, and B is unreported (P-2). The paper presents it as a parameter of an "assumed formula" (Sec. III), and no conclusion beyond the fit itself rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Sec. III equation; paper: Fig. 9(a)
- **Would settle it:** An independent linewidth series at fixed f.
- **Summary:** w0 has no uncertainty and belongs to a fit that does not reproduce the data.

### C-05: more Cu can lower κ

**Internal evidence.** The expression does fall with f when B f/w is large (lowest curves of Fig. 9b). No data at fixed narrow w and varying f show it.
**Strongest reading.** The fitted formula has this property.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 9(b)
- **Would settle it:** Layers of equal narrow w and different f.
- **Summary:** This is a property of the fitted expression, not shown by measurement.

### C-06: 2.5-fold at 30% B

**Check.** Where the curves are flat in f, B f/w dominates and κ scales as 1/B, so 0.3 B gives up to 3.33x. The reviewer's reconstruction gives a best-fit plateau of 0.63 W/m-K at 50 nm, matching a drawn curve; 0.3 B gives 2.05, also drawn: a factor 3.2. A factor 2.5 matches the drawn pair 3.07/1.23.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9(c); paper: Sec. III equation
- **Would settle it:** Identify which curve is the best fit.
- **Summary:** The paper's own equation and curves give about 3.2-fold.

### C-07: interfaces dominate

**Check.** Sensitivity to B is built into the form, which applies the interface term even at f = 1. No measurement isolates TBR and the dielectric explanation is not excluded (A-08, P-4).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 9(c); C-009
- **Would settle it:** Independent TBR and κ_die values.
- **Summary:** Varying a parameter of an unvalidated fit does not show which resistance dominates.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
