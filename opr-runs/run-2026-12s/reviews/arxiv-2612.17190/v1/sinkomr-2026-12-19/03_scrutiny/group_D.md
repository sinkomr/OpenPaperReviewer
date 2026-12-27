# Group D: Arrhenius analysis and vortex motion

### D-01: ln R approximately linear in 1/T

**Claim (verbatim).** "In Fig. 4(a), ln R is approximately linear in 1/T." (Sec. III C, p. 5)

**Internal evidence.** Fig. 4a: the filled points at 10–40 mT lie close to straight lines over 0.7–1.9 decades with 3–6 temperatures per field; the open points above 0.2 Rn curve away. The shift-only curves (dashed) are also nearly straight over the same range. The observation is accurate. Its force as a test of the Arrhenius form is small: the fitted windows span ΔT/T of about 3–7% (1/T from 0.49 to 0.53 K⁻¹). I computed the largest departure of an exact Arrhenius law with U/kB = 200 K at T = 2 K from the best straight line in T over windows of 0.06, 0.10 and 0.14 K: 0.012, 0.034 and 0.066 in ln R (1–7% in R), against ln R spans of 3, 5 and 7. [Phase 7 recomputation: 0.015, 0.042 and 0.084 from the least-squares line and 0.011, 0.031 and 0.061 from the minimax line, i.e. 1–9% in R; the conclusion is unchanged.] With 3–6 points the two forms cannot be told apart at the precision shown, so a straight line in ln R against 1/T is expected for any steep smooth tail.

**Literature.** [21], [22] (C-002) describe Arrhenius TAFF, in the small-drive regime.

**Alternatives.** A smooth distribution of local Tc also gives an exponential tail (C-003).

**Standard practice.** An Arrhenius law is usually tested over a wide range of 1/T and several decades, or with a second variable (current or field scaling) (P-26).

**Strongest reading.** ln R is approximately linear in 1/T over narrow windows; the form is not discriminated from other exponentials.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The figure shows near-linear ln R(1/T); my calculation shows this is not diagnostic of an Arrhenius law (stated under D-03).

### D-02: Apparent activation energies and their field dependence

**Check.** From Fig. 4b (±5 K): 236 K at 10 mT and 140 K at 45 mT, −41% (paper −41%); shift-only 236 → 214 K, −9% (paper −9%); at 45 mT the shift-only values for H_ref = 5, 10, 15, 20 mT put the measured value 50%, 35%, 25% and 17% below (S5; read from Fig. 4b: 48%, 28%, 17% for 5, 15, 20 mT, within reading error). The comparison depends on the common-S assumption of Eq. (5) and on the 10 mT reference (the paper tests four). S5: window changes of ≤ 3%. A shift of S by 7% (the fit-window sensitivity) changes the shift-only prediction by under 1% (the shift of 0.11 K between 10 and 45 mT changes T² by 10.9%; with S lower by 7% the factor goes from 0.891 to 0.899, so the predicted decrease moves by about 0.8 points; Phase 7 recomputation). The fits use 3–6 points each; error bars are standard errors of the fits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 41% and 9% recompute from Fig. 4b; robust to H_ref and window, and to a 7% change in S.

### D-03: Consistent with thermally activated vortex motion

**Claim (verbatim).** "In the thinner film, the field also broadens the low-resistance tail, which is approximately Arrhenius, consistent with thermally activated vortex motion." (Abstract)

**Internal evidence.** The measured broadening beyond a common-S shift is established (C-04, D-02). What links it to vortex creep is (a) the size of U0 compared with a lattice energy (D-05) and (b) the field dependence of U0. Against this: (1) Eq. (4) is the ohmic limit, valid when the energy gained in a hop is small compared with kBT; the paper finds 8–23 K at T ≈ 2 K (4–11 kBT) and a nonlinear zero-field response (D-07), and says the U0 are apparent energies outside that regime. (2) With the paper's U(T) = U0(1 − t) (S5), the barrier at the measuring temperatures is U0(1 − T/Tc): for the 10 mT scan (Tc = 2.125 K, fit points at about 1.98–2.06 K, 1 − t = 0.03–0.07, U0/kB = 236 K) U/kB ≈ 7–16 K, comparable to the 16 K drive energy at 10 mT (f a0/kB, with a0 = 0.45 µm and K = 0.24 A/m); this is a calculation with the paper's own form and its stated assumptions, and it shows that at 1 mA the tilted barrier is near zero over the fitted range. (3) The Arrhenius form is not discriminated (D-01). (4) A correlated spread of local S and Tc is not excluded (C-06; S4). (5) No current dependence in field is measured; S5 says whether the dissipation persists at low current "cannot be established".

**Literature.** [22] (C-002): TAFF theory is for small driving forces. [35] (C-003): tails from distributed local Tc.

**Alternatives.** Correlated S–Tc inhomogeneity; current-driven (not activated) dissipation; a field-dependent pinning-limited creep regime. The paper lists the first in Sec. III B and S4 and states the regime problem in Sec. III C.

**Standard practice.** TAFF is identified by ohmic I–V at low current and by Arrhenius behaviour over a wide 1/T range, and checked with a second film or a patterned bridge (P-25, P-26).

**Strongest reading.** At 1 mA the field broadens the 90 Å tail beyond a common-S shift, with ln R roughly linear in 1/T and apparent U0 falling with field; this is not inconsistent with thermally activated vortex creep, which is what the claim says. The data do not distinguish that reading from correlated inhomogeneity or driven dissipation, and the abstract does not carry those limits (the conclusions carry only part: "apparent activation energies of 140–320 K at 1 mA"), though Secs. III B and III C and S4–S5 state them. The claim stands as written because "consistent with" is the whole of what it asserts; the evidential weight of that consistency is low.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** "Consistent with" holds; the data do not discriminate vortex creep from two other non-excluded readings.

### D-04: Vortices form a 2D lattice

**Check.** Recomputed: a0 = (Φ0/B)^½ = 0.64 µm at 5 mT and 0.20 µm at 50 mT. Pearl length Λ = 2λ²/d with the dirty-limit λ² = ħρ/(πμ0Δ0), Δ0 = 1.764 kBTc and the lower-bound ρ: 90 Å: λ = 216 nm, Λ = 10.3 µm; 122 Å: λ = 114 nm, Λ = 2.1 µm (paper: 10 and 2 µm). a0 ≪ Λ by a factor 15–50, which does not depend on the value of ρ at the 3-fold level; the Pearl length is for the V layer alone, with the Pd's superfluid contribution unknown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** a0 and Λ recompute; a0 ≪ Λ is robust to factors of a few.

### D-05: Estimated barrier of the same order as the measured U0

**Claim (verbatim).** "For the 90 Å film, the estimated barrier, 70–200 K, is of the same order as the measured U0/kB = 140–320 K [29]." (Sec. III C, p. 5)

**Internal evidence.** Recomputed: ε0d/kB = Φ0²/(2πμ0Λ kB) = 3.80×10³ K at T = 0 (paper 3.8×10³); 2.65 times this is 1.0×10⁴ K; divided by 16π gives 200 K; with R_V up to 2.8 R□ it falls to about 70 K (paper 70–200 K). The prefactor 1/16π is described as "of the order of" in S5 and attributed to [S7, S9] (Blatter et al., Fisher); I did not open their full text, and the abstracts read in Phase 7 (C-027, C-028) do not give a prefactor. The estimate carries a stated systematic uncertainty of up to 40% from R□ plus the unknown prefactor. The comparison is with apparent U0 measured at 1 mA, outside Eq. (4)'s regime (D-03). At 5 mT the measured U0 (319 K) is 1.6 times the upper estimate. The ranges overlap only at 140–200 K and their extremes differ by a factor of 4.6 (320/70), so agreement "in order" is a weak test.

**Literature.** [40] and [42] were read at abstract level only (C-027, C-028) and [41] at record level (C-029); none of them gives the prefactor.

**Alternatives.** Any steep tail of width a few tens of mK gives U0 of order 100–300 K at T ≈ 2 K (the shift-only curve gives 214–236 K), so agreement in order does not distinguish vortex creep.

**Standard practice.** A quantitative prediction with stated prefactor and an estimate of its uncertainty (P-4, P-25).

**Strongest reading.** The estimate of the dislocation-pair energy and the measured apparent U0 are within a factor of 2–5 of each other; that is not a test of the mechanism. Narrower statement that is established: the paper's own order-of-magnitude scale (ε0d/16π with an unverified prefactor, 70–200 K, arithmetic recomputed) overlaps the apparent U0 range at 140–200 K. Not established: that this is a quantitative test of plastic creep (prefactor "of the order of", its sources not verified; U0 measured outside the ohmic regime). Phase 7 considered Supported, since the claim says only "same order"; kept Partially Supported because the estimate itself rests on a source the review could not verify.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** A sourced prefactor with uncertainty, and U0 measured at low current.
- **Basis:** paper: S5; C-002
- **Summary:** Numbers recompute; "same order" holds loosely and is weakened by the unsourced prefactor and the driven regime.

### D-06: U0(H) described equally well by a power law

**Check.** The quoted passage (S5) is the paper's own caveat: five or so points over under one decade; U* ln(H0/H) and H^−α with α ≈ 0.37 fit equally well. Fig. 4b draws the log fit without saying this in the main text, but the caveat is in the supplement and the main text does not use the form quantitatively.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stated caveat is accurate: the fields cover under one decade.

### D-07: Nonlinear zero-field response of the 90 Å film at 1 mA

**Check.** Fig. 5b: at 2.125 K R/Rn = 0.03 (0.1 mA) and 0.30 (1 mA): V ratio 100 over a decade of I, a = 2.0 (from two points, as S5 states); at 2.150 K 0.38, 0.55, 0.82: a ≈ 1.16; at 2.175 K a ≈ 1.03. Fig. 5a: curves converge by 2.2 K. The midpoint shifts by about 25 mK from 0.01 to 1 mA (read ±5 mK). At 4 K the I–V is linear to 0.5% up to 10 mA (S5), so the contacts are ohmic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 5 gives a ≈ 2 at 2.125 K (two points) falling to about 1 above 2.17 K.

### D-08: A softer vortex lattice in the 90 Å film

**Claim (verbatim).** "Because of the 3 times higher sheet resistance and the lower Tc of this film, its estimated vortex-lattice energy is at least 4 times smaller." (Sec. V)

**Internal evidence.** The ratio R□(90)/R□(122) = 9.98/3.10 = 3.2. ε0 d ∝ d/λ² ∝ Tc/R□, so the ratio of the 122 to the 90 Å values is (3.189/3.10)/(2.125/9.98) = 4.83 with the edge rows and (3.189/2.5)/(2.125/7.0) = 4.20 with the diagonal rows (paper: 4.9 and 4.3), and rises to 11 and 6.0 if the Pd carries current (S2). "At least 4" holds across the paper's own limits. The scaling assumes a dirty-limit λ set by the bilayer's resistivity and Tc, with the unknown superfluid weight of the Pd in two limits; no λ or stiffness measurement is offered. Two films.

**Literature.** [40] (not opened).

**Alternatives.** If the Pd cap contributes to the superfluid stiffness in a way not captured by either limit, the ratio could be smaller; the paper brackets this by two assumptions.

**Standard practice.** An independent penetration-depth or critical-current measurement (P-13).

**Strongest reading.** Estimated from R□ and Tc, the vortex-line energy scale of the 122 Å film is 4–11 times that of the 90 Å film; the 90 Å lattice is "softer" in that sense.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ratio recomputes to 4.8 (4.2 with diagonal rows); the model limits are stated.

### D-09: The estimate agrees with the weak broadening of the 122 Å tail

**Check.** The paper supplies no prediction of the 122 Å broadening: with U0 larger by at least 4 (about 560–1300 K using 4 × 140–320 K, a scaling I made, assuming U0 ∝ ε0d) the thermally activated contribution is negligible, which agrees qualitatively. The weak broadening is also what an inhomogeneity-dominated, coarsely sampled transition (83 mK wide, 49 mK steps) would show, and it is what the correlated-inhomogeneity alternative gives with g close to zero. The agreement is therefore consistent but not a test, since both readings predict it. Phase 7 changed the verdict from Partially Supported to Supported: the claim says only that the estimated ε0d "agrees with the weak field-induced broadening" (Sec. III C, p. 5); it makes no quantitative prediction and does not say that the agreement discriminates between readings. The qualitative agreement holds as worded (D-08 and C-01, C-02 are Supported), and it is the same standard the D-03 block applies to "consistent with". That the agreement is not a test stays recorded in the reasoning and in the Medium confidence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Would sharpen it:** A quantitative prediction of the 122 Å broadening from the same model, compared with the data.
- **Basis:** paper: Sec. III C, Fig. 3a
- **Summary:** Qualitative agreement, as worded; both readings predict it, so it is not a test.

## Group D summary

- Verdicts: 8 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03 (G-06), D-04 (D-08), D-08 (D-09)
- Registry changes made in this phase: none
