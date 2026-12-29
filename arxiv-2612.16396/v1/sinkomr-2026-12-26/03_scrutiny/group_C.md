# Group C: Density series: structure

### C-01: SEM coarsening

**Claim (verbatim).** "At lower densities, scanning electron microscopy (SEM) revealed a more open and coarser morphology" (Abstract)

**Internal evidence.** Fig. 2c,d show visibly larger voids than 2a; 2b is close to 2a. Single fields, no size statistics.

**Literature.** —

**Alternatives.** Os coating and field selection; the paper limits SEM to qualitative use.

**Standard practice.** A void-size distribution from several fields would quantify it (optional).

**Strongest reading.** As written, qualitatively.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** Representative images show larger voids at 99.61 and 99.79 %; the step from 99.05 to 99.45 % is subtle.

### C-02: Surface area falls

**Claim (verbatim).** "The BET specific surface area SBET shown in Fig. 3(b) increases monotonically with ρa , from approximately 480 m2 /g at 4.6 mg/cm3 to about 750 m2 /g at 20.9 mg/cm3 ." (Sec. IV.B; abstract)

**Internal evidence.** 475, 527, 625, 746 m2/g. In Fig. 3b the 746 point is drawn at 20.1 mg/cm3 (vector read against the axis ticks), with the ± 1.1 error bar of the 20.9 batch.

**Literature.** —

**Alternatives.** Batch scatter; one specimen per batch. The same recipe family spans 328-746 m2/g with D alone (D-06).

**Standard practice.** Isotherms and BET C are not shown (P-11).

**Strongest reading.** As written for these four specimens.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table IV; paper: Fig. 3b
- **Summary:** Table IV values rise monotonically; Fig. 3b draws the densest point near 20.1 instead of 20.9 mg/cm3.

### C-03: Coarsening lowers SBET

**Claim (verbatim).** "Such network coarsening may also contribute to the decrease in SBET ." (Sec. IV.B)

**Internal evidence.** SEM shows voids of hundreds of nm. Area per mass is set by the solid feature size d: S ≈ 6/(rho_s d). For 746 m2/g d = 6/(2196 × 746000) m = 3.7 nm; for 475 m2/g d = 5.8 nm. A 2 nm change is below what the images resolve under an 8 nm coating.

**Literature.** [C-001] suggests inaccessible micropores instead.

**Alternatives.** Closed or small pores; thicker primary particles; batch scatter.

**Standard practice.** A SAXS Porod/Guinier size or TEM would test it.

**Strongest reading.** A possibility, not shown by the SEM voids.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3b; C-001
- **Would settle it:** Primary-particle size versus density from SAXS or TEM.
- **Summary:** Larger voids do not change area per mass; only thicker strands or particles would, and these are not measured.

### C-04: Effective pore diameter

**Check.** All Dpore entries of Tables IV and V recompute within 1 nm. Most of the rise comes from 1/density, not from a pore measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Tables IV, V
- **Summary:** 4V/S recomputes to 254 and 1827 nm; the paper calls it a derived descriptor.

### C-05: Mass-fractal networks

**Claim (verbatim).** "All profiles exhibit power-law behavior in the intermediate q regime, indicating mass-fractal networks." (Sec. IV.B; Fig. 4a)

**Internal evidence.** Slopes of the vector curves of Fig. 4a over 0.107-0.2 and 0.107-0.3 nm^-1 differ by at most 0.08; by 0.45 nm^-1 local slopes reach 2.3-2.8 as the crossover sets in. The range is well under a decade.

**Literature.** Mass-fractal dimensions of 1.6-2.4 are usual [C-006].

**Alternatives.** A broad crossover can mimic a slope; the low-q plateau is absent.

**Standard practice.** A full form-factor fit (Teixeira) would use the whole range (P-10).

**Strongest reading.** Fractal-like scattering over a limited low-q range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-006
- **Summary:** The density-series curves are near power laws below about 0.3 nm^-1 with slopes 1.75-2.2.

### C-06: Dm uncertainty

**Claim (verbatim).** "The uncertainty in Dm was less than 0.01 for all samples and is smaller than the symbol size." (Fig. 4 caption)

**Internal evidence.** For the four Fig. 4 samples, log-log fits to the vector curves have standard errors of 0.001-0.009, so a statistical fit error below 0.01 is credible. Widening the window from 0.107-0.2 to 0.107-0.5 nm^-1 moves those slopes by 0.09-0.23 (all plotted points weighted equally). On Fig. S2 the synthesis-series slopes move by 0.1-0.5 (batch 1: 2.10 to 2.69, or 2.09 to 2.59 with points even in log q). Figs. 5c and 7b plot batch 1 at 2.17; Table V gives 2.11.

**Literature.** —

**Alternatives.** The authors may mean the statistical error of one fit, over windows they chose per curve. That reading fits the Fig. 4 data.

**Standard practice.** Quote the spread over reasonable windows (P-2, P-10).

**Strongest reading.** The statistical error of a single fit is below 0.01 for the Fig. 4 samples. It is not the uncertainty of Dm, which the window choice dominates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Fig. S2; paper: Table V; paper: Figs. 5c, 7b
- **Would settle it:** The fitting code, windows and weighting, and Dm with a window-variation uncertainty.
- **Summary:** A statistical fit error below 0.01 is credible for the Fig. 4 samples, but the fit window moves Dm by 0.1-0.2 there and up to 0.5 in the synthesis series.

### C-07: Stated fit window

**Claim (verbatim).** "Power-law fits were performed over 0.1 ≲ q ≲ 0.5nm−1 for Dm" (Sec. III.C)

**Internal evidence.** Over 0.105-0.5 nm^-1, with points even in log q, the Fig. S2 curves give 2.59, 2.15, 1.97, 1.90, 1.86, 1.83, 1.73, 1.89 for batches 1-8 against 2.11, 1.99, 1.86, 1.86, 1.83, 1.68, 1.63, 1.77 in Table V. The density series (Fig. 4a) agrees within 0.06. A least-squares fit in linear intensity comes within 0.05 except batch 1 (0.14). Windows ending at 0.3 nm^-1 reproduce batches 2, 6, 7 and 8 to 0.01 but not batch 1.

**Literature.** —

**Alternatives.** Different weighting, background handling or per-sample windows ("≲").

**Standard practice.** State weighting and the exact range per curve (P-4).

**Strongest reading.** Fits were made at low q; the procedure is not described well enough to reproduce.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C; paper: Fig. S2; paper: Table V
- **Would settle it:** Exact per-curve fit ranges and weighting.
- **Summary:** An unweighted log-log fit over that window does not reproduce Table V; narrower or low-q-weighted fits come close.

### C-08: Dm range of density series

**Check.** Vector curves of Fig. 4a give 1.86, 2.09, 1.95, 2.29 (stated window) and 1.75, 1.89, 1.78, 2.13 (0.107-0.2): ordering unchanged; absolute values ±0.1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Curves give 1.86-2.29 over the stated window, and the ordering survives window changes.

### C-09: Typical base-catalysed Dm

**Claim (verbatim).** "The present Dm values are close to the range of 1.8–2.0 typically reported for base-catalyzed silica aerogels[34], except for the 99.79% porosity sample." (Sec. IV.B)

**Internal evidence.** Table IV: 1.83, 2.03, 1.97.

**Literature.** The review states "1.8 for basic catalysis" and 1.6-2.4 overall [C-006].

**Alternatives.** —

**Standard practice.** —

**Strongest reading.** The values lie within the general 1.6-2.4 range and near 1.8.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table IV; C-006
- **Would settle it:** A source that gives the 1.8-2.0 range.
- **Summary:** The cited review gives 1.8 for basic catalysis, not 1.8-2.0.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-06
- Registry changes made in this phase: none
