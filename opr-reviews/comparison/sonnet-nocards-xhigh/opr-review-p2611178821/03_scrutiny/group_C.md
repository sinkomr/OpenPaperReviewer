# Group C: Field-driven transition: critical point and scaling

Figures 2a, 2b and 2c were checked against numbers read from the PDF's vector drawing (marker positions converted to data units; see `07_verification.md`, section on recomputed numbers). These readings are approximate (about ±0.005 T and ±0.02 kΩ) and are described as own checks, not as the authors' data.

### C-01: isotherms cross at one point, Bc = 0.345 T, Rc = 3980 Ω

**Claim (verbatim).** "ρxx(B) curves intersect at one single point, corresponding to a critical magnetic field Bc = 0.345 T and a critical resistance Rc = 3980 Ω that is insensitive to temperature changes." (Sec. II.B, p.5; Fig. 2b)

**Internal evidence.** In Fig. 2b the seven isotherms (0.3 to 1.9 K) meet at |B| ≈ 0.375 T and ρ ≈ 4.03 kΩ; the arrows sit at ±0.376 T. At those fields the spread among the seven isotherms is 0.07 kΩ (under 2%). So a crossing near 4.0 kΩ is real and insensitive to T over 0.3 to 1.9 K. The stated Bc = 0.345 T is about 8% lower than the crossing. At 0.345 T the isotherms are not equal: ρ rises from 3.81 kΩ (0.3 K) to 4.03 kΩ (1.9 K). The 60 mK trace in the Fig. 2b inset passes 4 kΩ at about 0.33 T, below the 0.3 K isotherm's 0.375 T, so the crossing is T-independent only down to 0.3 K. Rc = 3980 Ω agrees with 4.03 kΩ to 1.2%.

**Literature.** Crossing isotherms are the standard first sign of a field-tuned SIT (C-001, C-004).

**Alternatives.** An isotherm crossing at a resistance equal to the common high-temperature plateau (all fields converge to about 4 kΩ above 3 K in Fig. 2a) is expected where a superconducting and an insulating branch meet a flat normal-state value; see C-03 and C-05.

**Standard practice.** P-3 and P-16: a stated Bc needs a method and an error bar and must match the figure.

**Strongest reading.** Isotherms between 0.3 and 1.9 K cross near 0.375 T and 4.0 kΩ. The quoted Bc (0.345 T) is a scaling or 60 mK value, not the isotherm crossing.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b arrows and curves, Fig. 2b inset; Sec. II.B p.5
- **Would settle it:** State how Bc was defined (crossing, 60 mK, or scaling fit) and give its uncertainty.

### C-02: Rc/RQ

**Check.** 3980 Ω / 6453.2 Ω = 0.617, so "about 0.62" is right; 0.62 RQ = 4001 Ω. The geometry factor that turns V/I into sheet resistance and its uncertainty are not given (P-4), so the 0.62 carries an unstated error, probably of the order of 10%. "Of the order of" is the paper's own hedge. [34] (C-008) and [62] (C-009) predict universal resistances at the bosonic transition of order RQ; these were read at abstract level.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: universal critical resistivity Rc ≈ 0.62 RQ

**Claim (verbatim).** "a universal critical resistivity of Rc ≈ 0.62RQ" (Abstract; Sec. II.B, pp.5-6; Sec. III)

**Internal evidence.** One crossing, in one device, at one filling (ν = 2.5), one displacement field (D = -0.6 V/nm) and one field direction (C-01). Replication across contact pairs, a second sample, the doping-driven transition and in-plane field is attributed to SM Notes 3, 4 and 7, not supplied. The paper itself writes that the value "is not expected to be strictly universal in the presence of parallel conduction channels and dissipation [40]" (p.5). The same 4 kΩ is the zero-field resistance above T_c, the value all B⊥ curves reach above about 3 K (Fig. 2a), and the large-bias dV/dI at every field (Fig. 3a, 3e). Rc equals the normal-state resistance at this filling; the paper does not compare them or give H_c2.

**Literature.** In a-InO films (C-001) a weak-disorder branch has Rc ≈ 4.1 kΩ close to the normal-state resistance and Hc ≈ Hc2(0), while the strong-disorder, dirty-boson branch has Rc → RQ and Hc/Hc2(0) → 0. The review of SITs (C-004) reports Rc from 1 to 30 kΩ, only fluctuating around RQ. [64] (C-003), the same material class, finds Rc well below RQ and reads the insulator as Anderson localization. So an Rc near 0.62 RQ does not by itself identify a universal bosonic value.

**Alternatives.** Rc is the normal-state resistance; or 0.62 reflects an uncertain geometry factor; or it is a coincidence at this filling.

**Standard practice.** P-24, P-25: Rc/R_N and Hc/Hc2 must be compared; P-20: independent samples should be shown in the main text.

**Strongest reading.** At one filling and field direction in one device, the isotherm crossing occurs at Rc ≈ 0.62 RQ (4 kΩ). Universality is not established by the main text.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Sec. II.B p.5 (own caveat); C-001; C-003; C-004
- **Would settle it:** Rc at several fillings and displacement fields and in at least two devices, with R_N and Hc2 stated for each.

### C-04: earlier moiré SITs were obscured or fermionic

**Check.** [63] (C-007, abstract and Fig. 2 caption) reports a field-induced superconductor-to-insulator transition in magic-angle graphene, near a correlated state. [64] (C-003, full text) reports a field-tuned transition in twisted trilayer graphene with Rc well below RQ and an insulator it attributes to 2D Anderson localization, "fundamentally different from the Bose insulators"; that matches "strongly influenced by the fermionic conduction". "Leaving the bosonic SIT unexplored" is a novelty claim that cannot be checked beyond these two works.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: compelling evidence of a bosonic SQPT, driven by both field directions

**Claim (verbatim).** "We observe compelling evidence of a bosonic superconducting quantum phase transition, driven by both out-of-plane and in-plane magnetic fields" (Abstract; Sec. II.B, p.5; Sec. II.C, p.7)

**Internal evidence.** A field-driven SIT with isotherm crossing (C-01) and a collapse (C-06) is shown for B⊥. The four offered discriminators of bosonic character are each non-selective: (i) Rc ≈ 0.62 RQ equals the normal-state plateau (C-03); (ii) ρ ∝ -ln T holds equally for ρ, σ or ln ρ over 0.2 to 3 K (own check, D-03), and conductance corrections of that form are expected for interacting electrons (C-002); (iii) a zero Hall trace at one point (D-05); (iv) a zero-bias peak that has a fermionic reading (E-03, C-002, C-003). No control separates a pair-breaking (fermionic) scenario: no Hc2 or amplitude measurement, no normal-state comparison, no heating control (E-09). The in-plane part rests on SM Note 7 (see E-05 to E-07).

**Literature.** Fermionic and bosonic readings differ in Rc/R_N and Hc/Hc2 (C-001), and sample-by-sample the dichotomy "breaks down" (C-004). The theory of the bosonic transition predicts finite universal Hall values at the transition (C-009, abstract), not a trivially zero Hall trace.

**Alternatives.** A fermionic SIT of a disordered, partly inhomogeneous 2D superconductor with a 4 kΩ normal state and interaction-corrected insulator (C-002, C-003).

**Standard practice.** P-6, P-8, P-12, P-13, P-25.

**Strongest reading.** A magnetic-field-driven superconductor-insulator transition with finite-temperature scaling is shown for B⊥ at one filling. Its bosonic character is suggested but not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b, 2c; Sec. II.B pp.5-6; C-001; C-002; C-003; C-009
- **Would settle it:** Rc/R_N and Hc/Hc2 across fillings, and a probe of pairing amplitude (tunnelling gap or fluctuation conductivity) on the insulating side.

### C-06: all data collapse onto two branches

**Claim (verbatim).** "All the data are collapsed into two distinct branches, one for B > Bc and the other B < Bc, thereby capturing the key evidence of QPT." (Sec. II.B, p.5; Fig. 2c)

**Internal evidence.** Fig. 2c (9 temperatures, 0.3 to 1.10 K) is a good collapse near the critical point. From the plotted points: at fixed x the spread in ρ/Rc among temperatures is about 0.01-0.03 for x up to 0.15, 0.05-0.06 at x = 0.2-0.25, and up to 0.16 at x = 0.3 on the B < Bc side; at larger x the order of curves is systematic in T (the lowest-T curve lies highest on the B > Bc branch). No residual or goodness-of-fit measure is given (P-21, P-23). The temperature window is under 0.6 decade (0.3-1.1 K), and its upper end is at T_BKT (about 1.05 K), where vortex physics is not part of a QPT scaling form. The axis label reads "T/K^2.3" where T^(1/2.3) is meant. Bc = 0.345 T is used, not the isotherm crossing (C-01).

**Literature.** Collapse onto two branches is the accepted first test of a QPT (C-001), but is a necessary condition. Any set of curves with a single T-dependent scale can collapse.

**Alternatives.** A smooth crossover with one T-dependent scale; BKT physics near T_BKT.

**Standard practice.** P-7, P-11, P-21, P-23, P-24.

**Strongest reading.** A collapse onto two branches is obtained for 0.3 to 1.1 K with scatter of a few per cent near the critical point and larger at the tails; it is consistent with a QPT, not proof of one.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; own digitisation of Fig. 2c
- **Would settle it:** The fitted collapse with a stated cost function and window dependence.

### C-07: finite-temperature scaling of zνB ≈ 2.3

**Claim (verbatim).** "finite-temperature scaling of zνB ≈ 2.3" (Abstract; Sec. II.B, pp.5-6; Fig. 2c)

**Internal evidence.** The value is read from one collapse (Fig. 2c) with no uncertainty, no fit procedure and no test against fixed exponents (4/3, 7/3). From the plotted collapse (own check, approximate): the local slope of ρ(B) near the crossing between neighbouring temperatures implies zν values between about 1.8 and 2.9; and refitting the reconstructed isotherms for a free Bc shows a shallow minimum (best near 2.8, with residuals at zν = 2.0 and 3.4 only 44% and 11% larger than the minimum) with Bc and zν strongly correlated (Bc 0.29 to 0.34 T over that range). So 2.3 is a reasonable central value; an uncertainty of order ±0.5 is implied, which is not given. The window is under 0.6 decade, ends near T_BKT, and uses Bc not at the crossing (C-01).

**Literature.** The method follows [34], [62], [68] (C-001 tests the exponent against 4/3 and 7/3 explicitly and quotes 2.3 ± 0.2).

**Alternatives.** Exponent values from 2 to 3 would collapse similarly; the quoted precision of two figures is not supported.

**Standard practice.** P-3, P-7, P-11, P-21, P-24.

**Strongest reading.** The data collapse with zν near 2.3 and would collapse similarly for values from about 2 to 3.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, no uncertainty given; C-001
- **Would settle it:** The best-fit zν and Bc with confidence intervals, and the window dependence, obtained from the raw isotherms.

### C-08: zνB = 2.3 reflects a quantum-percolative collapse

**Claim (verbatim).** "Thus, zνB ≃ 2.3 reflects a quantum-percolative collapse of the phase-coherent Cooper-pair transport network, where strong phase quantum fluctuations lead to localized bosons without global phase coherence [68,69]." (Sec. II.B, p.6; Sec. II.D, p.8; Sec. III)

**Internal evidence.** The only evidence is the numerical closeness of 2.3 to 7/3. No percolation-specific measurement is made. The paper's own doping-driven transition gives zν = 1.5 (C-10), explained as "a distinct microscopic mechanism".

**Literature.** [68] (C-001) uses the 7/3 value empirically, only on the strong-disorder branch (Rc → RQ, Hc/Hc2 → 0), and finds the weak-disorder branch with Rc ≈ R_N at the classical value 4/3. Here Rc is about the normal-state value. [69] (C-010, abstract) derives 7/3-like exponents (ν = 2.4 ± 0.2, z = 1) for quantum-Hall plateau transitions, a different system. In the same material class (C-003) zν ≈ 1.5 is reported and called classical percolation at one filling.

**Alternatives.** Another universality class, classical percolation with a different z, or an inhomogeneous fermionic transition. An exponent of order 2.3 cannot select among them.

**Standard practice.** P-8, P-12, P-24, P-25: a mechanism assigned to an exponent needs an independent test (for example Rc/R_N, Hc/Hc2, or exponents in a second sample).

**Strongest reading.** zν is near 7/3, which is compatible with a quantum-percolation interpretation; it is not evidence for it.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B p.6 (single exponent, no independent test); C-001; C-003; C-010
- **Would settle it:** Exponents with uncertainty in several samples or fillings, together with Rc/R_N and Hc/Hc2 for each.

### C-09: replication across contacts and a 1.26° sample (SM Note 3)

**Check.** The evidence is in SM Note 3, which was not supplied. A same-sample, different-contact-pair repeat is not an independent sample, and the main text gives no numbers. The claim "demonstrating the universality of the SIT transition in small-angle ATTG" depends on the same note.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. II.B p.6 cites SM Note 3, not supplied
- **Would settle it:** The SM figure showing the crossing, Rc, Bc and zν from the second sample and each contact pair with their uncertainties.

### C-10: doping-driven SIT with zνB = 1.5 and Rc ≈ 0.62 RQ

**Check.** The evidence is in SM Note 4, not supplied. A doping-driven scaling at fixed field was not tested in the main text. The paper reads the different exponent as a distinct mechanism and the same Rc as universality; with Rc near the normal-state value (C-03) the equal Rc is not independent.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. II.B p.6 cites SM Note 4, not supplied
- **Would settle it:** The SM scaling plot with the fitted Bc, Rc, zν and their uncertainties.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01 (C-02, C-03, C-05, C-06), C-03 (C-05), C-07 (C-05, C-08, E-06), D-03 and D-04 (C-05)
- Registry changes made in this phase: none
