# Group B: Resistivity and magnetoresistance

Re-read before this group: Sec. III.B, Fig. 2 (rendered at 220 dpi; curves digitized by colour from the legend), SI S2 and Fig. S2.

Digitized values used below (Fig. 2(a): rho at 0, 3, 8 T; Fig. 2(b): isothermal TMR):

| T | rho(0 T) | rho(3 T) | rho(8 T) | TMR at 3 T implied by Fig. 2(a) | TMR at 3 T in Fig. 2(b) | TMR at 8 T implied by Fig. 2(a) | TMR at 8 T in Fig. 2(b) |
|---|---|---|---|---|---|---|---|
| 20 K | 8.02 | 7.53 | 6.14 mOhm cm | -6% | -7% | -23% | -28% |
| 30 K | 8.32 | 7.97 | 7.02 | -4% | -5% | -16% | -25% |
| 50 K | 8.15 | 8.08 | 7.92 | -1% | -3.5% | -3% | -12.5% |
| 100 K | 6.60 | 7.34 | 7.42 | +11% | +0.4% | +12% | +1.0% |
| 300 K | 4.54 | 4.68 | 4.93 | +3% | +1.7% | +9% | +8.4% |

Field of the MR minimum at 2 K (Fig. 2(b),(c)): TMR minimum about -10.7% near 4.5 T; LMR minimum about +1.4% near 2.5-3 T; at 2.5 K the LMR minimum is -16% near 3.5 T.

### B-01: Zero-field rho(T)

**Check.** Fig. 2(a) shows rho rising from 4.5 mOhm cm at 300 K to a maximum of 8.4 mOhm cm near 35 K and falling to about 4.4 mOhm cm at 2 K; the transport sigma_dc in Fig. 5(a) is consistent with these values (0.22 and 0.12 x 10^3 S/cm). The maximum is nearer 35 K than 30 K (Fig. 5(a) puts the minimum of sigma_dc at 35 K), a difference that changes nothing.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: "Semiconductor-like" resistivity

**Claim (verbatim).** "The electrical resistivity exhibits semiconductor-like behavior" (Abstract)

**Internal evidence.** rho rises on cooling only between 300 and 35 K, by a factor of 1.8, and then falls by a factor of about 2 down to 2 K (Fig. 2(a)); the body text describes the low-temperature part as "metallic transport associated with small Fermi pockets" (Sec. III.B). No activation energy is extracted. The optical data show a Drude term at all temperatures (Fig. 4(b), 5).

**Literature.** For HoPdBi, a similar rho(T) was decomposed into metallic and activated channels with a fitted gap [C-003]; that analysis is not done here.

**Alternatives.** A weakly temperature-dependent carrier density with temperature-dependent scattering (CEF scattering is invoked in Sec. III.B) can also give a resistivity that rises on cooling without a gap.

**Standard practice.** An activation fit or a two-channel fit if a gap is claimed from transport (P-14).

**Strongest reading.** rho(T) is semiconductor-like above about 35 K and metallic below; the abstract's unqualified wording drops the low-temperature metallic regime.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); Sec. III.B
- **Would settle it:** an activation or two-channel fit of rho(T) above 35 K, with the gap and its uncertainty.

### B-03: Field effect on rho(T)

**Claim (verbatim).** "Application of magnetic field does not significantly modify the overall shape of ρ(T), although the position of the broad maximum shifts to higher temperatures." (Sec. III.B, Fig. 2(a))

**Internal evidence.** The description matches Fig. 2(a) itself. But the in-field curves cannot be reconciled with the isothermal field sweeps of Fig. 2(b), measured in the same stated geometry (I perpendicular to B || [001]): at 100 K Fig. 2(a) implies a TMR of +11-12% at 3 and 8 T, while Fig. 2(b) gives +0.4% and +1.0%; at 50 K the 8 T curve implies -3% against -12.5% (table above). They agree at 20 K and 300 K. Between 100 and 200 K the 0 T curve lies 0.6-1.3 mOhm cm below both in-field curves (an implied MR of +14-19%), which no isotherm in Fig. 2(b) shows. The shift of the maximum is therefore not corroborated by the isotherms. The paper does not state whether Fig. 2(a) and 2(b) come from the same crystal and contacts (P-20).

**Literature.** Not needed.

**Alternatives.** Different crystals or contact configurations for the two panels; a thermal-history or temperature-lag effect in the in-field sweeps; a mislabelled curve. Nothing in the paper decides.

**Standard practice.** The rho(T, B) curves and the isotherms should give the same MR at the same (T, B) (P-16, P-17).

**Strongest reading.** In the measurement of Fig. 2(a), fields of 3 and 8 T leave the overall shape of rho(T) unchanged; the size and the shift of the maximum are not consistent with Fig. 2(b) above about 30 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a) versus Fig. 2(b) at 50 and 100 K
- **Would settle it:** a statement of sample and contacts for each panel, and rho(T) at 3 and 8 T re-measured on the crystal used for the isotherms.

### B-04: MR maximum near 1 T and upturn "above approximately 4 T"

**Claim (verbatim).** "Near the antiferromagnetic ordering temperature, both transverse and longitudinal magnetoresistance initially increase … attain a maximum around 1 T. … the magnetoresistance decreases. Interestingly, this trend changes above approximately 4 T, where the resistivity starts to increase again with the magnetic field." (Sec. III.B, Fig. 2(b),(c))

**Internal evidence.** At 2 K the TMR peaks at +13% near 0.7-1 T and has its minimum near 4.5 T; the LMR peaks at +9% near 1 T but turns up already near 2.5-3 T. At 2.5 K (LMR) the minimum is at 3.5 T; at 4 K (TMR) there is no upturn but a plateau from 5 to 9 T. The low-field maximum and the decrease hold. "Approximately 4 T" fits the 2 K TMR; for the LMR, the upturn begins about 1.5 T lower, close to where the heat capacity shows the AFM state being suppressed (3-5 T, A-09). The 2 K and 2.5 K LMR curves differ by over 30 percentage points at 9 T (+27% against -7%), so the result is very sensitive to temperature near TN; temperature stability is not reported.

**Literature.** Not needed.

**Alternatives.** Not applicable to an observation; the field values are read from the figures.

**Standard practice.** State the field of the minimum for each geometry and temperature, with the temperature stability (P-16, P-18).

**Strongest reading.** At 2 K both MRs peak near 1 T and then fall; the resistivity turns up again above about 4.5 T (TMR) and 2.5-3 T (LMR).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b),(c), 2 K and 2.5 K curves
- **Would settle it:** dR/dB curves at 2 K for both geometries with the field of the minimum and the temperature stability stated.

### B-05: Sign of TMR and LMR at 2 K

**Check.** At 2 K the TMR is positive below about 2.3 T and negative from there to 9 T (-4% at 9 T); "remains negative up to 9 T" reads as describing the high-field branch. The 2 K LMR stays positive (minimum +1.4%) and reaches +27% at 9 T, matching "nearly 30%".

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: Temperature evolution and orbital MR at 300 K

**Check.** Fig. 2(b),(c): the negative MR shrinks from about -28% (4-30 K) to -14% (50 K) and +2% (100 K); at 300 K the TMR is positive, roughly quadratic and reaches +10% at 9 T without saturating. Consistent with the text.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: Weak antilocalization

**Claim (verbatim).** "The low-field magnetoconductivity exhibits a cusp-like behavior similar to that reported in several rare-earth HHs and can be attributed to the weak antilocalization effect (WAL)." (Sec. III.B; SI S2, Fig. S2)

**Internal evidence.** Fig. S2 fits the HLN formula to Delta sigma_xx^L at 2, 4, 8 and 15 K using five field points (0, 0.1, 0.2, 0.3, 0.4 T), four of them non-zero, for two parameters per curve; at 0.1 T spacing a cusp cannot be told from a rounded minimum. The prefactor "of the order of 10^6" is described as the "number of active conduction channels" but is not dimensionless in a fit to a bulk conductivity in Ohm^-1 m^-1. The same low-field positive MR, rising to +13% near 1 T, persists to 20-30 K (Fig. 2(b)) and coincides at 2 K with the metamagnetic anomaly at 0.8 T (A-05).

**Literature.** The cited works say the HLN theory was developed for two-dimensional sheets and report bulk prefactors far above the 2D value: about 10^6 m^-1 for TmPdSb [C-004] and of order 10^4 for HoPdBi [C-003]. They support that the practice is used, not that it identifies WAL in a bulk crystal.

**Alternatives.** (i) Field-induced changes of magnetic order or domains (metamagnetism at 0.8 T); (ii) classical multiband MR, which grows quickly at low field for carriers with mobilities of 4000-5000 cm^2 V^-1 s^-1 (C-05: mu B = 0.2 at 0.4 T); (iii) suppression of spin-fluctuation scattering of the opposite sign. None is excluded.

**Standard practice.** Dense low-field data, a 3D localization formula, the angle dependence, and a nonmagnetic analogue (P-8, P-11, P-28).

**Strongest reading.** A sharp positive low-field MR is present; its HLN fit is possible but does not single out WAL.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2; Fig. 2(b); Fig. 1(c) inset; C-004; C-003
- **Would settle it:** densely sampled low-field MR at several field angles and temperatures on DyPtSb and on a nonmagnetic analogue (LuPtSb or YPtSb), fitted with a 3D model.

### B-08: Chiral anomaly unlikely

**Check.** Negative MR of comparable size appears in both geometries at 4-50 K (Fig. 2(b),(c)), whereas chiral-anomaly MR is negative only for B parallel to I; the inference is sound and conservative.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-09: High-field upturn implies Fermi-surface modification

**Claim (verbatim).** "the high-field upturn of the magnetoresistance above about 4 T is somewhat unexpected because spin-disorder scattering should be substantially reduced once the moments become polarized. This behavior suggests a modification of Fermi surface in the AFM state … [43, 44]." (Sec. III.B, p. 5)

**Internal evidence.** The upturn appears only at 2 K, at fields where the heat capacity shows the AFM state being suppressed (3-5 T, A-09). No quantum oscillations, no Fermi-surface calculation in field and no Hall change at this field are shown.

**Literature.** [43] and [44] do discuss Fermi-surface rearrangement as a possible cause of MR features near metamagnetic transitions in NdAlGe and EuAg4Sb2, and both say it is not demonstrated ([43]: quantum oscillations were not observed, so the scenario could not be validated) [C-005], [C-006]. They support "previously discussed", not the inference.

**Alternatives.** Once spin-disorder scattering is saturated, ordinary orbital MR, which is positive and grows as (mu B)^2, takes over; with the paper's own mobilities of 3900-4600 cm^2 V^-1 s^-1 (C-05), mu B is about 4 at 9 T, so a positive high-field contribution is expected, not unexpected. This explains the TMR upturn; it explains the larger LMR upturn less well (B parallel to I), which leaves room for something else, such as current jetting, misalignment or a change in magnetic scattering at the phase boundary. Nothing in the paper excludes these.

**Standard practice.** Separate the orbital contribution (for example by Kohler scaling or a two-band fit of sigma_xx(B) and sigma_xy(B) together) before invoking a Fermi-surface change (P-8, P-24).

**Strongest reading.** The MR turns up at fields where the AFM state is suppressed; its cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b),(c); Fig. 1(d) inset; SI S3 mobilities; C-005; C-006
- **Would settle it:** quantum oscillations, or a joint multiband fit of sigma_xx(B) and sigma_xy(B) at 2 K across 3-6 T, showing a change in carrier parameters at the field of the upturn.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04 (D-07), B-09 (G-02)
- Registry changes made in this phase: none
