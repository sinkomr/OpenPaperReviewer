# Phase 3: Group D, First-principles and micromagnetic modelling

### D-01: Moments on Fe only

**Check.** Fig. 4a shows moments within the FGT layers and essentially zero in Bi2Te3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Shown by the calculation.

### D-02: Layer-resolved DMI

**Check.** Broken inversion symmetry permits a net DMI, and Fig. 4a shows incomplete cancellation and a small contribution on interfacial Bi. The slab's free top surface also breaks symmetry, and the paper does not separate the two contributions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** A net DMI is symmetry-allowed and appears in the calculation.

### D-03: DMI value

**Claim (verbatim).** "Spin-spiral calculations yield an interfacial Dzyaloshinskii–Moriya interaction strength of D ≈ −1.5×10−4 J m−2" (p. 12)

**Internal evidence.** The slab uses a = 4.00 Å for both materials with 4 FGT layers and one interface, a relaxation with residual forces up to 0.149 eV/Å, and no convergence tests. The lattice constant was chosen because its anisotropy matches experiment. No uncertainty is given.

**Literature.** The paper's own ref. 39 (C-005) measures 3.90 ± 0.10 Å for FGT and 4.30 ± 0.10 Å for Bi2Te3 in this epitaxial system, with a moiré and low strain. The DFT cell therefore compresses Bi2Te3 by about 7 %. The FGT layer itself is close to unstrained: ref. 10 (C-007) gives a ≈ 3.985 Å by RHEED.

**Alternatives.** Strain, termination and moiré registry can change both size and sign of a small DMI.

**Standard practice.** Convergence tests, strain dependence, and an isolated-FGT reference (P-12, P-13).

**Strongest reading.** For the strained commensurate slab chosen, LDA gives a small net D of about 0.15 mJ/m².

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 12, 25; C-005; C-007
- **Would settle it:** D for slabs with unstrained or weakly strained Bi2Te3 (larger supercell) and for the same FGT slab without Bi2Te3.
- **Summary:** A value for a Bi2Te3 layer compressed about 7 %, without a no-Bi2Te3 reference or uncertainty.

### D-04: DMI sufficient for chiral bubbles

**Claim (verbatim).** "which is sufficient to stabilize chiral bubble domains in the presence of perpendicular magnetic anisotropy" (p. 12)

**Internal evidence.** No simulation in the main text compares with D = 0 (S.I.X not available), and wall chirality is not analysed. STXM at normal incidence measures Mz only, so chirality is not observed. For A = 0.9 pJ/m and K = 75 kJ/m³ the critical DMI 4·sqrt(AK)/π ≈ 0.33 mJ/m², about twice D (textbook formula, reviewer's judgement; it uses Ku, and an effective anisotropy including shape, which needs the unstated Ms, would lower the value).

**Literature.** Ref. 27 (C-003) finds D ≈ 0.12 mJ/m² sufficient for Néel walls in exfoliated FGT without a topological insulator, and describes bubble states as largely dipolar.

**Alternatives.** Dipolar interaction and anisotropy alone can stabilise bubbles.

**Standard practice.** D = 0 control and wall-helicity analysis (P-14).

**Strongest reading.** A D of this size can influence wall type; whether it is needed for the textures is untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 12, Fig. 4d
- **Would settle it:** Identical simulations with D = 0.
- **Summary:** No D = 0 comparison or chirality analysis.

### D-05: Anisotropy modified

**Claim (verbatim).** "interfacial coupling to Bi2 Te3 modifies the magnetic anisotropy" (Abstract)

**Internal evidence.** Methods say anisotropy energies were calculated, but the main text and figures give no anisotropy value, with or without Bi2Te3. The lattice constant was selected for agreement of the anisotropy with experiment, so that agreement is not a test.

**Literature.** The cited proximity studies (refs 35-37) were not opened; nothing here rests on them.

**Alternatives.** Strain from the forced cell would itself change the anisotropy.

**Standard practice.** Report K for FGT with and without Bi2Te3 at the same lattice constant (P-13).

**Strongest reading.** Not assessable.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 12-16, 25
- **Would settle it:** The two anisotropy values.
- **Summary:** No anisotropy value is given in the material available.

### D-06: Where stripes and bubbles lie

**Claim (verbatim).** "Bubble domains occupy an intermediate region of parameter space where exchange, anisotropy, and interfacial DMI are comparably balanced, while stripe-like phases dominate when either exchange or anisotropy strongly outweighs the chiral interaction." (p. 14; Fig. 4d)

**Internal evidence.** In Fig. 4d(i) smooth stripe fills the low-anisotropy edge (up to Aex 1.5 at Ku 50, and 1.1 at Ku 75) and low exchange up to Ku 100; rigid stripe lies at Ku 100-150 with Aex up to about 1.1. At the largest Aex the diagram is 'bubble' for every Ku above 50: strong exchange gives bubbles, not stripes. Large Ku gives stripes only at low exchange. The bubble region fills the high-exchange side, not an intermediate band. DMI is fixed, so balance with DMI was not varied here. No classification criterion is given, and many 'bubble' snapshots are connected irregular networks.

**Literature.** No source needed.

**Alternatives.** Finite box size may limit domain shapes at large Aex.

**Standard practice.** A quantitative classifier and a box much larger than the domains (P-14).

**Strongest reading.** Morphology and feature size change gradually with A and K at D = 0.16 mJ/m².

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** A stated classification rule applied to larger simulations.
- **Summary:** The plotted diagram shows bubbles, not stripes, at strong exchange; stripes lie at low anisotropy or low exchange.

### D-07: Sweep starts from bubble state

**Claim (verbatim).** "Starting from the zero-field bubble-domain state, increasing field progressively suppresses nonuniform magnetization and drives the system toward saturation" (p. 14; Fig. 4e)

**Internal evidence.** In Fig. 4e the curves for D = 0.10 and 0.16 mJ/m² (the latter closest to the DFT value) start at Mz ≈ -0.87 and σ(Mz) ≈ 0.3 at 0 mT, the same values as at high field: a uniformly magnetised state. σ then rises, peaks at 100 and 40 mT, and falls. Only D = 0.22 starts non-uniform. This is a reversal sweep from negative saturation, not a suppression of a zero-field bubble state, and it disagrees with the zero-field textures of Fig. 4d for the same A and K.

**Literature.** No source needed.

**Alternatives.** The sweep may have been initialised from negative saturation; the text then misdescribes it.

**Standard practice.** State the initial state and protocol (P-14).

**Strongest reading.** Simulated reversal passes through domain states at fields that fall as D rises.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Would settle it:** The simulation input files.
- **Summary:** The plotted sweeps for D = 0.10 and 0.16 start uniformly magnetised, not in a bubble state.

### D-08: Sigma peak means dense bubbles

**Claim (verbatim).** "the maximum in σ(Mz ) coincides with dense bubble-domain configurations" (p. 15; Fig. 4e(ii))

**Internal evidence.** The snapshot at the 100 mT peak (D = 0.10) is one large domain; those at 40 and 20 mT show about five and nine large, irregular domains separated by narrow walls. The 100 mT case is plainly not a dense bubble array; the others are debatable. For an up/down pattern σ(Mz) is fixed by the mean, σ ≈ sqrt(1 - <m>²) (times a geometry factor), so it peaks at zero net magnetisation whatever the morphology.

**Literature.** Elementary statistics of a two-valued variable.

**Alternatives.** Not applicable.

**Standard practice.** Count and size domains directly (P-14).

**Strongest reading.** σ(Mz) marks the switching field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** Domain number and shape against field.
- **Summary:** σ(Mz) tracks net magnetisation, and the peak snapshots show one to about nine large domains.

### D-09: Peak position depends on DMI

**Check.** Peaks at about 100, 40 and 20 mT with different widths for D = 0.10, 0.16, 0.22 mJ/m². This holds for the parameters and single runs shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Summary:** Shown for the three values simulated.

### D-10: Interface shifts the phase space

**Claim (verbatim).** "shifting the magnetic phase space towards bubble-domain stabilization without field-cooling" (Abstract)

**Internal evidence.** A shift needs two states to compare. No phase diagram without DMI or with the anisotropy of isolated FGT is shown in the main text (Fig. S13, on other DMI strengths, and S.I.X were not available; the text cites S13 for a trend that persists, not for a shift), and Fig. 4d fixes D = 0.16 mJ/m². The sources of Aex and Ku are not given, nor Ms, thickness, cell size, temperature or code. The ranges Ku = 50-150 kJ/m³ are below the 170-450 kJ/m³ that ref. 27 measured on bulk FGT, although ref. 27 needed 44 kJ/m³ to fit a thin flake.

**Literature.** C-003 for the anisotropy values.

**Alternatives.** Dipolar interaction and anisotropy alone may produce the same diagram.

**Standard practice.** D = 0 and with/without-Bi2Te3 parameter sets; full micromagnetic inputs (P-13, P-14).

**Strongest reading.** With assumed parameters and D = 0.16 mJ/m², simulations give irregular domains over part of the A-K plane.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4d, 4e, pp. 14-16, 23-25
- **Would settle it:** The same diagram at D = 0 with DFT-derived A and K for FGT with and without Bi2Te3. No change would falsify the claim.
- **Summary:** No comparison without the interfacial terms is shown, so no shift is demonstrated.

### D-11: Same interactions control field evolution

**Claim (verbatim).** "These results show that the interfacial interactions responsible for zero-field bubble stability also control their field-driven evolution, consistent with experiment." (p. 15)

**Internal evidence.** In the main text (S.I.X not available) the sweeps vary D only and do not start from the zero-field state described (D-07). Agreement with experiment is qualitative; switching fields of 20-100 mT across the chosen D bracket the measured ~50 mT, so this does not select a mechanism.

**Literature.** No source needed.

**Alternatives.** Reversal through domain states is generic for perpendicular films.

**Standard practice.** Quantitative loop comparison with a D = 0 case (P-14).

**Strongest reading.** Simulated reversal fields depend on D.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** As for D-10.
- **Summary:** Generic reversal behaviour; no test of the interfacial origin.

### D-12: Surface state and hybridisation

**Claim (verbatim).** "the topological surface state of the Bi2 Te3 slab remains intact but is shifted above the Fermi level" (p. 14; Fig. 4b,c)

**Internal evidence.** Fig. 4c shows a Bi2Te3-weighted crossing at Γ near +0.23 eV. No spin texture, layer localisation or invariant is shown, which are needed to call it an intact surface state, and the Bi2Te3 here is strongly compressed (D-03).

**Literature.** No source cited.

**Alternatives.** A Rashba-split or quantum-well state would look similar in this projection.

**Standard practice.** Layer- and spin-resolved weights (P-12).

**Strongest reading.** There is a Bi2Te3-derived crossing above EF in this slab.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c, p. 25
- **Would settle it:** Spin- and layer-resolved band analysis.
- **Summary:** A band crossing is shown; its identity as an intact surface state is not.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 4 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-10
- Registry changes made in this phase: none
