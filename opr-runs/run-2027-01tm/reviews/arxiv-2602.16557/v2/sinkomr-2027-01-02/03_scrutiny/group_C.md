# Phase 3: Group C, Surface moment magnitude

### C-01: Curie constant per area

**Check.** 0.33² × (2/0.125 nm³) × 632.5 nm = 1.10×10³ µB²/nm²; with 8.6 Fe/nm², µ = 11.3 µB and 97 µB/nm². The 97 is √(N_A C_A), an effective (not saturation) moment density that depends on the assumed N_A.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic reproduces under the stated assumptions.

### C-02: Magnetization per area

**Claim (verbatim).** "the linearly additive magnetization at 2 K and 5 T gives 60 µB /nm2" (p.2; App. C)

**Internal evidence.** 5.9×10^-3 × 16 nm^-3 × 632.5 nm = 59.7 µB/nm². If V/S scales with ⟨d⟩ from the finest step, the 12 and 43 µm powders give about 215 and 390 µB/nm² (M×⟨d⟩ ratios in A-02). "Linearly additive" does not make the per-area value step-independent.

**Literature.** No outside source bears on this verdict.

**Alternatives.** None that changes the verdict.

**Standard practice.** Nothing beyond the items in the registry is needed.

**Strongest reading.** The finest powder, taken alone, gives about 60 µB per nm² of spheroid area.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, Eq. C1
- **Would settle it:** V/S or BET area for every step and the per-area moment for each.
- **Summary:** 60 holds for the finest step only; other steps imply several times more.

### C-03: Upper bounds

**Claim (verbatim).** "Both values are upper bounds, because the spheroid approximation underestimates the true area of irregular, rough fragments" (p.2)

**Internal evidence.** App. C correctly restricts the bound to surface area. The values are not bounds on the other grind steps (C-02), and would not bound anything if part of the signal is not a surface term.

**Literature.** No outside source bears on this verdict.

**Alternatives.** None that changes the verdict.

**Standard practice.** Nothing beyond the items in the registry is needed.

**Strongest reading.** For the finest powder, a larger true area lowers the per-area value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. C
- **Would settle it:** Measured area.
- **Summary:** Bounds with respect to area for this step only, not overall.

### C-04: Roughness-corrected range

**Claim (verbatim).** "a microroughness factor of r ≈ 4– 11 brings the moment to 1–3.5 µB per surface Fe." (App. C)

**Internal evidence.** Magnetization route (the subject of App. C and Fig. 8): 7 µB / 11 = 0.64, 7/4 = 1.75. Curie route (App. A, reduced by √r): 11.3/√11 = 3.4, 11.3/√4 = 5.7. In Fig. 8 the 7 µB line meets the 1 and 4 µB lines at r = 7 and 1.75.

**Literature.** No outside source bears on this verdict.

**Alternatives.** None that changes the verdict.

**Standard practice.** Nothing beyond the items in the registry is needed.

**Strongest reading.** r = 4–11 brings the magnetization-derived moment to about 0.6–1.8 µB.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. C, Fig. 8
- **Would settle it:** Correct the range.
- **Summary:** 7/r gives 0.6–1.75; 11/√r gives 3.3–5.6; neither is 1–3.5.

### C-05: Roughness factor from literature

**Claim (verbatim).** "surface areas measured by Brunauer–Emmett–Teller (BET) gas adsorption exceed the geometric value by a factor r ≈ 7 (range 4–11) [38]." (p.2-3)

**Internal evidence.** 

**Literature.** Brantley and Mellott [C-009], abstract only: ground silicate (olivine) area follows log SSA = 5.2 − 1.0 log d, which by my estimate is roughly 9 times the sphere area, consistent in order; the 4–11 range is not in the abstract. The materials are silicates, not FeSb2.

**Alternatives.** FeSb2 fragments may have a different roughness.

**Standard practice.** Nothing beyond the items in the registry is needed.

**Strongest reading.** Ground brittle minerals commonly have BET areas several times geometric.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** BET on the actual powders.
- **Summary:** The source full text was not reached; its abstract does not state the factor.

### C-06: Moments assigned to the surface

**Claim (verbatim).** "we were able to ascribe the observed low temperature Curie-Weiss moment in pure FeSb2 to moments associated with the surface, with a magnitude of order 1–3 µB per surface Fe" (p.6)

**Internal evidence.** The association with ground surfaces rests on the fine/coarse contrast. The magnitude rests on one step and a borrowed roughness factor: the two routes give 0.6–1.8 and 3.4–5.7 µB for r = 4–11 (C-04), and other steps give several times more (C-02).

**Literature.** Bulk FeSb2 crystals show a very small low-temperature impurity tail [C-006]; ground powder adds damage.

**Alternatives.** Grinding-induced defects in a near-surface layer (acknowledged, p.4), which the conclusion words as surface moments.

**Standard practice.** Measured area, per-step analysis, anneal control.

**Strongest reading.** A Curie-like moment that resides in material altered or exposed by grinding.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, App. C
- **Would settle it:** Per-step BET area and an anneal of the fine powder in vacuum.
- **Summary:** Grinding creates the moment; its per-site size is uncertain by far more than 1–3 µB.

### C-07: FeSi comparison

**Check.** 60/22.5 = 2.7, 97/22.5 = 4.3. The FeSi powder value, 500, matches Avers et al. (100±40 µB/a², a = 4.48 Å) [C-008]; Table I omits that uncertainty. The 22.5 film value was not checked against [C-017].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Factor 2.7–4.3 between FeSb2 powder and FeSi film fits inside the quoted roughness range.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
