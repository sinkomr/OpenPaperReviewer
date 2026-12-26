# Group D: Transport and calibration

Re-read before this group: Sec II.III pp.20–25, Figs 14–18 (extracted images at full resolution), Table 1.

### D-01: Hall-sensor calibration of the applied field

**Claim (verbatim).** "A micro-Hall sensor with ten transverse voltage bridges (5.0 × 0.2 × 0.01 mm³) was used to calibrate the magnetic field actually applied to the sample." (Abstract)

**Internal evidence.** What is described is a check of the PPMS magnet's residual field at nominal zero: two readings, 0.19 and 0.23 Oe, mean 0.21 Oe (p.20; arithmetic correct), to be subtracted. Not given: the Hall sensor's own calibration (reference field, sensitivity, offset, temperature dependence), any uncertainty, calibration at non-zero fields, whether the residual field was measured after the high-field (≥ 1 T) excursions that precede the low-field I–V runs, and any equivalent correction for the MPMS used for M(H) loops (B-07). The "experimental calibration data … can be found elsewhere or at the supplementary material section" is not supplied (P-3, P-5).

**Literature.** None opened (no benchmark source reachable for magnet remanence; an unverified judgement).

**Alternatives.** Remanent fields after high-field operation of superconducting magnets are typically much larger than 0.2 Oe; if present during the Ic(H) runs, they shift the zero of the oscillation pattern.

**Strongest reading.** The residual field of the PPMS magnet at nominal zero was measured as ≈ 0.2 Oe on two occasions.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec II.III p.20, p.24
- **Would settle it:** the sensor calibration and the field-correction record for each Ic(H) and M(H) run.

### D-02: resistive onset 8.2 K

**Check.** Fig 14b shows R(T) at H = 0 leaving a plateau of 1.562–1.563×10⁻⁴ Ω, with first clear drop between 8.2 and 8.0 K, consistent with the labelled onset; the onset criterion is not stated, and the plateau scatter is comparable to the first step. The same label appears in Figs 14a, 15a, 15b. Accepted as an observation (its meaning is B-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: no anisotropy in R(T, H, θ)

**Claim (verbatim).** "The most important new information which we can draw from the measures (confirmedby the structural analysis by scanning electron microscopy) of the figures 14 and 15 is that there is no evidenceof granular anisotropy in the magneto transportR dc ( V , H ,T , θ )properties of the sample Cu20wt%Nb." (Sec II.III, p.21)

**Internal evidence.** Figs 14a (0°), 15a (45°), 15b (90°) have the same onset (8.2 K) and similar families. Reading R(2 K): at 500 Oe ≈ 1.6×10⁻⁵ Ω (0°), 1.6×10⁻⁵ (45°), 1.0×10⁻⁵ (90°); at 1000 Oe ≈ 2.9, 3.1, 2.3×10⁻⁵ Ω; at 2000 Oe ≈ 4.2 (0°), 3.8×10⁻⁵ Ω (90°). The 90° curves lie 10–35% lower. θ is not defined (field relative to strip plane or to current), and the field sets differ between panels. With a thin strip, demagnetization alone differs strongly between in-plane and perpendicular field, so near-isotropy is notable, but "no evidence" is too strong. "Confirmed by the structural analysis by SEM": no 3D structural analysis is shown (P-18).

**Literature.** Peyral and Rosenblatt (C-004) found critical currents in 3D Josephson arrays "similar … irrespective of field orientation" and attributed it to random junction orientation, so isotropy is generic for random arrays and does not by itself indicate spherical grains.

**Strongest reading.** R(T, H) depends only weakly on field orientation (within ≈ 35% at 2 K for 0.5–2 kOe).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs 14a, 15a, 15b; C-004
- **Would settle it:** R(θ) at fixed T and H with θ defined relative to the current and the strip normal.

### D-04: normal-state resistance 1.56×10⁻⁴ Ω

**Check.** Figs 14–15 saturate at ≈ 1.56–1.57×10⁻⁴ Ω above 8.2 K, as stated. "(note that thesevalues are normalized)" contradicts the absolute unit; Cosmetic. With Table 1 geometry (L = 0.40 cm, A = 0.20 × 0.01 cm²) this is ρn ≈ 7.8×10⁻⁷ Ω cm (subject to A-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: "we found" ρ ≈ 10⁻²⁴ Ω cm

**Claim (verbatim).** "Also, we found values close to ρCu 20 wt %Nb ≈ 10− 24 Ωcm for the resistivity." (Sec IV)

**Internal evidence.** Sec II.III (p.21) introduces the value as a literature bound: "this will have values close to ρ ≈ 10−24 Ωcm seefor example, information on these values ??in the references [36] [40]", then inserts it into R = ρL/A (Eqs 19–20). Nothing in the paper measures it; a four-probe PPMS measurement resolves of order nΩ at best, about 15 orders of magnitude above the 10⁻²³ Ω such a resistivity would give in this strip. Eq 20 is also miscomputed: 10⁻²⁴ × 0.20/(0.01 × 0.40) = 5×10⁻²³ Ω, not 5×10⁻²⁴ Ω, and L = 0.20 cm is the strip width, not its length (P-14, P-15, P-17).

**Literature.** [36], [40] (books) not reachable; the point does not turn on them.

**Strongest reading.** R falls to zero within the resolution of the measurement at H = 0 below ≈ 7 K (Figs 14a, 15b).

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec II.III p.21, Eqs 19–20; Sec IV
- **Would settle it:** state the measured upper bound on R (and ρ) from the voltage resolution and current used.

### D-06: Maxwell estimate ρ = ρCu(1 − 3f)

**Claim (verbatim).** "Now considering that at temperatures T ≈ T c , ρ Nb =0, the equation 24 is simplified to ρ (alloy Cux 20 %Nb ) = ρ Cu ( 1− 3 f ) for T ≈Tc" (Sec II.III, p.22)

**Internal evidence.** Putting ρNb = 0 in Eq 22 gives ρ = ρCu(1 − f)/(1 + 2f) exactly; (1 − 3f) is its first-order expansion, valid only for f ≪ 1. At f = 0.2, exact 0.571 vs linear 0.40, so 1.21×10⁻⁹ Ω cm rather than 8.48×10⁻¹⁰ Ω cm (the arithmetic of Eq 26 is otherwise right). f is a weight fraction; the volume fraction is 0.207 (close). More importantly, the estimate is compared with the superconducting bound 10⁻²⁴ Ω cm (D-05), not with the measured normal-state resistivity just above Tc, ≈ 7.8×10⁻⁷ Ω cm (D-04), which is ≈ 600× larger than the Maxwell estimate with pure-Cu ρ; this shows that the Cu matrix is far from pure (dissolved Nb), a point the paper does not draw (P-17).

**Strongest reading.** Maxwell's formula with superconducting inclusions predicts ρ ≈ 0.57ρCu for 20% inclusions; with ρCu of pure copper this is ≈ 1.2×10⁻⁹ Ω cm.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs 21–26; Figs 14–15; Table 1
- **Would settle it:** comparison of the Maxwell estimate, using the matrix resistivity measured above Tc, with R(T) just below the onset.

### D-07: "cubic … as suggested by Debye's theory"

**Claim (verbatim).** "The explanation for this is that in normal metals such as Cu and other metals, the dependence of the resistance (resistivity) with temperature, for temperature values considered low, is cubic as suggested by Debbye's theory [43], and not linear as suggested by Maxwell" (Sec II.III, p.23)

**Internal evidence.** The "difference" being explained is between a normal-state estimate (8.5×10⁻¹⁰ Ω cm) and a superconducting-state bound (10⁻²⁴ Ω cm), which describe different states; a temperature law for the normal resistivity cannot account for it. Maxwell's mixture formula contains no temperature dependence, so it does not "suggest linear". At low temperature the resistivity of Cu is dominated by its residual (impurity) value, as the paper's own normal-state R(T), flat from 8 to 10 K (Fig 14b), shows. The standard low-temperature phonon term in metals is usually given as T⁵ (Bloch–Grüneisen), not T³; this is recalled, not verified in this run, and the verdict does not rest on it.

**Strongest reading.** None; the argument does not address the comparison it is meant to explain.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec II.III pp.22–23; Fig 14b
- **Would settle it:** removal of the comparison, or a comparison between quantities for the same state.

### D-08: Jc = 406 A/cm² (Cu20, 2 K) and 152.5 A/cm² (Cu10, 4 K)

**Claim (verbatim).** "The values obtained were (a) J C Cu 20 wt %Nb ( H ) ≈ 406 A / cm2 at T =2 K and (b) J C Cu 10 wt %Nb ( H ) ≈ 152.5 A / cm2 at T =4 K ." (Sec II.III, p.24)

**Internal evidence.** The text says these were found "using the data on the figures 17 and 18", both at 4 K and both labelled Cu20; no I–V data for Cu10 are shown at all, and the 2 K value cannot come from 4 K figures. Fig 16 (Cu20, 2 K) shows Ic at the 10⁻⁷ V criterion of at most ≈ 0.18 A (lowest field). With the Table 1 cross-section of 11-02 (0.20 × 0.01 = 0.002 cm²), Jc ≲ 90 A/cm²; 406 A/cm² would need Ic ≈ 0.81 A. The field at which each Jc applies ("Jc(H)") is not given. The cross-section itself is doubtful (A-03): with the thickness implied by the mass (≈ 0.03 cm), Jc would be ≈ 30 A/cm² (P-16, P-17).

**Alternatives.** A different cross-section or current scale was used; not stated.

**Strongest reading.** At 2 K and low field the Cu20 strip carries ≈ 0.18 A at 10⁻⁷ V, i.e. Jc of order 30–90 A/cm² depending on the true thickness.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig 16; Table 1; Sec II.III p.24
- **Would settle it:** the Ic, field and cross-section behind each Jc value, and the Cu10 I–V data.

### D-09: Ic points extracted from I–V curves at 10⁻⁷ V

**Claim (verbatim).** "These measurements, I × V were very important so that we could extract the spectrum of the I c Cu 20 wt %Nb , points, with a cut-off voltagecriterion: V cut − off =10−7 V ." (Fig 17 caption)

**Internal evidence.** At the same temperature (4 K) and on the same sample, Fig 17 (left) shows the voltage rising at ≈ 35–40 mA for every field from 1.9 to 20 Oe, with nearly identical curves; Fig 18 (right, axis "I [A]") shows the 10⁻⁷ V crossing at 0.165 A (0 Oe) falling to ≈ 0.10 A (14–16 Oe), a strong field dependence. Fig 18 left shows what appear to be the same 0–16 Oe curves with the axis labelled "I [mA]" (0.10–0.15). Fig 18's 22–42 Oe sub-panel has a baseline offset of ≈ 0.03 μV and crossings at ≈ 0.17–0.26 on its axis, i.e. above Ic(0 Oe) if the units are the same, which would conflict with a central maximum. Fig 17 (right) has a 0.5 μV baseline offset at zero current. So the I–V sets meant to give Ic(H) disagree by a factor of ≈ 4 in Ic and in field dependence, the current units are inconsistent, and offsets are not removed (P-9, P-10, P-16, P-19). The criterion itself (10⁻⁷ V) is standard; its robustness (e.g. 10⁻⁶ V) is not shown (P-11).

**Alternatives.** Different runs (e.g. before/after a field excursion, different contacts) shown under one label; mislabelled axes.

**Strongest reading.** I–V curves at 2 K and 4 K show a field-dependent onset of dissipation; a single consistent Ic(H) data set is not established from the figures shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs 16–18 and captions
- **Would settle it:** the raw I–V files with run identifiers, units and offsets, and the Ic(H) table extracted from them.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-09 (E-01, E-02)
- Registry changes made in this phase: none
