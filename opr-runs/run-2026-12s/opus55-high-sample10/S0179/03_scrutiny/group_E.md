# Group E: First-principles calculations

Re-read for this group: pp. 2, 8–10, Fig. 4 (embedded 300-ppi image), with Fig. 1(f) for comparison.

### E-01: Model cell

**Check.** Replacing 25% of the Co in Co2MnGa (2 Co → 1.5 Co + 0.5 Mn) gives Mn1.5Co1.5Ga, as stated; the experimental composition is Mn1.6Co1.4Ga. Fig. 4(a) draws the Co sites as mixed Co/Mn spheres and Fig. 4(c)–(f) show spectral weights, so whether an ordered supercell (with unfolding) or a disorder average was used is not clear from the main text; S6 is not supplied (P-2). The text implies a = b = 5.77 Å is kept while c is extended, so the cell volume grows by up to 7.6%; the in-plane constant of the films is not measured (A-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: pp. 8–9, Fig. 4(a)
- **Summary:** The model composition follows from the stated substitution; set-up details are in missing S6.

### E-02: Calculated Ms within the experimental range

**Check.** Calculated Ms for the distorted cells (264–270 emu/cm³, Fig. 4b) lies within 193–368 emu/cm³ (Fig. 1f); the cubic value 150 emu/cm³ lies below, but no film is cubic. "Approximately 8% lower": 269 vs 293 emu/cm³ (10 nm, c = 6.21 Å) is 8.2% lower, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The distorted-cell Ms values fall in the measured range and the 8% figure recomputes.

### E-03: Disorder explains the Ms discrepancy at 3 nm

**Check.** The 3-nm Ms (193 emu/cm³) is 27% below the value calculated for c = 6.05 Å (264 emu/cm³). The paper attributes this to disorder, which it does not measure (D-06); magnetic dead layers or intermixing at the two interfaces, which matter most in the thinnest film, are not considered.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9, Fig. 1(f), Fig. 4(b)
- **Would settle it:** Ms against thickness fitted for a dead layer, or a measured order parameter for the 3-nm film.
- **Summary:** A plausible explanation, but disorder is not measured and interface dead layers are not considered.

### E-04: KU agrees in magnitude and evolution

**Claim (verbatim).** "Both the magnitude and the evolution of the calculated KU agree well with the experimental observations." (p. 9)

**Internal evidence.** At matching c: calculated 1.06 vs measured 2.17 ×10⁶ erg/cm³ at c ≈ 6.05–6.06 Å (3 nm), a factor of 2; 3.13 vs 3.92 at c = 6.21 Å (10 nm), 20% lower; 3.08 (c = 6.15 Å) vs 1.80 at c = 6.13 Å (40 nm) and 3.85 at c = 6.16 Å (6 nm). The calculated KU rises monotonically with c; the measured KU does not (A-12). Neither carries an uncertainty.

**Literature.** [C-003] reports a positive c/a–KU correlation in Mn–Co–Ga.

**Alternatives.** Not applicable.

**Standard practice.** Comparison against measured c/a (P-29).

**Strongest reading.** The calculated KU has the right order of magnitude and rises with c, as the 3–10-nm films do; it does not reproduce the 40-nm value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(f), Fig. 4(b), p. 9
- **Would settle it:** KU computed with the measured a and c of each film, compared point by point.
- **Summary:** Right order of magnitude and trend for 3–10 nm; off by a factor of 2 at 3 nm and 1.7 at 40 nm.

### E-05: Sizable intrinsic SHC

**Claim (verbatim).** "First-principles calculations reveal a sizable intrinsic spin Hall conductivity (SHC) in MCG" (Abstract; p. 9)

**Internal evidence.** Fig. 4(b) gives SHC of 238–655 Ω⁻¹cm⁻¹ for c = 5.77–6.21 Å, from a Wannier-based linear-response calculation [36]. The tensor component, magnetization direction, k-mesh and broadening are in S6, not supplied (P-2, P-30); units lack the usual ħ/e.

**Literature.** Intrinsic SHC of a few hundred (ħ/e) Ω⁻¹cm⁻¹ is common in Heusler compounds; the cited survey [25] was not opened.

**Alternatives.** Not applicable to a model result.

**Standard practice.** State the component and convergence (P-30).

**Strongest reading.** The calculation gives an intrinsic SHC of a few hundred (ħ/e) Ω⁻¹cm⁻¹ for the model cell; the claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), p. 9
- **Summary:** The calculation gives a few hundred Ω⁻¹cm⁻¹, as claimed; set-up details are in missing S6.

### E-06: Originating from topological band structure

**Check.** The evidence offered (Weyl points near EF) is in S7, not supplied; the main text shows no Berry-curvature decomposition of the SHC, and itself names a non-topological cause, the position of EF relative to the t2g/eg manifolds (E-10).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: pp. 9–10 (S7 not supplied)
- **Would settle it:** S7, and a k-resolved spin Berry curvature showing the share of the SHC from the Weyl points.
- **Summary:** The topological origin rests on missing S7, and the text gives a non-topological cause as well.

### E-07: SHC values

**Check.** 238.48, 491.97 and 655.53 Ω⁻¹cm⁻¹ agree with Fig. 4(b) (≈ 238, 492, 508, 655 for the four c values). Five significant figures are quoted with no convergence estimate; that precision is not meaningful, but no conclusion depends on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted values match Fig. 4(b).

### E-08: SHC enhanced by distortion without changing sign

**Claim (verbatim).** "which is enhanced by the tetragonal distortion without changing sign." (Abstract; p. 10)

**Internal evidence.** Fig. 4(b): four c values, SHC positive and increasing (238, 492, 508, 655). The calculation's conclusion depends on choices the main text does not give: (i) which component was computed. Current along x and torque from spins along y flowing along z needs σ^y_zx; in a tetragonal cell this differs from σ^z_xy and the other components, and in a magnet it depends on the magnetization direction. (ii) The Fermi level: the features at L and X cross EF exactly in this range of c (Fig. 4c–f, E-10), where the SHC is most sensitive to EF, and the experimental composition (Mn1.6Co1.4Ga), disorder and charge transfer at interfaces shift EF; no SHC(E) curve is shown. (iii) The cell keeps a = 5.77 Å while the films' a is unmeasured (A-04, E-01). (iv) Only intrinsic SHC; extrinsic terms, which can have either sign, are not addressed.

**Literature.** Jadaun et al. find that "Fermi level positioning is critical to the total value of SHC" [C-006]. Leiva et al. measured θSH = −0.19 ± 0.04 in Co2MnGa [C-011]; whether this paper's positive sign uses the same convention is not stated.

**Alternatives.** A different sign for σ^y_zx, or a sign change within ±0.1 eV of EF, would undo the conclusion that the SHC sign is fixed; neither is excluded in the main text.

**Standard practice.** Report the component relevant to the measurement geometry and SHC against energy (P-30).

**Strongest reading.** For the model Mn1.5Co1.5Ga cell with a = 5.77 Å, the computed intrinsic SHC (component unstated) is positive at the calculated EF for all four c values and grows with c.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)–(f), pp. 9–10; C-006
- **Would settle it:** σ^y_zx (magnetization along z) against energy within ±0.2 eV of EF for each c, from S6 or a new calculation.
- **Summary:** Shown for one unstated SHC component at the nominal EF of an idealized cell; the sign's robustness to component, EF and strain state is not shown.

### E-09: Band shifts with distortion

**Check.** The spin-resolved shifts are shown only in S7, not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 9 (S7 not supplied)
- **Would settle it:** Supporting Information S7.
- **Summary:** The evidence is only in missing S7.

### E-10: Fermi level crosses t2g/eg features at L and X

**Check.** In Fig. 4(c)–(f) the circled features at L and X move from ≈ +0.2 eV (c = 5.77 Å) to ≈ 0 eV (c = 6.21 Å). The path labels (L, X, K, W) are those of the cubic zone, applied to a tetragonal cell; which X point is meant is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The circled band features move to EF with increasing c, as stated.

### E-11: Fermi-level design rule "in Heusler compounds" [38]

**Claim (verbatim).** "Previous studies have shown that positioning the Fermi level within the t2g and eg manifolds in Heusler compounds favors a large SHC [38]." (p. 10)

**Internal evidence.** Reference only.

**Literature.** [38] is a study of 5d transition-metal oxides and anti-perovskites, not Heusler compounds [C-006]. It does state a general rule close to the one cited: "for non-zero SHC, the Fermi level should pass through the region where the bands di and dj are crossing or being mixed by SOC", and that structural distortions enhance SHE. See `04_references/ref_38.md`.

**Alternatives.** Not applicable.

**Standard practice.** Cite a Heusler-specific source, or state that the rule is carried over from oxides.

**Strongest reading.** A general design principle for intrinsic SHC, shown for 5d oxides, is applied to a Heusler alloy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** A citation that shows the rule in Heusler compounds, or rewording.
- **Summary:** The cited work concerns 5d oxides; the general rule is there, the Heusler claim is not.

### E-12: Weyl points near EF

**Check.** Shown only in S7, not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 10 (S7 not supplied)
- **Would settle it:** Supporting Information S7.
- **Summary:** The evidence is only in missing S7.

### E-13: Band reconstruction and Weyl points enhance the SHC

**Check.** No decomposition of the SHC into contributions (k-resolved spin Berry curvature, or SHC with and without the bands in question) is shown; the attribution follows from coincidence in Fig. 4 and S7.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, Fig. 4(c)–(f)
- **Would settle it:** k-resolved spin Berry curvature along the path for each c.
- **Summary:** The causes of the enhancement are named but not shown by a decomposition.

### E-14: Co2MnGa Weyl SHE [26–28]

**Claim (verbatim).** "In particular, the Weyl semimetal Co2MnGa exhibits a large SHE associated with Berry curvature near the Fermi level [26-28]" (p. 2)

**Internal evidence.** Reference only.

**Literature.** [26] is on Mn2CoAl, a spin-gapless semiconductor [C-007]; [27] on sputtered Mn2CoGa films [C-008]; [28] on the AHE of Mn2CoAl [C-009, abstract]. None concerns Co2MnGa or its SHE. The statement itself is supported by [22], which the paper cites elsewhere: Leiva et al. report a spin Hall angle in Co2MnGa "among the highest reported for a ferromagnet" [C-011].

**Alternatives.** Not applicable.

**Standard practice.** Correct citation.

**Strongest reading.** Co2MnGa has a large SHE (from [22]); the cited [26]–[28] do not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-007; C-008; C-009; C-011
- **Would settle it:** Replace [26]–[28] by references on Co2MnGa.
- **Summary:** The three references cited concern Mn2CoAl and Mn2CoGa, not Co2MnGa; the statement is true per [22].

## Group E summary

- Verdicts: 5 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: E-05, E-07, E-08
- Registry changes made in this phase: none
