# Phase 3: Group D, Filling dependence of mass, mobility and lifetime

### D-01: Mobility above 1e5 in the lowest-density crystal

**Claim (verbatim).** "the mobility exceeds 1.0 × 105 cm2 /Vs at 2 K" (Abstract)

**Internal evidence.** Fig. 8(a) inset: |sigma_xy| peaks at 0.085 ±0.01 T, so mu = 1/Bpeak = 1.2 x 10^5 cm^2/Vs (±0.15). Table I agrees.

**Literature.** Ref. [11] reported 62,000 cm^2/Vs by the same method [C-005].

**Alternatives.** rho_xx geometric factors and rho_xx admixture into rho_yx shift Bpeak; neither is described (P-18). For one carrier, ne mu from nH and mu predicts rho(0) = 2.4 mOhm cm against about 3.5 measured (Fig. 1c), so a Drude check is only rough.

**Standard practice.** No uncertainty is given; one crystal carries the value.

**Strongest reading.** Supported for LK7.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The sigma_xy peak of LK7 near 0.085 T gives about 1.2 x 10^5.

### D-02: Mobility enhanced with decreasing density

**Claim (verbatim).** "Both the mobility and transverse MR ratio are enhanced with decreasing the carrier density" (Conclusions)

**Internal evidence.** Table I (nH in 10^16, mu in 10^4): 2.2/12, 3.6/5.0, 4.7/6.7, 4.8/4.0, 8.5/3.3, 8.5/2.9, 11/5.0. Above 3.6 the values are not ordered. The mean of the four crystals below 5 x 10^16 (6.9) is higher than that of the three above (3.7), so a loose trend is there. Fig. 8(a), read from pixel positions (±0.1 x 10^16), has points at 0.22, 0.26, 0.40, 0.47, 0.81, 0.85, 1.06 x 10^17: the 6.7 x 10^4 point (LM16) sits at 2.6 although Table I gives 4.7, and the 5.0 point (LM5) at 4.0 against 3.6. The last point reads 4.2 where Table I gives 5.0 for S5. Fig. 8(c,d) use the Table I densities. The smooth falling guide in Fig. 8(a) depends on these positions.

**Literature.** No outside source is needed. Ref. [33] finds that screened charged impurities at fixed impurity density give mobility rising with density [C-007], so impurity density may also differ between crystals.

**Alternatives.** Sample-to-sample impurity density, unrelated to filling, could set the mobility.

**Standard practice.** Several crystals per density and stated uncertainties (P-16, P-17).

**Strongest reading.** The lowest-density crystal has a markedly higher mobility than the other six, which lie between 2.9 and 6.7 x 10^4.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 8(a), p. 22, p. 24
- **Would settle it:** Corrected Fig. 8(a,b) against Table I, and more low-density crystals.
- **Summary:** Table I shows no monotonic trend apart from the single lowest-density crystal, and Fig. 8(a) places points at densities that differ from Table I.

### D-03: MR ratio enhanced with decreasing density

**Claim (verbatim).** "The MR ratio is enhanced in the low-nH regime; in particular, it exceeds 2,000 % for the sample with the lowest carrier density" (p. 9)

**Internal evidence.** Fig. 8(c), 12 T (±30%): (2.2, 2640), (3.6, 1280), (4.7, 1080), (4.8, 560), (8.5, 680), (8.5, 460), (11, 480). The two lowest densities give the two largest values.

**Literature.** No outside source is needed.

**Alternatives.** Disorder differences between crystals explain the factor 1.9 between LM16 and LU17 at nearly equal nH.

**Standard practice.** One crystal per low density; no uncertainties (P-16).

**Strongest reading.** Supported as a trend with large scatter.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The seven MR values fall with density, with scatter of about a factor of two at equal density.

### D-04: Vf independent of filling and linear dispersion

**Claim (verbatim).** "the Fermi velocity is nearly independent of the cross-sectional area of the Fermi surface, or equivalently the carrier density, supporting a k-linear dispersion of the Dirac node." (Abstract)

**Internal evidence.** Fig. 7: kF 0.68 to 1.03 x 10^-2 A^-1, mc/m0 0.094 to 0.126, vF 0.84 to 0.96 x 10^5 m/s (±10%). A parabolic band would keep mc fixed and raise vF by 1.5; observed vF rises 1.14. In mc ~ kF^p, p = ln 1.34/ln 1.51 = 0.7 with wide error.

**Literature.** Ref. [11] calculates a Dirac-like line node near U [C-005]; Ref. [18] gives its symmetry protection [C-008].

**Alternatives.** A gapped Dirac (Kane-like) band would give p below 1, consistent with the data; the isotropic kF assumption affects the scale but not the ratios if the shape is unchanged with filling.

**Standard practice.** The range is narrow (factor 1.5) and the per-sample mass fits are not shown (P-2).

**Strongest reading.** Supported in the word 'nearly': dispersion predominantly linear over 4 to 6 meV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** mc rises about 1.34 times over a 1.5 times range of kF, favouring mostly linear dispersion over parabolic.

### D-05: Fermi energy range resolved

**Check.** hbar x 0.84e5 x 0.68e8 = 3.8 meV; hbar x 0.96e5 x 1.03e8 = 6.5 meV (linear-band definition of E_F from the node).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** hbar vF kF reproduces the range.

### D-06: Transport lifetime grows, quantum lifetime flat

**Claim (verbatim).** "As shown in Fig. 8(b), τtr is enhanced with decreasing kF , while τQ remains nearly constant." (p. 9)

**Internal evidence.** Calculation: tau = mu mc/e reproduces Fig. 8(b) from Fig. 8(a), so 8(b) carries the same positions as D-02. At kF = 0.84 x 10^-2 (LU17, LU26, LM16) tau_tr spans 1.8 to 4.3 ps; at the largest kF it is 2.9 ps, above two lower-kF samples. The plot is against nH, not kF as the text says. tau_Q (six points) is 0.5 to 1.1 ps with no trend.

**Literature.** No outside source is needed.

**Alternatives.** Impurity density varying between crystals.

**Standard practice.** Dingle plots are in unavailable Fig. S3 (P-1).

**Strongest reading.** tau_tr is largest in LK7; tau_Q shows no trend.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(a,b), Table I
- **Would settle it:** tau_tr plotted against kF from Table I, with uncertainties.
- **Summary:** tau_tr shows no order at equal kF and inherits the Fig. 8(a) density placement; tau_Q is roughly flat within a factor of two.

### D-07: Suppressed backscattering

**Check.** tau_tr/tau_Q is about 6 for LK7, which for any forward-weighted scatterer means backscattering is suppressed relative to total scattering. 'background' appears to mean 'backward' (cosmetic).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** As a hedged statement, a ratio tau_tr/tau_Q above one does indicate forward-weighted scattering.

### D-08: Two causes of the mobility enhancement

**Check.** mu = e tau/mc: between LK7 and the 8.5 x 10^16 samples mc falls about 1.3 times and tau rises about 3 times. The claim is hedged and concerns the LK7 enhancement; the weakness of the trend is judged in D-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** For LK7 both the lower mass and longer lifetime contribute, the lifetime more.

### D-09: Highest mobility among bulk oxide semiconductors

**Check.** Ref. [11] reported 62,000 as the largest among oxide semiconductors [C-005]; ReO3, a metal, gives 90,000 [C-009]. No exhaustive search was made.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hedged, and above the values in the comparisons opened.

### D-10: Field of the MR panel

**Check.** Panel label and p. 9 say 12 T; the plotted values equal the 12 T values of p. 5 (at 14 T LM5 would be about 1850, not 1280).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 8(c), pp. 5, 9, 24
- **Summary:** The panel is labelled 12 T and its values match 12 T.

## Group D summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
