# Phase 3: Group D, Hall effect and two-band analysis

### D-01: Electron-type at high temperature

**Claim (verbatim).** "Hall resistivity measurements show predominantly electron-type conduction at high temperatures" (Abstract; Sec. III.D)

**Internal evidence.** Fig. 5(a): at 100, 200 and 300 K ρxy is nearly linear with negative slope. Read as a single band, the slopes of the plotted fit curves give apparent densities of 2.7, 3.2 and 1.6e22 cm^-3. The Hall field direction and any antisymmetrisation are not stated.

**Literature.** Not needed.

**Alternatives.** A wiring sign error would reverse the reading; no reference sample is described.

**Standard practice.** State field direction, geometry and antisymmetrisation (P-6).

**Strongest reading.** Net negative Hall response at high temperature.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a)
- **Summary:** ρxy has a negative slope at 100 to 300 K.

### D-02: Growing hole contribution

**Claim (verbatim).** "with an increasing hole contribution upon cooling." (Abstract; Sec. III.D)

**Internal evidence.** Below 50 K ρxy bends upward at high field and at the lowest temperatures approaches zero or changes sign at 9 T, while the zero-field slope stays negative. The curvature is visible above the noise in the fits over many points.

**Literature.** Not needed.

**Alternatives.** A single anisotropic band can also give nonlinear Hall response, but the sign change of slope favours two carrier types.

**Standard practice.** Antisymmetrisation should be shown (P-6).

**Strongest reading.** A hole-like contribution becomes visible on cooling. This rests on the curve shape, not on the Fig. 5(c) parameters.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b)
- **Summary:** Curvature with positive high-field upturn grows on cooling.

### D-03: Onset of nonlinearity

**Check.** Fig. 5(a) shows linear ρxy at 100 K and above and clear curvature at 50 K and below.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a)
- **Summary:** Curvature is obvious at and below 50 K and absent at 100 K.

### D-04: Two-band description

**Claim (verbatim).** "is well described within a semiclassical two-band framework." (Abstract; Sec. III.D; Fig. 5)

**Internal evidence.** The odd, cubic-corrected curves of Fig. 5(a,b) follow the data. Putting the Fig. 5(c) values into Eq. (4) reproduces the plotted 3 K curve (at 3, 5 and 8.9 T: −0.048, −0.058, +0.020 µΩ cm against −0.051, −0.064, +0.011). It does not at other temperatures: at 10 K Eq. (4) gives −0.38 µΩ cm at 8.9 T against +0.02 plotted, and at 300 K −6.1 µΩ cm at 5 T against −0.20. The same values predict zero-field ρ = 1/[e(neµe + nhµh)] of 36, 60, 69 and 53 µΩ cm at 30, 50, 100 and 300 K against 22–25, 25–28, 35–39 and 71–77 measured. They also predict MR with H^2 dependence, 4.9% at 3 K and 9 T, against H^1.19 and 7.6%. Eq. (4) itself is the standard two-carrier expression.

**Literature.** The LaSbSe study cited as ref. 29 fits ρxx and ρxy together [C-009]; that constraint is not reported here.

**Alternatives.** A transcription or unit error in Fig. 5(c), or fit curves made with other parameters, would explain the mismatch; either way the printed analysis is not what produced the curves. The resistivity comparison assumes that the Hall and ρ(T) currents are comparable (the Hall current is given only as "in the ab plane"); the curve mismatch does not depend on this. The MR comparison uses isotropic bands and is indicative only.

**Standard practice.** Parameters, constraints and uncertainties are reported, and the model is checked against ρxx (P-15, P-16).

**Strongest reading.** A two-carrier functional form can describe the shape of ρxy(H).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(a–c); Fig. 2(a,c); C-009
- **Would settle it:** Refit ρxx(H) and ρxy(H) together, publish the parameters used for each curve, and check them against ρ(T,0).
- **Summary:** The curve shape fits, but the reported parameters do not reproduce the fit curves above 3 K, ρ(T) or the MR.

### D-05: Densities and mobilities at 3 K

**Claim (verbatim).** "The Hall resistivity is well described by a two-band model, yielding carrier densities ne = 2.5 × 1020 and nh = 1.35×1021 cm−3 , and mobilities µe = 3.8 × 102 and µh =1.5×102 cm2 V−1 s−1" (Conclusions; Sec. III.D)

**Internal evidence.** Eq. (4) has the form B(α + βB^2)/(γ + δB^2), so ρxy(B) fixes at most three combinations of the four unknowns. Here (µB)^2 < 0.12, and in practice only the slope and the B^3 term are fixed. Even adding ρ0 leaves one free. Solving for the 3 K slope, cubic coefficient and ρ0 of the Fig. 5(c) set gives, for example, (ne, nh, µe, µh) = (2.21e20, 2.40e20, 700, 663) and (7.95e19, 4.44e21, 500, 61.9), with curves within 0.006 µΩ cm of the original up to 9 T. A hole density of 1.0e22 cm^-3 (with ne = 2.4e19, µe = 699, µh = 29.5) still matches within 0.01. The quoted parameters are one member of this family. They give ρ0 = 19.9 µΩ cm (measured 20.8 or 23.2) and reproduce the curve only at the unrounded values: with the rounded 3.8e2 and 1.5e2 the 9 T value is −0.17 µΩ cm against +0.02, because the slope is a small difference of two large terms. No uncertainties are given.

**Literature.** No source needed: the count follows from Eq. (4).

**Alternatives.** Not applicable.

**Standard practice.** Constrained fits with uncertainties and correlations (P-15).

**Strongest reading.** One parameter set consistent with the 3 K Hall curve and roughly with ρ0.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (4); Fig. 5(b,c)
- **Would settle it:** Simultaneous ρxx and ρxy fit with quoted covariances, or quantum oscillations.
- **Summary:** ρxy cannot fix four parameters; other sets with very different densities give the same curve and ρ0.

### D-06: Uncompensated system

**Claim (verbatim).** "At 3 K, the hole density exceeds the electron density, indicating an uncompensated charge-carrier system." (Sec. III.D)

**Internal evidence.** Within the two-band model of Eq. (4), R_H(B) = ρxy/B runs from its low-field value R0 to 1/[e(nh − ne)], and R∞ − R0 = ne nh (µe + µh)² / [e(nh − ne)(ne µe + nh µh)²]. The curvature therefore has the sign of nh − ne: equal densities give a straight line, and an upward bend requires nh > ne. The 3 K curve of Fig. 5(b) bends upward, so every two-carrier set that reproduces it has more holes than electrons. The ratio is not fixed: sets in the D-05 family run from nh/ne of about 1.1 to above 50.

**Literature.** Not needed; the result follows from Eq. (4).

**Alternatives.** More than two carrier groups, or a single anisotropic band, would make the inference inapplicable; the paper's model assumes two. The 3 K data are noisy and the antisymmetrisation is not described.

**Standard practice.** Quote the ratio with an uncertainty (P-15).

**Strongest reading.** Holes outnumber electrons within the two-band model, by an amount that is not determined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (4); Fig. 5(b)
- **Summary:** The upward bend of ρxy requires nh > ne in a two-band model; the size of the excess is not determined.

### D-07: Temperature dependence of densities

**Claim (verbatim).** "With increasing temperature, the electron density shows a gradual increase, whereas the hole density decreases." (Sec. III.D; Fig. 5(c))

**Internal evidence.** The Fig. 5(c) values at 10 to 300 K, inserted in Eq. (4), give Hall resistivities up to tens of times larger than the plotted fit curves, and at 30–100 K a zero-field resistivity 1.5 to 2.4 times the measured one (D-04).

**Literature.** Not needed.

**Alternatives.** Parameters taken from a different fit run or mistyped; the paper does not allow this to be checked. The mismatch shows that the plotted parameters are not a fit to the plotted curves, not that the opposite trend holds.

**Standard practice.** Plotted parameters regenerate the plotted fits (P-16).

**Strongest reading.** No temperature dependence of the densities is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(a–c); Fig. 2(a)
- **Would settle it:** Refit and replot Fig. 5(c) from parameters that regenerate Fig. 5(a,b).
- **Summary:** The densities behind the trend do not regenerate the paper's Hall curves or resistivity.

### D-08: Monotonic mobilities

**Claim (verbatim).** "the mobilities of both carriers decrease monotonically which can be attributed to enhanced phonon scattering at elevated temperatures." (Sec. III.D; Fig. 5(c))

**Internal evidence.** Plotted µe at 3, 5, 7, 10, 15, 30, 50, 100, 200, 300 K: 383, 362, 370, 385, 384, 344, 323, 270, 284, 233 cm2/V s. µh falls monotonically from 159 to 10.

**Literature.** Not needed.

**Alternatives.** Fit scatter, in which case the values need error bars.

**Standard practice.** Text matches figure (P-7).

**Strongest reading.** µh falls monotonically; µe falls overall with scatter, subject to D-07.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(c)
- **Would settle it:** Quote uncertainties and correct the description.
- **Summary:** The plotted electron mobility rises and falls more than once.

### D-09: Low densities and nodal lines

**Claim (verbatim).** "These values are lower than those of conventional metals and are often associated with nodal-line band crossings near the Fermi level." (Sec. III.D)

**Internal evidence.** Rests on the undetermined densities (D-05). The high-temperature Hall slopes, read as one band, correspond to 2–3e22 cm^-3 (D-01); low densities would require near cancellation.

**Literature.** Ref. 29 notes that its densities are comparable to those of nodal-line ZrSiM compounds [C-009]; it does not argue that low density implies nodal lines.

**Alternatives.** Semimetallic overlap without any symmetry-protected crossing gives low densities.

**Standard practice.** Topological band features need spectroscopic, quantum-oscillation or calculated evidence (P-21).

**Strongest reading.** If the densities were confirmed, they would be below those of simple metals.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.D; C-009
- **Would settle it:** Band-structure calculation or ARPES.
- **Summary:** Low density does not indicate nodal lines, and the densities are not determined.

### D-10: Comparison densities

**Claim (verbatim).** "Similar carrier concentrations have been reported in Dirac nodalline semimetals such as LaSbSe (1019 –1020 cm−3 ) [29] and LaMn0.86 Sb2 (1021 –1022 cm−3 ) [30], where clear nodal-line features are observed near the Fermi level." (Sec. III.D)

**Internal evidence.** Not applicable.

**Literature.** Ref. 29 gives ne = 5.7e20 and nh = 7.5e19 cm^-3 at 2 K [C-009], matching the quoted range; it is a transport and heat-capacity study and does not itself observe nodal-line features. The abstract of ref. 30 reports a calculated Dirac dispersion below the Fermi level and gives no carrier density or nodal line [C-010]; its full text was not reached.

**Alternatives.** Not applicable.

**Standard practice.** Cited values and features should match (P-14).

**Strongest reading.** Comparable densities are reported for LaSbSe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; C-010
- **Would settle it:** Quote the densities and band evidence of ref. 30 exactly.
- **Summary:** LaSbSe densities match; the ref. 30 abstract reports Dirac dispersion, not observed nodal lines.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05
- Registry changes made in this phase: none
