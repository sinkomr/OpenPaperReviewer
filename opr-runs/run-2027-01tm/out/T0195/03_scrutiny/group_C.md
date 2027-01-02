# Group C

### C-01: resistivity minimum

**Check.** Fig. 2(a) shows a minimum near 46 K and an upturn to about 101 µΩ cm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Fig. 2(a).

### C-02: Kondo-model fit

**Check.** Recomputing Eqs. (1)-(3) with Table I gives ρ = 100.6, 82.2 and 90.0 µΩ cm at 2, 46 and 80 K, matching Fig. 2(a). No parameter uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fit reproduced from the printed parameters.

### C-03: Kondo effect in ρxx(T)

**Claim (verbatim).** "the existence of small amount magnetic impurities ... results in Kondo effect emerging in ρxx (T )" (Abstract; Conclusions)

**Internal evidence.** The upturn of about 19 µΩ cm saturates at low temperature and is fitted by Eq. (1) with TK = 56.1 K (C-02), and χ(T) has a Curie tail. The fit has five free parameters and no uncertainties. The upturn persists at 9 T (Fig. 3(a)), which is not decisive since 9 T corresponds to about 12 K, well below TK. The density implied by the Hall slope changes between 2 and 300 K (Fig. 3(e)), which can also move ρ(T).

**Literature.** The exponent s = 0.22 for spin 1/2 is the form used by Goldhaber-Gordon et al. [C-006]. The VAs2 precedent used a different (Hamann) expression [C-003].

**Alternatives.** Electron-electron interaction or localization corrections are far too small in a 3D conductor of this conductivity to give a change of about 2000 S/cm (estimate as in F-02). Temperature-dependent carrier density or mobility in a multiband semimetal is not excluded. Nothing isolates magnetic scattering, for example by changing the moment content.

**Standard practice.** P-3, P-5: a Kondo assignment is normally supported by the field response of the upturn (negative spin-scattering contribution) or by samples with different impurity content.

**Strongest reading.** The upturn is consistent with Kondo scattering from the local moments seen in χ(T).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(a),(b), 3(a),(e); C-006
- **Would settle it:** Compare crystals with different moment content, or longitudinal magnetoresistance of the upturn.
- **Summary:** Consistent with Kondo scattering; other sources are not excluded.

### C-04: model as used for VAs2

**Check.** The VAs2 paper [C-003] fits a Hamann expression with S = 0.5 and an RKKY temperature TW, not the numerical-renormalization-group form of Eqs. (2)-(3). The form used here is a standard one [C-006].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-006
- **Would settle it:** State that the model differs from [20] and why.
- **Summary:** The cited precedent used a different Kondo expression.

### C-05: no transition, χ upturn

**Check.** Fig. 2(b) shows a smooth χ(T) with an upturn below 100 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read from Fig. 2(b).

### C-06: Curie constant and χ0

**Check.** χ0 + C/(T + 13.6 K) gives 5.87e-5 emu/mol at 2 K and 1.02e-5 at 150 K, matching Fig. 2(b). Sample mass and background subtraction are not described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values reproduce the plotted curve.

### C-07: θ = +13.6 K

**Check.** With the printed form χ0 + C/(T − θ) and θ = +13.6 K, χ would diverge at 13.6 K and equal −6.7e-5 emu/mol at 2 K. The plotted fit requires θ = −13.6 K. It is a Curie-Weiss temperature, not a 'Curie temperature'.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 formula; Fig. 2(b)
- **Would settle it:** Correct the sign and name.
- **Summary:** Sign of θ is wrong for the printed formula and plotted fit.

### C-08: linear 1/χ

**Check.** The inset of Fig. 2(b) is visibly curved below 150 K, as it must be when χ0 is not negligible. Linearity would be expected for 1/(χ − χ0).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b) inset
- **Would settle it:** Plot 1/(χ − χ0).
- **Summary:** The plotted 1/χ is curved.

### C-09: impurity fraction 2.24 %

**Claim (verbatim).** "The V4+ (S = 1/2) impurity molar fraction was estimated to be of 2.24 (±0.02)%" (Abstract; p. 3)

**Internal evidence.** A Curie constant for S = 1/2, g = 2 moments is N_A g² µB² S(S+1)/(3 kB) = 0.375 emu K/mol. The paper's C = 8.37e-4 emu K/mol therefore gives 8.37e-4 / 0.375 = 2.23e-3, that is 0.22 % per formula unit, ten times smaller than stated. The quoted digits (2.24) agree with this apart from the decimal place.

**Literature.** The same group's VAs2 paper [C-003] gives C = 1.27e-3 emu K/mol and 0.34 %, which agrees with the same formula and so confirms the conversion.

**Alternatives.** Another g value or spin changes the fraction by factors below about 3, not 10. A per-atom or per-formula-unit convention does not give 10 here, since there is one V per formula unit. The χ axis of Fig. 2(b) agrees with C.

**Standard practice.** P-11: the arithmetic from C to concentration should be shown, with g and the molar unit.

**Headline status.** Settled as not headline: the abstract prints the figure in parentheses and no conclusion or fit uses it. The headline claim is the presence of the moments (C-10). The error still changes an abstract value by a factor of ten, hence Major.

**Strongest reading.** A small moment concentration, about 0.2 % if the moments are S = 1/2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 2(b); C-003
- **Would settle it:** Recompute the fraction and correct abstract and text.
- **Summary:** The stated C gives 0.22 %, not 2.24 %.

### C-10: V4+, S = 1/2 interstitial species

**Claim (verbatim).** "magnetic impurities (V4+ , S = 1/2) ... existing in crystals as the interstitial ions" (Abstract; p. 3)

**Internal evidence.** χ(T) shows a Curie tail. Valence, spin and site are assumed: a Curie constant fixes only the product of concentration and moment. EDS (33.3:66.7, or 33.4:66.6 in Fig. 1(c)) cannot resolve a 0.2 % excess.

**Literature.** The paper argues by analogy with VAs2 [C-003] and VSe2 [34] (not opened); neither measures the species in VP2.

**Alternatives.** V3+ (S = 1), other 3d impurities from the starting materials, iodine-transport contamination or defects would give a Curie tail too. None is excluded.

**Standard practice.** P-3, P-11: identification normally uses chemical analysis, EPR, or a saturation-magnetization fit for the spin.

**Strongest reading.** The crystals contain a small concentration of local moments.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(b), p. 3
- **Would settle it:** M(H) at 2 K fitted with a Brillouin function, plus EPR or trace-element analysis.
- **Summary:** Local moments are shown; their identity is assumed.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06, C-09, C-10
- Registry changes made in this phase: none
