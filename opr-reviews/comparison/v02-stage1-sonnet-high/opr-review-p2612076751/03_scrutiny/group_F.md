# Group F: Interpretation, mechanism and significance

### F-01: A field-induced modification of the electronic structure near the AFM to spin-polarized crossover

**Internal evidence.** The paper builds the case from four observations: the MR minimum and upturn at about 3-5 T (B-04), the sign change of the four-fold AMR amplitude at about 4.1 T (C-02), a change in the Hall-fit model from three bands at 2 K to two bands at 4 K and above (B-13), and the FM-state calculations (E-05, E-06). The text of Sec. V then names "reconstruction of Fermi surface" as the likely mechanism.

Against this:

- **The 4 T field is not tied to a magnetic change.** The paper shows M(B) to 7 T, where M is still rising (about 5.6 mu_B against the 10 mu_B of a free Dy3+ ion), and dM/dB only up to 2 T, where it peaks at 0.8 T. The text refers to a "spin-polarized regime" near 4 T, yet no magnetization or heat-capacity feature at 4 T is shown (Q-1).
- **The 4 T features persist above T_N.** The MR upturn is visible at 2.5, 3 and 4 K (B-04), and the AMR crossover of C4 through |C2| occurs at 4 K in the paramagnetic state (C-04). A feature that does not need antiferromagnetic order cannot be a crossover out of the antiferromagnetic state.
- **An ordinary explanation sits at the same field.** For the printed 2 K three-band mobilities the orbital condition mu B = 1 is reached at 2.2 T (electrons) and 2.6 T (second hole band), so ordinary orbital magnetoresistance turns on at 2-3 T against a negative spin-disorder background that saturates (B-03 and C-02). Their competition yields a minimum and a sign change of the angular harmonics in this range without any change in the Fermi surface. The mobilities come from fits that fail the sigma_xx check (B-11), so this is an order-of-magnitude argument only.
- **The corroboration is not independent.** The Hall evidence is a model-order choice (B-13). The MR and AMR are slices of one rho(B, theta) data set (F-02). The calculations do not follow any Fermi surface with field (E-06).

**Literature.** [C-006] (Malick et al., EuAg4Sb2) proposes a Fermi-surface rearrangement for field-induced metamagnetic transitions, and the same compound shows true metamagnetic steps and spin alignment near 3 T. [C-007] (Dhital et al., NdAlGe) names "the possibility of Fermi surface reconstruction" and shows no quantum oscillations that test it. Neither provides a case where a transport feature at a field without a magnetic anomaly was shown to be a reconstruction.

**Alternatives.** Orbital MR competing with magnetic scattering; field-induced spin polarization changing scattering but not the band structure; Zeeman shift of small pockets.

**Possible reply.** The polarization of paramagnetic Dy moments also grows with field above T_N, so a feature at 4 K is not by itself inconsistent with a polarization-driven change. That would make the feature a crossover of the paramagnetic state, not an exit from the antiferromagnetic one as the abstract says, and it would still need a magnetization anomaly or a probe of the bands, neither of which is shown.

**Standard practice.** A Fermi-surface change would be shown by quantum oscillations, ARPES or optical spectra in field, or by a magnetization or heat-capacity anomaly at the same field.

**Strongest reading.** The transport data show a crossover in the magnetoresistance and its angular dependence at 3-5 T that exists above and below T_N; they do not identify a change of electronic structure, nor a magnetic transition at that field.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 1(c) inset, Fig. 2(b, c), Fig. S4(c, d); C-006; C-007
- **Would settle it:** M(B) and dM/dB above 2 T and specific heat in field at 2-4 K, with quantum oscillations or field-dependent ARPES or magneto-optics; also a transport model with orbital MR plus saturating magnetic scattering.
- **Summary:** the 4 T feature persists above T_N, has no magnetic anomaly at that field, and sits where orbital MR begins; reconstruction is not tested. The narrower statement that a transport crossover occurs at 3-5 T stands (B-04, C-02).

### F-02: A common characteristic field near 4 T in two independent measurements

**Internal evidence.** The MR minimum is at 3-4 T at 2-3 K and 4-5 T for TMR; the C4 zero is at 4.1 T, interpolated between 3 T, 4 T and 5 T (C-05). So the fields agree to about +/-1 T. Both sets come from one crystal, one rotator and the same quantity, rho(B, theta). The "two independent transport measurements" of Sec. V are therefore two cuts through one data set, not independent checks. Both features appear at 4 K above T_N as well.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Figs. 2(b, c), S4(c, d), 3(n, o)
- **Would settle it:** a finer field grid with uncertainties on both fields, and a measurement on a second crystal.
- **Summary:** the two fields agree to within 3-5 T and are not independent measurements; the coincidence itself is carried in C-05.

### F-03: Transport is governed by multiband conduction plus field-induced evolution of the electronic states

**Internal evidence.** The two parts of the claim are not equally supported. The multiband part has support in the Hall nonlinearity at 30 K and above (B-09), with the parameter fits unconstrained at 2 K (B-10, B-11). The field-induced evolution part is F-01, which stands unsupported. No fit or calculation apportions the observed MR, Hall response and AMR among the mechanisms (F-04): the three-band Hall parameters do not reproduce the measured sigma_xx at 2 K by a factor of 6.6 (B-11), and no multiband magnetoresistance is calculated from them (B-14). "Governed by" implies a quantified dominance that the paper does not give.

**Strongest reading.** Multiband conduction is shown to contribute to the Hall response at 30 K and above; the contribution of a field-induced electronic change is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: Fig. 2(d), Fig. S3; paper: B-11 recomputation
- **Would settle it:** a simultaneous multiband fit of rho_xx(B) and rho_xy(B) at one temperature with the sigma_xx constraint, compared with an alternative that adds a field-dependent scattering term.
- **Summary:** multiband conduction is plausible; the claim of "governed by" a field-induced evolution rests on F-01.

### F-04: The combined results allow assessing the relative importance of the mechanisms

**Internal evidence.** The three candidate mechanisms named in the text are multiband transport [17, 19, 30], magnetic scattering [21] and field-induced changes in the electronic structure [25, 33, 64]. The paper gives no quantity from which a ranking follows: no joint fit, no weights, no calculation of MR from the Hall parameters, and no separation of the magnetic-scattering contribution (the negative MR). The conclusion text itself says that the multiband picture "does not by itself account for all of the magnetotransport behavior" and that the Fermi-surface calculation of field evolution is "beyond the scope of the present work".

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. V text
- **Would settle it:** a quantitative apportioning, for instance a joint fit of MR, Hall and AMR with each mechanism as a separate term.
- **Summary:** no analysis ranks the mechanisms; the paper itself defers the Fermi-surface part.

### F-05: DyPtSb lies close to the boundary between trivial and inverted electronic structures

**Internal evidence.** The statement summarises E-01: MBJGGA (NM) is trivial, GGA (NM) is inverted with a zero gap, the FM MBJGGA+U calculation is partly inverted with a 15 meV gap, and 1 % lattice contraction changes the order in GGA. That the order depends on such small changes does show that the calculated structure is near the boundary. It tells us about the calculations' sensitivity (to the functional and the lattice constant), not about the real band order; no experiment in the paper probes band order, and the optical result does not constrain it (D-07). The cited sources are [C-008], where LuPtSb is inverted in MBJLDA, and [C-009], abstract only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Figs. 6, S7; C-008
- **Would settle it:** ARPES or a calculation with a hybrid functional, which would fix the order.
- **Summary:** the calculations are close to the boundary; whether the compound is, is not tested.

### F-06: Sb-based half-Heuslers are a regime where small changes in magnetic polarization strongly influence electronic states near E_F

**Internal evidence.** The statement generalises from one compound and from calculations of the electronic states (E-05) in one magnetic state, with a single U_eff. No other Sb-based half-Heusler is calculated or measured here. The wider claim for the family needs a comparison with the other compounds.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. V
- **Would settle it:** the same FM and NM calculations for other RPtSb or RPdSb compounds.
- **Summary:** the generalisation to Sb-based half-Heuslers rests on one calculated compound.

### F-07: The electronic and transport properties of single-crystalline DyPtSb remain largely unexplored

**Check.** I searched Crossref and OpenAlex for DyPtSb. They return this work and an early structural paper (1974), and no earlier study of its transport or electronic properties. A related compound, HoPtSb [C-013], has a published study (abstract only), which fits "DyPtSb itself unexplored". Search coverage is limited to those two indexes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** I found no earlier transport or electronic study of DyPtSb in Crossref or OpenAlex.

## Group F summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01 (used in F-03)
- Registry changes made in this phase: none.
