# Group C: materials and identity

### C-01: mechanism in metallic grains

**Claim (verbatim).** "we identify a previously unrecognised decoherence mechanism originating from Coulomb blockade and microwave-driven charge tunnelling in metallic grains." (Abstract)

**Internal evidence.** Island behaviour and periodic loss are shown. No defect is imaged: location accuracy is about 1 um (p. 6), far above a 10-30 nm grain. The materials characterisation is for Nb on Si only, while the best-characterised defect is on NbN/sapphire. p. 6 lists dopant clusters, electronic disorder and contaminants as other possible boxes.

**Literature.** Grains acting as single-electron boxes were proposed for charge noise [C-006]; the Sisyphus mechanism is known in engineered boxes [C-001]. Both are cited. No earlier report of this loss channel in resonators was found in a brief search.

**Alternatives.** Dopant cluster, adsorbate or residue island: not excluded by any measurement; persistence through warm-up is not shown (A-06).

**Standard practice.** Correlating a defect position with a physical grain, or changing grain structure and seeing the density change (P-4).

**Strongest reading.** Coulomb-blockaded islands near the surface, tunnel-coupled to the film, add microwave loss to resonators; metallic grains are the leading candidate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 5-6; SI VI
- **Would settle it:** Compare defect density between films differing only in grain or oxide structure.
- **Summary:** Charge islands causing resonator loss are shown; that they are metallic grains is inferred, and no qubit decoherence is measured.

### C-02: grains ubiquitous

**Claim (verbatim).** "Such grains are ubiquitous in thin-film devices fabricated by standard lithography processes." (Abstract)

**Internal evidence.** XRD, AFM and SEM show a polycrystalline Nb film with 21 nm crystallites. Grains in a connected film are not islands.

**Literature.** Bose et al. find resistive grain boundaries in some nano-crystalline Nb films [C-003].

**Alternatives.** Most grains are metallically connected to the film and cannot be electron boxes.

**Standard practice.** Characterisation of more than one film (P-8).

**Strongest reading.** Grains are ubiquitous in polycrystalline films; how often one is tunnel-isolated is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI VII
- **Would settle it:** TEM statistics of oxide-isolated grains.
- **Summary:** Polycrystallinity is shown for one Nb film; tunnel-isolated grains are not.

### C-03: XRR and XRD

**Check.** SI gives 7(3) nm oxide, 204(3) nm film and 21.2(2) nm crystallite size, with fits plotted. The value is for a companion piece of the same wafer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fits with stated uncertainties are shown.

### C-04: all defects fit 10-30 nm

**Claim (verbatim).** "Electrostatic simulations in the SI show that all the Sisyphus defects found are consistent with grains of size 10–30 nm residing near the sample surface" (p. 5; SI VI)

**Internal evidence.** SI VI simulates defect A only and finds rg = 12 nm (a radius, which the SI calls a grain size), noting the tip shape is uncertain. It places the disc on a silicon substrate although defect A is on sapphire. No simulation is shown for the defects on resonators B or C.

**Literature.** Not a literature claim.

**Alternatives.** Larger islands or clusters are not excluded for the other defects. The fitted Cj of defect 3 (0.35 fF) corresponds to r about 20 nm by SI VI.A, inside the range, but that is a junction estimate, not the electrostatic simulation the sentence cites.

**Standard practice.** A simulation or scaling per defect with uncertainty (P-2, P-8).

**Strongest reading.** Defect A's tip capacitance is consistent with a disc of order 12 nm radius.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI VI; Fig. S10c
- **Would settle it:** Ctip(r) and the inferred size for every defect claimed.
- **Summary:** Only defect A was simulated, giving one radius with no uncertainty; 'all the defects' is not shown.

### C-05: RC values commensurate

**Claim (verbatim).** "and the junction capacitances and resistances extracted from the theoretical modelling are commensurate with such grain sizes" (p. 5)

**Internal evidence.** Cj = 2πε0εr r^2/d with εr = 30, d = 2 nm gives 0.08 to 0.75 fF for r = 10 to 30 nm (the SI uses size for radius), so the fitted 0.1 and 0.35 fF fall inside. The Rt estimate of 100 kOhm differs from the fitted 600 and 15 kOhm by factors of about 6. A Nb oxide estimate is applied to the NbN device.

**Literature.** Im et al. were not opened; the SI statement about Nb junctions is unverified.

**Alternatives.** εr and d are assumed, so agreement within a factor of a few is weak evidence.

**Standard practice.** Ranges with uncertainties (P-2).

**Strongest reading.** Order-of-magnitude compatibility.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI VI.A
- **Would settle it:** Independent Cj from the measured temperature dependence.
- **Summary:** Fitted Cj fit the stated size range; Rt agrees only to order of magnitude, with assumed oxide constants.

### C-06: nanograins in Nb oxide

**Claim (verbatim).** "Nb is known to form an amorphous oxide which can hold closely-packed nm-sized metallic grains in an otherwise insulating matrix (51)." (p. 5)

**Internal evidence.** The sentence omits the condition. The paper's Nb was sputtered at room temperature and no anneal is described.

**Literature.** Oh et al.: the initial amorphous oxide decomposes into Nb nanograins in an amorphous Nb-O matrix after heating at 360 °C inside the microscope [C-002].

**Alternatives.** As-grown oxide may hold other clusters; that source does not show it.

**Standard practice.** Cite the condition.

**Strongest reading.** Heated Nb oxide can contain metallic nanograins.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; paper: p. 5
- **Would settle it:** TEM of the as-fabricated film.
- **Summary:** The source reports the nanograins only after in-situ heating of the oxide to 360 °C.

### C-07: reduced critical temperature

**Claim (verbatim).** "also consistent with our films where Tc = 8.95 K < Tc,bulk = 9.4 K." (p. 5)

**Internal evidence.** No resistance or susceptibility curve is given.

**Literature.** Bose et al. quote 9.4 K as their bulk value and elsewhere 9.2 K [C-003]; a niobium study reports 9.25 to 9.26 K [C-009].

**Alternatives.** A 0.3 K reduction from 9.25 K can also come from impurities or strain.

**Standard practice.** Show the transition (P-1).

**Strongest reading.** The film's Tc is about 0.3 K below bulk.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; C-003; paper: p. 5
- **Would settle it:** The measured transition.
- **Summary:** Tc is below bulk, but the bulk value is usually given as 9.25 K and no Tc measurement is shown.

### C-08: similar films, power-independent loss

**Check.** Drimmer et al. (arXiv v1) find power-independent loss growing with temperature in some Nb-on-sapphire films and attribute it to quasiparticle trapping at grain boundaries [C-004]; that is a different mechanism from the one proposed here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The source reports power-independent loss it relates to grain-boundary density.

### C-09: 1e periodicity

**Check.** Savin et al. detected no 2e periodicity with Nb islands and attribute this to material properties [C-007] (arXiv version).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The source finds no 2e periodicity in Nb-island transistors.

### C-10: not created by scanning

**Check.** The argument is that the location of defect A had not been AFM scanned; this relies on the authors' record, and SGM lifted 10 um above the surface is unlikely to create grains.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The first defect was at a place not previously touched by AFM.

## Group C summary

- Verdicts: 4 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
