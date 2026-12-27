# Phase 3: Group D, Flux-flow analysis

### D-01: Two Uapp plateaus

**Claim (verbatim).** "the Uapp/kB–T curves under each magnetic field except for H = 0.2 T reveal two plateau-like regimes separated by a broad crossover" (Sec. III B, p. 6, Fig. 4b)

**Internal evidence.** Differentiating the digitized Fig. 4a points (±2 K windows): the upper plateau is flat (for example 6 T: 707, 719, 701, 692 K). The lower range is not: at 1 T Uapp goes 1300, 1910, 2690, 3100, 2790, 2420, 1630 K from 75 to 60 K; at 0.2 T it peaks near 3700 K and falls to 2400 K; at 7 T it peaks at 1600 K and falls to about 1290 K. At 2–7 T it is roughly level (within about 20 %) in noisy data.

**Literature.** Not needed.

**Alternatives.** Noise near the floor, derivative smoothing, or a temperature-dependent U(T).

**Standard practice.** Smoothing and plateau windows are not stated (P-7).

**Strongest reading.** One clear activated plateau at high temperature and, at 2–7 T, a roughly level lower range. The paper calls them "plateau-like" and notes the falling signal-to-noise (p. 6, Fig. 4c); at 1 T, as at the excepted 0.2 T, the lower range is a broad maximum. The crossover and the later use of averaged values survive with that caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Would settle it:** Lower-noise data, with the derivative procedure and windows stated.
- **Summary:** The high-temperature plateau is flat at 1–7 T and the lower one roughly level at 2–7 T; at 1 T it is a broad maximum.

### D-02: Low-T regime is TAFF

**Claim (verbatim).** "The low-temperature regime is well described by the thermally assisted flux flow (TAFF) model" (Abstract; Sec. IV; Fig. 4a)

**Internal evidence.** The black lines in Fig. 4a follow the digitized points between ln ρ = −18 and −13, a factor of about 150 in ρ, with rms residuals of 0.03–0.11 in ln ρ at 1–7 T and 0.18 at 0.2 T. Their slopes give U0 = 3075 K (0.2 T) to 1515 K (7 T). Fit windows are not stated, and the derivative Uapp varies within this range at 0.2 and 1 T (D-01). The lines extrapolate at Tc(H) to 17–75 ρn.

**Literature.** The standard TAFF prefactor is 2ρcU/kBT, with U/kBT of order 30 here, so a large extrapolated intercept is not evidence against TAFF; the same study uses U ∝ (1 − T/Tc)^1.5 [C-002].

**Alternatives.** A non-linear U(T) or an inhomogeneous current path would change the meaning of U0. Neither is tested (P-13).

**Standard practice.** Arrhenius lines of this extent are the usual evidence; windows and residuals should be stated (P-7).

**Strongest reading.** As written: the low-temperature resistivity is well described by an activated law over about two decades. U0 is a value within the linear-U form.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Eqs. 8–10; C-002
- **Would settle it:** Stated windows, residuals and a test of U(T) = U0(1 − T/Tc)^q would fix the meaning of U0.
- **Summary:** Arrhenius lines follow the data over about two decades in resistivity; fit windows and the U(T) form remain untested.

### D-03: Two TAFF regimes elsewhere

**Claim (verbatim).** "Two TAFF regimes have previously been reported in a number of unconventional superconductors." (Sec. III B, p. 6)

**Check.** Qiu et al. report a 3D to quasi-2D crossover between two thermally activated regimes [C-006]; Xing et al. report two linear Arrhenius regions [C-007]. Only abstracts were read, and the planar-defect detail was not confirmed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-007
- **Summary:** The abstracts of the YBa2Cu3O7−x and RbCa2Fe4As4F2 studies report two activated or Arrhenius regimes.

### D-04: Expected U0(H) forms

**Claim (verbatim).** "For TAFF, U0(H) in a 3D vortex system is often described by U0(H) ∝ H−α, where the exponent α ∼ 0.5–1 [38, 39]. In a 2D or strongly layered system, U0(H) ∝ ln H is expected [40, 41]." (Sec. III B, p. 6)

**Internal evidence.** Imported by citation; used as the yardstick for D-05 to D-08.

**Literature.** Kucera et al. find U ∝ H^(−1/2) in Bi2Sr2CaCu2O8+δ, a strongly layered material, and attribute it to plastic motion of the flux liquid [C-008]. Qiu et al. report ln B in a quasi-2D regime and B^(−0.46) in a 3D regime [C-006]. A power law is therefore not a marker of three-dimensionality.

**Alternatives.** Not applicable.

**Standard practice.** P-14.

**Strongest reading.** Both forms occur; their assignment to 3D and 2D is not general.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008; C-006
- **Would settle it:** Cite a source for the 3D range, or drop the dimensional assignment.
- **Summary:** Ref. [38], cited for the 3D power law, studies highly anisotropic Bi2Sr2CaCu2O8+δ films.

### D-05: U0 is not a single power law

**Claim (verbatim).** "within each plateau-like regime, the U0(H) data exhibit downward curvature on double-logarithmic coordinates and therefore cannot be represented by a single relation of the form U0(H) ∝ H−α" (Sec. III B, p. 6, Fig. 4d)

**Internal evidence.** Read from Fig. 4d, the local slope steepens with field in both sets (D-07). A single power-law fit to the upper set leaves residuals of −3 % at both ends and +3 % in the middle.

**Literature.** Not needed.

**Alternatives.** Reading error (about ±3 %) is comparable to the residuals in the upper set; in the lower set the curvature is larger.

**Standard practice.** No uncertainties on U0 are given (P-3).

**Strongest reading.** As written, mainly on the strength of the lower set.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** Both sets of U0(H) curve downward on log–log axes.

### D-06: U0 is not ln H

**Claim (verbatim).** "cannot be represented by a single relation of the form U0(H) ∝ H−α or U0(H) ∝ ln H" (Sec. III B, p. 6, Fig. 4d)

**Internal evidence.** The only test shown is curvature on double-logarithmic axes. A form U0 = a − b ln H is itself concave-down there, so the curvature does not count against it. The test is U0 against ln H. For the upper set read from Fig. 4d (1030, 930, 865, 815, 755, 715, 680 K at 1–7 T), U0 = 1047 − 180 ln H K fits with residuals within 2.3 %, better than the power law (3.2 %). The lower set fits less well: residuals up to 6 % at 1–7 T and 16 % with 0.2 T included.

**Literature.** ln H is the form the paper itself expects for 2D or layered systems (D-04).

**Alternatives.** Reading error about ±3 %.

**Standard practice.** Plot U0 against ln H, with uncertainties (P-14).

**Strongest reading.** The lower set is not a single ln H law; the upper set is consistent with one. The claim, made for each regime, holds for the lower one only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** A U0 versus ln H plot with error bars for both regimes.
- **Summary:** The lower-temperature U0 values depart from ln H; the higher-temperature ones are linear in ln H to about 2 %, and log–log curvature cannot tell the difference.

### D-07: Local exponents

**Claim (verbatim).** "the exponent αlow increases approximately from 0.05 to 0.64 with increasing field. In the high-temperature regime, however, αhigh increases only from 0.15 to 0.35" (Sec. III B, p. 6, Fig. 4d inset)

**Check.** For example, U0 from 3050 to 2800 K between 0.2 and 1 T gives α = ln(3050/2800)/ln 5 = 0.05, and 1870 to 1500 K between 5 and 7 T gives about 0.66.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d and inset
- **Summary:** Local slopes recomputed from the plotted U0 agree with the inset.

### D-08: High-T regime not vortex dynamics

**Claim (verbatim).** "the high-temperature regime cannot be explained by the vortex dynamics involved with the superconducting fluctuation" (Abstract; p. 6; Sec. IV)

**Internal evidence.** The argument is that α_high = 0.15–0.35 is below 0.5 (plastic) and 1 (collective creep), so the dissipation "cannot be explained by conventional vortex dynamics". But α_low is 0.05–0.3 at low fields (Fig. 4d inset) and that regime is accepted as TAFF. The reference values carry no citation on p. 6. The upper set is consistent with U0 ∝ −ln H (D-06), one of the two vortex forms the paper lists. The upper range is also where Uapp is most nearly constant, as activated motion predicts.

**Literature.** A small α (0.27) below about 2 T is reported in NaFe1−xCoxAs, attributed to collective pinning, alone (abstract) or coexisting with plastic pinning (text) [C-002]. Bi2Sr2CaCu2O8+δ shows α = 1/2 from plastic flux-liquid motion [C-008]. These show that α depends on pinning regime and field.

**Alternatives.** Vortex-liquid or plastic motion with a logarithmic barrier; a contribution of fluctuation conductivity near Tc(H); a second phase. None is tested.

**Standard practice.** A different mechanism needs a positive signature (P-8).

**Strongest reading.** The upper regime has a smaller activation energy and a weaker field dependence than the lower one. That does not show that it is not vortex motion. The best reply, that α_high stays below 0.5 at every field, is what a ln H barrier gives (α = 180 K/U0 ≈ 0.17–0.26). No narrower form of "cannot be explained" survives.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 4; C-002; C-008
- **Would settle it:** Current-voltage curves, angle dependence or Hall/Nernst data in the upper range; a quantitative vortex model that is shown to fail.
- **Summary:** α below 0.5 does not exclude vortex motion: the low-temperature regime, called TAFF, has α as low as 0.05, and the upper set is consistent with ln H.

### D-09: Theory: core sizes

**Claim (verbatim).** "Theoretical calculations suggest that the vortex cores associated with the dx2−y2 orbital are considerably larger than those associated with the dz2 orbital [42]." (Sec. III B, p. 6)

**Internal evidence.** Imported by citation.

**Literature.** A Bogoliubov–de Gennes study of La3Ni2O7 states that the vortex region in the dx2−y2 channel is more extensive than in dz2 [C-005].

**Alternatives.** Parameter dependence of the model.

**Standard practice.** Theory on a different composition.

**Strongest reading.** As written, as a model result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005
- **Summary:** Huang et al. find more extended vortex cores in the dx2−y2 channel than in dz2, by theory.

### D-10: Core-size scenario for crossover

**Claim (verbatim).** "The crossover between the two regimes may be associated with the orbital-dependent evolution of vortex cores." (Abstract; p. 6–7; Sec. IV)

**Internal evidence.** No core radius, coherence length or field-temperature criterion is calculated, and no observable is predicted that would differ from another explanation.

**Literature.** [C-005] gives relative core sizes, not this crossover.

**Order of magnitude (this review).** Vortex spacing a0 ≈ 1.07 (Φ0/B)^(1/2) is 49 nm at 1 T and 18 nm at 7 T. Ref. [15] quotes coherence lengths of 1.1–2.0 nm [C-009]; with ξ(T) ≈ ξ0/(1 − T/Tc)^(1/2) and T ≈ 75 K, ξ is of order 3–6 nm. Overlap (2ξ near a0) therefore needs a dx2−y2 length several times the Hc2-based one at 1 T and about 1.5–3 times at 7 T. This is an estimate, not a test: a second component could have a longer ξ.

**Alternatives.** Pinning crossover (collective to plastic), 3D–2D crossover of the vortex liquid, intergrowths or a second phase, weak links.

**Standard practice.** P-6, P-8.

**Strongest reading.** A hypothesis worth testing. The paper says "may" and cites theory for larger dx2−y2 cores (D-09), but that theory gives no crossover, and nothing measured here selects this cause.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 6–7
- **Would settle it:** A predicted crossover line T(H) with the needed length scales, tested against independent measurements such as STM core size.
- **Summary:** The scenario is qualitative and predicts no measured quantity; no dx2−y2 core size large enough for overlap is estimated or shown.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-10
- Registry changes made in this phase: none
