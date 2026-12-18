# Group C: Equation of state, distortion and the isosymmetric transition

### C-01: C2/m bulk modulus

**Check.** Fig. 3 gives B0 = 49.1(2) GPa and B' = 5.5(4) for a 3rd-order Birch-Murnaghan fit of the C2/m volumes (0 to about 4.4 GPa, seven points, partly inside the coexistence window). A three-parameter fit over a 4 GPa window cannot fix B0 and B' to ±0.2 GPa and ±0.4, because the two are strongly anti-correlated; the values 49 GPa and a similar value (53.1 ± 5.4 GPa, B' = 4) in MgV2O6 [25] (C-001) are of the same order, so the magnitude is plausible. The last two points (3.2, 4.4 GPa) lie 3-4 Å3 above the plotted curve, and V0 is not stated. The claim is a tier-1 value, and its stated uncertainty is the weak part.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Would settle it:** the fit with V0 fixed at the measured value, a stated window and a covariance matrix
- **Summary:** B0 near 50 GPa is plausible; the ±0.2 GPa uncertainty is not credible for a three-parameter fit over 4 GPa.

### C-02: Bulk moduli of the C2 regions

**Check.** Fig. 3: region 1 (1-~8 GPa): V0 = 225.77(6) Å3, B0 = 80.0(9) GPa, B' fixed at 4; region 2 (4.4-23.1 GPa): V0 = 222.75(6) Å3, B0 = 117.1(3), B' = 4 fixed; region 3 (23.1-31.1): V0 = 222.98(9), B0 = 133.9(9), B' = 2.0(9). The V0 values differ by up to 3 Å3 (1.3%) among regions that the paper treats as one phase; V0 and B0 are strongly correlated, so B0 across windows cannot be compared as if they referred to one reference state. The quoted uncertainties exclude the dependence on the fixed B' and on the window. A comparison at equal pressure is more meaningful: K = B0 + B'P gives 92 GPa (region 1) and 129 GPa (region 2) at 3 GPa, and 101 and 138 GPa at 5.2 GPa. Reading Fig. 3 directly (K = −V dP/dV, ±20%) gives about 88 GPa over 1-4.4 GPa and about 167 GPa over 5.2-10.2 GPa. All three views agree that the C2 phase is softer in the coexistence window than above 5.2 GPa, and that the C2 phase is stiffer than C2/m (K ≈ 49.1 + 5.5 × 3 = 66 GPa at 3 GPa). The "bulk moduli" are local compressibilities, and in the window a minority phase in a mixture is not an isolated EOS.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 (recomputed K)
- **Would settle it:** a single normalized-stress versus Eulerian-strain analysis over 5.2-31 GPa, with refinement uncertainties on the volumes
- **Summary:** The C2 phase is stiffer than C2/m and stiffens above 5.2 GPa; the quoted B0 values are not comparable across windows.

### C-03: "Large increase in bulk modulus"

**Check.** Within the pure C2 phase B0 rises from 117.1 to 133.9 GPa (14%) between regions 2 and 3; the "large increase" of 80 → 117 GPa is between the coexistence window and the single-phase region. That any solid becomes less compressible at higher pressure is trivial. As worded, the sentence holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stiffening with pressure is shown (see C-02 for what the numbers are).

### C-04: B' = 2.0(9) and a softer compression above 23.1 GPa

**Claim (verbatim).** "resulting in a softening of the rate at which the material becomes less compressible in the 3rd region" (p. 9; Abstract "an alteration in bulk compressibility"; Conclusions "B′ < 4")

**Internal evidence.** Region 3 is about nine points (23.1-31.1 GPa) fitted with a 3rd-order BM EOS (V0, B0, B' free). B0 and B' are almost completely anti-correlated there (K = B0 + B'P is fixed near ~27 GPa), so ΔB0 ≈ 0.9 × 27 ≈ 24 GPa, not the quoted 0.9 GPa; a Jacobian covariance of nine points at the pressures read from Fig. 3 (correlation −0.998) gives about 32 GPa, and σ(V0) about 4.7 Å3 against the quoted 0.09 (Phase 7, approximate). B' = 2.0(9) is 2.2 quoted standard deviations below 4, and the 23.1 GPa boundary was chosen from the same data. No test of one EOS over 5.2-31 GPa or normalized-stress plot is shown. In Fig. 3 the data lie 2 Å3 (about 1%) below the extension of region 2 at 28 GPa.

**Literature.** Angel [C-014, record only; not opened] is the benchmark for the normalized-stress test.

**Strongest reading.** The V(P) data show a slight reduction of slope relative to an extrapolation of the 5.2-23 GPa fit above ~23 GPa (≈ 1% in volume at 28 GPa, Fig. 3, p. 9); that is the narrower statement the evidence establishes. A significant change in compressibility, B' < 4 with its stated uncertainty, is not established. (Phase 7: Unsupported → Partially Supported; Major stays as the Conclusions, p. 18, state "B' < 4".)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 (regions and uncertainties), p. 9; calculation of the B0-B' covariance
- **Would settle it:** an F-f plot over 5.2-31 GPa with volume uncertainties and a comparison of one EOS against two
- **Summary:** Data fall slightly below the earlier curve above 23 GPa; B' < 4 rests on a nine-point three-parameter fit with a data-chosen boundary and an implausibly small B0 uncertainty.

### C-05: Mechanism for B' < 4

**Check.** The explanation (bending and tilting of the polyhedra; uniform bond shortening "should give B' > 4") has no structural evidence in the main text and no source. B' is a property of the volume-pressure curve and does not by itself distinguish bond shortening from tilting. No bond angles or tilts are reported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9 (no data); blocked only in part by C-04
- **Would settle it:** refined V-O-V and Ca-O-V angles and bond lengths across 5-31 GPa
- **Summary:** Tilting is asserted from B', with no angle or bond data.

### C-06: Isosymmetric transition above ~20 GPa

**Claim (verbatim).** "an isosymmetric structural modification within the C2 phase" (Abstract; p. 9 "an isostructural phase transition near 21–23 GPa [39, 40]")

**Internal evidence.** Four observations are offered: (i) the EOS split at 23.1 GPa (C-04); (ii) a rise of the VO6 distortion index from ~0.1577 to 0.1607 (about 2%) between ~20.8 and 31 GPa (Fig. 4b); (iii) broadening of the Raman modes P3 and N10 (D-08), which starts at 12-17 GPa, earlier than the proposed transition; (iv) the gap plateau (E-09). The pressure at which the "transition" occurs is quoted as 20, 20.8, 21-23, 22 and 23.1 GPa in the abstract, text, figures and conclusions, a spread of 3 GPa, wider than the 0.1-0.3 GPa pressure steps. XRD peaks broaden beyond 8 GPa (Fig. 2a). The Raman signal nearly disappears by 24 GPa (Fig. 5) while the sample darkens, so the Raman broadening can come from signal loss. No refined lattice parameters or atomic positions are shown above 5.2 GPa to show that the structure is unchanged (Figs. S1, S3 not supplied).

**Literature.** Christy [C-009] states that isosymmetric (type 0) transitions are first order or terminate at a critical point; beyond it the "crossover" is located at a minimum in a second derivative of the free energy with respect to an order parameter. The paper shows neither a volume discontinuity (it states there is none, p. 13) nor an order parameter. [39] (C-004) and [40] (C-005) are cited as precedents: [39] reports a compressibility change with "no structural transition" and calls it a strain-induced electronic transition; [40] reports a compressibility change at constant space group supported by Raman changes and by a calculated isosymmetric polymorph. [40] itself calls a constant-space-group compressibility change "isosymmetric", so the paper's terminology has precedent; what neither source supplies is a criterion that separates a transition from a smooth anomaly, and neither is a demonstration that a compressibility change is an isosymmetric structural transition.

**Alternatives.** Loss of hydrostaticity above 10 GPa; gradual anharmonic or electronic changes without a transition; pressure-scale effects; each unexcluded.

**Standard practice.** An order-parameter-based criterion (second derivative, or a clear discontinuity in lattice parameters), with lattice parameters and positions shown (P-30).

**Strongest reading.** Weak, gradual changes occur in the compression curve, the VO6 distortion index, the Raman linewidths and the gap between ~15 and ~23 GPa; a phase transition, isosymmetric or not, is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4b, Fig. 5, Fig. 7, Fig. 9; C-009; C-004; C-005
- **Would settle it:** lattice parameters of the C2 phase with uncertainties across 15-31 GPa in a hydrostatic medium (neon or helium), shown against an order parameter
- **Summary:** Mild coincident anomalies are shown; a transition is neither identified by an order parameter nor separated from non-hydrostatic effects.

### C-07: VO6 distortion increase near 20.8 GPa

**Check.** Fig. 4b: the VO6 distortion index is flat to slightly decreasing from ~0.1577 near 14 GPa to ~20 GPa, then increases to 0.1607 at 31 GPa (reading ±0.0002); error bars are shown and are small. The observation is visible in the figure. It rests on oxygen positions refined from powder data above 5.2 GPa, whose refinements are not displayed, and a 2% change in a distortion index is small. Eq. 3 as printed sums signed deviations, which is zero by construction; a version with absolute values was presumably used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Eq. 3
- **Summary:** The increase is plotted; the refinement behind it is not shown, and Eq. 3 is misprinted.

### C-08: Distortion "drives" the transition

**Check.** The sentence turns a coincidence of two quantities from the same refinement (volume and distortion index) into a cause. The distortion index at fixed bond topology is a function of the same positions that fix the volume. No test separates cause from consequence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10 (no test of causation), Fig. 3-4
- **Would settle it:** a lattice-dynamics or DFT calculation showing the soft coordinate
- **Summary:** Coincidence of two anomalies is read as causation.

### C-09: Isotropic compression of the C2 phase up to 5.2 GPa

**Check.** The evidence is only in Figs. S1 and S3, which were not supplied. Not evaluated; nothing in the main text contradicts it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 10 (evidence only in supplement)
- **Would settle it:** the supplement (Figs. S1, S3)
- **Summary:** Lattice-parameter anisotropy shown only in the unavailable supplement.

### C-10: Internal-strain anomaly

**Check.** The strain analysis (reduced pressure against Eulerian strain) is "discussed in the section A of the supplementary material", not supplied. The polyhedral-distortion half of the claim is judged in C-07; this block concerns the strain half.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 12 (evidence only in supplement)
- **Would settle it:** the supplement, section A
- **Summary:** The strain evidence is only in the unavailable supplement.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-04 (C-06), C-06 (D-09, E-10)
- Registry changes made in this phase: none
- Phase 7: C-04 verdict changed from Unsupported to Partially Supported (see 07_verification.md)
