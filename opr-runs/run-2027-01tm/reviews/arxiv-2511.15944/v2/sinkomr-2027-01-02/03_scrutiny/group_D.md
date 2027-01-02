# Phase 3: Group D, Transport and normal-state parameters

### D-01: Resistivity anisotropy by direction

**Claim (verbatim).** "The residual resistivity ratio (ρ(300)/ρ(2)) is 4 and 9.9 along and perpendicular to the c-axis, respectively" (Sec. VI, p. 5)

**Internal evidence.** Fig. 3a,b label the lower curve I ∥ c: ρ0 = 3.34 µΩ cm, ρ(300 K) ≈ 34.5, RRR ≈ 10; I ⊥ c: ρ0 = 9.75, ρ(300) ≈ 40, RRR ≈ 4. The text assigns 4 and 9.75 to 'along' c and 9.9 and '334(2)' (evidently 3.34) to perpendicular. Table I puts 3.34 under 'in ab-plane' and 9.75 'out of ab-plane'. Either the figure legend or both text and table are swapped.

**Literature.** The dirty-limit relation [C-009] gives λab = 299 nm for in-plane ρ = 9.75 µΩ cm (matching µSR at 9.8 mT) and 175 nm for 3.34 (matching the magnetization λ), so it does not decide between figure and text.

**Alternatives.** A legend error in Fig. 3 instead of the text; the paper cannot be used to decide.

**Standard practice.** P-8.

**Strongest reading.** The two directions differ in ρ0 by a factor 2.9; which is which is not reliably stated. The anisotropy and the dirty limit (p. 5) hold under either assignment.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b against p. 5 and Table I
- **Would settle it:** Confirm the contact geometry of each trace and correct figure or text and Table I.
- **Summary:** Fig. 3 shows the opposite assignment.

### D-02: Low disorder

**Claim (verbatim).** "suggesting low disorder in the measured single crystals" (Sec. VI, p. 5)

**Internal evidence.** RRR 4 and 10 with ρ0 3-10 µΩ cm.

**Literature.** None.

**Alternatives.** Point defects or off-stoichiometry within the ±3% EDS uncertainty can give this ρ0.

**Standard practice.** No comparison value is given.

**Strongest reading.** Disorder is moderate: enough to put the sample in the dirty limit (D-09).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Reword.
- **Summary:** RRR of 4-10 is moderate, and the paper concludes the dirty limit.

### D-03: Temperature dependence of resistivity

**Check.** The exponent tends to 1 above about 75 K and exceeds 1 below (Fig. 3a inset). This is qualitative; no Bloch-Grüneisen fit is made.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The measured shape is the ordinary metallic one; no BG fit is shown.

### D-04: Fermi-liquid exponent

**Claim (verbatim).** "The intermediate temperature range resistivity can be approximated with an exponent γ=2, consistant with Fermi-liquid behavior" (Sec. VI, p. 5)

**Internal evidence.** Fig. 3b fits T² up to 35 K; Fig. 3d fits T⁵ up to 25 K; the paper says the exponent cannot be determined.

**Literature.** None.

**Alternatives.** Electron-phonon scattering in a crossover region gives an apparent exponent near 2.

**Standard practice.** A Fermi-liquid attribution would need T² below the phonon range (P-5).

**Strongest reading.** The data can be approximated by T² over a window; this does not identify Fermi-liquid scattering.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Fit ρ0 + AT² + Bloch-Grüneisen together.
- **Summary:** A T² fit works over a window, but so does T⁵, as the paper says.

### D-05: Carrier density

**Claim (verbatim).** "Hall measurements reveal a high carrier density of n =1.68(31) × 1028 /m3" (Sec. VI, p. 5; Sec. IX)

**Internal evidence.** No Hall trace, geometry, field range or temperature appears anywhere; Sec. IX adds 'hole-like carriers'.

**Literature.** None.

**Alternatives.** A single-band reading of Hall data in a multiband metal can be far from the true density.

**Standard practice.** P-1, P-2.

**Strongest reading.** Not evaluable beyond the statement; the value feeds m*, vF, le and λL.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Show ρxy(H) and state temperature and analysis.
- **Summary:** No Hall data, method or temperature is given, nor support for 'hole-like carriers'.

### D-06: Mean free paths and effective mass

**Claim (verbatim).** "The estimated coherence lengths ξ0 (127.74 nm, 62.4 nm ) exceed the mean free paths l (55.4(11.7) nm, 19.5(4.1) nm)" (Sec. V, p. 5; Table I)

**Internal evidence.** m* = 2.51 me follows from γn = 2.76 (3.1 for 3.4). le = ħkF/(ne²ρ) gives 58 and 20 nm with ρ0 = 3.34 and 9.75; the quoted 55.4 and 19.5 nm correspond to the T⁵-fit values 3.50 and 9.97. Direction labels follow D-01. The ξ0 values are treated in D-08.

**Literature.** Free-electron relations.

**Alternatives.** None.

**Standard practice.** P-9.

**Strongest reading.** le is about 20-60 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** State which ρ and m* are used.
- **Summary:** The mean-free-path scale holds, but inputs and direction labels are inconsistent.

### D-07: London depth discrepancy

**Claim (verbatim).** "This could be due to the fact that the London model is a simplistic treatment of a singleband isotropic material, unlike BiPt, which is a multiband anisotropic system" (Sec. V, p. 5)

**Internal evidence.** λL = (m*/µ0ne²)^½ = 65 nm recomputes. The difference from 180-300 nm is what dirty-limit enhancement λL(1+ξ0/le)^½ gives: with BCS ξ0 = 0.18ħvF/kBTc ≈ 420 nm and le = 58 or 20 nm it is 186 or 305 nm.

**Literature.** [C-009] for the dirty-limit relation.

**Alternatives.** Disorder, the ordinary explanation, is given in the next sentence of the paper.

**Standard practice.** P-5.

**Strongest reading.** The clean London depth is not the expected λ of a dirty sample; no multiband conclusion follows.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Compare with λ from Eq. 9 using a computed ξ0.
- **Summary:** The paper's own Eq. 9 (impurity scattering) already accounts for the difference; multiband effects are not shown.

### D-08: BCS coherence lengths

**Claim (verbatim).** "The estimated coherence lengths ξ0 (127.74 nm, 62.4 nm )" (Sec. V, p. 5; Table I)

**Internal evidence.** 127.74 nm equals le[(λGL/λL)²-1] only with λGL = 178.6 and le = 19.5 nm, which Table I assigns to the other direction; 62.4 nm I could not reproduce from any pairing. A BCS estimate from the paper's vF gives about 420 nm. Inverting Eq. 9 also assumes the λGL it is meant to explain.

**Literature.** Standard BCS ξ0 = 0.18ħvF/kBTc (recalled, not checked).

**Alternatives.** None.

**Standard practice.** P-2, P-9.

**Strongest reading.** ξ0 is not established; either estimate exceeds le.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** State the formula and inputs.
- **Summary:** No derivation is given; the values do not follow from the paper's inputs.

### D-09: Dirty limit

**Claim (verbatim).** "Magnetization and electronic transport studies reveal that BiPt lies within the dirty limit" (Abstract; Sec. V, p. 5)

**Internal evidence.** The quoted ξ0 values are unreliable (D-08), but ξ0 ≈ 340-420 nm from vF (m* 2.5-3.1) exceeds le = 20-60 nm by 6-20 times.

**Literature.** [C-009]: the dirty-limit relation gives λab = 175 to 299 nm for ρ = 3.34 or 9.75 µΩ cm (Tc = 1.2 K), the range of the measured values.

**Alternatives.** A wrong Hall density would shift le and vF; ξ0/le stays well above 1 even for a factor-2 error in n.

**Standard practice.** P-14.

**Strongest reading.** BiPt samples here are in the dirty limit.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** le of 20-60 nm is well below the BCS coherence length, despite errors in the paper's ξ0.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05
- Registry changes made in this phase: none
