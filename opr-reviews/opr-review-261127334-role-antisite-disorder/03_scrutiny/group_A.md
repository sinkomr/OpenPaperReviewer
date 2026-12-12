# Group A: Structure and site symmetry

Passages re-read: Sec. I (p. 2), Sec. III.A (p. 3), Sec. III.B (p. 5), Fig. 1b,c, Fig. 5. References read: [46] (C-004), [20] (C-002), [50] (C-001); [36] reached only as metadata (C-005).

### A-01: NdGaSi is I41/amd with complete Ga/Si mixing on 8e

**Claim (verbatim).** "NdGaSi crystallises in the centrosymmetric space group I41/amd (α-ThSi2 type, No. 141) with complete Ga/Si antisite disorder on the single 8e site [Fig. 1b, right] [36, 46]." (Sec. III.A, p. 3)

**Internal evidence.** The paper does not show diffraction data for the average structure; it relies on its own earlier single-crystal XRD [46] and on [36]. The 300 K neutron comparison is in the missing SI (A-02). EDS was performed but no composition is reported (P-33).

**Literature.** [46] (opened, arXiv v2) states that NdGaSi crystals "crystallize in the tetragonal α-ThSi2-type centrosymmetric structure (space group I41/amd)" with "complete site mixing" of Ga and Si (Fig. 1a caption) [C-004]. [36] could be reached only as a bibliographic record [C-005]. [50] independently notes that site-mixed RAlSi (PrAlSi) adopts I41/amd with D2d rare-earth symmetry [C-001].

**Alternatives.** Partial ordering (a small I41md component) would not be resolved by the main text; the cited single-crystal XRD addresses it, and Ga/Si x-ray contrast is good.

**Standard practice.** Reporting the refined occupancies and EDS composition in this paper would be good practice (P-33, P-35); the claim needs only the cited refinement, which exists.

**Strongest reading.** The claim as written, on the authority of the authors' earlier refinement [46].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004

### A-02: 300 K SCND prefers the disordered model

**Claim (verbatim).** "the 300 K neutron data were refined with both the disordered (I41/amd) and ordered (I41md) models. The disordered model gives better agreement with the experimental data (see SI [58]), while the ordered model yields a non-positive thermal ellipsoid for the Si site" (Sec. III.B, p. 5)

**Internal evidence.** No agreement factors, number of reflections or refined occupancies are given in the main text; all are in the SI, which was not supplied and is not on arXiv.

**Literature.** For comparison, [20] distinguished I41md from I41/amd in NdAlSi with χ² of 5.70 vs 6.04 [C-002]; such numbers are what a reader would need here.

**Alternatives.** Not assessable without the SI.

**Standard practice.** Agreement indices for both models and the refined Ga/Si occupancies (P-23, P-35).

**Strongest reading.** Not determinable from the material available.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III.B (refers to SI [58], not supplied)
- **Would settle it:** the SI refinement table for both models at 300 K (R, wR, GoF, occupancies, ADPs).

### A-03: Nd at 4b with D2d site symmetry

**Check.** In I41/amd the 4a/4b Wyckoff sites have site symmetry 4̄m2 (D2d) and 8e has 2mm; the rare-earth site of the α-ThSi2 type is one of the D2d sites. [50] states the same D2d assignment for the I41/amd RAlSi member [C-001].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: D2d forbids all m = ±2 Stevens operators

**Check.** The S4 operation acts on the angular-momentum operators like a C4 rotation (J is axial), so only m ≡ 0 (mod 4) terms survive: B20, B40, B44, B60, B64. This is the Hamiltonian quoted in the paper and in [50] (Eq. 2 there) [C-001]. m = ±6 is also excluded, as Fig. 5 states.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: Disorder stabilises the centrosymmetric structure

**Claim (verbatim).** "we show that Ga/Si antisite disorder in NdGaSi stabilises the centrosymmetric I41/amd structure" (Abstract)

**Internal evidence.** The average structure with random occupation of one 8e site is I41/amd by construction; the paper's evidence that the occupation is random is A-01 (cited), A-02 (SI) and EXAFS (D-group, indirect).

**Literature.** [20] notes that Al/Si site mixing "can ... restore the mz mirror plane and change the space (point) group from non-centrosymmetic I41md ... to centrosymmetric I41/amd" [C-002], which is the same relationship.

**Alternatives.** "Stabilises" could suggest a thermodynamic statement; nothing here tests stability, but the plain reading (the disorder produces the centrosymmetric average structure) is what is shown.

**Standard practice.** As A-01.

**Strongest reading.** The claim, read as: complete Ga/Si mixing yields the centrosymmetric I41/amd average structure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004; C-002

### A-06: Disorder raises the Nd site symmetry to D2d

**Claim (verbatim).** "and raises the Nd3+ site symmetry to D2d, which forbids all m = ±2 Stevens operators in the crystalline electric field (CEF) Hamiltonian." (Abstract)

**Internal evidence.** The paper itself later writes "average D2d symmetry of the disordered lattice" (p. 10) and "average Nd site symmetry" (p. 2). With Ga and Si randomly distributed over the 12 nearest ligand positions, an individual Nd ion almost never sees a D2d-symmetric environment; Ga (group 13) and Si (group 14) are not isoelectronic, so the local charge and hybridization differ from ligand to ligand. The EXAFS fit itself returns a 0.045 Å spread and enlarged σ² (Table III), i.e. local distortion.

**Literature.** No source is cited that justifies using the average symmetry for the single-ion CEF in a site-disordered lattice.

**Alternatives.** Locally, m = ±2 (and odd-m, since local inversion is also absent) terms are generally non-zero with random sign and size; the bulk would then be described by a distribution of CEF ground states. Averaging the parameters (which removes m = ±2 terms on average) is not the same as averaging the observables of a distribution of mixed ground states. Nothing in the paper tests this (P-46).

**Standard practice.** A disorder-averaged CEF calculation (e.g. point-charge or ab initio over local configurations) or a spectroscopic probe of CEF level broadening (INS linewidths) would test it.

**Strongest reading.** The crystallographic (average) site symmetry of Nd is D2d, so the average CEF Hamiltonian has no m = ±2 terms. Whether individual Nd ions have a D2d CEF is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. IV.B p. 10 ("average D2d symmetry"); Table III
- **Would settle it:** INS on NdGaSi showing sharp CEF levels matching a D2d scheme, or a configuration-averaged CEF calculation showing the local m = ±2 terms leave the ground state ~97% |±7/2⟩.

### A-07: NdAlSi structure needed SCND plus SHG

**Check.** [20] states that "Contrary to x-ray scattering, the neutron scattering length of Al and Si are sufficiently different" and used SCND and second harmonic generation to confirm I41md [C-002]. The statement is consistent with the source.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-08: NdGaSi/NdAlSi is a clean test of disorder

**Claim (verbatim).** "The pair therefore offers a clean test of whether disorder on the non-magnetic sublattice can select the magnetic GS" (Sec. I, p. 2)

**Internal evidence.** The paper's own Table III gives different Nd–Nd distances (4.182 vs 4.215 Å), and the compounds contain different elements (Ga vs Al). The preceding sentence says "the only structural difference ... is the way the non-magnetic isoelectronic atoms ... position themselves", then "the main structural difference".

**Literature.** The authors' earlier paper [46] attributes the NdGaSi/NdAlSi contrast to "weaker 4f–4p (NdGaSi) compared to the 4f–3p (NdAlSi)" hybridization, which "strongly promotes a long-range 4f–4f ... RKKY interaction" in NdGaSi [C-004]. [15] computes that a 50/50 Al/Si alloy shifts the exchange J(q) toward ferromagnetism even without single-ion anisotropy [C-003].

**Alternatives.** Changes in p-orbital hybridization, lattice constants and band structure between Ga and Al compounds alter exchange independently of the CEF. Nothing in the paper isolates disorder from these.

**Standard practice.** A single-variable test would compare ordered and disordered forms of the same composition (e.g. annealed vs quenched, or NdAl(1−x)GaxSi series) (P-6).

**Strongest reading.** The pair differs in Al/Si order vs Ga/Si disorder and is a useful comparison, but it differs also in chemistry and lattice, so it is not a clean single-variable test.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table III; C-004; C-003
- **Would settle it:** measurements on ordered and disordered variants of one composition, or an exchange calculation for both compounds.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-04, A-05, A-06
- Registry changes made in this phase: none
