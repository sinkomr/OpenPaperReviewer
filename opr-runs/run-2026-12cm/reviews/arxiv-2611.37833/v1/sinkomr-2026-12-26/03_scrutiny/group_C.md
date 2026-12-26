# Group C

### C-01: origin of the fringes

**Check.** An annular reference with a radially varying phase beating against the atoms’ field gives the oscillation in Fig. 2. The phase φ(k) is not calibrated or computed for the reader, and the Fig. 2 inset shows temperature-ordered offsets far from the ring (about −0.9 to +0.1×10⁻⁷) that this does not explain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plausible and consistent with Fig. 2.

### C-02: contrast rises on cooling

**Claim (verbatim).** "The contrast C increases with decreasing temperature" (§III; Fig. 3)

**Internal evidence.** Fig. 3: C rises from 0.435×10⁻⁷ at T/Tc = 1.665 to about 1.4×10⁻⁷ below 0.64, a factor of 3.4, across 21 points with standard-deviation bars of about 0.05. Below 0.6 it is flat within the bars.

**Literature.** Phase-contrast signals of condensing clouds grow as the condensate forms because the column density rises [C-001].

**Alternatives.** Shrinking cloud size accounts for a rise of this sign (B-04); that concerns the cause, not the observation.

**Standard practice.** Repetitions (50) and error bars are given (P-9). Atom number per point is not (P-2).

**Strongest reading.** The observation stands as written, within the errors.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Directly shown with error bars.

### C-03: saturation near 0.6

**Check.** Fig. 3: points at 0.40 to 0.635 are 1.35 to 1.48×10⁻⁷, equal within errors; N0/N at 0.6 is 1 − 0.6³ = 0.78, matching "approximately 80%".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent with Figs. 3 and S2.

### C-04: small thermal contrast

**Claim (verbatim).** "For thermal atoms T > Tc , C is small which is mainly attributed by the density effect and weak enhancement." (Fig. 3 caption)

**Internal evidence.** C is small above Tc (0.435 to 0.62×10⁻⁷). In Fig. S6 the total simulation and the density-only curve coincide for T/Tc ≥ 0.94: the paper’s own model needs no enhancement term there, while C still changes from 0.44 to 0.6.

**Literature.** A homodyne signal is not sensitive to the thermal bosonic enhancement [C-001]; that enhancement as seen in incoherent scattering is up to about 1.4 in a harmonic trap [C-003].

**Alternatives.** Mean-density diffraction accounts for the whole signal in the paper’s simulation.

**Standard practice.** A separate measurement of the enhancement term would be needed (P-3).

**Strongest reading.** The thermal signal is accounted for by the density profile.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6; C-001
- **Would settle it:** Show the simulated enhancement contribution above Tc separately.
- **Summary:** The density part holds; no weak enhancement is visible in the data or model.

### C-05: agreement with simulation

**Claim (verbatim).** "The measurement agrees with a theoretical simulation (dashed line) based on the experimental parameters and accounting for the effect of the atomic density profile." (Fig. 3 caption)

**Internal evidence.** Supp. III: the density-profile factor is fitted to the data at T/Tc = 1.66 and "the residual" is then fitted with the structure factor. So the curve has at least two adjusted scales; the second is not reported. Overall shape follows, but at T/Tc = 0.94 data are 0.765 ± 0.047 against 0.64 (2.6 error bars; the bars are standard deviations of 50 shots, so the gap is many standard errors), 0.965 and 0.98 also lie above, and at 1.22 data are 0.605 ± 0.045 against 0.53. The density-only curve already rises to about 1.05–1.15 of 1.4 at T/Tc = 0.40.

**Literature.** Ref. [17] compares with theory using one overall scale and no other free parameter [C-003].

**Alternatives.** With a free second term, agreement does not single out bosonic enhancement; that term has no basis in the homodyne signal (B-02).

**Standard practice.** A prediction with one overall calibration, compared with ideal and interacting cases, and quoted residuals (P-13).

The paper itself says only that the overall trend is captured (§III) and states the two-step fit in Supp. III, but its introduction and abstract-level conclusions rest on the agreement without that reservation.

**Strongest reading.** A curve with two fitted scales follows the overall trend, with systematic deviation near Tc.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supp. III, Figs. 3 and S6; C-003
- **Would settle it:** An absolute prediction of C from measured N, T and trap frequencies with no fitted factor.
- **Summary:** The curve is fitted in two steps and misses the points just below Tc.

### C-06: C² linear in phase-space density

**Claim (verbatim).** "in both the thermal regime and the vicinity of the BEC transition, C2 exhibits a linear dependence on the total phase-space density" (§III; Fig. 3 inset)

**Internal evidence.** The inset does not plot C² against Dtot. Its abscissa is (1 + Dtot/8)/N, with a line through the origin of slope about 0.19×10⁻⁸, and the caption says "linearly proportional". The thermal points at abscissa 1.8–2.0×10⁻⁶ lie 30–45 % below that line, far outside their bars. Inverting the abscissa with Dtot = 1.202 (Tc/T)³ gives N from 5.7×10⁵ (hottest) to 1.7×10⁵ (T/Tc = 0.635): the abscissa spans a factor 5.3, of which 1/N gives 3.4 and 1 + Dtot/8 only 1.5. The five coldest points are omitted. The claim's own wording is weaker than the inset's: C² read from the main panel of Fig. 3, plotted by this review against Dtot = ζ(3)(Tc/T)³ for T/Tc ≥ 0.63, is fitted by a straight line with a small positive intercept within the plotted bars (C² ≈ (0.39 Dtot + 0.06)×10⁻¹⁴, reduced χ² about 1.1; values read from the figure).

**Literature.** No outside source is needed.

**Alternatives.** N and Dtot change together along the evaporation sequence, so the relation is a correlation along that path, not a dependence on Dtot alone.

**Standard practice.** Plot C² against Dtot at fixed N, with intercept and fit quality reported (P-2).

**Strongest reading.** Over T/Tc ≈ 0.63–1.7, C² rises approximately linearly with the estimated Dtot. It is not proportional to (1 + Dtot/8)/N as the inset's fit implies for the thermal points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 and inset; §III
- **Would settle it:** Tabulate N, T and C per point and fit C² against Dtot and 1/N separately.
- **Summary:** An approximately linear trend with estimated phase-space density holds; the inset's proportional scaling misses the thermal points and mostly reflects atom number.

### C-07: C² probes S(q)/N

**Claim (verbatim).** "The inset of Fig. 3 shows the squared contrast, which quantifies the enhancement of photon scattering and probes the normalized structure factor S(q)/N" (§III, p. 4)

**Internal evidence.** Rests on Eq. 4. The homodyne C² is the squared density form factor per atom.

**Literature.** Structure factors are obtained from scattered intensity or excitation rates, as in [18] [C-004] and in small-angle Bragg scattering [C-007].

**Alternatives.** Density form factor (B-04); atom-number variation (C-06).

**Standard practice.** Demonstration on a sample of known S(q) (P-10).

**Strongest reading.** C² is the squared coherent amplitude per atom.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Eq. 4; C-001
- **Would settle it:** Measure the incoherently scattered intensity or its noise and compare with S(q).
- **Summary:** The signal does not contain the incoherent part that S(q) − S_d describes.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
