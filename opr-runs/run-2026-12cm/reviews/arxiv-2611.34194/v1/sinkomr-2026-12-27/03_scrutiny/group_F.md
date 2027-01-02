# Group F: Fractal scaling and comparison of techniques

### F-01: Wu-Morbidelli floc dimensions

**Claim (verbatim).** "The mature enzyme gels and acid gels show 𝑑𝑑𝑓𝑓 −𝑓𝑓𝑓𝑓𝑓𝑓𝑓𝑓𝑓𝑓 ~ 2.51" (Sec. 3.2.3.3, Table 4)

**Check.** From d_f = D - 2/(n_G + n_γ), n_γ negative, with the plotted exponents I get enzyme 2.52, 2.52, 2.50 (as Table 4) and acid 2.45, 2.42, 2.48, against 2.43, 2.40, 2.47 in Table 4 (within the errors). The inputs are moduli at 3 h of clock time. From the Fig. 6B inset, (t - ts)/τ at 3 h runs from about 5 (7.5 %) to about 180 (30 %), so the gels are at very different states, and G' is still rising (Fig. 5B); acid pH may also differ (E-06). That three moduli give the same exponents (Table 4) does not remove this, since all were taken at the same clock time, and a tan δ plateau (Sec. 3.2.2.2) is not a modulus plateau. Wu and Morbidelli's model is as described [C-003].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; paper: Table 4; paper: Fig. 5B; C-003
- **Would settle it:** Moduli at matched reduced time or at a demonstrated plateau, with pH matched; then refit.
- **Summary:** The algebra reproduces for enzyme gels, but the moduli are not from gels in a common or settled state.

### F-02: Enzyme gels closer to weak-link

**Claim (verbatim).** "We also note that the mature enzyme gels are weaker (𝑎𝑎 ~0.6) than that of the mature acid gels (𝑎𝑎 ~0.5)" (Sec. 3.2.3.3, Table 4)

**Check.** 0.59 ± 0.04 against 0.48 ± 0.09 (x = 1) and 0.63 ± 0.03 against 0.53 ± 0.08 (x = 1.3). Both lie in Wu and Morbidelli's transition regime [C-003]. 'Weaker' here means nearer the weak-link limit, although the paper links it to lower moduli.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 4; C-003
- **Would settle it:** Smaller uncertainties on the exponents.
- **Summary:** The two values differ by about 1.2 combined standard errors.

### F-03: Similar fractal dimensions from both techniques

**Claim (verbatim).** "There are similar values of fractal dimensions from both techniques" (Abstract; Table 5)

**Check.** Table 5 averages reproduce (2.511, 2.431) and lie close to the USANS values. The claim is only that the values are similar, and Sec. 4.1 says they do not differ beyond the error bars. The quoted errors are too small on the USANS side (C-02) and the rheology inputs are from unmatched states (F-01), but with wider uncertainties both routes still give about 2.2-2.5. That supports 'similar' and no more: agreement at the hundredth level, or as an independent confirmation of one structure, is not shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 5; paper: Fig. 4
- **Summary:** Both analyses give dimensions of roughly 2.2-2.5; closer agreement than that is not shown.

### F-04: Rheology flocs larger than USANS correlation length

**Claim (verbatim).** "that suggests that connective units for the elastic properties of the network are not the same as the density fluctuations which are related to USANS curves." (Sec. 5.2, Fig. 11; abstract 'different sizes')

**Check.** Eq. 10 with a_eff = R = 495 Å, φ = 0.109 and Table 5 gives ξ_floc ≈ 4.6 µm (enzyme) and 2.4 µm (acid); with φ = 0.101, as printed on p. 41, 5.4 and 2.8 µm. Propagating the error on d_f gives factors of about 1.5 (enzyme) and 2 (acid). Teixeira's ξ is the cutoff of an exponential correlation, not a diameter: for g(r) ∝ r^(D-3) exp(-r/ξ) the radius of gyration is ξ sqrt(D(D+1)/2) ≈ 2.1 ξ, i.e. 1.7-2.0 µm, a diameter of 4-5 µm in the range of ξ_floc. Eq. 10 is also a proportionality with an unfixed prefactor. Sec. 6 itself says ξ_floc 'spans from close to ξ_USANS to higher values' depending on the unit chosen, but Sec. 5.2 and the abstract state different sizes without that condition. What stands: with a_eff = R the Shih estimate is about 2.5-6 times Teixeira's ξ, which would suggest a second level only under that choice.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 10; paper: Fig. 11; paper: Sec. 5.2
- **Would settle it:** A single size definition for both, or direct imaging or lower-q scattering showing a second length.
- **Summary:** The two lengths are defined differently and the Shih estimate has an uncertain prefactor; the gap is within what those allow.

### F-05: Rheology relates floc elasticity to bulk moduli

**Claim (verbatim).** "rheology relates – through Shih-Wu-Morbidelli models – the local elasticity both within and between the fractal flocs formed by these particles over different size ranges to the bulk moduli of the gels" (Abstract)

**Check.** The scaling theories are for gels well above the gel point with a common floc structure [C-002, C-003]. The paper fits exponents and reads off d_f and a; the intra- and inter-floc contributions are model parameters, not observations, and the inputs have the problems listed under F-01. What stands: the measured exponents are compatible with a Wu-Morbidelli transition-regime description.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 4; C-002; C-003
- **Would settle it:** Test the model on gels at matched state; an independent floc size.
- **Summary:** The models can be applied to the data, but their assumptions are not tested and no floc elasticity is measured.

### F-06: Mellema category IV structure

**Claim (verbatim).** "our mature gels can be defined as category IV-type particulate gels, similar to the casein gels of Mellema et al,31 where fractal clusters are composed of straight, flexible strands" (Sec. 3.2.3.3)

**Check.** Mellema et al. report straight strands with many deformable links for rennet casein gels at pH 6.0-6.6 and 25 °C [C-004]; whether these gels fall in the same class cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.2.3.3; C-004
- **Would settle it:** Supply SI Section 5.
- **Summary:** The analysis is only in the missing supplementary material.

### F-07: Range a decade beyond the earlier SAXS work

**Claim (verbatim).** "The length-scales explored by USANS are one decade larger than what formerly obtained through SAXS." (Sec. 6)

**Check.** USANS reaches 4e-4 nm^-1; the plotted USAXS curves of reference 58 start near 3e-3 nm^-1 (read from its Fig. 3a in the preprint) [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: Sec. 2.2
- **Summary:** The cited USAXS data begin near 3e-3 nm^-1, several times to about a decade above the USANS minimum.

### F-08: One correlation length because micelles are large

**Claim (verbatim).** "This is due to the larger elementary particles in skim milk - CM, than in carbon black suspensions described above." (Sec. 5.2)

**Check.** The carbon black gels were formed by flow cessation [C-008], a different history from quiescent milk gelation; particle size is one of several differences.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 5.2; C-008
- **Would settle it:** A size-controlled comparison or a calculation of the expected lower-q features.
- **Summary:** No test of this explanation is offered; the systems and gelation histories also differ.

### F-09: Two-level fractal hierarchy

**Claim (verbatim).** "a fractal arrangement of larger objects with an upper size limit of size ξ 𝐹𝐹𝐹𝐹𝐹𝐹𝐹𝐹𝐹𝐹 , not observed directly but inferred from rheology in the mature state" (Sec. 5.2 bullets; Sec. 6)

**Check.** Not marked headline: it is hedged and is not stated in the abstract, which F-04 covers. The paper words it as 'may' and says it was not observed. It rests on F-04. Because the paper says 'may' (Sec. 5.2) and 'would suggest' (Sec. 6) and states it was not observed, the finding calls for keeping it a hypothesis; uses of it as fact are judged under G-03. The USANS curves roll off below ξ rather than continuing as a second power law, down to 4e-5 Å^-1. A narrower statement stands: rheology does not exclude structure above the USANS cutoff.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-04
- **Basis:** paper: Sec. 5.2; paper: Fig. 11
- **Would settle it:** Lower-q scattering or large-field imaging of the gels.
- **Summary:** A second level is only a hypothesis: it rests on a size mismatch that definitions and prefactors can explain.

## Group F summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-04
- Registry changes made in this phase: none
