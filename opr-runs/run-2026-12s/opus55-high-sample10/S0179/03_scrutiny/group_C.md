# Group C: Harmonic Hall quantification

Re-read for this group: pp. 6–8, Eqs. (1), (2), Fig. 3 (panels cropped and enlarged), with Fig. 1(f) for Ms.

### C-01: Parabolic V1ω, linear V2ω

**Check.** Fig. 3(a), (b) show this for the 20-nm film over ±2 kOe. HK = 2KU/Ms ≈ 2 × 3.9×10⁶ / 299 ≈ 26 kOe, so the sweep stays well inside the small-angle range Eq. (1) needs (P-25) [C-001]. Raw data are shown for 20 nm only (P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown for 20 nm, with a field range far below HK.

### C-02: DL dominates FL

**Claim (verbatim).** "The calculated χDL in MCG single layers is larger than the χFL, indicating that the SOT is dominated by the DL component." (p. 7)

**Internal evidence.** Fig. 3(b) (20 nm): Hx slope ≈ 0.8 µV/kOe, Hy slope ≈ ±0.15 µV/kOe; with equal curvature for both sweeps (perpendicular film), HFL/HDL ≈ 0.19. No χFL value is given for any thickness, and no data for 3–10 nm are shown.

**Literature.** Hayashi et al. show that a planar Hall contribution mixes the two components: "the planar Hall effect mixes the signal from different components of the current induced effective field" [C-001]. RP/RA is not reported (P-24).

**Alternatives.** If RP/RA were large, the true ratio could differ, but the small Hy slope makes a reversal of the DL/FL ordering unlikely at 20 nm.

**Standard practice.** χFL reported for each thickness, with the PHE correction (P-24).

**Strongest reading.** At 20 nm the DL-symmetry signal is about five times the FL-symmetry signal; for other thicknesses it is asserted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), p. 7; C-001
- **Would settle it:** χFL for every thickness, with RP/RA and the corrected values.
- **Summary:** Shown for 20 nm only; χFL values and the PHE correction are not given.

### C-03: χDL values and sign

**Claim (verbatim).** "The 3 nm film exhibits a negative χDL of -22.71×10⁻⁷ Oe·cm2/A, while χDL becomes positive for thicker films and increases from 9.82 to 18.23×10⁻⁷ Oe·cm2/A as the thickness grows from 6 to 20 nm" (p. 7)

**Internal evidence.** Slopes read from Fig. 3(c) (≈ −2.3, +1.0, +1.0, +1.8 ×10⁻⁶ Oe·cm²/A) match the text; fits use four or five currents through the origin. Fig. 3(b) has the damping-like symmetry.

**Literature.** Eq. (1) omits Hayashi's planar-Hall term, HX = −2(BX ± 2ξBY)/(1 − 4ξ²), ξ = RP/RA [C-001]; with BY/BX ≈ 0.19, ξ = 0.1 shifts HDL by up to ≈ 8% and ξ = 0.3 by up to ≈ 70% (calculation). Thermoelectric signals "may lead to a significant overestimation of the antidamping SOT" [C-002]: a Nernst voltage from a vertical gradient is ∝ mx, mimicking Fig. 3(b). Co2MnGa shows "a large anomalous Nernst effect (ANE)" [C-011].

**Alternatives.** (i) ANE, not separated (P-26): fixed in sign, so it cannot give both signs, but it can change magnitudes and the thickness trend. (ii) PHE, not corrected (P-24). (iii) Shunting by the 3-nm Al cap. Speculative estimate, assuming 1.5 nm of metallic Al at 15 µΩ·cm and ρMCG ≈ 150 µΩ·cm: the cap carries ≈ 83% of the current at 3 nm and ≈ 43% at 20 nm, so χDL is low by ≈ 6× and ≈ 1.8×; 1× for an oxidized cap. Neither resistivities nor the J definition are given (P-5). None reverses the 3-nm sign; switching (B-01) confirms the reversal.

**Standard practice.** As above, plus raw data for every thickness (P-10).

**Strongest reading.** The damping-like signal changes sign between 3 and 6 nm; magnitudes and trend are uncorrected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)–(d), Eq. (1), p. 3; C-001; C-002; C-011
- **Would settle it:** RP/RA, a thermoelectric separation, and resistivities with the J definition, for each thickness.
- **Summary:** The sign change is robust; the magnitudes and their thickness trend lack PHE, thermoelectric and shunting corrections.

### C-04: ξDL from −0.042 to 0.303

**Claim (verbatim).** "ξDL increases with film thickness, rising from -0.042 at tMCG=3 nm to 0.303 at tMCG=20 nm." (p. 7)

**Internal evidence.** Recomputed from Eq. (2) with Ms(20 nm) = 299 emu/cm³ = 2.99×10⁵ A/m and χDL = 18.23×10⁻⁷ Oe·cm²/A = 1.823×10⁻¹⁴ T·m²/A: ξDL = (2e/ħ) Ms t χDL = 3.04×10¹⁵ × 2.99×10⁵ × 2.0×10⁻⁸ × 1.823×10⁻¹⁴ ≈ 0.33. Fig. 3(d) shows 0.33 ± 0.02 at 20 nm, and the paper's own ξDL/t = 0.01657 nm⁻¹ × 20 nm = 0.331. The text value 0.303 disagrees with all three by more than the plotted error bar. At 3 nm the recomputed value is −0.040 (text −0.042; −0.01339 × 3 = −0.040), within reading uncertainty.

**Literature.** Not needed.

**Alternatives.** None: the paper's own figure and ratio disagree with its text.

**Standard practice.** One value per quantity (P-16).

**Strongest reading.** ξDL rises from about −0.04 to about 0.33.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(d), p. 7, Eq. (2), Fig. 1(f)
- **Would settle it:** Correction of the text value to agree with Fig. 3(d) and ξDL/t.
- **Summary:** The text's 0.303 at 20 nm disagrees with Fig. 3(d), with Eq. (2) and with the paper's own ξDL/t, which all give 0.33.

### C-05: ξDL/t values

**Check.** −0.0134, +0.011, +0.009, +0.0166 nm⁻¹ read from Fig. 3(d) agree with the quoted end values; the trend is not monotonic between 6 and 10 nm, but the claim gives only the end points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted end values match Fig. 3(d).

### C-06: Contrast with the 1/t dependence of bilayers

**Claim (verbatim).** "This behavior contrasts with the typical 1/t of SOT efficiency observed in heavy metal/Co-based Heusler alloys heterostructures[33]" (p. 7)

**Internal evidence.** For a torque injected from one interface, HDL ∝ 1/(Ms t), so χDL should fall by 6/20 from 6 to 20 nm; instead it rises from 9.8 to 18.2 ×10⁻⁷ Oe·cm²/A (C-03). The 3-nm |χDL| (22.7) is larger than at 6 nm, which is what an interface term ∝ 1/t of opposite sign would add at the smallest thickness; the paper does not discuss this.

**Literature.** [33] reports Pt/Mn–Co–Al bilayers with θeff up to 0.33 (C-010, abstract); the abstract says nothing about the thickness dependence, so it could not be checked that [33] shows 1/t. The 1/t scaling of interface-injected torque is standard.

**Alternatives.** Thickness-dependent shunting and heating (C-03) also change χDL with t.

**Standard practice.** Not applicable.

**Strongest reading.** For 6–20 nm, χDL does not follow the 1/t expected for interface-injected torque.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), (d); C-010
- **Summary:** For 6–20 nm χDL grows rather than falling as 1/t; whether [33] shows 1/t could not be checked.

### C-07: Bulk SOT realized

**Claim (verbatim).** "Here, we realize bulk spin-orbit torque (SOT) in a single-layer Mn1.6Co1.4Ga (MCG) Heusler alloy" (Abstract; p. 7)

**Internal evidence.** A net current-induced damping-like torque exists in Al-capped MCG with no heavy metal (B-01, C-03). The bulk attribution rests on ξDL and ξDL/t growing with t and χDL not falling as 1/t (C-05, C-06). These trends use magnitudes that are not corrected for PHE, thermoelectric signals or shunting by the cap (C-03), and the trend is set by four films, one per thickness. Order of magnitude (derivation, assumption stated): for a spin-Hall mechanism the net torque efficiency of a single layer cannot exceed θSH = σSH·ρ. With the computed σSH ≈ 655 (ħ/e) Ω⁻¹cm⁻¹ (E-07), ξDL ≈ 0.33 at 20 nm (C-04) requires, with θSH = (2e/ħ)σSH·ρ and σSH in (ħ/e) Ω⁻¹cm⁻¹, ρ ≥ 0.33/(2 × 655 Ω⁻¹cm⁻¹) ≈ 2.5×10⁻⁴ Ω·cm = 250 µΩ·cm, or 500 µΩ·cm if the SHC is already in charge-equivalent units (the paper states no ħ/e factor; corrected in Phase 7 from 500 µΩ·cm alone). The paper reports no resistivity, so it cannot be told whether its efficiency is within what its own mechanism allows (P-15).

**Literature.** In a single magnetic layer the spin-Hall-like current produces opposite torques at the two surfaces, so a difference between the interfaces leaves a net torque [C-004] ("generates opposite spin-orbit torques on the surfaces of the magnetic film"). Here the top interface is Al and the bottom GaAs in every film.

**Alternatives.** (i) Interface-generated torques from the dissimilar Al/MCG and MCG/GaAs interfaces, ∝ 1/t, which would matter most at 3 nm: not tested (P-27). (ii) Thermoelectric contributions growing with heating (P-26). (iii) Thickness-dependent current partition with the cap (P-5). (iv) The DMI, σz and composition-gradient exclusions are in S3–S5, not supplied (D-02, D-03, D-05).

**Standard practice.** Thickness series with symmetric caps, or with the cap material changed, to separate interface and bulk terms; thermoelectric separation; resistivities.

**Strongest reading.** A net damping-like SOT is generated in the Al/MCG/GaAs stack without a heavy metal, and its thickness dependence for 6–20 nm is unlike interface injection from an adjacent layer; that it is a bulk torque is likely but not separated from interface and thermoelectric contributions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3(c), (d), p. 7; C-002; C-004
- **Would settle it:** A thickness series with the Al cap replaced by a different or symmetric termination, measured with thermoelectric separation and stated resistivities.
- **Summary:** A net SOT without a heavy metal is shown; its bulk origin rests on uncorrected magnitudes, and interface and thermoelectric alternatives are not tested.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-07
- Registry changes made in this phase: none
