# Group D: Field dependence and mechanism

### D-01: Loop area changes with temperature and sample

**Check.** Fig. 3 shows this. At 55 K both film loops are nearly closed and unsaturated at ±2 kOe, so their 'area' is that of a minor loop.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 3.

### D-02: Loop area measures Berry curvature

**Claim (verbatim).** "The Nernst loop area is sensitive to the strength of the Berry curvature near the Fermi level, which in turn depends on the material's electronic structure and magnetization[63]." (p. 4)

**Internal evidence.** No derivation is given.

**Literature.** Ref. [63] (read as arXiv:1111.6734) studies the scaling of the anomalous Hall resistivity with resistivity; it contains no Nernst measurement and no loop-area argument [C-017].

**Alternatives.** Loop area is coercive field times amplitude; coercivity is set by domain nucleation and pinning, which depend on thickness, defects and temperature, not on Berry curvature.

**Standard practice.** Use the saturated coefficient, not the area (P-23, P-24).

**Strongest reading.** The saturated amplitude depends on electronic structure and M; the area does not measure Berry curvature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-017; paper: p. 4
- **Would settle it:** A derivation, or data separating amplitude from coercivity.
- **Summary:** The cited work does not say it, and coercivity dominates loop area.

### D-03: Slab Nernst scales with M

**Claim (verbatim).** "In the SRO slab, the Nernst response is observed to scale directly with magnetization at both 145K and 55K" (p. 4, Fig. 4a,b)

**Internal evidence.** At 145 K the normalised loops nearly coincide. At 55 K the coercive fields are about 0.8 kOe (V) and 1.05 kOe (M), and the branches are visibly separated.

**Literature.** None.

**Alternatives.** Temperature offset between the two measurements, since 10 K is applied during the Nernst run and the T label is not defined.

**Standard practice.** Plot V against M point by point with matched temperature.

**Strongest reading.** Close agreement at 145 K; only approximate at 55 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b
- **Would settle it:** V against M at matched temperature and history.
- **Summary:** At 55 K the coercivities differ by about 25%.

### D-04: Slab dominated by skew scattering

**Claim (verbatim).** "indicating that it is predominantly governed by extrinsic skew scattering." (p. 4)

**Internal evidence.** The only evidence is that V(H) follows M(H) at fixed T. Logic: at fixed T, every anomalous mechanism (intrinsic, side jump, skew) reverses with the magnetization of the domains, so following M(H) cannot tell them apart. Separation needs σxy or αxy against σxx or ρ.

**Literature.** Estimate from Fig. 1a: slab ρ ≈ 850 µΩcm at 145 K and about 400 at 55 K, so σxx ≈ 1–3×10³ S/cm. Ref. [57] places skew-dominated behaviour in very clean metals (σxx about 10⁶ S/cm) and treats σxx below 10⁴ as the dirty regime [C-001]. Ref. [63] finds the linear-in-ρ (skew) term expected only at high conductivity [C-017].

**Alternatives.** Intrinsic or side-jump contributions (not excluded); pellet porosity affects ρ but not by the orders needed.

**Standard practice.** Measure AHE, ρxx, Sxx and decompose (P-24).

**Strongest reading.** The slab's signal is tied to its magnetization; its mechanism is undetermined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 1a; C-001; C-017
- **Would settle it:** αxy and σxy against σxx across temperature.
- **Summary:** Following M(H) does not identify skew scattering.

### D-05: 800 nm film: skew scattering at 145 K

**Claim (verbatim).** "At 145 K, the SRO 800 nm thin film shows a clear scaling between the Nernst loop and the magnetization, indicating that skew scattering dominates" (p. 4, Fig. 4c)

**Internal evidence.** The loops agree well. The inference has the same gap as D-04: overlap with M(H) is expected for any anomalous mechanism.

**Literature.** As for D-04, the film's σxx (about 4×10³ S/cm at 145 K, from ρ ≈ 240 µΩcm) is outside the clean regime where skew scattering dominates [C-001].

**Alternatives.** Intrinsic or side-jump response.

**Standard practice.** Scaling with σxx (P-24).

**Strongest reading.** At 145 K the signal follows M(H).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c; C-001
- **Would settle it:** Decomposition of αxy against ρxx.
- **Summary:** The overlap does not discriminate mechanisms.

### D-06: 10 nm film deviates from M

**Claim (verbatim).** "the SRO 10nm thin film deviates from the magnetization behavior at both temperatures." (p. 4, Fig. 4e,f)

**Internal evidence.** Large difference at 145 K: coercivity about 0.55 kOe (V) against about 0.1 kOe (M). Smaller difference in shape at 55 K. 145 K is above the film's quoted Tc of 142 K, yet Fig. 3a shows a remanent loop there.

**Literature.** None.

**Alternatives.** A film temperature during the Nernst run below the label (10 K applied), or different field direction for M, would produce such a mismatch.

**Standard practice.** Both measurements with the same field direction and film temperature (P-5).

**Strongest reading.** As plotted, the two loops differ. Whether they were taken at the same film temperature and field direction is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 4e,f
- **Summary:** The plotted loops differ.

### D-07: Variation implies intrinsic contribution only

**Claim (verbatim).** "suggests that this type of ANE behavior occurs only when the intrinsic momentum-space Berry curvature contributes." (p. 4)

**Internal evidence.** Only a difference in shape or area between V(H) and M(H) is shown.

**Literature.** Ref. [64] (read as arXiv:1806.06753) shows a large ANE in Co2MnGa beyond the magnitude expected from magnetization scaling; it does not show that loop mismatch implies an intrinsic origin [C-018].

**Alternatives.** Mismatched temperature or field direction, ordinary Nernst signal, unsaturated minor loops, domain states differing between runs.

**Standard practice.** Saturating fields, matched M, ordinary-term subtraction (P-23).

**Strongest reading.** A mismatch is a reason to investigate, not a signature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: p. 4; C-018
- **Would settle it:** Saturated, decomposed data at matched conditions.
- **Summary:** No step from mismatch to Berry curvature.

### D-08: 800 nm at 55 K: intrinsic, possibly topological

**Claim (verbatim).** "The anomalous behavior observed at 55K in the SRO 800nm thin film—both relative to its magnetization and in comparison with the SRO 10nm thin film at the same temperature—suggests an intrinsic Berry-curvature contribution, possibly of topological origin." (pp. 4–5, Figs. 3d, 4d)

**Internal evidence.** At 55 K the 800 nm signal is linear in H with almost no hysteresis, reaching about 5.5 nV mm⁻¹ K⁻¹ at 2 kOe, about 7% of its 145 K value. M(H) in the same field range is open with coercivity about 1 kOe (Fig. 4d). Neither curve is saturated. Normalising both to their 2 kOe values hides this. Compared with the 10 nm film (Fig. 3d) the difference is mainly in amplitude (5.5 against 3).

**Literature.** Ref. [66] (abstract) concerns the anomalous Hall effect of the kagome metal Fe3Sn [C-022] and gives no test for these films. The paper itself says the topological origin needs further study.

**Alternatives.** (i) An odd, linear-in-H term from the ordinary Nernst effect or reversible moment rotation, with the hysteretic domains barely moved because of a different cooling history than in the M run; (ii) M measured along a different direction from the Nernst field; (iii) film temperature differing under the 10 K drive. Each gives the observation without topology; none is excluded.

**Standard practice.** Fields above the anisotropy field, ordinary-term removal, identical history, and AHE data (P-11, P-23).

**Strongest reading.** At 55 K and ±2 kOe the 800 nm transverse voltage is a nearly linear function of field.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3d, 4d, pp. 4–5
- **Would settle it:** High-field Nernst and M loops at 55 K on one film with one protocol.
- **Summary:** A small linear minor loop has ordinary explanations.

### D-10: Differences due to uniaxial vs planar anisotropy

**Claim (verbatim).** "can be attributed to their distinct magnetic anisotropies—uniaxial in the SRO 800nm film and planar in the 10nm film." (p. 5)

**Internal evidence.** No measurement along a second direction is shown for either film, so neither 'uniaxial' nor 'planar' is observed.

**Literature.** Easy-plane order is reported for coherent trigonal films on SrTiO3(111) (ref. [28]) [C-007]; the 10 nm film on sapphire is not shown to be in that state.

**Alternatives.** Thickness-dependent coercivity, defects, grain structure, strain, and measurement temperature.

**Standard practice.** In-plane and out-of-plane M(H), angle dependence (P-26).

**Strongest reading.** The two films behave differently; the anisotropy of each is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** M(H) and torque for both films along in-plane and normal directions.
- **Summary:** Anisotropy of neither film was measured.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-07, D-08, D-10
- Registry changes made in this phase: none
