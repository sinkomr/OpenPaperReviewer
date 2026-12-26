# Group A: Solutions and shear rheology

### A-01: Dilute blending rule

**Claim (verbatim).** "which implies that η is independent of LEu fraction, ru and depends only on Be = c[η]." (Sec. I, Eq. 1, p. 3)

**Internal evidence.** Eq. 1 is the first-order virial expansion. Table 2: η0 goes 1.4 to 1.1 mPa·s and ηsp 0.57 to 0.28 as ru goes 0 to 100%, although the two stocks are nominally at the same Be. Table 3 is flatter (ηsp 0.9-1.3).

**Literature.** No outside source is needed for the expansion.

**Alternatives.** The mismatch may come from the 5000 kDa 0.5c* stock being lower in concentration or degraded (see E-06): neat 5000 kDa at 0.02 wt% gives ηsp ≈ 0.5 (SF1d), while 0.0175 wt% gives 0.28 in Table 2. Nothing in the paper excludes this.

**Standard practice.** A matched blend would verify both stocks' viscosity (P-17). (P-5, P-8)

**Strongest reading.** Blend viscosity follows Be approximately, within a factor of 2 in ηsp.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2, Fig. 6c
- **Would settle it:** Remeasure both 0.5c* stocks and report their ηsp with uncertainties.
- **Summary:** Holds to first order; measured η0 falls 21% across the 0.5c* series.

### A-02: Overlap concentrations

**Claim (verbatim).** "c * = 0.18 wt.% and c * = 0.035 wt.% for PEO 600 kDa and PEO 5000 kDa, respectively." (Sec. II, p. 3; SF1d)

**Internal evidence.** SF1d defines c* at ηsp = 1. The 600 kDa data stop at 0.15 wt% (ηsp ≈ 0.85), so 0.18 is an extrapolation. Table 3 gives ηsp = 1.3 for that solution (ru = 0). The MHS cross-check recomputes: [η] = 4.02 and 21.0 dl/g, 0.77/[η] = 0.19 and 0.037 wt%.

**Literature.** Cross-check uses the MHS constants quoted in the paper; not verified against an outside source.

**Alternatives.** Interpolation error or preparation scatter.

**Standard practice.** An interpolation within measured data would be normal. (P-3, P-8)

**Strongest reading.** c* is about 0.15-0.19 wt% (600 kDa) and about 0.035 wt% (5000 kDa).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SF1, Table 3
- **Would settle it:** Measure η at and above 0.18 wt% for 600 kDa and give the fit.
- **Summary:** 600 kDa value is extrapolated past the data, and the 0.18 wt% solution has ηsp = 1.3, not 1.

### A-03: Shear-rate independence

**Claim (verbatim).** "Figure 1c shows that the steady shear viscosity of the two series of ee-cv polymer solutions was independent of shear rate over the range 10-103 s-1 ." (Sec. III, p. 5; Fig. 1c)

**Internal evidence.** In the enlarged Fig. 1c, most curves are flat. The ru = 100% c* curve falls from about 2.0 to 1.65 mPa·s between 20 and 700 s^-1 (reading ±0.05) and returns up at 1000 s^-1. SF1b shows thinning in neat 5000 kDa solutions. Methods state 0.01-10^3 s^-1, but points start near 15-20 s^-1, so the 'zero-shear' values are from that range.

**Literature.** None needed.

**Alternatives.** Instrument scatter at low torque could produce part of the 15% change.

**Standard practice.** Repeat sweeps with uncertainties (P-10). (P-9)

**Strongest reading.** Viscosity varies by no more than about 20% over 20-1000 s^-1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, SF1b
- **Would settle it:** Error bars from repeated flow sweeps for the high-ru blends.
- **Summary:** Flat within scatter for most blends; the high-LEu c* blends thin by roughly 15-20%.

### A-04: Nearly constant viscosity within a series

**Claim (verbatim).** "Despite nearly constant shear viscosity (Figure 3, insets)" (Sec. III, p. 5)

**Internal evidence.** Table 3: η0 1.7-2.1 mPa·s; Table 2: 1.1-1.4 mPa·s. These are small against the changes in λE (0.41-3.7 and 1.0-30 ms) and tf. In ηsp the 0.5c* series varies by 2, treated in A-06.

**Literature.** None needed.

**Alternatives.** A viscosity change of this size cannot produce an order-of-magnitude change in EC timescale; Oh stays near 0.01.

**Standard practice.** No uncertainties on η0, which would be good to have. (P-5, P-8)

**Strongest reading.** Within each series the shear viscosity is constant to about 30%.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Tables 2, 3
- **Summary:** η0 varies by at most 1.3 within a series while λE varies 9 to 30 times.

### A-05: Constant density and surface tension

**Claim (verbatim).** "density, and surface tension, the polymer solutions exhibit a distinct increase in filament lifespan" (Sec. III, p. 5)

**Internal evidence.** No value of Γ or ρ appears in the paper or SI. ηE = Γ/(Rε̇) scales directly with Γ, so Figs. 4a,b,d and Tables 2-3 cannot be reproduced.

**Literature.** Warwaruk et al. [C-003] treat surface tension as a required input for ηE.

**Alternatives.** Dilute PEO changes Γ modestly from water and weakly with concentration, so constancy is plausible; it is not shown.

**Standard practice.** Pendant-drop Γ per solution (P-12). (P-4, P-12)

**Strongest reading.** The pinching differences are far larger than any plausible change in Γ or ρ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, III
- **Would settle it:** Report measured Γ for the stocks and blends, and the value used for ηE.
- **Summary:** Neither density nor surface tension is measured or given, although ηE is computed from surface tension.

### A-06: Matched specific viscosities

**Claim (verbatim).** "the ee-cv polymer solutions at c * and 0.5c * exhibit nearly matched η sp = 1 (red dashed line) and η sp = 0.5 (blue dashed line), respectively." (Sec. III, Fig. 6c, p. 11)

**Internal evidence.** Table 2 ηsp: 0.57, 0.52, 0.53, 0.54, 0.52, 0.51, 0.48, 0.46, 0.31, 0.28. Table 3: 0.91-1.3.

**Literature.** None.

**Alternatives.** See A-01 and E-06 for the low values at high ru.

**Standard practice.** None beyond uncertainties. (P-8)

**Strongest reading.** Matched within about 30% for c*, and for 0.5c* up to ru = 50%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2, Fig. 1d
- **Would settle it:** Check the stock concentrations of the 0.5c* series.
- **Summary:** Table 2 ηsp runs from 0.57 to 0.28.

### A-07: Neat solutions linear in Be

**Claim (verbatim).** "The specific viscosity, η sp for the neat 600 kDa and 5000 kDa solutions increases linearly with Be, with a slope of 1." (Sec. III, p. 11; Fig. 6c)

**Internal evidence.** Fig. 6c neat points run from about (0.3, 0.43) to (1.05, 1.5): ηsp/Be ≈ 1.2-1.4; the log-log slope is about 0.9-1.2 (reading ±0.05 in ηsp).

**Literature.** None.

**Alternatives.** Quadratic (Huggins) term.

**Standard practice.** A fit with slope and uncertainty. (P-8)

**Strongest reading.** ηsp is roughly proportional to Be for Be ≲ 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c, SF1d
- **Would settle it:** State the fitted slope and prefactor.
- **Summary:** Roughly linear, but ηsp exceeds Be by 20-40%.

### A-08: No elasticity in torsional rheometry

**Claim (verbatim).** "The ee-cv polymer solutions exhibit no measurable elasticity on a torsional rheometer, yet exhibit elastocapillary pinching" (Abstract)

**Internal evidence.** Methods describe steady shear viscosity only. No first normal stress difference, oscillatory or relaxation measurement appears in text, figures or SI. EC pinching is clearly shown (Fig. 3).

**Literature.** The expectation that water-thin solutions with millisecond λE give no resolvable N1 or G' on a torsional instrument is standard, and the paper's introduction says so; it was not checked against an outside source here.

**Alternatives.** The claim is very probably true of such fluids; it has not been demonstrated for these.

**Standard practice.** Show G' and N1 against the instrument floor (P-16). (P-16)

**Strongest reading.** The solutions show no resolvable shear-thinning signature of elasticity (within A-03), and do show EC pinching.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II, Fig. 1c
- **Would settle it:** SAOS and N1 data with the instrument's torque and normal-force limits, or reword to 'no elasticity was detectable in steady viscosity'.
- **Summary:** Only steady viscosity is reported; no N1, G' or stress relaxation data are shown.

### A-09: Shear measurements probe weak deformation

**Check.** λZ recomputes to 0.040 and 1.75 ms, giving Wi ≈ 0.9 at 500 s^-1 and 1.7 at 1000 s^-1. Basis: paper: Sec. III.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** λZ recomputes to 0.040 and 1.75 ms, giving Wi ≈ 0.9 at 500 s^-1 and 1.7 at 1000 s^-1.

## Group A summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
