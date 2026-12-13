# Group C: Transport

Re-read: Sec. II.III (pp. 19–26); Figs. 14–18 viewed at 130–200 dpi; Table 1.

### C-01: transport onset Tc = 8.2 K

**Claim (verbatim).** "It is possible to observe the temperature value of volumetric transition of Nb grains, T c−onset (Cux20%Nb) =8.2 K." (Fig. 14 caption, pp. 20–21)

**Internal evidence.** Fig. 14b (H = 0, θ = 0°) shows R ≈ 1.561–1.563 × 10⁻⁴ Ω above 8.2 K with scatter of about ±0.001 × 10⁻⁴ Ω, a first drop at 8.0–8.2 K, and a steep fall below 8.0 K; the marker at 8.2 K is at the start of the drop. Figs. 14a and 15 show the same onset at 45° and 90°. The criterion ("onset") is stated; the probe disagreement with the χ onset of 7.3–7.6 K on the same sample (Figs. 3–6) is not discussed (P-22). The terminal configuration is not stated (P-20), but an onset temperature does not depend on it.

**Literature.** Bulk Nb Tc is about 9.2 K; the paper quotes 9.25 K. A lower onset is expected for Nb with dissolved impurities.

**Alternatives.** A thin Nb-rich surface layer ("cocoon") could set the resistive onset rather than the grains; the onset would then still be a Nb onset.

**Standard practice.** P-22: onset criterion stated; agreement between probes not shown (a note).

**Strongest reading.** As written: the resistive onset of Cu20wt%Nb-11-02 is about 8.2 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 14–15

### C-02: Tc lowered from 9.25 K by dissolved Cu

**Claim (verbatim).** "this value different from the volumetric transition temperature of Nb (T c−Bulk = 9.25 K) pure because there is, in the case of samples Cuxwt%Nb an amount of Cu dissolved in Nb (also possible Nb dissolved in Cu)." (p. 21)

**Internal evidence.** No composition of the Nb grains is measured (EDS "will be showed elsewhere"). The paper's own figure for the solubility of Cu in Nb is about 0.07 wt% (pp. 3, 19); whether that much Cu lowers Tc by 1.05 K is not argued. The Nb starting purity is given as "≈9.99%" (p. 3), evidently a typo, so the impurity content of the Nb is unknown. Bulk Nb Tc is quoted as "(9.25 ± 2.02) K" (p. 3), an uncertainty that would make a 1.05 K shift undetectable.

**Literature.** Refs. [14], [24]–[26] are cited for solubility, not for Tc suppression; Ref. [24] abstract does not address Tc of the Nb particles [C-006].

**Alternatives.** Interstitial O, N or H in Nb (a well-known cause of Tc suppression in Nb), strain, proximity suppression by surrounding Cu, or small-size effects. None is excluded.

**Standard practice.** Grain composition by EDS/WDS and impurity analysis (CL-SUPERCONDUCTIVITY 6).

**Strongest reading.** Tc is about 1 K below bulk Nb; the cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 3, 19, 21
- **Would settle it:** compositional analysis of the Nb grains (Cu, O, N content) with Tc of a Nb reference melted the same way.

### C-03: no anisotropy in R(T,H,θ)

**Check.** At the fields common to Figs. 14a (0°), 15a (45°) and 15b (90°), R at 2 K is similar: about 1.0–1.6 × 10⁻⁵ Ω at 500 Oe, 2.2–3.0 × 10⁻⁵ Ω at 1000 Oe, 3.8–4.2 × 10⁻⁵ Ω at 2000 Oe, and the onset is unchanged. Differences of 20–40 % at 500–1000 Oe are not discussed, and there are no repeat runs to show the run-to-run spread, so "no evidence" is a qualitative statement; isotropy is the expected behaviour of randomly oriented junctions in 3D arrays [C-003]. The claim as worded ("no evidence of anisotropy") is supported at that qualitative level.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: "we found values close to ρ ≈ 10⁻²⁴ Ω cm"

**Claim (verbatim).** "Also, we found values close to ρCu 20 wt %Nb ≈ 10− 24 Ωcm for the resistivity." (Sec. IV, p. 35)

**Internal evidence.** The value is not measured. On p. 21 it is introduced from the literature ("this will have values close to ρ ≈ 10⁻²⁴ Ωcm see for example … [36] [40]"), then used in Eq. 20 to compute R. The resolution of the paper's own measurement is set by the scatter in Fig. 14b, about 10⁻⁷ Ω, which with Table 1 geometry (L = 0.4 cm, A = 0.002 cm²) is about 5 × 10⁻¹⁰ Ω cm, fourteen orders of magnitude above 10⁻²⁴ Ω cm. Eq. 20 itself mixes geometry (it uses L = 0.20 cm and A = 0.01 × 0.40 cm², whereas Eq. 19's description and Table 1 give L = 0.40 cm and A = 0.20 × 0.01 cm²), and its arithmetic gives 5 × 10⁻²³ Ω, not 5 × 10⁻²⁴ Ω (P-16).

**Alternatives.** none; the issue is that the number is a literature bound, not a result.

**Standard practice.** CL-SUPERCONDUCTIVITY 1: residual resistance in ohms with the measurement resolution.

**Strongest reading.** Below about 7 K at H = 0, R is zero within the instrument resolution (about 10⁻⁷ Ω).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 21–22, Eqs. 19–20, Fig. 14b, Sec. IV
- **Would settle it:** state the measured residual resistance and the resolution in place of the literature bound.

### C-05: discrepancy with Maxwell's mixture formula explained by a cubic (Debye) resistivity law

**Claim (verbatim).** "The explanation for this is that in normal metals such as Cu and other metals, the dependence of the resistance (resistivity) with temperature, for temperature values considered low, is cubic as suggested by Debbye's theory [43], and not linear as suggested by Maxwell" (p. 23)

**Internal evidence.** The "difference of values" being explained (p. 22) is between 10⁻²⁴ Ω cm, a bound for a superconductor carrying a persistent current, and 8.48 × 10⁻¹⁰ Ω cm, Maxwell's estimate for a Cu matrix containing non-resistive inclusions. These describe different states (fully superconducting versus normal matrix with superconducting inclusions), so they are not expected to agree, and no temperature law enters the comparison. Maxwell's formula (Eq. 21) contains no temperature dependence, so "not linear as suggested by Maxwell" has no referent. Eq. 22 substitutes the Nb weight fraction for p, which Eq. 21 defines as the fraction of constituent 2 (Cu) and which should in any case be a volume fraction. The first-order form 1 − 3f (Eq. 25) gives 0.4, while the full formula with ρ_Nb = 0 gives (1 − f)/(1 + 2f) = 0.57 (P-16). The paper's own normal-state data give ρ ≈ R·A/L = 1.56 × 10⁻⁴ Ω × 0.002 cm² / 0.4 cm ≈ 7.8 × 10⁻⁷ Ω cm, about 370 times the Cu value used, and this measured value is not compared with anything.

**Alternatives.** The residual resistivity of the alloy (Nb, impurities and interfaces scattering electrons in Cu) explains the measured normal-state value; this is ordinary and not discussed.

**Standard practice.** Compare the measured normal-state resistivity with a mixture model using measured residual resistivities and volume fractions.

**Strongest reading.** None of the explanation follows from the paper's inputs.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 21–23, Eqs. 21–26, Figs. 14–15, Table 1
- **Would settle it:** a mixture-model calculation of the normal-state resistivity with measured inputs, compared with the measured 7.8 × 10⁻⁷ Ω cm.

### C-06: Jc ≈ 406 A/cm² (Cu20, 2 K) and 152.5 A/cm² (Cu10, 4 K)

**Claim (verbatim).** "The values obtained were (a) J C Cu 20 wt %Nb ( H ) ≈ 406 A / cm2 at T =2 K and (b) J C Cu 10 wt %Nb ( H ) ≈ 152.5 A / cm2 at T =4 K." (p. 24)

**Internal evidence.** With the Table 1 cross-section of Cu20wt%Nb-11-02 (0.20 cm × 0.01 cm = 0.002 cm²), 406 A/cm² requires Ic ≈ 0.81 A. Fig. 16 (Cu20, 2 K) shows the zero-field transition at about 0.18 A (current axis in 10⁻¹ A), i.e. about 90 A/cm², and the Ic(0) used to normalise the Ic(H) curve is 156 mA (78 A/cm²). For Cu10wt%Nb no I–V curve is shown: Figs. 16–18 are all labelled Cu20wt%Nb. With the Cu10 cross-section (0.15 × 0.016 cm²) 152.5 A/cm² would need 0.37 A. The field at which each Jc applies is not stated ("J_C(H)").

**Alternatives.** A different cross-section (for example, only the Nb-rich surface layer) would change Jc; none is stated.

**Standard practice.** P-25: Jc stated with field, criterion and cross-section.

**Strongest reading.** Ic of Cu20wt%Nb at 2 K and low field is about 0.16–0.18 A, i.e. Jc ≈ 80–90 A/cm² for the Table 1 cross-section.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1 (p. 5); Fig. 16 (p. 23); p. 32 (Ic(0) = 156 mA); p. 24
- **Would settle it:** the I–V data and cross-section from which each Jc value was computed.

### C-07: Ic(H) points extracted from I–V curves with a 10⁻⁷ V criterion

**Claim (verbatim).** "These current vs voltage spectra data measurements, I × V curves, were very important so that we could extract the points (I C …( H )), with a cut-off voltage criterion of V cut−off =10−7 V" (p. 24)

**Internal evidence.** The criterion is stated and drawn in Figs. 16–18. But Fig. 17 (left; Cu20wt%Nb, T = 4.0 K, H = 0–20 Oe) shows the voltage rising at about 35–40 mA for every field, with no visible field dependence, while Fig. 18 (right; Cu20wt%Nb, T = 4.0 K, H = 0–16 Oe) shows transitions between about 0.10 and 0.17 A that move with field. Two data sets labelled with the same sample and temperature thus give critical currents differing by a factor of 3–4 at the same fields. In Fig. 17 (right; 66–86 Oe) the voltage at I = 0 is about 0.5 µV, five times the 0.1 µV criterion, so the criterion is met at zero current unless an offset was subtracted; no offset subtraction is described (P-8). In Fig. 18 (middle) some curves dip below zero. The field step, sweep direction and whether the current was reversed are not stated (P-27, P-33). Self-heating is unlikely to matter: at 0.17 A and 10 µV the dissipation is about 2 µW.

**Alternatives.** The two 4 K sets may be different samples, contact configurations or cooldowns; nothing says so.

**Standard practice.** T-TRANSPORT 6 and C-PROCESSING 1: offsets removed by current reversal, criterion applied above the noise floor, data sets identified.

**Strongest reading.** I–V curves of Cu20wt%Nb at 2 K and 4 K show transition currents of order 0.1 A at low fields that decrease with field; Ic extracted with the criterion is not shown to be consistent between the data sets.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 16–18 (pp. 23–24)
- **Would settle it:** the raw I–V curves behind the Ic(H) plot, with offsets, field steps and sweep direction stated, and the two 4 K data sets reconciled.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (B-01), C-07 (E-01)
- Registry changes made in this phase: none
