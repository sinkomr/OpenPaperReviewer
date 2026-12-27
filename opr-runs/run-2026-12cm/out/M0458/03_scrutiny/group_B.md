# Phase 3: Group B, Mechanical response and thermomechanics

### B-01: Monotonic modulus rise

**Check.** Read from Fig. 1c: SiO2 1.79 to 3.85 MPa, TiO2 1.79 to 3.02 MPa, each point above the one before (±0.02 MPa reading). Internal disagreements between panels (B-03) do not change the order.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both series rise at every step, by up to about 2x.

### B-02: Departure from linearity

**Check.** SiO2 at 0.8% is 2.74 MPa against about 2.04 on the line; TiO2 at 1.96% is 2.12 against about 2.41. The two fillers differ at equal φn, so φn alone does not fix E.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Silica points lie far above the line and titania points below it.

### B-03: Extracted moduli

**Claim (verbatim).** "The elastic modulus E, extracted from the linear small-strain region, is shown as a function of the nanoparticle volume fraction φn in Fig. 1c." (Results, p. 2; Fig. 1b,c)

**Internal evidence.** At 300 K, Fig. 2b gives 2.05, 2.17 and 2.58 MPa for TiO2 1.28, 1.96 and 2.66%; Fig. 1c gives 1.95, 2.12 and 2.44 (±0.01-0.02 reading). The Fig. 1b fit for TiO2 15 wt% rises to about 0.36 MPa at 10% strain, E about 3.55 MPa, against 3.02 ± 0.18 in Fig. 1c. Fig. 5c uses the Fig. 2b values (for 1.28%: EU = 2.05 - 300 x 0.0068 = 0.01 MPa; with 1.95 it would be -0.09).

**Literature.** Not needed.

**Alternatives.** Different specimens or temperatures in different panels; the paper does not say so.

**Standard practice.** One value per quantity, or a stated reason for differences (P-8, P-9).

**Strongest reading.** Silica values agree between panels; titania values agree only to about 0.15-0.5 MPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b, Fig. 1c, Fig. 2b
- **Would settle it:** Tabulate E per specimen and state which set each figure uses.
- **Summary:** Titania moduli at room temperature differ between Figs. 1b, 1c and 2b.

### B-04: Linear E(T)

**Claim (verbatim).** "the elastic modulus increases linearly with temperature for all fractions (Fig. 2a & b)" (Results, p. 2; Fig. 2a,b)

**Internal evidence.** All series rise. In Fig. 2b the 1.28% series sits about 0.1 MPa above its line at 300 and 393 K and 0.09 below at 353 K, with bars of 0.03-0.06 MPa; 1.96% and 2.66% sit about 0.1 and 0.08 MPa above at 393 K. Silica series look linear.

**Literature.** Not needed.

**Alternatives.** Cure advancing at the highest temperature, or specimen-to-specimen variation larger than the bars.

**Standard practice.** Report residuals or fit-range dependence (P-6).

**Strongest reading.** E increases with T in every series and is close to linear for most.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results, p. 2; Fig. 2a,b
- **Would settle it:** Report residuals and slopes for different fit ranges, with heating and cooling data.
- **Summary:** E rises for all samples, but several titania series curve upward beyond their error bars.

### B-05: dE/dT saturation

**Claim (verbatim).** "For both types of composite systems, dE/dT increases sharply at low φn followed by a saturation at higher nanoparticle fractions." (Results, p. 2; Fig. 2c)

**Internal evidence.** Fig. 2c: 4.47 ± 0.36 kPa/K pure, 6.5 ± 0.27 at SiO2 0.2%, then 7.0-7.8 (±0.35 to ±1.0) above about 2%. If slope had grown in proportion to E, SiO2 6.54% would give 4.47 x 3.85/1.79 = 9.6, about 2.9 standard errors above the measured 7.6 ± 0.7.

**Literature.** Not needed for the observation.

**Alternatives.** What the slope means is judged in B-06; it does not change the measured slopes.

**Standard practice.** Slopes carry fit errors (P-2); reversibility is not shown (P-10).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Results, p. 2; Fig. 2c
- **Summary:** The rise from 4.5 to about 7.5 kPa/K and the flat region above 1-2% are resolved within the bars.

### B-06: Slope read as entropic

**Claim (verbatim).** "Because dE/dT directly reflects the entropic restoring force of the network, this saturation at higher φn provides direct evidence that the entropic contribution saturates even though the total modulus continues to increase" (Results, p. 2)

**Internal evidence.** Eq. 4 follows from equilibrium thermodynamics at constant V and L. The networks were cured at 75 °C for 2 h and measured up to 120 °C (p. 2). The order of temperatures and the reuse of specimens are not stated; no cooling run, repeat at 27 °C or post-cure is reported. Pure PDMS gives ES/E = 300 x 4.47/1790 = 0.75.

**Literature.** Sylgard 184 modulus rises strongly with cure temperature (1.32, 3.09, 4.42 MPa for cures at 25, 100, 150 °C) [C-001]; a fit over published data gives 2.71 kPa/°C in shear modulus, about 8 kPa/°C in E [C-002]. Neither measures post-cure of an already cured sheet.

**Alternatives.** (1) Further curing during the hotter holds raises E with T and inflates dE/dT: not excluded (size unknown; a slope of this order would be comparable to the whole 4.5-7.8 kPa/K). (2) Temperature-dependent particle or filler contacts change the slope: not excluded. (3) Measurement at constant pressure rather than volume: a few-percent effect for small strain, not the main concern.

**Standard practice.** Thermoelastic separation needs reversibility over a heat-cool cycle on equilibrated networks (P-10, P-4).

**Strongest reading.** The measured slope of E(T) stops growing above about 2%; if reversible, the entropic part saturates.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, Eqs. 3-4; C-001; C-002
- **Would settle it:** Cycle each specimen 27-120-27 °C twice, or post-cure at 120-150 °C before the sweep, and compare slopes.
- **Summary:** The slope is entropic only if E(T) is reversible equilibrium elasticity, which is not shown.

### B-07: Decoupling the two parts

**Claim (verbatim).** "Here, we decouple the entropic and enthalpic contributions to the elasticity of crosslinked poly(dimethylsiloxane) nanocomposites using temperature-dependent thermomechanical measurements." (Abstract)

**Internal evidence.** ES = T dE/dT and EU = E - ES (Fig. 5b,c). This is the slope and the 0 K intercept of a line fitted over 300-393 K, so EU is a long extrapolation (bars ±0.15 to ±0.35 MPa). The "pure PDMS" matrix is Sylgard 184.

**Literature.** Sylgard 184 base contains 30-60% silica-type filler [C-002], so the reference network is itself filled.

**Alternatives.** Cure advance during the hot holds (B-06) would move modulus from EU into ES.

**Standard practice.** Reversibility, constant-volume correction and uncertainty propagation (P-2, P-10, P-11).

**Strongest reading.** An apparent decomposition of E(T) into a T-proportional and a constant part.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sample preparation, Fig. 5; C-002
- **Would settle it:** Reversible E(T) on equilibrated specimens.
- **Summary:** A slope-intercept split of E(T) is shown; its thermodynamic meaning rests on untested reversibility.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05, B-06, B-07
- Registry changes made in this phase: none
