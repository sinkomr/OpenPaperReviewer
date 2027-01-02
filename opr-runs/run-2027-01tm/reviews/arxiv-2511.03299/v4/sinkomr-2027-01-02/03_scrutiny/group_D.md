# Phase 3, Group D: Cluster-model fits and parameters

### D-01: XAS peak position confirms Co2+ (d7)

**Claim (verbatim).** "Our data of Fig. 8(b) also shows a very similar spectrum with the Co L3 main peak at hν = 778.8 eV and confirms the divalent Co2+ (d7) configuration in CoTe2." (§III.D)

**Internal evidence.** Peak position compared with ref 47; no reference spectra of other Co valences or metal. The later fit gives 11% d7 and dn = 8.14.

**Literature.** Ref 47 was reached only as an abstract, which reports XANES evidence of charge transfer to nanotubes and states no L-edge position or valence [C-004].

**Alternatives.** A metallic, covalent Co state gives a single broad L3 line near 778–779 eV; a different formal valence with fractional Te charge (A-02). No calculation with another starting basis is shown.

**Standard practice.** Compare references of known valence, or show that a d7 basis is preferred to alternatives (P-8, P-20).

**Strongest reading.** Two CoTe2 samples show a similar Co L3 line, and a d7-based three-configuration model can be made to resemble it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §III.D, Table V; C-004
- **Would settle it:** Cluster fits from a d6 basis and comparison with Co metal and Co3+ reference spectra.
- **Summary:** Agreement with another CoTe2 sample’s peak position does not determine the valence; the fit then gives d8.14.

### D-02: Calculations reproduce the spectra

**Claim (verbatim).** "we carried out an extensive set of calculations varying the values of ∆, T eg , T t2g (=T eg /2) and 10Dq to obtain calculated spectra very similar to the experimental spectra, as shown in Figs. 8(a-d)." (§III.D, Fig. 8)

**Internal evidence.** Fig. 8. CoO and the CoTe2 XAS agree in main features. In Fig. 8a the calculation has separate peaks near 780, 782 and 784 eV where the data show a smooth tail and one broad hump; the CoTe2 L3 line is also somewhat narrower than measured.

**Alternatives.** Similar visual agreement with other parameter sets: Fig. S1b is nearly unchanged for Δ from −3 to +2 eV.

**Standard practice.** A stated figure of merit and parameter ranges (P-14, P-20).

**Strongest reading.** The model reproduces main-line positions, spin-orbit intensities and overall satellite weight, not the satellite shape of CoTe2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8a, Fig. S1a,b
- **Would settle it:** A quantified residual over the parameter space, and a model with a ligand band (Anderson impurity) for the metallic screening.
- **Summary:** Main lines and XAS are reproduced; the CoTe2 2p3/2 satellite region has calculated structure absent from the data.

### D-03: The cluster model independently validates Udd

**Claim (verbatim).** "We then used the obtained Udd in CT cluster model calculations to simulate the Co 2p core-level PES and L-edge XAS in order to independently validate the Udd value." (§III.C)

**Internal evidence.** Udd is fixed to 3.0 eV (§III.D). SM scans Δ, Fk and Gk for CoTe2; the Udd scan (Fig. S2a,b) is for CoO only.

**Alternatives.** Other Udd with re-optimized Δ, Fk, Gk could fit equally well; nothing shown excludes it.

**Standard practice.** A validation would vary Udd and show that the fit degrades (P-13, P-20).

**Strongest reading.** The spectra are compatible with Udd = 3.0 eV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §III.C, §III.D, Figs. S1, S2
- **Would settle it:** Fits over Udd = 2–6 eV with the other parameters re-optimized.
- **Summary:** Udd is an input held fixed, and no Udd scan is shown for CoTe2.

### D-04: CoTe2 is negative-Δ, Δ = −2.0 eV

**Claim (verbatim).** "The obtained parameters show that CoTe2 is a negative-∆ system, while CoO is confirmed to be a positive-∆ system" (§III.D; Table IV)

**Internal evidence.** Fig. S1a: calculations with Δ ≥ +1 eV have satellite peaks clearly unlike the data; −3 to 0 eV differ by smaller amounts, none matching the satellite shape. Fig. S1b (XAS) discriminates weakly. Δ was scanned in 1 eV steps with Udd, Teg, 10Dq and the 0.5 Slater reduction fixed.

**Literature.** A negative Δ for a late-3d telluride follows the ligand electronegativity trend the paper cites (ref 13, not read); the companion NiTe2 preprint reports Δ = −2.8 eV by the same method [C-005], which is not independent.

**Alternatives.** Correlated changes of Udd, Teg and Δ; metallic screening from Te states not in a single cluster; a different d basis (A-02). None is tested.

**Standard practice.** Joint parameter uncertainties (P-14, P-20).

**Strongest reading.** Within a d7-based single-cluster model with Udd = 3 eV and Slater integrals halved, Δ ≲ 0 fits better than Δ ≥ +1 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S1a,b; §III.D
- **Would settle it:** A joint Δ–Udd–Teg fit with residuals and intervals.
- **Summary:** Small or negative Δ is favoured within this model; −2.0 eV has no stated range and rests on satellite detail the model does not reproduce well.

### D-05: CoO parameters (5.0, 4.0) eV, positive Δ

**Claim (verbatim).** "Udd and CT energy ∆ are (3.0 eV, -2.0 eV) for CoTe2, and (5.0 eV, 4.0 eV) for CoO" (abstract; Table IV)

**Internal evidence.** This block judges the CoO values only; the CoTe2 values in the same sentence are C-05 and D-04. Fig. S2 scans Udd and Δ; Fig. 8c,d agree well.

**Literature.** Published CoO values: U = 5.3, Δ = 5.5 eV [C-006]; Udd = 6.8, Δ = 4.1 eV [C-007]. All give positive Δ.

**Alternatives.** Other values within about 1–2 eV, as the literature spread shows; the sign is not in doubt.

**Strongest reading.** CoO is a positive-Δ insulator with Udd of about 5 eV or more.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The CoO part agrees with published analyses and with the SM scans. The CoTe2 part is judged in C-05 and D-04.

### D-06: Source of the CoO Udd

**Claim (verbatim).** "a value of Udd = 5.0 eV for CoO (from ref.48 )" (§III.D)

**Internal evidence.** SM Table I lists 5.3 eV for ref 48 and 5.0 eV for this work.

**Literature.** van Elp et al. give U = 5.3 eV, Δ = 5.5 eV [C-006].

**Alternatives.** Rounding or an own re-optimization (Fig. S2 scans 4–7 eV), which the sentence does not say.

**Strongest reading.** 5.0 eV is the authors’ optimized value, close to the published 5.3 eV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM Table I; C-006
- **Would settle it:** Say that 5.0 eV is this work’s value.
- **Summary:** Ref 48 reports U = 5.3 eV, as the paper’s own SM table also says.

### D-07: Hybridization weaker in CoTe2

**Check.** Fitted ratio 1.2/2.5 = 0.48. A d^−3.5 scaling of p–d hopping (textbook estimate, not checked against a source here) gives (2.13/2.565)^3.5 = 0.52. No Teg scan of the fit is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fitted ratio 0.48 agrees with a bond-length scaling estimate.

### D-08: dn = 8.14, dominant d8L

**Check.** The number follows from the weights (recomputed 8.14). It is a property of the fitted model, not an independent measurement; see D-04 for the inputs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct output of the stated model; its reliability is that of D-04.

### D-09: Parameters checked by systematic calculations

**Claim (verbatim).** "The values of negative-∆, Udd , as well as the Slater parameters Fk and Gk for CoTe2 and CoO were checked by systematic calculations to determine optimal parameters" (§III.D)

**Internal evidence.** Fig. S1 scans Δ, Fk, Gk. Fk,Gk = 0.5 for CoTe2 (0.8 for CoO) appears only in the SM; the Methods describe 0.8 as the usual correction.

**Literature.** No outside source needed.

**Alternatives.** Not applicable beyond D-04.

**Standard practice.** List every input including Upd and widths, and scan or justify each (P-2, P-20).

**Strongest reading.** Δ and the Slater reduction were scanned one at a time by eye.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, SM SN1, Figs. S1, S2
- **Would settle it:** Full input list and scans.
- **Summary:** For CoTe2 only Δ, Fk and Gk are scanned; Udd, Teg and 10Dq are not, and Upd is not given.

### D-10: Δ/Teg varies little among negative-Δ materials

**Claim (verbatim).** "for negative-∆ cases, while Udd varies between 3.0 eV to 7.0 eV, the scaled Coulomb energy Udd /T eg and ∆ /T eg show small variation." (§III.E, Table IV)

**Internal evidence.** Table IV: Δ/Teg = −1.7, −0.8, −0.7 for CoTe2, CrTe, NaCuO2.

**Literature.** NaCuO2 negative Δ is confirmed [C-008].

**Alternatives.** None.

**Strongest reading.** Udd/Teg is similar for the three; Δ/Teg is negative for all but not similar.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table IV
- **Would settle it:** Reword, or define what variation counts as small.
- **Summary:** Udd/Teg is similar (2.5–2.7), but Δ/Teg ranges over more than a factor of two (−1.7 to −0.7).

### D-11: Similarity to metallic RNiO3

**Claim (verbatim).** "using these values of Udd , our calculations indicate CoTe2 is a negative-∆ material with a dominant 3dn+1 L1 contribution in the ground state. This indicates a very similar electronic structure like the high temperature metallic phase of RNiO3 ." (§III.E)

**Internal evidence.** Table V: Udd 3 vs 6–7 eV, Teg 1.2 vs 2.6–3.0 eV, d9L2 25% vs 10–15%.

**Literature.** Green et al. use Udd = 6 eV, Δ = −0.5 eV, Veg = 3.0 eV for nickelates in a double-cluster model [C-009].

**Alternatives.** Any strongly covalent d7 compound would share dominant d8L weight.

**Strongest reading.** Both have ground states dominated by d8L.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table V; C-009
- **Would settle it:** State which properties are meant to be similar.
- **Summary:** Both have a dominant d8L weight; Udd, Δ and Teg differ by factors of two or more.

### D-12: dn for RNiO3 from ref 54

**Claim (verbatim).** "d n count 8.14 7.76 7.83" (Table V)

**Internal evidence.** 0.24×7 + 0.61×8 + 0.15×9 = 7.91. The other two columns recompute correctly.

**Literature.** The ref 54 preprint gives the parameters but the weights are shown only graphically [C-009].

**Alternatives.** A typo in a weight or in the count.

**Strongest reading.** The column has a dominant d8L weight; one of its numbers is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table V
- **Would settle it:** Check the source values.
- **Summary:** The third column’s own weights give 7.91, not 7.83.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
