# Group E: First-principles calculations and mechanism

### E-01: Stability of the Al2CoFe model

**Check.** SM Fig. S3 is a phonon dispersion at 0% strain with no imaginary branch, which supports dynamical stability of the unstrained cell. It shows about five distinct branches where a four-atom cell has twelve (degeneracies may account for some; the cell is not stated). The formation energy is said to be negative; no value, reference phases or convex-hull comparison is given in the main text or the SM, and a negative formation energy does not by itself show stability against competing phases (CoAl-type B2 plus Fe-rich phases). Phonons are not shown for the strained cells, including the ±1% states where the magnetic state changes (P-28, P-29).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** the formation energy against competing phases, and phonons of the strained cells.
- **Basis:** paper: p. 4; SM S3, Fig. S3
- **Summary:** Dynamical stability shown at 0%; thermodynamic stability rests on an unshown negative formation energy.

### E-02: Antiparallel Co–Fe moments at zero strain

**Check.** Table I gives Co −0.708 and Fe +1.887 µB at 0% for Al2CoFe, as quoted. Their sum is 1.18 µB, while Fig. 5b gives 1.98 µB/f.u. at 0%, a difference of +0.80. At −1% the site sum is 3.64 µB against 3.14 µB in Fig. 5b (−0.50), at −5% 3.53 against 3.15 (−0.38), at +1% 1.59 against 1.48, at +5% 1.41 against 1.39 (recomputed). For stoichiometric Co2FeAl the site moments (2 × 1.169 + 2.964 = 5.30) differ from 5.000 by −0.30, which sits with small negative Al and interstitial moments. A +0.80 offset for Al2CoFe at 0% is not explained. The tensile site sums (1.59, 1.89, 1.75, 1.65, 1.41 µB at +1 to +5%) are also not monotonic and not flat, whereas Fig. 5b is flat from +2% (1.40 µB). The paper compares no energies of the ferrimagnetic and ferromagnetic states, so the antiparallel state being the ground state is not shown, and the sharp change of the Co moment between 0 and −1% suggests competing minima. The model composition has Co:Fe = 1:1; the film has 1.57:1 (SM Fig. S5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** energies of FM, ferrimagnetic and non-magnetic starting states at each strain, and a table of Al and interstitial moments.
- **Basis:** paper: Table I; Fig. 5b; SM Fig. S5
- **Summary:** Site moments match the text; the totals in Table I and Fig. 5b differ by up to 0.8 µB and energetics are not shown.

### E-03: Inverted strain response of the Al2CoFe model

**Check.** Fig. 5b and Table I: total moment 1.98 µB at 0%, 3.14 at −1% and constant to −5%, 1.48 at +1% and 1.40 from +2 to +5%. The sign of the change matches the sentence. Two limits belong with it: the response is a jump between 0 and ±1% followed by a plateau, not a graded response, and no calculation lies between 0 and 1%. The strains (1–5%, "epitaxial" in Table I and Fig. S9, "uniaxial" in the text) are 4–20 times the experimental 0.25%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table I and Fig. 5b show the sign pattern at |ε| ≥ 1%; a jump, not a graded response.

### E-04: "consistent with the experiment"

**Claim (verbatim).** "is consistent with the experiment [Fig. 4 (a)]" (p. 4, after the Fig. 5b statement)

**Internal evidence.** What agrees: the sign (compression raises, tension lowers the total moment). What does not, or is untested:
1. Range. DFT 1–5% against experiment 0–0.25% (4–20 times); nothing is computed below 1%.
2. Shape. DFT is a jump and a plateau (Fig. 5b: 3.14 flat from −1 to −5%); experiment is graded and still rising at −0.25% (Fig. 4a: 10.22, 10.04, 10.38, 11.65).
3. Magnitude. Experimental Ms at 0% is 5.08 µB per formula unit at the model volume (C-01), 2.6 times the model's 1.98 µB; at −0.25% it is 5.8 µB, above the model's largest value (3.15 µB) and above the stoichiometric 5 µB.
4. Composition. Co:Fe is 1.57:1 in the film (SM Fig. S5), 1:1 in the model.
5. Structure and strain type. An ordered cell with epitaxial strain against an amorphous film under uniaxial strain, as the paper states ("these models do not represent the exact amorphous structure").
The sign agreement is real; no quantitative agreement is shown.

**Literature.** Ordered Co2FeAl calculations under strain exist (C-003, abstract); none addresses this model.

**Alternatives.** Any non-intrinsic cause of the C-01 trend would give a trend with this sign and no relation to the calculation.

**Standard practice.** A comparison states the calculated and measured change at the same strain, with the calculation covering the measured range (P-28, P-29).

**Strongest reading.** The calculation and experiment agree in the sign of the response only.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** the calculation for 0–0.5% uniaxial strain with the film's Co:Fe ratio, with the calculated and measured Ms on one scale.
- **Basis:** paper: Fig. 4a; Fig. 5b; Table I; SM Fig. S5
- **Summary:** Only the sign agrees; DFT strains are 4–20 times larger, jump-like, and the absolute moments differ by a factor of about 2.6.

### E-05: Co spin flip under compression

**Check.** Table I: Co −0.708 (0%), +0.908 (−1%), then 0.861–0.898 to −5%; Fe 1.887 to 2.729. The statement describes the model correctly. The transition lies between 0 and −1%, where no calculation is reported, and with tension the Fe moment also rises (1.887 to 2.492 at +1%), so the reduction of the total moment under tension is entirely from the Co side, as the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table I shows the Co sign change between 0 and −1% in the model.

### E-06: Origin in exchange splitting against crystal field

**Claim (verbatim).** "First-principles calculations reveal that this unconventional response originates from a strain-induced competition between exchange splitting and crystal-field effects in an inverse-Heusler-like local environment created by Al enrichment." (Abstract)

**Internal evidence.** The causal chain has four links, and each needs support. (1) The effect is an intrinsic strain response of the material: not established (C-01). (2) The model represents the film: it has Co:Fe 1:1, an ordered cell and a different strain type (E-04, F-01). (3) The model's behaviour has this mechanism: the text relies on the PDOS in SM Fig. S9 (at −3, 0, +3%), which shows qualitative changes of d-derived peaks near E_F; the claim that tension "sharpens the DOS near EF" is not what Fig. S9 shows (sharpest near-E_F feature at 0%, panel e; panel f not visibly sharper than d), and no exchange splitting or crystal-field splitting is computed or compared (E-08). The Landau model (Eqs. 1–7) is "not fitted to the DFT data" (E-09). (4) The robustness against U and starting magnetic state is not shown (E-10). The moment sign change between 0 and −1% is a magnetic-state transition, which the data describe but do not trace to a competition of the two named energy scales.

**Literature.** None cited for the mechanism. Ordered-Co2FeAl strain calculations exist (C-003).

**Alternatives.** Magnetic-state bistability of an itinerant ferrimagnet near a moment collapse, which would follow from any hybridisation or volume change; DFT+U with large U (3.5 and 4.5 eV) producing a metastable antiparallel state.

**Standard practice.** Quantify the exchange splitting and ligand-field splitting against strain, compare energies of magnetic states, and test U (P-28, P-29).

**Strongest reading.** In an ordered Al2CoFe cell, DFT+U gives a Co moment that changes sign between 0 and −1% strain, with a net moment that jumps, and the paper traces the model's inversion to this change of Co alignment (p. 4, right column: "The origin of this inversion can be traced to the instability of the antiparallel Co-Fe alignment"; Table I; E-05). Attribution to a named competition of exchange splitting and crystal-field effects, and relation to the film, are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** a computed exchange-splitting and ligand-field-splitting analysis against strain with the film's composition, the energy landscape of the magnetic states, and an element-resolved experiment (XMCD or polarised neutron reflectivity) on the strained film.
- **Basis:** paper: Table I; Fig. 5; SM Fig. S9; pp. 4–6
- **Summary:** Only a model-level origin (Co-moment sign change) is shown; no computation separates exchange from crystal-field effects and the model is not tied to the film.

### E-07: "Sublattice-dependent magnetic state, consistent with ... reconfiguration of Co and Fe moments"

**Claim (verbatim).** "This leads to a highly sensitive, sublattice-dependent magnetic state, consistent with a strain-induced reconfiguration of Co and Fe moments." (Abstract)

**Internal evidence.** The sublattice dependence exists in the calculation (Table I). Experimentally, only the total Ms and MOKE loops are measured; no probe resolves Co and Fe moments (XMCD, polarised neutrons, Mössbauer). "Consistent with" therefore compares the sign of one scalar. The same limits as E-04 apply.

**Literature.** None.

**Alternatives.** Any mechanism that changes the total moment, including C-01's non-intrinsic ones.

**Standard practice.** An element-resolved measurement for a sublattice claim (P-13).

**Strongest reading.** The calculation has a sublattice-dependent response; the experiment gives no information on sublattices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** XMCD at the Co and Fe L edges on films at ±0.25%.
- **Basis:** paper: Table I; Fig. 5b; Fig. 4a
- **Summary:** Sublattice reconfiguration appears only in the ordered-cell calculation; no experiment resolves Co and Fe.

### E-08: DOS statement

**Check.** SM Fig. S9 d–f (Al2CoFe, −3, 0, +3%): the sharpest near-E_F structure, a minority-spin peak ≈ −9.7 states/eV at ≈ −0.15 eV, is in panel e (0%); panel f (+3%) has peaks of ≈ −5 at +0.25 eV, no sharper than panel d (−3%, ≈ −4.5 at +0.35 eV). The text's monotonic pattern (compression broadens, tension sharpens) is not visible (reading by eye from the SM image). "Crystal-field effects over exchange" is not quantified by any calculation or by the figure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** a numerical measure of near-E_F DOS and exchange and ligand-field splittings at several strains.
- **Basis:** paper: SM Fig. S9
- **Summary:** Fig. S9 does not show the claimed monotonic sharpening with tension and no splitting is quantified.

### E-09: Landau picture

**Check.** Eqs. 1–7 are algebraically consistent (differentiating Eq. 3 gives Eq. 5; Eq. 6 is the Hessian). The coefficients are "not fitted to the DFT data" and the paper calls the model "a minimal interpretive framework rather than a quantitative fit". No Hessian eigenvalue is computed, so "lies close to a soft sublattice-compensation instability" is an assertion, and a model with several free coefficients can describe either sign. The paper states this limit itself, in the text and in SM S9.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** fit the coefficients to the DFT moments and compute the Hessian.
- **Basis:** paper: pp. 5–6, Eqs. 1–7; SM S9
- **Summary:** The Landau parameters are not fitted; the soft-mode statement is an illustration.

### E-10: Insensitivity to U

**Check.** U_Co = 3.5 eV and U_Fe = 4.5 eV are used; "any change in the U parameters around these values does not impact the results significantly" is stated with no data in the main text or the SM. The paper reports a magnetic-state transition and a sign flip of Co, features that can depend strongly on U and on the starting configuration; the denser k-mesh is not stated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** Table I for several U values and for FM and ferrimagnetic starting states.
- **Basis:** paper: p. 2, right column; SM S3 (no U data)
- **Summary:** U-robustness is asserted with no data, for a magnetic-state transition.

## Group E summary

- Verdicts: 2 Supported, 5 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-05, E-06
- Registry changes made in this phase: none
