# Group F: Model and fits

### F-01: two-band field dependence

**Check.** Recomputed: Eqs. (4) and (10) are the inverse of σxx = Σσi/(1+γi²), σxy = Σσiγi/(1+γi²); Eqs. (7)–(9) and (16) follow. This checks the form in terms of σ̄i and γi, not Eqs. (5), (6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (4), (7)–(10)
- **Summary:** The two-conductor expressions are algebraically correct.

### F-02: effective densities, Eqs. (5), (6)

**Claim (verbatim).** "The effective densities α2 and β 2 are obtained from the following equations" (Sec. V, p. 5; Eqs. 3, 5, 6)

**Internal evidence.** Set K3 = K4 = 0 with K1 > K2, so λ1 = K1, λ2 = K2 (Eq. 3). Eq. (5): α = −kd(K2 − K1)/(K1 − K2) = kd. Eq. (6): β = kd(K1 − K1)/(K1 − K2) = 0. Then σ0 = e²kd²/(2πmdK1): the heavy holes, which carry most of the density, do not conduct. For K1 < K2 one gets α = 0, β = kd, again without kh. Two independent bands must give both.

**Literature.** [4] could not be opened [C-008].

**Alternatives.** A typographical error; the plotted model curves may come from correct code.

**Standard practice.** Check the decoupled limit (P-10); publish the code (P-1).

**Strongest reading.** The general two-band form is right (F-01); the printed densities are not, so the fits cannot be reproduced from the paper.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (3), (5), (6)
- **Would settle it:** Publish correct expressions and the fitting code.
- **Summary:** As printed, heavy holes drop out of the conductivity when interband scattering vanishes.

### F-03: ratio K3/K4

**Claim (verbatim).** "we impose strong backscattering in the intervalley parameters, assuming" (Sec. V, p. 6; Eq. 13)

**Internal evidence.** Eq. (13) states K3/K4 ≈ 0.04 (the claim text is the sentence introducing it). Fig. 5a: at 50 K K3 ≈ −7 and K4 ≈ −0.3, so K4/K3 ≈ 0.04 and K3/K4 ≈ 25. The ratio ε/(mh v²) = 15/418 = 0.036.

**Literature.** Not needed.

**Alternatives.** Swapped labels.

**Standard practice.** P-7.

**Strongest reading.** K4 = 0.04 K3 was imposed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (2), (13), Fig. 5a
- **Would settle it:** Fix Eq. (13).
- **Summary:** Fig. 5a has |K4| ≪ |K3|, so 0.04 is K4/K3, not K3/K4.

### F-04: off-diagonal coupling reduced

**Claim (verbatim).** "effectively increasing the diagonal elements and reducing the off-diagonal coupling for the Dirac-heavy hole transitions, leading to a suppression of coherent backscattering" (Sec. V, p. 6; Eq. 14)

**Internal evidence.** K3* = K3 − 1/τdh with K3 < 0, and Fig. 5a shows |K3| rising with T: the coupling increases. Nothing in the paper concerns phase coherence.

**Literature.** None cited.

**Alternatives.** "Reducing" meant algebraically.

**Standard practice.** P-7.

**Strongest reading.** Inelastic terms raise the diagonal rates and make K3 more negative.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (14), Fig. 5a
- **Would settle it:** Rewrite the sentence.
- **Summary:** The off-diagonal K3 is negative and grows in magnitude from about 0.3 to 7.

### F-05: excellent agreement of fits

**Claim (verbatim).** "We find excellent agreement with the theoretical model of Ref. [4], as modified here for hybrid band systems, across a broad range of magnetic fields and temperatures." (Sec. V, p. 6)

**Internal evidence.** Figs. 2c,d and 4c,d resemble the data; field range is 0–0.35 T. No overlay or residuals.

**Literature.** Not needed.

**Alternatives.** Any two-carrier model with three free parameters per temperature fits similarly (F-06).

**Standard practice.** Overlay data and fit with residuals (P-2).

**Strongest reading.** The model curves reproduce the data semi-quantitatively to well over the plotted resolution in most places.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4
- **Would settle it:** Overlay data and model with residuals.
- **Summary:** Curves look similar by eye; no residuals, and three parameters are refitted at each temperature.

### F-06: simpler two-band model fails

**Claim (verbatim).** "comparison with a simplified two-subband model [3], which does not account for intravalley scattering, fails to reproduce our results for any choice of adjustable parameters" (Sec. V, p. 6)

**Internal evidence.** No fit is shown and the failing model is not written out; as worded (no intravalley scattering) it differs from the usual two-carrier model. The reviewer fitted the deposit with two independent carriers without interband terms, n1 + n2 = 3.2×10¹¹ cm⁻² fixed and n1, µ1, µ2 free at each T (three parameters, as many as the paper's): rms residuals 0.5–1.6% in ρxx and 0.4–1.4% in ρxy for sample A, 1–6% and 1–3% for B, over 0–0.29 T (A) and 0–0.37 T (B). With one density split for all T: 1–7% [C-006].

**Literature.** [3] not opened [C-003].

**Alternatives.** The authors may mean a more restricted model, for example densities fixed at band-structure values or no intraband rates; neither is stated.

**Standard practice.** Show the failing fit and its constraints (P-11).

**Strongest reading.** Some more tightly constrained two-band model may fail; the general independent-carrier model does not, so the comparison does not show that the added terms are needed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4; C-006
- **Would settle it:** Show the failing fit with its constraints.
- **Summary:** The failing model is neither defined nor shown, and a plain independent two-carrier fit describes the deposited curves to about 0.4–6% rms.

### F-07: which parameters depend on T

**Claim (verbatim).** "K1 and K3 exhibit a noticeable temperature dependence, whereas K2 and K4 remain nearly independent of temperature" (Sec. V, p. 6; Fig. 5a)

**Internal evidence.** Fig. 5a: K1, K3 vary strongly; K2 varies by about 30% (A) and up to about 50% (B); K4 looks flat only because it is 0.04 K3.

**Literature.** Not needed.

**Alternatives.** Meant in absolute size.

**Standard practice.** P-7.

**Strongest reading.** K2 is nearly constant; K4 is small by construction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (13), Fig. 5a
- **Would settle it:** Say K4 is imposed.
- **Summary:** K4 was tied to 0.04 K3, so it varies in the same proportion as K3.

### F-08: universal T² of excess rates

**Claim (verbatim).** "all dependencies converge to a unique T 2 behavior, indicating a universal mechanism governing the scattering-rate relaxations" (Sec. V, p. 6; Fig. 5b)

**Internal evidence.** ∆Ki = Ki(T) − Ki(10 K) is zero at 10 K, yet Fig. 5b plots about 0.3–0.7×10¹² s⁻¹ there, so another constant was subtracted. Fig. 5a nevertheless follows constant + cT²: sample A K1 ≈ 2.6, 3.5, 5.1, 7.1, 10.2 (10, 20, 31, 40, 50 K; ±0.2) against 2.6, 3.5, 5.3, 7.3, 10.2 for c fixed by the end points; |K3| behaves similarly. The plotted ∆K at 10 K matches c×(10 K)², the constant such a law implies. No fit or uncertainty is given. Both samples follow a common curve; sample B's ∆K3 is scattered below 20 K.

**Literature.** None needed.

**Alternatives.** K1 and K3 enter one fit of one model (F-02), so their common law is not two independent sightings of a mechanism; the mechanism itself is judged under F-09.

**Standard practice.** State the subtracted constant, fit the exponent (P-12).

**Strongest reading.** K1 and |K3| rise as a constant plus roughly cT², similarly in both samples; that this shows a universal mechanism does not follow.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, 5b
- **Would settle it:** Fit Ki(T) = Ki0 + cTⁿ with uncertainties and report Ki0 and n.
- **Summary:** The fitted rates do follow about T², but Fig. 5b is mislabelled, no exponent is fitted, and a universal mechanism is not established.

### F-09: T² rates from interparticle scattering

**Claim (verbatim).** "These rates are expected to exhibit a quadratic temperature dependence, such as 1/τdh ∝ T 2 , consistent with the observed ∆Ki ∝ T 2 behavior in Fig. 5(b)" (Sec. V, p. 6; Eq. 15)

**Internal evidence.** Sec. V says the times are for "degenerate Dirac and heavy-hole gases". Sec. IV places the working regime at µ − Δ < kT < µ, with µ − Δ ≲ 1.5 meV (17 K) from the stated window (Δ = 15 meV, ∆ε to −16.5 meV), where it quotes T³. The data reach 50 K (4.3 meV). The density at 3.4 V implies µ − Δ of a few meV depending on the valley number, so the degree of degeneracy is not established.

**Literature.** Ref. [21] gives T² in the fully degenerate and T³ in the partially degenerate regime [C-005]; [31] derives the same form for a different system (triple well) [C-009].

**Alternatives.** Phonon scattering or carrier redistribution; or degeneracy persisting to higher T than stated.

**Standard practice.** State µ−Δ and check kT against it (P-13).

**Strongest reading.** A T² rate is what friction theory gives if both gases remain degenerate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. IV, V; C-005
- **Would settle it:** State µ − Δ at the working density and compare the partially degenerate theory with Fig. 5b.
- **Summary:** Eq. (15) holds for degenerate gases; by the paper the heavy holes are largely non-degenerate here.

### F-10: momentum balance orders τdh and τhd

**Claim (verbatim).** "interactions between holes conserve the over-all momentum density md Pd τdh = mh Ph τhd . It follows from this equation that τdh ≫ τhd" (Sec. V, p. 7)

**Internal evidence.** Equal and opposite momentum transfer requires Pd md/τdh = Ph mh/τhd; with mhPh ≫ mdPd this gives τdh ≪ τhd. The paper's next statement (∆K1 = 1/τdh dominant, 1/τhd negligible) needs that ordering, not the printed one.

**Literature.** Ref. [21]'s Eq. (3) (τdh = τint(md nd + mh nh)/(mh nh)) implies md nd/τdh = mh nh/τhd, and it states 1/τhd ≪ 1/τdh; its prose sentence prints the same product form as this paper [C-005].

**Alternatives.** Typo carried into the sentence after it.

**Standard practice.** P-7.

**Strongest reading.** 1/τhd ≪ 1/τdh.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V; C-005
- **Would settle it:** Fix the relation.
- **Summary:** The relation is inverted: md Pd/τdh = mh Ph/τhd, so τdh ≪ τhd.

### F-11: fitted interaction strength A

**Claim (verbatim).** "renormalize the effective interaction by a factor of order unity (typically ∼ 2–3), consistent with the fitted value A ≃ 2.8" (Sec. V, p. 7)

**Internal evidence.** qs = mhe²/(εħ²) corresponds to a density of states mh/(2πħ²). With the paper's mh/(πħ²) (Eq. 11), qs doubles, U0 halves and A rises about fourfold, to about 11; with two valleys, more. vF, needed in Eq. (15), is not stated. No uncertainty on A.

**Literature.** No source gives the 2–3 factor for this system.

**Alternatives.** A absorbs any error in U0 or vF.

**Standard practice.** Give inputs and uncertainty (P-2).

**Strongest reading.** The observed rates are within one to two orders of magnitude of a screened-Coulomb estimate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (11), (15), Sec. V
- **Would settle it:** List all inputs to Eq. (15), with valley degeneracy in qs.
- **Summary:** vF is not given, and the screening vector used is at least a factor 2 below the paper’s own density of states.

### F-12: calculated excess matches Fig. 3b

**Claim (verbatim).** "We also directly calculated this difference ∆ρ(T) = ∆ρ(B = 0.35 T) − ∆ρ(B = 0.35 T, T = 10 K) using Eqs. 1–13. The results, shown in Fig. 3(b), demonstrate good agreement" (Sec. V, p. 7)

**Internal evidence.** Lines and points agree above about 15 K in Fig. 3b. The K(T) inputs were fitted to these curves (p. 6).

**Literature.** None.

**Alternatives.** Consistency of the fit.

**Standard practice.** Predict from a few T-independent parameters (P-6).

**Strongest reading.** The fit is self-consistent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Predict Fig. 3b from Eq. (15) with constants fixed elsewhere.
- **Summary:** The curves use rates fitted to the same data at each temperature, so agreement is not a prediction.

### F-13: saturation ratio a/c grows as T²

**Claim (verbatim).** "Since λ1 ≈ αT 2 , we find a/c ∝ T 2 ." (Sec. V, p. 7; Eqs. 16, 17)

**Internal evidence.** Eqs. (8), (9) give a/c = f(1−f)(x−1)²/x, with f the Dirac density fraction and x = µ1/µ2 = mhλ2/(mdλ1). Eq. (17), ∝ λ1/λ2, is the limit x ≪ 1 (it also drops the density ratio α²/β²). But mh/md ≈ 0.15/0.0054 = 28 and Fig. 5a with Eq. (3) gives λ1/λ2 ≈ 5 at 50 K, so x ≈ 6 or more: then a/c ≈ f(1−f)x ∝ λ2/λ1, falling with T. Data: ρ(0.29 T)/ρ(0) − 1 falls from 148% to 17%; a two-carrier fit gives a/c ≈ 4.4 (8 K) and 0.8 (50 K) [C-006].

**Literature.** None.

**Alternatives.** λ1/λ2 above about 28 would restore the limit; Fig. 5a does not reach it. The separate numerical calculation (F-12) does not use Eq. (17).

**Standard practice.** P-10.

**Strongest reading.** The model has a saturating magnetoresistance (Eq. 16); its ratio to ρ(0) falls with T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (8), (9), (17), Figs. 2a, 5a; C-006
- **Would settle it:** Plot a/c from the fitted parameters against T.
- **Summary:** With the stated masses and fitted rates the limit behind a/c ∝ T² does not apply; a/c falls with T, as the measured ratio does.

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02, F-05, F-06, F-09
- Registry changes made in this phase: none
