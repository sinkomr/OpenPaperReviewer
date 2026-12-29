# Group D: transport models and interpretation

### D-01: hectorite k∥ is linear in volume fraction

**Check.** Refs 24 and 25 report 5.71 for pure hectorite and 4.19, 3.58, 3.47, 4.52 W m⁻¹ K⁻¹ for PEG hybrids, as plotted [C-001, C-002]. A line from 0.181 to 5.71 gives 3.94 at φ = 0.68 (MegHc 3.72 ± 0.19). The non-annealed MegHcNA, 3.04–3.12, lies about 20 % below and is set apart as defective.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Literature values and MegHc follow the mixing line.

### D-02: in-plane k follows a parallel-resistor model, "as evidenced by" BLS

**Claim (verbatim).** "We demonstrate that in-plane thermal conductivity follows a parallel-resistor effective medium model driven by heat transport within the nanosheets, as evidenced by acoustic phonon velocity measurements." (Abstract)

**Internal evidence.** For hectorite, several volume fractions fall on the line (D-01). For ilerite and kenyaite there is one composition each, and k_sheet is obtained by inverting the model, so the data cannot test it. Acoustic velocities correlate with k∥ (C-04) but are not an input to, or a test of, the parallel formula.

**Literature.** Ref 24 reports parallel mixing for PVP-hectorite and ref 25 for PEG-hectorite [C-001, C-002]. So the hectorite result is largely prior work extended by one point (MegHc).

**Alternatives.** Any k_sheet fits a single composition. Confinement or surface chemistry could change the interlayer or sheet conductivity in MegIl and MegKe without being seen.

**Standard practice.** A volume-fraction series per silicate (P-11).

**Strongest reading.** Hectorite stacks follow parallel mixing, and MegHc is consistent with it. For all three, sheets carry most of the in-plane heat: with k_Meg ≈ 0.18 the interlayer contributes under 0.1 W m⁻¹ K⁻¹. That ilerite and kenyaite stacks follow the model is assumed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: §3.1, Fig. S6; C-001; C-002
- **Would settle it:** k∥ at two or more gallery heights for ilerite and kenyaite.
- **Summary:** Tested for hectorite only; BLS does not test the model.

### D-03: sheet conductivities of kenyaite and ilerite

**Check.** (1.19 − 0.30 × 0.181)/0.70 = 1.62 and (0.87 − 0.53 × 0.181)/0.47 = 1.65, as quoted. The ± 0.09 reflects only the error of k∥. Varying k_Meg from 0.15 to 0.35 moves the values over 1.55–1.64 and 1.46–1.68. These are model values, not measurements of sheets, and the model is untested for these silicates (D-02).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3.1, p. 12
- **Would settle it:** a volume-fraction series that fixes slope and intercept.
- **Summary:** Arithmetic is right; they are model-conditional estimates.

### D-04: MegKe–MegIl difference comes from volume fraction

**Check.** Within the parallel model the two k_sheet values agree for any k_Meg between 0.15 and 0.35 to within 0.1. The attribution is conditional on the model (D-02), and "closely related crystal structures" is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.1, p. 12
- **Would settle it:** the same series as for D-03.
- **Summary:** Holds inside an untested model.

### D-05: hectorite sheets conduct about 3.5 times more

**Check.** 5.71/1.635 = 3.5 with ref 24's pure hectorite [C-001]; from MegHc's own k∥ the inversion gives 5.4, a factor 3.3. In ln terms this is about 60 % of the ln(20.6/2.7) anisotropy contrast, the largest single part.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The factor and its weight in the anisotropy follow, given the mixing model.

### D-06: MegIl interfaces scatter less than MegHc's

**Check.** k⊥ is 0.32 ± 0.07 against 0.18 ± 0.02, a ratio of 1.8 ± 0.4 and a difference of about 1.9 standard errors. The direction agrees with the series model (D-07), but gallery thickness (8.0 against 4.5 Å) and Meg content also differ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Tables 1, 2
- **Would settle it:** a smaller error on MegIl k⊥.
- **Summary:** A two-sigma difference between films that differ in more than surface.

### D-07: interfacial resistances from the series model

**Claim (verbatim).** "(2.6 ± 0.4)∙10‑9 … (1.4 ± 0.3)∙10‑9 … and (-0.1 ± 0.5)∙10‑9 m2KW‑1" (MegHc, MegKe, MegIl, p. 13)

**Internal evidence.** R = (d/2)(1/k⊥ − φ/k_sheet − (1−φ)/k_Meg) reproduces 2.58, 1.39 and −0.10 × 10⁻⁹ m² K W⁻¹. The quoted errors are those of k⊥ alone.

Sensitivity (same units, recomputed):

| Change | MegHc | MegKe | MegIl |
|---|---|---|---|
| paper | 2.6 | 1.4 | −0.1 |
| k⊥ = e√D (B-02) | 2.2 | 0.55 | −0.04 |
| k⊥ = e²/ρc_p | 1.8 | −0.1 | 0.03 |
| k_Meg = 0.15 | 2.3 | 1.0 | −0.6 |
| k_Meg = 0.25 | 2.9 | 1.9 | 0.5 |
| k_Meg = 0.35 | 3.2 | 2.3 | 1.0 |

**Alternatives.** k_Meg is that of a pressed pellet of neutral meglumine (1271 kg m⁻³), used for confined, protonated, differently packed galleries in all three films; the paper names confinement as neglected (§3.1, p. 12) and does not vary it; the abstract states the results without that limit.

**Standard practice.** Propagate k_Meg, k_sheet, φ and the k⊥ route (P-4, P-24).

**Strongest reading.** MegHc needs a positive extra resistance of about 2–3 × 10⁻⁹. MegKe lies between 0 and 2 × 10⁻⁹, MegIl between about −0.6 and 1 × 10⁻⁹.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3.1, Table S1
- **Would settle it:** k⊥ against period at fixed chemistry, giving R from a slope and intercept without k_Meg.
- **Summary:** Errors omit the k⊥ route and the assumed interlayer conductivity.

### D-08: interfaces suppress k⊥ in hectorite

**Claim (verbatim).** "pronounced interfacial resistances suppress cross-plane conductivity in Hectorite Bragg stacks" (Abstract)

**Internal evidence.** The layers-only series value is 0.53 against a measured 0.18 (Fig. 5B). The gap survives every variation in D-07's table. To remove it, k_Meg would have to be 0.059 W m⁻¹ K⁻¹, a third of the measured meglumine value.

**Literature.** Ref 24 finds interface-dominated cross-plane resistance in hectorite stacks, 219 MW m⁻² K⁻¹ for the pure clay [C-001], which is 2.3 × 10⁻⁹ per half period in this paper's convention.

**Alternatives.** Imperfect stacking or voids would also add resistance; the sharp XRD argues against gross disorder but is not a test.

**Strongest reading.** As stated: k⊥ is well below what the two bulk-like layers would give.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The excess resistance is large and robust to the assumptions tested.

### D-09: interfacial contribution negligible in ilerite

**Claim (verbatim).** "this contribution becomes negligible in Ilerite Bragg stacks." (Abstract)

**Internal evidence.** R = −0.1 ± 0.5 × 10⁻⁹ is consistent with zero but also, at two linearly propagated standard errors, with 0.9 × 10⁻⁹ (1.8 × 10⁻⁹ by direct inversion at k⊥ = 0.32 − 2 × 0.07), comparable with MegKe's 1.4. It is a small difference of large terms: the assumed interlayer resistance (1−φ)d/k_Meg is about 4.4 × 10⁻⁹ against a total d/k⊥ of 4.7 × 10⁻⁹. With k_Meg = 0.35 the result is 1.0 × 10⁻⁹.

**Alternatives.** A confined interlayer that conducts better than the meglumine pellet, offset by a finite interface resistance, gives the same k⊥.

**Standard practice.** An upper bound with its assumptions (P-4, P-9).

**Strongest reading.** With k_Meg = 0.181 W m⁻¹ K⁻¹, no interfacial resistance is resolved in MegIl; the upper bound is roughly 1–2 × 10⁻⁹ m² K W⁻¹.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3.1, Tables 2, S1
- **Would settle it:** k⊥ of ilerite stacks at several gallery heights.
- **Summary:** "Not resolved under one assumed k_Meg" is weaker than "negligible".

### D-10: interfacial resistance depends strongly on surface chemistry

**Claim (verbatim).** "thermal resistances at the nanosheet–interlayer interfaces, which depend strongly on the nanosheet surface chemistry." (Abstract)

**Internal evidence.** Model R differs between hectorite and the others (D-07). The three silicates differ at once in surface groups, sheet composition (Mg/Li/F against silica), sheet thickness, layer charge, Meg content and gallery height (4.5 against 6.8–8.0 Å). Hydrogen bonding is inferred from a 940 cm⁻¹ band "likely" from Si–O–H (§2.1); no measurement isolates the bond at the interface.

**Literature.** Ref 24 shows that changing the interlayer changes the conductance strongly [C-001]; that is not a change of sheet surface.

**Alternatives.** Vibrational mismatch between silica and octahedral-sheet hectorite; a different Meg packing in a wider gallery; an interlayer k that differs between films, which the model books as R (D-07). None is excluded.

**Standard practice.** Vary surface chemistry on one sheet structure (P-6, P-7).

**Strongest reading.** The extra cross-plane resistance, on the paper's assumptions, is largest in the hectorite stack. Its cause is not identified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, §3.1
- **Would settle it:** the same silicate with silanols capped or protonation changed, at fixed gallery height.
- **Summary:** Surface chemistry is confounded with several other differences.

### D-11: attribution to hydrogen bonding

**Check.** Megluminium-hectorite (R = 2.6) is no lower than Na-hectorite (2.3, ref 24) [C-001], and no measurement varies hydrogen bonding. The attribution is asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3.1, p. 13
- **Would settle it:** an interlayer cation of similar size without H-bond donors.
- **Summary:** No test of the proposed mechanism.

### D-12: megluminium raises resistance less than PVP

**Check.** Ref 24 gives conductances of 219 ± 28 (pure hectorite) and 89 ± 8 MW m⁻² K⁻¹ (PVP interface), matching 2.3 (halved, one interface per period) and 11.2 × 10⁻⁹ [C-001]. MegHc 2.6 is far below 11.2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited values are as stated and MegHc is much lower.

### D-13: silicate-layer stiffness is the main factor

**Claim (verbatim).** "we identified the stiffness of the silicate layer as the main factor enabling high in-plane conductivity and thus high anisotropy" (§4)

**Internal evidence.** Composite C11 is 163 GPa for MegHc against 68 and 55, and MegHc has the highest k∥. Sheet stiffness itself is not measured, and only one stiff, high-k silicate is compared with two others. MegKe and MegIl differ by a quarter in C11 and by 37 % in k∥ with equal model k_sheet, a difference the paper assigns to φ.

**Alternatives.** Hectorite's octahedral layer also changes mass density, heat capacity, symmetry and anharmonicity, any of which could raise k. Not separated.

**Standard practice.** Compare sheets differing mainly in stiffness, or compute phonon transport (P-7, P-11).

**Strongest reading.** The stiffest composite has the most conductive sheets, consistent with stiffness contributing. That it is the main factor is not shown. Not headline: the statement is in the conclusion, and neither the title nor the abstract depends on it. Major because it is the main explanatory conclusion of §4 and has to be weakened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S2, §3.2
- **Would settle it:** lattice-dynamics calculations of the three sheets, or further silicates spanning stiffness.
- **Summary:** A correlation with one stiff example does not rank causes.

## Group D summary

- Verdicts: 4 Supported, 8 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07, D-10
- Registry changes made in this phase: none
