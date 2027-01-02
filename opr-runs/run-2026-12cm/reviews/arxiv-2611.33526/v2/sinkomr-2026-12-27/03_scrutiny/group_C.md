# Group C: the pressure-dependent jamming point

Method for numbers marked "from the figure": marker centres and drawn lines were read from the vector drawing of Figs. 2, 4A, S2 and S3 in the arXiv PDF (pdfplumber) and converted with the axis tick positions. Reading error is about 1%.

### C-01: compressibility law

**Claim (verbatim).** "droplet deformability shifts the jamming transition, and the data collapse onto a simple compressibility law" (p. 3, Eq. 4)

**Internal evidence.** The shift is clear in Fig. 1C and in the squares of Fig. 2B, which follow a power law closely (from the figure: exponent 0.412 ± 0.003, prefactor 0.61). The coefficients depend on how Π/E is computed, and the figure does not match the stated constants. (1) The triangles, at Π = 25, 50 and 75 Pa, are plotted at Π/E = 0.0110, 0.0221, 0.0331, which implies E = 2.27 kPa, not 1.8 kPa. (2) The diamonds are said to be Πy = τy/µc with µc = 0.0602. Dividing the lowest-rate stress of each diamond curve in Fig. 4A by 0.0602 × 1813 Pa gives Π/E larger than plotted by a factor 1.40, the same for every point. The soybean panel Fig. S3C shows the same kind of offset (implied E = 3.20 kPa against 2.8 kPa). (3) Fit exponents differ between data sets: squares 0.41, triangles 0.43, diamonds 0.45; all points together 0.44. (4) The solid line drawn in Fig. 2B does not follow its legend: it is 0.63 (Π/E)^0.42, not 0.61 (Π/E)^0.43, and lies 6% to 14% above the legend formula over the plotted range.

**Literature.** A pressure-dependent jamming fraction for soft spheres is reported in [C-003] and [C-004].

**Alternatives.** A different E, µc or a rescaling used when plotting; none is stated. An apparent shift from membrane or gap compliance would not be separated by these data.

**Standard practice.** State E and µc used for each series, give Π in Pa, and propagate their uncertainties into A and α (P-4).

**Strongest reading.** ϕ'J rises with Π roughly as a power law with exponent 0.41 to 0.45. The prefactor is tied to an undocumented normalisation: with the stated E, the diamonds alone give A = 0.63 rather than 0.73.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 2-4, Figs. 2B, 4A, S3C
- **Would settle it:** the plotted (Π in Pa, ϕ'J) table with the E and µc used.
- **Summary:** The power-law shift holds; the plotted Π/E values do not follow from the stated E and µc.

### C-02: agreement of three protocols

**Claim (verbatim).** "The quantitative agreement on the compressibility law across these three independent protocols demonstrates the robustness of Eq. 4" (p. 4)

**Internal evidence.** From the figure, relative to the line drawn in Fig. 2B: squares within 2%, diamonds -9% to +6%, triangles +12% to +14%. Relative to the printed formula 0.61 (Π/E)^0.43: squares +4% to +11%, diamonds +3% to +13%, triangles +21% to +22%. The triangle excess over the drawn line is 0.012 to 0.02 in ϕ, against a quoted ±0.005 on ϕJ. The diamonds are not independent of the pressure-imposed data (they use µc from it) and carry the normalisation problem of C-01.

**Literature.** Not needed.

**Alternatives.** Loading-to-loading differences in ϕ (SI.6 quotes about 1%); extrapolating ramps to J → 0 against holding at small J.

**Standard practice.** Residuals with uncertainties for each protocol (P-5, P-9).

**Strongest reading.** The three protocols give the same trend and agree to about 15% in ϕ'J − ϕJ.

**Why Minor.** Over more than two decades of Π/E in Fig. 2B all points lie within about 15% of the drawn line, so the conclusion that one compressibility law describes the three protocols stands once that scatter is stated. The doubt about the law's coefficient is carried by C-01.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2B
- **Would settle it:** repeat loadings for each protocol with error bars.
- **Summary:** Same trend; the triangles sit about 13% above the drawn line.

### C-03: independent intercept

**Claim (verbatim).** "These parameters are tightly constrained because the intercept at zero pressure ϕJ = 0.73 ± 0.005 is independently fixed by the volume fraction at which a yield stress first appears" (pp. 3-4)

**Internal evidence.** The Methods state that ϕ is "calibrated from the hard-sphere jamming limit estimated from the droplet polydispersity" (p. 7). If so, the ϕ at which yield stress appears is set by that estimate, not measured independently. The parameter table gives ϕJ = 0.74 ± 0.01 from the pressure-imposed data, and SI.6 says the uncertainty in ϕJ was about 1%. No Fig. 4A curve close to onset is identified with its ϕ.

**Literature.** Not needed.

**Alternatives.** The calibration may refer only to the soybean sample; the Methods sentence does not say so.

**Standard practice.** A ϕ scale fixed by a measurement independent of the fit (P-16). Errors on absolute ϕ for soft particles can be several percent [C-003].

**Strongest reading.** Onset of yield stress is placed at 0.73 on the paper's own ϕ scale.

**Why Minor.** The fit to the Π-imposed data gives ϕJ = 0.74 ± 0.01 (table, p. 17), and Eq. 4 uses the difference ϕ'J − ϕJ on one ϕ scale, so a calibration shift of a few percent changes A by about as much and leaves the law standing. "Tightly" should be dropped: the table gives A = 0.61 ± 0.10.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 3-4, 7, parameter table p. 17
- **Would settle it:** a description of how each sample's ϕ was obtained.
- **Summary:** The intercept is not shown to be independent of the ϕ calibration, and ±0.005 is not derived.

### C-04: static osmotic relation

**Claim (verbatim).** "our data reproduce the empirical osmotic relation Π/E ≃ K(ϕ − ϕJ )2 /(1 − ϕ)1/2 with K ≃ 3.2 previously reported for statically compressed emulsions and foams" (p. 4)

**Internal evidence.** The paper defines E = 2γ/d and ϕJ = 0.73 and writes the relation as Eq. S1. Putting its own plotted points into it does not give 3.2. Triangle at Π/E = 0.0110, ϕ'J − ϕJ = 0.107: K = 0.0110 × (0.27 − 0.107)^0.5 / 0.107² = 0.39. Square at Π/E = 0.0034, 0.059: K = 0.45. With K = 3.2 the relation predicts Π/E = 0.090 at 0.107, about 8 times the plotted value, or ϕ'J − ϕJ about 0.04 at Π/E = 0.011. The curve labelled Eq. SI.1 in Fig. S2 passes near the points, but read from the vector drawing it corresponds to K = 0.32 to 0.39, not 3.2.

**Literature.** The abstract of [C-009] reports a single osmotic-pressure law; its formula, coefficient and droplet radius were not seen. The verdict does not rest on it.

**Alternatives.** A different pressure scale in the source. If it uses a surface-mean (Sauter) radius, which I recall but did not verify, the scale for a log-normal distribution of the stated width would be 2 to 2.4 times smaller than E, which leaves K below 1. The E = 2.27 kPa implied by the triangles (C-01) against 1.8 kPa accounts for a factor 1.26. Neither reaches 8, and the paper states neither.

**Standard practice.** State the radius convention on both sides and draw the cited curve with the quoted coefficient (P-18).

**Strongest reading.** The data follow the functional form, with K of about 0.4 to 0.5 on the paper's own definitions.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, Eq. S1, Figs. 2B, S2
- **Would settle it:** Π in Pa against ϕ compared with the published law using its own radius and coefficient.
- **Summary:** The paper's own points and drawn curve give K near 0.4, not 3.2.

### C-05: stiffer response at higher polydispersity

**Claim (verbatim).** "The slightly stiffer response at higher polydispersity is consistent with increased coordination in disordered packings" (p. 4)

**Internal evidence.** Two emulsions, α = 0.43 and 0.5. They also differ in oil, preparation, surfactant history and size. The soybean α comes from yield stresses with µc borrowed from the other sample and γ assumed.

**Literature.** Not checked.

**Alternatives.** Differences in α within the spread between protocols for one sample (0.41 to 0.45, C-01).

**Standard practice.** Vary polydispersity with other properties fixed (P-13).

**Strongest reading.** The two samples gave exponents differing by about 0.07.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, SI.3
- **Would settle it:** a polydispersity series of one oil and surfactant.
- **Summary:** Two dissimilar samples cannot establish a polydispersity effect.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
