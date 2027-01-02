# Review of "Modified-Exponential “Optimal Waveforms” (MEOWs): Mimicking true steady planar extensional flows in shear across materials by solving the inverse problem"

| | |
|---|---|
| Paper | arXiv:2612.36138v1 |
| Notices on the paper | none found on the arXiv listing (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper designs a shear waveform (MEOW) from an upper-convected Maxwell (UCM) model so that the principal stresses in shear follow those of steady planar extension, and tests it on one polymer solution. The inversion is correct and the waveform is much gentler than exponential shear, so it runs to larger nominal strain at moderate Weissenberg number (Wi). The experimental conclusions drawn from it go further than the data. The reported finite-extensibility plateaus sit at the levels set by the 20 N normal-force limit. The effective rate computed from the measured stresses with the paper's own definition is about 1.6-3.8 times the target. The second-cycle relaxation time after "scission" rests on extrapolated data. The most important single point is the first.

**In plain language.** The authors found a smarter way to program a standard rheometer so that it imitates stretching a liquid. The method works on paper for an idealized fluid. In the experiments, the flat levels read as the polymer being fully stretched are where the force sensor runs out of range. The test fluid also did not follow the stretching rate the program intended.

## 2. What the paper establishes

- For a single-mode UCM fluid the waveform keeps the principal-axis rate constant, exactly as derived (A-04), while exponential shear does not (A-05) and the two merge at high Wi (A-06).
- MEOWs are less aggressive than exponential shear (A-03) and reach the motor limit at much larger strain (C-01). The piecewise strain formulas stay within 10 % on UCM (B-04).
- In simulation, FENE-CR responses coincide with planar extension at Wi ≤ 1/2 (B-01).
- At low Wi the normal stress is below the floor, as stated (D-07). Birefringence patterns at equal strain look alike in the two cycles (E-06). The rate was updated between cycles (E-03).
- Methods done well: triplicate reloads with spread shown, out-of-range segments faded and limits drawn, imaging during the run, and disclosure of the G' extrapolation in the caption.

## 3. Main problems

### 3.1 Critical

#### I-1: The plateaus are at the force limit (D-01)

The 20 N limit corresponds to N1 = 81.49 kPa. Dividing by α = Wi/0.71 s gives 1.16×10⁴, 5.79×10⁴ and 8.68×10⁴ Pa s for Wi = 5, 1 and 2/3. Fig. 4(d) shows flat segments at about 1.2×10⁴ and 6×10⁴ Pa s and a peak at about 8.7×10⁴ Pa s, all drawn faded as out of range (reading uncertainty ±0.1 decade; the faded drawing and the limit line in Fig. 4(c) do not depend on it). MEOW 2 in Fig. 5(b), at a different α, flattens at the same force level. At Wi = 5 the run has nothing after the clip. At Wi = 1 and 2/3 the curve then falls by a factor of 2-3 while the shear stress drops and turns noisy. This would be expected from a damaged or partly lost sample; a real saturation after the overload is not excluded but is not shown. Large strain hardening is shown; saturation is not. The claim is therefore judged Unsupported, not disproved.

![Fig. 4(d): MEOW extensional viscosity against strain](figures/fig4d.png)

*What to look at: the flat or rounded faded segments at the top of the three strong-flow curves, and the fall after them. From Fig. 4(d) of Peng et al., arXiv:2612.36138v1; CC BY-NC-ND 4.0; cropped only.*

### 3.2 Major

#### I-2: The intended extension rate is not shown on the real fluid (A-01, A-02, A-07)

The rate along the principal stress axis is γ̇σxy/∆σ, the definition the paper uses in Fig. 1(b) [C-002]. Applied to stresses read from Fig. 4(c), it gives 3.7, 3.8, 2.8, 1.9 and 1.7 times α at ε = 6, 8, 10, 12 and 16 (Wi = 2/3), and 2.8, 2.9, 2.2, 1.9 and 1.7 at ε = 5-9 (Wi = 1); a second, independent reading gave 1.6-3.6 and 1.6-2.9. So ∆σ/α is not the planar stress growth coefficient at rate α for this fluid. The paper's FENE-CR simulation shows the same failure in principle: about 11 times the planar value at Wi = 1, ε = 10. The relation holds for fluids that obey the design closure, not for "all viscoelastic materials".

#### I-3: MEOW data do not agree with UCM (D-05)

At Wi = 2/3 the measured viscosity is 3.5-5 times below the UCM curve for ε = 6-10 and above it at ε ≈ 18 (digitized from Fig. 4(d)). The shortfall is mainly in N1. This gap is the reason for I-2.

#### I-4: The strain-range numbers include post-overload data (D-03, D-04)

At Wi = 2/3 the force limit is reached near ε ≈ 18, not 25; exponential shear reaches it near 6. The "over two times" gain holds at Wi = 2/3 (about 3x), but is about 1.7x at Wi = 1 and 1.1x at Wi = 5.

#### I-5: The priority statement omits an earlier report (D-02)

The paper's ref. 2 (preprint) already reports finite extensibility for a 0.3 wt% PIB Boger fluid in a torsional rheometer, with a plateau near ε = 5.85 [C-001]. That plateau is a brief levelling at one rate, and its soundness is not judged here.

#### I-6: The relaxation-time drop and its cause (E-01, E-02)

τ̄η ηp equals the low-frequency limit of G'/ω². Post-scission G' below about 4 rad/s is extrapolated, so 0.077 s follows the extrapolation. A weaker elastic response at high frequency is measured. Only one reduction was observed (no chirp after MEOW 2), with no control and no molar-mass measurement, so "chain scission ... on each MEOW" is not shown.

#### I-7: Constant Wi over cycles is not verified (E-07)

The commanded rates were 1/τ. Neither τ for cycle 2 nor the effective rate is established (I-2, I-6).

#### I-8: Sample integrity is shown only part way (E-05)

Images stop at ε = 10.78; the force limit starts at about 10.2 and MEOW 1 runs to 16.25.

#### I-9: Simulated finite-extensibility statements (B-03, C-02)

The dashed criterion in Fig. 3 is the planar-extension plateau strain, where the MEOW-driven FENE-CR response is still rising. One single-mode case cannot make the error a "worst case".

#### I-10: Breadth of the conclusions (E-08, F-01)

One fluid and one two-cycle sequence are measured. Path dependence, longer holding of stretched chains and other materials are not tested.

## 4. Minor and cosmetic points

- B-02: the text calls a change of slope in the MEOW-driven FENE-CR curve a "plateau", although the preceding sentences say the response keeps increasing.
- B-05: the "under 5 %" waveform error in the Contributions note conflicts with Fig. 6(b) (up to about 9 %).
- E-04: at fixed Wi = 1, γ(ε) is the same in both cycles; rate amplitude and time scale change.
- D-06: agreement of exponential-shear data with UCM is rough at late times.
- The arXiv listing abstract differs from the PDF abstract: it omits the chain-scission and several other sentences.
- The fluid's CaBER relaxation time in ref. 26 is 0.96 s [C-004], against 0.71 s used here, a viscosity-weighted shear value; the two are different measures, and the difference is not discussed.

## 6. References

Refs. 2, 3 and 26 were read and support the specific uses checked; ref. 2 also bears against D-02. Ref. 13 was read as its v2 preprint; a Comment disputes how general its equivalence is [C-005], which does not affect the kinematic rate used here. Refs. 1, 17, 14, 15, 21 and most others were not opened.

## 7. Methods

The algebra and the approximate waveforms are sound. The main gaps are: no check of the delivered rate, plateaus read at transducer limits, integrity not covered after overload, a post-scission τ set by extrapolation, no control or stated replication for the sequence, and no data statement. Replication and limit marking in Fig. 4 are sound.

## 8. What would settle the open questions

1. **(Resolves I-1.)** Repeat Wi = 2/3, 1 and 5 with a smaller cone so that ∆σ stays in range, with edge video; test for a strain-independent ∆σ/α.
2. Report γ̇σxy,p/∆σ against ε for every existing run.
3. Chirp after MEOW 2, a chirp-only control, and GPC of recovered sample.
4. Measure post-MEOW G' at low frequency, or give the τ range.
5. Deposit raw stresses and images.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: MEOWs match steady planar extension | established in part |
| A-02: ∆σ/α for all materials | established in part |
| A-03: much less aggressive than exponential shear | established |
| D-01: finite-extensibility plateaus observed | not established |
| D-03: εf 25 against 6 | established in part |
| D-04: over twice the strain range | established in part |
| E-01: scission lowers τ on each MEOW | established in part |
| E-03: rate updated after each chirp | established |
| E-08: path-dependent states | established in part |
| F-01: larger operational space across materials | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | MEOWs match steady planar extension in time | 3 | Partially Supported | Major | High |
| A-02 | ∆σ/α is the extensional viscosity for all materials | 3 | Partially Supported | Major | High |
| A-03 | MEOWs are less aggressive than exponential shear | 2 | Supported | none | High |
| A-04 | UCM MEOW follows planar extension exactly | 1 | Supported | none | High |
| A-05 | Exponential shear gives an unsteady extensional history | 1 | Supported | none | High |
| A-06 | Waveforms merge at high Wi | 1 | Supported | none | High |
| A-07 | Stress control implies backbone stretch-rate control | 2 | Partially Supported | Major | High |
| B-01 | Three predictions coincide at low Wi | 1 | Supported | none | High |
| B-02 | MEOW-driven FENE-CR plateau at high Wi | 2 | Partially Supported | Minor | High |
| B-03 | Closure error shown is worst case | 2 | Unsupported | Major | High |
| B-04 | Approximate waveforms stay within 10 % | 1 | Supported | none | High |
| B-05 | Waveform error kept under 5 % | 1 | Contradicted | Minor | High |
| C-01 | Strains of about 20 before motor limit | 1 | Supported | none | High |
| C-02 | All MEOWs reach finite extensibility within force limit | 2 | Partially Supported | Major | High |
| D-01 | Plateaus from finite extensibility observed | 3 | Unsupported | Critical | High |
| D-02 | Plateau never seen before in torsional rheometer | 3 | Contradicted | Major | Medium |
| D-03 | εf of 25 against 6 | 2 | Partially Supported | Major | High |
| D-04 | More than twice the strain range | 2 | Partially Supported | Major | High |
| D-05 | MEOW data agree with UCM | 2 | Contradicted | Major | High |
| D-06 | Exponential shear data agree with UCM | 1 | Partially Supported | Minor | High |
| D-07 | Low-Wi normal stress below floor | 1 | Supported | none | High |
| E-01 | Scission reduces τ on each MEOW | 3 | Partially Supported | Major | Medium |
| E-02 | Relaxation time falls from 0.71 to 0.077 s | 2 | Unsupported | Major | High |
| E-03 | Rate updated after each chirp | 2 | Supported | none | High |
| E-04 | Waveform shape changes between cycles | 1 | Partially Supported | Minor | Medium |
| E-05 | Sample free of fracture and secondary flow | 2 | Partially Supported | Major | Medium |
| E-06 | Similar birefringence at equal strain | 2 | Supported | none | Medium |
| E-07 | Same constant Wi achieved each cycle | 3 | Unsupported | Major | High |
| E-08 | Sequences drive path-dependent states | 3 | Partially Supported | Major | Medium |
| F-01 | Larger operational space across materials | 3 | Partially Supported | Major | High |
| F-02 | King and McKinley rate is Wi-independent | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kroo et al., arXiv:2506.16667 | full_text | confirmed |
| C-002 | King and McKinley, PRL 137, 144003 (2026); read as arXiv:2604.11678v2 | full_text | confirmed |
| C-003 | King et al., arXiv:2611.10780 | full_text | confirmed |
| C-004 | Peng et al., arXiv:2608.16943 | full_text | confirmed |
| C-005 | Hillebrand, Comment on C-002, arXiv:2611.18048 | full_text | corrected |
| C-006 | Doshi and Dealy (1987) | metadata | unverified |
| C-007 to C-013 | Background references of the paper named in this review (its refs. 5, 8, 14, 15, 17, 21, 27) | metadata | unverified |
| C-014, C-015 | Imaging references (its refs. 30, 31) | none | unverified |

## Appendix C: Limits of this review

- Values from figures were digitized from 400 dpi renders of log axes; raw data are not available.
- The effective-rate computation uses the commanded rate from Eq. (A34); delivered strain was not reported.
- Doshi and Dealy (1987), Venerus (2000), Kwan et al. (1999, 2001) and Chilcott and Rallison (1988) were not opened; no open copy was found or searched successfully. No finding rests on them.
- Ref. 13 was read as its v2 preprint, not the published version. The imaging references (30, 31) were not available.
- Ref. 2 was read as its v1 preprint.
