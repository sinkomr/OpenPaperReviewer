# Group D: Planar Hall effect, AMR and channel decomposition

Re-read before writing: pp. 9–11, Eq. 2, Methods Eqs. 8–12 (pp. 16–17), SI-3, Fig. 3 (panels a, e, f re-rendered at 220 dpi), Fig. 2a,c, Fig. 4b.

Values read from the figures at 9 T, 5 K (reading accuracy about ±0.5 µΩ cm for C12, ±1 µΩ cm for C6):
- C12, Fig. 3a: ρxx(ϕ = 0) ≈ 1759, ρxx(ϕ = 90°) ≈ 1762 µΩ cm (peak-to-peak ≈ 3); planar-Hall component of ρxy peak-to-peak ≈ 16 µΩ cm (≈ ±8). Fig. 3f: ρ0 ≈ 1784, ρϕ=90 ≈ 1762, ρϕ=0 ≈ 1754 µΩ cm. Fig. 3c: Δρxy ≈ 8 µΩ cm.
- C6, Fig. 3e: ρ0 ≈ 3698, ρϕ=90 ≈ 3681, ρϕ=0 ≈ 3662 µΩ cm; Fig. 3c: Δρxy ≈ 18.6 µΩ cm. Fig. 2a: MR at θ = 0, 9 T ≈ −0.35 %.
- C0, Fig. 3b: ρxx(ϕ = 0) ≈ 64.7, ρxx(ϕ = 90°) ≈ 68.2 mΩ cm; Fig. 3d: Δρxx ≈ 3.4, Δρxy ≈ 0.15 mΩ cm. Fig. 3g: ρϕ=0 ≈ ρϕ=90 ≈ 68 mΩ cm.

### D-01: PHE-dominated CGeSn versus AMR-dominated C0

**Claim (verbatim).** "For the reference alloy C0 (Fig. 3(b), bottom panel), the transport is overwhelmingly AMR-dominated, with ∆ρxx exceeding ∆ρxy by more than a factor of twenty at 9 T (Fig. 3(d)). In contrast, all CGeSn alloys exhibit a PHE-dominated response, with ∆ρxy exceeding ∆ρxx by factors of 1.2-2.7" (p. 10)

**Internal evidence.** C0: 3.4/0.15 ≈ 23 (Fig. 3d). C12: 8/3 ≈ 2.7 (Fig. 3c and 3a; also Fig. 4b at 5 K). The other CGeSn films' AMR amplitudes are not shown, so the 1.2 end of the range cannot be checked. The PHE amplitude convention is inconsistent: the C12 planar-Hall component in Fig. 3a spans ≈ 16 µΩ cm peak to peak, and under Eq. 2 the peak-to-peak value of ρxy equals Δρxy; the reported Δρxy (≈ 8) is half of that, whereas Δρxx is reported as the full peak-to-peak of ρxx. On the Eq. 2 convention the C12 ratio would be ≈ 16/3 ≈ 5. Either way ρxy's planar component exceeds ρxx's anisotropy in C12, and the opposite holds in C0.

**Literature.** Under the anomaly theory the two amplitudes are the same quantity, Δρ = ρ⊥ − ρ∥ [C-001, C-002]. The inequality is the observation; what it means is D-02.

**Alternatives.** Measurement artefacts that scale ρxy and ρxx differently (geometric conversion: ρxy uses thickness only, ρxx also uses w/L; Hall-probe misalignment; inhomogeneous current) are not discussed (P-18).

**Standard practice.** P-18, P-19, P-32: the conversion factors and the amplitude definition should be stated.

**Strongest reading.** As written for C12 and C0 (ratio ≈ 2.7 or larger in C12, ≈ 1/23 in C0); the values for C6 and C18 are not shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–d; Fig. 4b

### D-02: PHE dominance shows carbon suppresses orbital MR and promotes unconventional transport

**Claim (verbatim).** "This systematic transition from AMR-dominated to PHE-dominated transport demonstrates that carbon incorporation strongly suppresses the conventional orbital magnetoresistance while promoting the unconventional anisotropic transport related to the observed NLMR." (p. 10)

**Internal evidence.** Orbital MR is indeed much weaker in the carbon films (Fig. 2c: out-of-plane MR 15 → 5 %), consistent with their lower Hall mobility (B-02). The second half does not follow. For any in-plane resistivity tensor rotated in the plane (the paper's own SI-3 derivation, Eqs. S13–S14), Δρxx and Δρxy are the same number; the paper says so in Eq. 12. A PHE larger than the AMR by 2.7× (or ≈ 5× on the Eq. 2 convention) is therefore outside the model used to interpret it, and the ratio keeps falling smoothly to ≈ 0.45 at 200 K (Fig. 4b), i.e. it also departs from unity on the other side, where the paper attributes the response to ordinary scattering.

**Literature.** The anomaly theories cited give equal amplitudes [C-001, C-002]; Liang et al. find that in the anomaly regime the parametric contours expand "roughly isotropically" [C-003]. None gives PHE ≫ AMR as an anomaly signature.

**Alternatives.** Unequal amplitudes point to something outside a uniform in-plane tensor: a geometry or conversion factor, contact misalignment, a non-uniform current path, or crystalline (cubic) anisotropy that makes the response depend on current direction relative to the crystal axes. Each would act on both C0 and CGeSn, but differently with resistivity and carrier density.

**Standard practice.** P-32: the inequality should be explained before it is interpreted.

**Strongest reading.** Carbon films have much weaker orbital MR, consistent with their lower mobility; the PHE/AMR ratio differs between C0 and C12, but its departure from unity is not explained and is not an anomaly signature.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 12, SI-3 Eqs. S13–S14, Fig. 4b; C-001; C-002; C-003
- **Would settle it:** an explanation of Δρxy ≠ Δρxx, for example the same angular measurement on a second contact pair or a second current direction relative to the crystal axes.

### D-03: PHE field dependence B² → B → saturation

**Claim (verbatim).** "The magnetic field dependence of the PHE exhibits the characteristic evolution expected for chiral-anomaly transport (Fig. 3(c)). The response evolves from a quadratic low-field dependence (weak coupling), through an intermediate approximately linear regime, toward high-field saturation (strong coupling)" (p. 10)

**Internal evidence.** Fig. 3c: C6 Δρxy ≈ 0.5, 2, 4, 6.3, 9.2, 12, 14.5, 16.8, 18.6 µΩ cm at 1–9 T. Low-field rise is superlinear on three or four points; increments fall from ≈ 2.9 to ≈ 1.8 µΩ cm per tesla above 5 T, a mild sublinearity, not a saturation. The strong-coupling fit line is labelled "B⁻¹", which is not a saturating form for an amplitude. C12 is quadratic then linear, with no saturation (the paper says so).

**Literature.** Burkov's anomaly theory gives a small B² correction at weak field and a Δρ that approaches its maximum at strong field [C-001]. A low-field B² rise is also what any orbital or anisotropic MR gives at µB < 1 (µB ≈ 0.45 at 9 T for C6), so the B² and linear segments are not specific.

**Strongest reading.** The PHE amplitude grows as roughly B² below ≈ 4 T and roughly linearly above, with a mild sublinear bend in C6 above 6 T; saturation is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-001
- **Would settle it:** PHE amplitudes to fields where a plateau can be seen, with uncertainties.

### D-04: C6 "clearly approaches" saturation because of a longer chiral diffusion length

**Claim (verbatim).** "Although the available magnetic field range is insufficient to reach complete saturation in C12, the C6 alloy clearly approaches this regime. The differing saturation behavior of C6 and C12 is consistent with the relation lc ∝ √τc … The earlier onset of saturation in C6 therefore suggests a longer chiral diffusion length, consistent with its lower alloy disorder." (pp. 10–11)

**Internal evidence.** As in D-03, C6 shows only a mild bend, not a clear approach to saturation. C6 has less carbon but slightly more Sn than C12 (Table 1), so "lower alloy disorder" is not measured; it does have higher Hall mobility (495 vs 299 cm²/Vs), which would make any field-dependent term bend earlier, anomaly or not.

**Strongest reading.** The C6 PHE grows slightly sublinearly above 6 T, C12's does not; no chiral diffusion length is extracted or compared.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 3c; Table 1; Table 2
- **Would settle it:** fits of the PHE field dependence to the anomaly model giving lc for each film, with uncertainties.

### D-05: PHE comparable to topological semimetals and orders of magnitude above ferromagnets

**Claim (verbatim).** "Equally noteworthy, the magnitude of the PHE observed in CGeSn is comparable to that reported for established topological semimetals, while exceeding by several orders of magnitude the values expected from spin dependent scattering in ferromagnetic systems [54]." (p. 10)

**Internal evidence.** No numbers are given. From Fig. 3: Δρxy/ρ ≈ 8/1784 ≈ 0.45 % (C12) and ≈ 18.6/3698 ≈ 0.50 % (C6) at 9 T.

**Literature.** The source cited [54] lists experimental AMR ratios Δρ/ρ for ferromagnets from ≈ 0.12 % to ≈ 2.2 % (Ni) and up to ≈ 4–7 % (Fe4N at 4 K) [C-005]: the same range as CGeSn, not several orders of magnitude below. Topological semimetals show far larger anisotropies: in Na3Bi the jetting-corrected ρxx falls by a factor 10.9 between 0 and 10 T [C-003]. So the CGeSn PHE is not "comparable" to that either in relative terms.

**Strongest reading.** The CGeSn planar anisotropy (≈ 0.5 % at 9 T) is of the same order as ferromagnetic AMR ratios and much smaller, relatively, than in Na3Bi.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a,c,e,f; C-005; C-003
- **Would settle it:** a table of normalized PHE amplitudes (Δρxy/ρ) for CGeSn and the compared materials.

### D-06: Observations rule out conventional magnetic mechanisms

**Claim (verbatim).** "Together, these observations strongly support a common transport phenomenology while effectively ruling out conventional magnetic mechanisms as the origin of the observed response." (p. 10)

**Internal evidence.** The magnitude argument fails (D-05). The independent argument that no magnetic elements were introduced (SI-4.4) is reasonable for an RPCVD group-IV film grown from Ge2H6, SnCl4 and CBr4, but no impurity analysis is shown (F-04). "Common transport phenomenology" depends on G-02.

**Strongest reading.** A magnetic origin is unlikely because no magnetic species are used in growth; the observations offered do not themselves rule it out.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; SI-4.4; C-005
- **Would settle it:** SIMS limits for transition-metal and rare-earth impurities in the films.

### D-07: The parallel channel falls below ρ0, directly demonstrating an anomaly-type enhancement

**Claim (verbatim).** "Once the WAL contribution is overcome, ρϕ=0 decreases below ρ0 , directly demonstrating that transport in the semiclassical regime is governed by an enhancement of conductivity in the parallel channel, a stringent transport signature expected of the chiral-anomaly." (p. 11)

**Internal evidence.** The plotted ρϕ=0 is not measured directly: it is reconstructed from the fitted amplitudes (Methods p. 17); its values match ρϕ=90 − Δρxy, i.e. it is built from the PHE amplitude, as the text notes ("closely follows that of the PHE"). The directly measured ρxx at ϕ = 0 differs from it: C12, 1759 (Fig. 3a) vs 1754 µΩ cm (Fig. 3f); C6, 9 T MR ≈ −0.35 % (Fig. 2a, i.e. ≈ 3685 µΩ cm) vs ρϕ=0 ≈ 3662 µΩ cm (−0.97 %, Fig. 3e). In the direct data, both in-plane directions fall below ρ0 by similar amounts: C12 −1.4 % (ϕ = 0) and −1.2 % (ϕ = 90°), so ≈ 85–90 % of the longitudinal NLMR is also present with B ⊥ I. For C6 the directly measured ϕ = 0 drop (−0.35 %, Fig. 2a) is, if anything, smaller than the orthogonal-channel drop (−0.46 %, Fig. 3e) — a cross-figure inconsistency the paper does not address (Medium confidence, since Fig. 2 and Fig. 3 may come from different runs).

**Literature.** The anomaly theories cited put the enhancement in the parallel channel with ρ⊥ unchanged [C-001, C-002]; in Na3Bi the anomaly regime shows ρ∥ falling while ρ⊥ rises [C-003]; in TaAs no NLMR appears with B ⊥ I [C-006].

**Alternatives.** An in-plane, ϕ-independent negative MR (see C-04) gives ρϕ=0 < ρ0 without any anomaly; the cos²ϕ part that would carry an anomaly signature is ≈ 3 µΩ cm (0.17 %) in C12.

**Standard practice.** P-2, P-12, P-16: the decomposition should be checked against the directly measured ρxx(ϕ = 0), and the anomaly part should be the cos²ϕ part.

**Strongest reading.** At 5 K and 9 T the resistivity of the carbon films for in-plane B ∥ I lies below ρ0; so does that for in-plane B ⊥ I, by nearly as much. The anisotropic part is small (≈ 0.2 % in C12 by the direct ρxx data).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3e, 3f; Fig. 2a; Methods p. 17; C-001; C-003
- **Would settle it:** directly measured ρxx at ϕ = 0 and ϕ = 90° versus B for each film, plotted with ρ0.

### D-08: The orthogonal channel should stay at ρ0 because the in-plane Lorentz force vanishes

**Claim (verbatim).** "For an ideal planar measurement, the orthogonal channel is expected to remain equal to ρ0 at finite magnetic fields because the Lorentz force within the plane vanishes." (p. 11)

**Internal evidence.** The films are ≈ 300 nm thick and three-dimensional for transport (the paper's SI-4.5 gives a mean free path ≈ 9 nm and stresses 3D behaviour). With B in the plane and perpendicular to I, the Lorentz force on carriers moving along I points out of the plane; in a film many mean free paths thick this produces the ordinary transverse orbital MR, the same in kind as for an out-of-plane field. The paper's own out-of-plane data show that transverse orbital MR is +5 to +15 % at 9 T in these films (Fig. 2c). For an isotropic 3D conductor, in-plane B ⊥ I and out-of-plane B ⊥ I are equivalent transverse geometries.

**Literature.** In Na3Bi measured with B ⊥ J in the plane of the sample, ρbb rises with field; for compensated Bi it rises as B² without saturation [C-003].

**Alternatives.** The statement would hold for a strictly two-dimensional conductor; these films are not.

**Strongest reading.** None; for these 3D films an in-plane field perpendicular to the current gives transverse orbital MR, so the orthogonal channel is expected to rise above ρ0.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c; SI-4.5 p. 27; C-003
- **Would settle it:** the authors' estimate of in-plane transverse orbital MR for a 300 nm film with their mobility and mean free path.

### D-09: Simultaneous enhancement of both channels, a first report

**Claim (verbatim).** "Accordingly, ρϕ=90 is also observed to decrease with increasing magnetic field, although considerably more weakly than the parallel channel (Fig. 3(e,f)). The simultaneous enhancement of both transport channels, dominated by the parallel conductivity as expected for chiral-anomaly transport, has not, to our knowledge, been reported previously" (p. 11)

**Internal evidence.** ρϕ=90 does decrease (C12 −1.2 %, C6 −0.46 % at 9 T). "Considerably more weakly than the parallel channel" holds only for the reconstructed ρϕ=0; in the direct C12 data the two differ by 0.17 % of ρ out of a ≈ 1.3 % drop (D-07). The interpretation rests on D-08, which does not hold: a transverse in-plane field should raise ρ⊥, so a falling ρ⊥ points to a mechanism other than the one theory places in the parallel channel.

**Literature.** The Berry-curvature orthogonal-channel enhancement is attributed to [8] (not read). Anomaly theories [C-001, C-002] and experiments [C-003, C-006] show ρ⊥ unchanged or rising; a negative MR of nearly equal size for B ∥ I and B ⊥ I is not the anomaly pattern.

**Alternatives.** An isotropic in-plane negative MR (C-04) explains both channels decreasing by similar amounts.

**Strongest reading.** In these films, at 5 K, both in-plane channels show negative MR of similar size; this is an unusual observation, but not evidence of an anomaly-dominated response.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-08
- **Basis:** paper: Fig. 3a, 3e, 3f; C-001; C-003; C-006
- **Would settle it:** direct ρxx(ϕ) versus B together with an estimate of the expected transverse orbital MR, showing the cos²ϕ part separately from the ϕ-independent part.

### D-10: In C0 the two channels barely separate

**Claim (verbatim).** "In contrast, the reference alloy (C0) exhibits only a negligible separation between the two channels, both of which increase monotonically with magnetic field (Fig. 3(g)), fully consistent with conventional magnetoresistance [55]." (p. 11)

**Internal evidence.** Fig. 3g shows ρϕ=0 ≈ ρϕ=90 ≈ 68 mΩ cm at 9 T. But at 9 T Fig. 3b shows the measured ρxx of C0 at ϕ = 0 ≈ 64.7 mΩ cm and at ϕ = 90° ≈ 68.2 mΩ cm, and Fig. 3d gives Δρxx ≈ 3.4 mΩ cm: a 5 % separation, larger in relative terms than in any carbon film. Fig. 3g's "parallel" channel is reconstructed from the small C0 PHE amplitude (Δρxy ≈ 0.15 mΩ cm), not from the measured ρxx(ϕ = 0). The paper's own data are inconsistent with "negligible separation".

**Strongest reading.** Both C0 channels rise with field; their measured separation at 9 T is ≈ 3.4 mΩ cm (≈ 5 %), with ρϕ=0 below ρϕ=90.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, 3d, 3g
- **Would settle it:** plotting the directly measured ρxx(ϕ = 0) and ρxx(ϕ = 90°) of C0 versus B.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-07, D-08, D-09
- Registry changes made in this phase: none
