# Phase 3: Scrutiny, group C: Field-driven transition: crossing, scaling, universality, in-plane field (Figs. 2, 3b)

### C-01: Isotherm crossing

**Claim (verbatim).** "ρxx(B) curves intersect at one single point" (Sec. II.B, p. 5; Fig. 2b)

**Internal evidence.** In Fig. 2b the isotherms from 0.3 K to 1.9 K cross at |B| of about 0.37-0.38 T at about 4.05 kOhm, on both field polarities, within a spread of a few percent in resistance. In Fig. 2a the 0.3 T and 0.4 T curves are nearly flat in temperature near 3.4-4.7 kOhm between 0.1 and 7 K, bracketing a critical curve near 0.35 T. A temperature-independent crossing is therefore shown by the paper's own isotherms. Number values are judged in C-02.

**Literature.** A temperature-independent crossing in the magnetoresistance isotherms is the standard signature of a field-tuned superconductor-insulator transition [C-003, opened]. The same feature, with a drift of the crossing point, is reported in twisted trilayer graphene by [C-001].

**Alternatives.** A crossing alone does not tell a bosonic from a fermionic transition, nor a quantum phase transition from a crossover at the normal-state resistance (see C-04, C-05). As an observation of a crossing these do not matter.

**Standard practice.** Isotherms at several temperatures, shown for both field polarities, are standard; the paper has them (P-10, P-18).

**Strongest reading.** The claim as written: the isotherms cross at one field.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b; paper: Fig. 2a; C-003

### C-02: Values of Bc and Rc

**Check.** The arrows in Fig. 2b sit at about 0.38 T on both polarities, 10% above Bc = 0.345 T; Rc = 3980 Ohm is within 2% of the 4.05 kOhm at the arrows. No uncertainty is given for either number and no method is stated (crossing of two isotherms, a fit, or the scaling result). Recomputed: 3980/6453 = 0.617. The temperature insensitivity of the crossing is visible.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b arrows at about 0.38 T
- **Would settle it:** The method and uncertainty for Bc and Rc.

### C-03: Rc of 0.62 RQ against the dirty-boson value

**Claim (verbatim).** "the critical sheet resistance is about 0.62RQ, of the order of the quantum resistance expected for a bosonic (dirtyboson) SIT [34,62]" (Sec. II.B, p. 5)

**Internal evidence.** Recomputed: h/4e^2 = 6453.2 Ohm; 3980/6453.2 = 0.617, which rounds to 0.62. The statement 'of the order of' RQ is as weak as written; 0.62 is 38% below RQ.

**Literature.** [C-003] (opened) finds that for strongly disordered films the critical resistance approaches RQ, while for weak disorder 'the critical resistance decreases with respect to RQ until it is indistinguishable from the normal-state resistance of the sample'. A value of 0.62 RQ therefore does not by itself place the transition in one class or the other; see C-04 and C-05. [34] and [62] were not opened (records match; [34] is paywalled).

**Alternatives.** Closeness to RQ at the factor-of-two level also arises when the normal-state resistance happens to be a few kOhm (see C-05).

**Standard practice.** A comparison with RQ is normally accompanied by the normal-state resistance and its variation with the control parameters (P-25).

**Strongest reading.** Rc is 0.62 RQ, 'of the order of' RQ, which is all that is claimed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B, Rc = 3980 Ohm; C-003

### C-04: Bosonic superconductor-insulator transition

**Claim (verbatim).** "We observe compelling evidence of a bosonic superconducting quantum phase transition" (Abstract; Intro p. 3; Sec. II.B p. 5 ('To sum up...'))

**Internal evidence.** The evidence is a list of features each read as consistent with localized pairs: Rc of order RQ, zν = 2.3, a logarithmic R(T), a near-zero Hall signal, a zero-bias peak and a common large-bias resistance. None is a direct measurement of paired carriers in the insulator. The paper reports no measurement of the upper critical field, so Bc = 0.345 T cannot be placed against Hc2. Rc equals the normal-state resistance seen at 3-7 K (C-05).

**Literature.** [C-003] (opened) separates a dirty-boson branch (Rc near RQ, Hc far below Hc2) from a weak-disorder branch in which Rc is indistinguishable from the normal-state resistance. [C-001] (opened) reports a field-tuned transition in mirror-symmetric twisted trilayer graphene with Rc well below RQ and assigns the insulating state to 2D Anderson localization, 'fundamentally different from the Bose insulators'. [C-002] (opened) shows a logarithmic conductivity in granular normal metals from Coulomb effects without pairing.

**Alternatives.** Fermionic scenarios, in which the field breaks pairs (or the superconducting islands decouple) and the normal electrons localize with quantum-interference or interaction corrections (C-001, C-002), reproduce a crossing at the normal-state resistance, a logarithmic R(T), a zero-bias peak that bias suppresses, and a large-bias return to the normal resistance. The paper tests none of these against the bosonic reading except weak localization (D-04).

**Standard practice.** A bosonic assignment is usually supported by a magnetoresistance peak or activated insulating behaviour, Rc independent of the normal-state resistance, a measurement sensitive to charge 2e, and Hc well below Hc2 (P-8, P-12, P-24, P-25). None is shown.

**Strongest reading.** A field-tuned superconductor-insulator transition with a temperature-independent crossing and a scaling collapse with zν of about 2.3; a localized-pair reading is compatible with the data but is not distinguished from fermionic readings.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b, 2c, 3e; C-001; C-003
- **Would settle it:** Rc and the insulator's temperature dependence at several D and nu where the normal-state resistance differs, together with Hc2(0) and a probe sensitive to charge 2e or pair tunnelling.

### C-05: Universal critical resistivity

**Claim (verbatim).** "with a universal critical resistivity of Rc ≈ 0.62RQ" (Abstract; Sec. II.B p. 5; Sec. II.B p. 6)

**Internal evidence.** The main text gives Rc for one device, one filling and one displacement field. The resistance at the crossing (3980 Ohm) equals the resistance that all the curves reach at 3-7 K in Fig. 2a (about 3.9-4.0 kOhm, independent of B from 0 to 1 T), the plateau of rho_xx(nu) between nu = 2.4 and 3.1 above 2 K in Fig. 1a, and the large-bias dV/dI in Fig. 3a-e (about 4 kOhm, labelled 0.62 RQ again). So Rc is numerically the normal-state resistance at this nu and D, and every reproduction listed (other contacts, in-plane field, doping-driven) would share that normal-state value. The text itself says that Rc 'need not be exactly universal' (Introduction) and 'is not expected to be strictly universal' (Sec. II.B), contradicting the abstract's unqualified 'universal'.

**Literature.** [C-003] (opened) states that with weak disorder the critical resistance becomes 'indistinguishable from the normal-state resistance', so a coincidence of Rc with the normal-state value is the generic outcome there, and universality of Rc at RQ is claimed only for the strongly disordered limit. [C-001] (opened) finds Rc well below RQ in the same material class.

**Alternatives.** Rc set by the normal-state resistance of this device at nu = 2.5, D = -0.6 V/nm. The paper does not vary the normal-state resistance (other D or nu, other samples) and show Rc staying at 0.62 RQ.

**Standard practice.** Universality is tested by changing the parameters that set the normal-state resistance and showing Rc unchanged; a single device at one filling shows reproducibility, not universality (P-6, P-12, P-25).

**Strongest reading.** Rc is about 0.62 RQ in this device at this filling and field, for out-of-plane field in the main text; the supplementary reproductions were not available. Universality is not established, and the paper's own text qualifies it.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 1a, 2a, 3a-e (4 kOhm normal-state plateau); paper: Intro p. 2 and Sec. II.B p. 5 (not strictly universal); C-003
- **Would settle it:** Rc at several D and nu (and in a second sample) where the normal-state resistance differs, showing whether Rc tracks 0.62 RQ or the normal-state resistance.

### C-06: Scaling collapse

**Claim (verbatim).** "All the data are collapsed into two distinct branches, one for B > Bc and the other B < Bc, thereby capturing the key evidence of QPT." (Sec. II.B, p. 5; Fig. 2c)

**Internal evidence.** Nine isotherms (0.30-1.10 K) fall on two branches over x of about 0.003 to 0.5 in Fig. 2c, with ratios from 0 to 1.4; the B < Bc branch shows a small separation of the 0.3 K points at large x. The temperature window spans a factor of 3.7, so T^(1/2.3) varies by a factor of 1.8 (3.67^0.435), a narrow leverage on the exponent. No uncertainty on zνB, no fit procedure, and no comparison with fixed exponents are given. The x-axis units read T/K^2.3, while 1/zνB = 0.43 would give T/K^0.43.

**Literature.** [C-003] (opened) fixes the exponent at 4/3 and at 7/3 in turn to compare collapse quality and quotes zν = 2.3 +/- 0.2 for the free fit, a practice the present paper does not follow.

**Alternatives.** A collapse over a narrow window is also obtained with neighbouring exponents; the effect of the choice of Bc (0.345 or 0.38 T) on the collapse is not shown.

**Standard practice.** Report the fit window, the exponent with uncertainty and the quality of the collapse for alternative exponents (P-2, P-3, P-11, P-21, P-24). These are missing; the collapse itself is shown.

**Strongest reading.** The isotherms between 0.3 and 1.1 K collapse onto two branches with zνB of about 2.3 within that window; the exponent's uncertainty is not given.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-003

### C-07: zν = 2.3 and quantum percolation

**Check.** [C-003] gives the quantum-percolation value zν = 7/3 = 2.33 (classical percolation 4/3), so 2.3 is in line with it numerically. The same value in [C-003] belongs to strongly disordered films with Rc near RQ, so it does not tell a pair-based transition from other realizations. [69] (Lee, Wang, Kivelson) was not opened (record only).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-08: Exponent read as quantum-percolative collapse

**Claim (verbatim).** "𝑧𝜈𝐵 ≃ 2.3 reflects a quantum-percolative collapse of the phase-coherent Cooper-pair transport network, where strong phase quantum fluctuations lead to localized bosons without global phase coherence [68,69]." (Sec. II.B, pp. 5-6; Sec. II.D p. 8)

**Internal evidence.** The only evidence is the value 2.3 and its numerical match to 7/3. The same device gives zνB = 1.5 for a doping-driven transition (Note 4), which the paper assigns to a different mechanism (C-11).

**Literature.** [C-003] ties zν = 7/3 to strongly disordered films whose critical resistance is near RQ; for weak disorder it finds zν near 4/3 and Rc near the normal-state resistance. [69], an analysis of quantum Hall plateau transitions (record only), is the origin of 7/3 for fermionic systems; the exponent does not distinguish pairs from electrons. [C-001] finds zν of about 1.5 at one filling of twisted trilayer graphene and a divergent zν near another, and relates both to disorder.

**Alternatives.** The same exponent from quantum percolation of fermionic puddles, or from classical percolation plus a finite-temperature correction; a window of a factor of 3.7 cannot separate them.

**Standard practice.** An exponent identifies a universality class only in combination with independent information on dimensionality, disorder and interactions (P-8, P-24).

**Strongest reading.** zνB of about 2.3 is numerically consistent with a quantum-percolation exponent; it does not identify localized Cooper pairs.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; Note 4 value zν = 1.5 for the same device; C-003; C-001
- **Would settle it:** The exponent with uncertainty from fixed-exponent fits over a wider temperature window, and the same analysis at several fillings.

### C-09: Reproduction across contacts and a second sample

**Check.** The evidence is in Supplemental Material Note 3, which was not supplied. If it shows the same exponent at the same filling and field, it would support reproducibility (not universality; C-05). Nothing in the main text bears on it.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. II.B cites Supplemental Material Note 3, not supplied
- **Would settle it:** Supplemental Material Note 3.

### C-10: Doping-driven transition

**Check.** The evidence is in Supplemental Material Note 4, which was not supplied. In the main text, Fig. 1a shows that rho_xx(nu) above 2 K is a plateau near 4 kOhm between nu = 2.4 and 3.1, so a crossing of doping-driven isotherms at a similar resistance is expected for any mechanism (C-05); this is a note, not a finding about the Supplement.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. II.B cites Supplemental Material Note 4, not supplied
- **Would settle it:** Supplemental Material Note 4.

### C-11: Different exponents read as different mechanisms

**Check.** Two exponents differing by 0.8 are read as two mechanisms without an uncertainty on either; [C-001] obtains zν of about 1.5 and a divergent zν at different fillings of one trilayer device and attributes the difference to disorder, so a different exponent need not mean a different mechanism. The 'identical Rc' is the normal-state resistance in both cases (C-05), and the sentence is hedged ('may signal').

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-10
- **Basis:** paper: Sec. II.B; no uncertainty on either exponent; C-001
- **Would settle it:** Exponent uncertainties and a test of whether disorder or fitting window changes them.

### C-12: In-plane field insulating dV/dI

**Check.** Fig. 3b shows a gapped dV/dI with peaks at about +/-55 nA at 0-2 T, which weaken with field, and a central dV/dI peak of about 4.4 kOhm at 6 T and 5.5 kOhm at 7 T on a high-bias background of about 4 kOhm, similar in shape to Fig. 3a at 0.6-1 T. The 4.6 T value is not marked on the figure, and the in-plane rho_xx(B) isotherms and the in-plane critical field are not shown in the main text. Alignment of the field to the plane is not described (Q-9).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-13: In-plane scaling with the same Rc and zν

**Claim (verbatim).** "FTS analysis reveals the identical quantum phase transition for both in-plane and out-of-plane magnetic fields, evidenced by the same critical resistance Rc and the same critical exponent 𝑧𝜈𝐵 = 2.3 (Supplemental Material Note 7 [47])" (Sec. II.C, p. 7)

**Internal evidence.** No in-plane isotherms, critical field or scaling plot is in the main text. Only dV/dI traces (Fig. 3b) are shown. The in-plane critical field is not given (the text says 'B-parallel > 4.6 T' for the insulating state). If the in-plane critical field is about 4.6 T, a tilt of about 4.3 deg (arcsin(0.345/4.6)) would supply a perpendicular component equal to the out-of-plane Bc; the alignment procedure is not described.

**Literature.** [C-001] (opened) reports a sharp in-plane transition at about 5.5 T in a twisted trilayer device, with no Griffiths-like broadening, and says it is unclear how coherence is lost in-plane.

**Alternatives.** A small residual perpendicular component of the in-plane field would give the same Rc and zν as the out-of-plane transition, because the transition is then driven by that component.

**Standard practice.** In-plane experiments normally state the alignment accuracy and show the angular dependence of the critical field (P-6).

**Strongest reading.** Not determined: the claim rests on Supplemental Material Note 7, which was not supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. II.C cites Supplemental Material Note 7, not supplied
- **Would settle it:** Supplemental Material Note 7, with the alignment procedure and the angular dependence of the in-plane critical field.

### C-14: Same regime for both field directions

**Claim (verbatim).** "The identical scaling and nonlinear evolution indicate that both field directions flow to the same low-energy phasefluctuation regime." (Sec. II.C, p. 7)

**Internal evidence.** The paper says the in-plane field acts mainly through the Zeeman energy and the perpendicular field through orbital frustration and vortices, and concludes from identical scaling that both reach one regime. A Zeeman field breaks singlet pairs, which is a fermionic route; the paper does not say why pairs would survive and only phase coherence be lost. Identical scaling and Rc follow equally from a field-independent normal state, and from a tilt component (C-13).

**Literature.** [C-001] raises the same dilemma for twisted trilayer graphene (Zeeman versus a spin-triplet or Josephson-island picture) and leaves it open.

**Alternatives.** Pair breaking by the in-plane field; a perpendicular component from misalignment; or a common normal-state resistance (C-05). None is excluded.

**Standard practice.** An in-plane test of a pair-localization picture would include the angle dependence, the spin susceptibility and a check for Pauli-limit behaviour (P-6, P-8).

**Strongest reading.** Not established; depends on C-13 and on excluding tilt.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-13
- **Basis:** paper: Sec. II.C, Zeeman coupling stated; no alignment data; C-001
- **Would settle it:** The angular dependence of the in-plane critical field and an alignment calibration.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05
- Registry changes made in this phase: none
