# Group D: model and rules

### D-01: the "concise formula"

**Claim (verbatim).** "According to a multi-domain model, a concise formula of this Hall magnetoresistance was revealed" (Abstract)

**Internal evidence.** No formula relating R* to the Hall resistances is written anywhere: not in the text of pp. 4-7, Fig. 3 or a caption. The paper gives R* = ΔU/I (a definition), says "By using the formula" (p. 7), and plots "Calc. from (a,b)" in Fig. 4(c,d). A reader can reverse-engineer it: the calculated curves follow R*(CD) = −R*(AB) = [Ryx(CA) − Ryx(DB)]/2, which matches the values digitized here to about 0.5 Ω.

**Literature.** For a single wall far from the probes the corresponding result is in Cheng et al. [C-001], whose Eq. (4) gives the longitudinal signal in terms of the Hall resistivity; Fujiwara et al. state that the antisymmetric part equals Ryx [C-003].

**Alternatives.** The formula may be in the unavailable "Fig. S3" material; the main text does not say so.

**Standard practice.** The central result should be written out with its sign convention and assumptions (P-2).

**Strongest reading.** A relation between edge resistances and the two Hall resistances was used, and can be inferred from Fig. 4.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 4-7, Fig. 4; C-001
- **Would settle it:** The equation, its derivation and its validity conditions in the text.
- **Summary:** The announced formula is never written; it has to be inferred from the calculated curves in Fig. 4.

### D-02: experimental verification of the formula

**Claim (verbatim).** "By using the formula to obtain R*xx(AB) and R*xx(CD). They closely coincide with our experimental measurements (Fig. 4(c, d)), which proves good verification of our conclusions." (p. 7)

**Internal evidence.** For any electrostatic potential, U_CD − U_AB = (U_C − U_A) − (U_D − U_B) = U_CA − U_DB. So R*(CD) − R*(AB) = Ryx(CA) − Ryx(DB) holds whatever the domains, material or model. Digitized values obey it to about 0.5 Ω (for example at +225 Oe: (27.6 + 9.6)/2 = 18.6 against (40 − 3)/2 = 18.5 Ω). The model's content is the other combination, [R*(AB) + R*(CD)]/2 = 0. It is +8 to +10 Ω at +215 to +235 Oe, about half the antisymmetric part (17-21 Ω), and about −4 Ω at −200 to −230 Oe. At +215 Oe the calculated AB and CD are −20.6 and +20.8 Ω; the measured ones are −11.1 and +30.0 Ω. In the two-domain plateaus the departure is 2-3 Ω.

**Literature.** The edge relation follows from device symmetry and a wall away from the probes [C-001].

**Alternatives.** The mismatch is not sweep-to-sweep scatter: AB and CD were recorded simultaneously, and their difference agrees with the separately recorded Hall loops.

**Standard practice.** Test the part not fixed by circuit identity, and state the residual (P-15, P-4).

**Strongest reading.** The Hall and longitudinal data are mutually consistent, and the equal-and-opposite form holds to within a few ohms when one Hall pair is fully reversed and the other is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a-d)
- **Would settle it:** A plot of R*(AB) + R*(CD) over the loop, with a model (for example a potential-flow solution with imaged domains) that predicts it.
- **Summary:** The matching half is a circuit identity; the model-specific half fails by up to 10 Ω in the intermediate state.

### D-03: pseudo-resistance from AHE field redistribution

**Claim (verbatim).** "Rather than the real change of longitudinal resistance, this Hall magnetoresistance originates from an additional electric field distribution induced by the transverse giant AHE through the domain wall" (Abstract)

**Internal evidence.** The signal reverses between the two edges (Fig. 4(c,d)), is confined to unsaturated states (Fig. 2) and its edge-antisymmetric part equals half the Hall difference. A local change of material resistivity would give the same sign on both edges. The edge sum is also mostly odd under field reversal (half sum +9.5 Ω at +215 Oe, −4.2 Ω at −215 Oe), whereas a wall resistivity is even; the even remainder of a few ohms cannot be assigned.

**Literature.** Established for single and multiple walls [C-001] [C-002] [C-003].

**Alternatives.** A true domain-wall resistance is even in the edge exchange and small; Fujiwara et al. find about 1.2-1.6 Ω per wall in an 80 µm wide film [C-003]. The symmetric part seen here (up to 10 Ω) is larger, but a Hall-driven redistribution can itself be symmetric (D-05), so it does not require a resistivity change.

**Standard practice.** Domain imaging would show the walls directly (P-16). Good to have; the edge reversal already carries the argument.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Edge-sign reversal and the Hall-difference relation match the established mechanism; no domain imaging.

### D-04: rule 1

**Check.** With UCA = UDB the identity in D-02 gives R*(CD) = R*(AB), so a uniform sample has no edge-antisymmetric part; Figs. 2 and 4 show no signal when saturated. The converse (UCA = UDB implies no domains) is not claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No edge-antisymmetric signal appears in saturated states, as symmetry requires.

### D-05: rule 2, R*(CD) = −R*(AB)

**Claim (verbatim).** "Second, R*CD=-R*AB, which is a way to distinguish between R* and normal R by examining the signs measured from two boundaries of the sample." (p. 6)

**Internal evidence.** Fig. 4(c,d), digitized (±1.5 Ω): at +165 Oe AB, CD = −36.4, +41.2; at +215 Oe −11.1, +30.0; at +235 Oe −8.6, +25.2; at −200 Oe +18.2, −26.9 Ω. The signs are opposite, but magnitudes differ by up to a factor of 3.

**Literature.** Cheng et al. derive edge antisymmetry using mirror symmetry of the leads and a wall configuration [C-001]; their own two edges differ in size.

**Alternatives and reason.** In a sheet with uniform σxx and position-dependent Hall angle h(x,y), to first order in h, a part of h that is even across the width gives a potential change of opposite sign on the two edges; a part that is odd across the width gives the same sign on both (calculation by parity of ∇²δφ and its boundary condition). The latter matters where the domain pattern near a voltage probe is not mirror-symmetric across the width, as is likely while junction DB switches in several steps.

**Standard practice.** State the symmetry assumption (P-15).

**Strongest reading.** Opposite signs on the two edges; each edge within about 3 Ω of half the Hall difference (magnitudes within about 6 Ω of each other) on the plateaus where junction CA is reversed and DB is not; not a general rule for arbitrary multi-domain patterns.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(c,d); C-001
- **Would settle it:** Edge sum against field, with domain images at the fields where it is nonzero.
- **Summary:** In the paper's own intermediate state the edges differ by up to about 19 Ω, a factor of about 3.

### D-06: rule 3

**Check.** Fig. 4(c,d) shows R* changing sign between the two sweep branches with similar shape. Matched fields differ by about 6 Ω at several points, and by more near the last switching steps (for example R*(AB) −36.4 at +175 and +42.9 at −175 Oe), which may reflect non-identical domain patterns.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Approximate antisymmetry under reversal is visible in both edge loops.

### D-07: generality of the formulas

**Claim (verbatim).** "More generally, the formulas are also applicable in the case of Fig. 3(a2), in which random multi-domain states including 180° or arbitrary-angle reverse magnetic domains, and inhomogeneous compositional domains are distributed in the matrix" (p. 4)

**Internal evidence.** The support is "see more details in Fig. S3", which was not supplied and is not among arXiv ancillary files. The main text shows no test with arbitrary-angle or compositional domains. The parity argument in D-05 indicates that an edge-by-edge formula cannot hold for random patterns, while the difference relation holds always.

**Literature.** Multi-domain cases have been treated numerically [C-002].

**Alternatives.** Fig. S3 may restrict the patterns considered.

**Standard practice.** Derivation with assumptions (P-15).

**Strongest reading.** The difference R*(CD) − R*(AB) follows the Hall difference for any pattern.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4 (Fig. S3 absent)
- **Would settle it:** Fig. S3 and a solution for a pattern that is asymmetric across the width.
- **Summary:** The evidence is in missing material, and a symmetry argument limits what it could show.

### D-08: nucleation at the same defects

**Claim (verbatim).** "As the reverse domains tend to nucleate at the same locations of defects[16-19]" (p. 5)

**Internal evidence.** Fig. 4(a,b) loops are roughly, not exactly, symmetric between branches (CA switches near +140 and −130 Oe).

**Literature.** Abstracts of [16] (bubble domains in a garnet film [C-015]) and [17] (a Kerr-microscopy method [C-016]) do not address nucleation sites; their full texts were not read. [18] mentions defects in connection with domain widths [C-010]; [19] reports that surface defects govern nucleation in SmCo5 [C-014]. Reuse of the same centres in both field directions is reported by Cheng et al. for Co/Pt [C-001], cited elsewhere as [20].

**Alternatives.** Stochastic nucleation.

**Standard practice.** Cite a source that shows it, or image it.

**Strongest reading.** Defects commonly control nucleation, and nucleation centres can repeat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-014; C-015; C-016
- **Would settle it:** Repeated domain images of the device under both field directions.
- **Summary:** The behaviour is documented elsewhere, but the cited set supports it only partly as far as read.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-05
- Registry changes made in this phase: none
