# Scrutiny, group B: Carrier tuning and mobility

### B-01: Gate-free tuning through neutrality

**Claim (verbatim).** "enabling continuous tuning of the sheet carrier density over more than an order of magnitude through the charge-neutrality point without an external gate electrode." (Abstract)

**Internal evidence.** Fig. 1(f) shows n2D falling from about 1.3×10^13 to about 3×10^11 cm^-2 over many films, Fig. 2(e) reaching about 1×10^11, and Fig. 2(d) a reversed Hall sign at 15 min.

**Literature.** Not needed.

**Alternatives.** Run-to-run variation is excluded by the monotonic trend over many films.

**Standard practice.** The tuning is across separately grown films, not within one device; films at one cap time scatter by up to about a factor of two (Fig. 1(f)). This is a caveat on "continuous", not on the range.

**Strongest reading.** The claim as written, with tuning understood as a growth series.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** n2D spans about two decades across films and the Hall sign reverses.

### B-02: One series tuned by cap time only

**Check.** Methods give one growth recipe with only the cap duration varied; Fig. 1(f) shows the resulting trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Growth description and trend agree.

### B-03: Hall response becomes linear

**Claim (verbatim).** "as the cap time increases from 0 to 11 min (Figs. 2(a),(b)), Ryx (B) evolves from a nonlinear, multi-carrier response into a strictly linear field dependence" (p.5)

**Internal evidence.** In Fig. 2(b) the 0-min trace is close to straight and the 8- and 11-min traces bend into plateaus; the 11-min trace is the least linear over 0–14 T.

**Literature.** None.

**Alternatives.** The sentence probably means the low-field slope; S3 was not available.

**Standard practice.** State the field range of linearity (P-14).

**Strongest reading.** Below the quantum regime the Hall response of the capped films may be linear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** Low-field Ryx fits with the field range, for each cap time.
- **Summary:** Fig. 2(b) traces at 8 and 11 min are strongly nonlinear; at most the low-field part is linear.

### B-04: Mobility maximum and power-law branches

**Claim (verbatim).** "For the high-mobility n-type samples, two power-law branches are separated by a mobility maximum at n2D ≈ 1 × 1012 cm−2 ." (p.7; Fig. 2(e))

**Internal evidence.** The high-density branch follows the n^-0.5 guide well. Below the maximum, µ is nearly flat (about 4–5×10^3 cm²/Vs) from 3 to 8×10^11 cm^-2, and the few films below 3×10^11 scatter from about 140 to 2000 cm²/Vs at similar density.

**Literature.** None.

**Alternatives.** A broad maximum with a sharp fall near neutrality, not a power law.

**Standard practice.** Fitted exponents with uncertainties (P-3); the lines are guides.

**Strongest reading.** Mobility peaks near 10^12 cm^-2 and falls on both sides.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e)
- **Would settle it:** Fitted exponent with uncertainty on each branch.
- **Summary:** A maximum and a high-density decline are seen; the low-density power law is not defined by the data.

### B-05: n^-0.5 as short-range Dirac exponent

**Claim (verbatim).** "µ follows µ ∝ n−0.5 2D , the exponent expected for Dirac carriers when momentum relaxation is dominated by short-range disorder under strongly screened long-range Coulomb potentials [48, 49]." (p.7)

**Internal evidence.** The data follow about n^-0.5.

**Literature.** The cited review [C-001] states that for short-range disorder the Dirac conductivity is independent of density, which gives µ = σ/(ne) ∝ n^-1, and that screened charged impurities give σ ∝ n, which gives constant µ. Neither mechanism alone gives n^-0.5. The other reference cited, [48] [C-006], treats charged-impurity and short-range scattering in graphene and states no n^-0.5 law in the passages read.

**Alternatives.** A Matthiessen sum of the two, 1/µ = a + b n, has a local slope between 0 and −1 and could pass through −0.5 over a limited range; change of band mass or a second (bulk) channel at high density could also bend µ(n). The paper tests none.

**Standard practice.** Fit the two-mechanism model (P-20).

**Strongest reading.** At high density the mobility falls roughly as n^-0.5, which a mixture of scatterers might produce.

**Defence pass (Phase 7).** The measured µ(n) in Fig. 2(e) stands whatever the mechanism, and neither the abstract (p.1) nor the Conclusion (p.12) states an exponent or scatterer. Correcting the attribution leaves those conclusions as written, so severity is Minor.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-006; paper: p.7
- **Would settle it:** A fit of σ(n) with charged and short-range terms, bulk channel separated.
- **Summary:** [49] gives constant conductivity, so µ ∝ 1/n, for short-range scattering of Dirac carriers.

### B-06: µ ∝ n as puddle signature

**Claim (verbatim).** "the trend reverses to µ ∝ n2D , the characteristic signature of the charge-puddle regime near the Dirac point" (p.7)

**Internal evidence.** See B-04: the low-density points do not define a power law.

**Literature.** [C-001] describes puddle-dominated transport near the Dirac point and a conductivity that tends to a minimum value or, with a gap, an insulating response. A roughly constant minimum conductivity gives µ rising, not falling, as n falls; µ ∝ n would need σ ∝ n². The review was searched for the relevant passages, not read whole.

**Alternatives.** Gapping or localization at low density (the text itself mentions carrier localization), inhomogeneity between films, or a Hall density that no longer equals the carrier density near neutrality.

**Standard practice.** Temperature dependence of σ near neutrality, and n*, the residual density (P-20).

**Strongest reading.** Mobility drops sharply in the lowest-density films.

**Defence pass (Phase 7).** The measured µ(n) in Fig. 2(e) stands whatever the mechanism, and neither the abstract (p.1) nor the Conclusion (p.12) states an exponent or scatterer. Correcting the attribution leaves those conclusions as written, so severity is Minor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 2(e)
- **Would settle it:** σ against n on densely sampled films near neutrality, with temperature dependence.
- **Summary:** µ ∝ n means σ ∝ n², which is not shown to follow from puddle transport; the data do not fix the exponent.

### B-07: Self-regulating mechanism

**Claim (verbatim).** "this self-regulating mechanism underlies the wide tunability and high mobility achieved in our films." (p.7)

**Internal evidence.** τq rises from about 42 fs to 100 fs as n2D falls from 10^13 to 10^12 cm^-2 (Fig. 4(c)), then stays flat, and µ falls below 10^12 (Fig. 2(e)). The impurity density is not measured.

**Literature.** Not a literature claim.

**Alternatives.** Reduced bulk conduction (a second, low-mobility channel leaving), the lighter cyclotron mass at low density, or changing microstructure could each raise µ. Also, if charged impurities dominated with density equal to n, screened-Coulomb theory [C-001] would give µ ∝ 1/n, not the n^-0.5 reported.

**Standard practice.** An extracted impurity density against cap time.

**Strongest reading.** Carrier density falls and τq rises together over part of the range.

**Defence pass (Phase 7).** The main text states the mechanism and refers to Supplementary Note S2 (p.7; p.11) for it. S2 was not available, so the claim cannot be judged rather than being shown unsupported. Tunability and mobility are measured directly (Figs. 1(f), 2(e)) and stand without the mechanism; the unmeasured defect chemistry is carried by A-04. Severity is Minor.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(e), 4(c)
- **Would settle it:** Supplementary Note S2 and an independent estimate of the scatterer density against cap time.
- **Summary:** The case for the mechanism is in Supplementary Note S2, not supplied; the main text measures neither donor nor impurity density.

### B-08: p-type films lack oscillations

**Check.** Fig. 2(e) p-type points are at about 60–600 cm²/Vs against several thousand for n-type; the 15-min traces show no oscillations. Only three representative p-type films are plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted p-type points lie about tenfold lower; the 15-min traces are featureless.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
