# Group B: Static anisotropy

### B-01: Linear Gradmann trend

**Check.** Fit of the plotted points (calculation): slope -1.8 mJ/m² per nm, intercept 1.40 mJ/m². The slope agrees with -μ0 Ms²/2 = -1.82 MJ/m³ at Ms = 1.7 MA/m.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Five thicknesses fall on a line whose slope matches the shape anisotropy of Fe.

### B-02: SRT thickness

**Claim (verbatim).** "We estimate tSRT = 0.7 nm from the intersection of the linear trend with the horizontal t-axis." (Sec. 2.2, p.5)

**Internal evidence.** Calculation: least squares on (0.7,0.05), (0.8,0), (1.3,-1.03), (2.2,-2.4), (4.0,-5.9), unweighted or weighted, gives t_SRT = 0.76-0.77 nm; Kint/(μ0Ms²/2) = 1.4/1.82 = 0.77 nm. The drawn line and marker sit near 0.72 nm. The error formula (Eq. 6) is proportional to Keff, so it gives zero error where Keff = 0.

**Literature.** None needed.

**Alternatives.** Reading error from the figure is about ±0.03 nm, smaller than the difference only marginally.

**Standard practice.** State uncertainty on the intercept (P-2).

**Strongest reading.** The SRT lies between about 0.7 and 0.8 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** Report the fit parameters and covariance, with an absolute error floor near Keff = 0.
- **Summary:** A fit of the plotted points crosses zero at 0.76-0.77 nm; no uncertainty is given.

### B-03: 0.8 nm sample near SRT

**Claim (verbatim).** "we selected a sample that was energetically very close to the Spin Reorientation Transition (SRT)" (Sec. 3, p.12)

**Internal evidence.** Two methods agree within their reach. Calculation: from FMR, Keff·t = -μ0 Ms (Ms-Hk) t/2 = -0.5 x 1.77e6 A/m x 0.3 T x 0.8e-9 m = -0.21 mJ/m², compared with Kint = 1.3-1.4 mJ/m².

**Literature.** Not needed.

**Alternatives.** Thickness inhomogeneity gives a distribution of local Keff; the paper says so.

**Standard practice.** Met (P-7).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 2e, Fig. 9f
- **Summary:** Magnetometry gives Keff·t near zero and FMR gives about -0.2 mJ/m², small compared with Kint.

### B-04: Fe/SrTiO3 surface anisotropy

**Claim (verbatim).** "Hence, we estimate Ks,F e/SrT iO3 ≈ 0.6-0.8 mJ/m2" (Sec. 2.2, p.5)

**Internal evidence.** The text takes Ks,top <= K(Fe/Ag) as an upper bound (p.5), so Kint - Ks,top gives a lower bound of about 0.6 mJ/m²; the upper end 0.8 is not bounded. The top interface is described as partly exposed to the cap and intermixed.

**Literature.** The abstracts of [60] and [67] confirm work on Fe on Ag but do not state the 0.64-0.8 mJ/m² values [C-007] [C-008].

**Alternatives.** Ks,top near zero would give Ks,Fe/STO up to about 1.4 mJ/m².

**Standard practice.** Separate the two interfaces experimentally (P-2). Optional for the VCM result.

**Strongest reading.** Ks,Fe/STO is at least about 0.6 mJ/m² if the literature Fe/Ag value is a true ceiling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2; C-007; C-008
- **Would settle it:** Thickness series with a second, known top layer.
- **Summary:** Treating Ks,top as an upper bound gives only a lower bound on Ks; the top interface is mixed and uncontrolled.

### B-05: DFT comparison with Keff·t

**Claim (verbatim).** "As a firstprinciples verification of our anisotropy characterization, density functional theory (DFT) calculations were performed" (Sec. 2.2, p.5; Fig. 2a; S3)

**Internal evidence.** Section S3 defines MAE as the difference of spin-orbit energy contributions and calls it the equivalent of Keff·t. The measured Keff contains the magnetostatic term. Calculation: μ0Ms²t/2 at Ms = 1.7 MA/m, t = 0.50 nm is 0.90 mJ/m²; 0.86 - 0.90 = -0.04 mJ/m² for 3 ML, against +0.4 to +0.5 mJ/m² on the experimental fit line.

**Literature.** Reviews of multilayer anisotropy separate interface spin-orbit and magnetostatic terms [C-010].

**Alternatives.** A dipolar term added elsewhere would change the plotted values, but none is described.

**Standard practice.** Add the dipole-dipole term before comparing (P-15).

**Strongest reading.** DFT finds a positive spin-orbit interface anisotropy of the order of Kint. The experimental anisotropy rests on SQUID-VSM and FMR (Sec. 2.2, Fig. 9f), and Sec. 3 uses no DFT anisotropy, so the fix is to the comparison only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. S3, Fig. 2a; C-010
- **Would settle it:** Replot the DFT points with the shape term included and redo the extrapolation.
- **Summary:** The DFT values are spin-orbit energies only and omit shape anisotropy, so they are not the quantity Keff·t they are plotted against.

### B-06: Anisotropy falls on cooling

**Check.** Visible in Fig. 2b,c. No Keff value at 4.2 K is given, and coercive loops make the area method less exact there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c
- **Summary:** The area between in-plane and out-of-plane loops is clearly smaller at 4.2 K.

### B-07: FMR interface anisotropy

**Check.** Recomputed: μ0Ms = 2.22 T, μ0Hk = 1.92 T, Ku = Ms μ0Hk/2 = 1.70 MJ/m³, Ku x 0.8 nm = 1.36 mJ/m². This agrees with 1.3 ± 0.2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 7, Fig. 9f
- **Summary:** The value follows from the fitted Ms - Hk and agrees with the magnetometry intercept.

### B-08: Cause of low-temperature FMR broadening

**Claim (verbatim).** "This is attributed to sharp local magnetic anisotropy variations, linked to the nonuniform Fe thickness and microstructure." (Sec. 2.2, p.6)

**Internal evidence.** Fig. 2f shows guide lines, not fitted resonances.

**Literature.** None cited.

**Alternatives.** Lower signal to noise at 5 K, a different cryostat background, or field-dependent transmission.

**Standard practice.** Linewidth against frequency at several temperatures. (P-4)

**Strongest reading.** The 5 K spectrum lacks a sharp resonance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f
- **Would settle it:** Fitted linewidths versus frequency and temperature.
- **Summary:** At 5 K the resonance is barely visible and no linewidth is extracted, so no cause is tested.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
