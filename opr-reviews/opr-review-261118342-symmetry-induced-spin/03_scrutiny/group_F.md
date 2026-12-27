# Group F: Interpretation, mechanism and significance

### F-01: Independent Dirac carriers give only odd plateaus

**Claim (verbatim).** "For two independent Dirac carriers, one expects Hall plateaus only at odd-integer filling factors." (Abstract)

**Internal evidence.** As written, the sentence is general; it holds only when the two surfaces have equal densities and degenerate Landau levels. For unequal densities, two independent surfaces give even totals as well, as the paper's own Fig. 2(c) (even-only sequence parallel to P–Q) and Fig. 1(c) show. The main text gives the qualified form: "This should then result into an odd integer sequence of Hall plateaus at equal density" (p. 1).

**Literature.** [4] reports: "When the bottom surface is gated to match the top surface in carrier density, only odd integer QH plateaus are observed" [C-003], which supports the qualified form.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** At equal densities, two independent Dirac surfaces give only odd totals.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2(c); p. 1; C-003
- **Would settle it:** adding "at equal density" to the abstract sentence.

### F-02: Structural inversion symmetry induces the splitting

**Claim (verbatim).** "This phenomenon originates in structural inversion symmetry, which remarkably induces a spin splitting" (Abstract)

**Internal evidence.** In the paper's own model (Eqs. 4–5), the splitting between the isoparity states is the symmetric term αjσz, which "model[s] the magnetic field" (p. 2), and the text says "The magnetic field induces a Zeeman-like splitting between the two states with the same Landau index" (p. 2) and "it lifts the degeneracy" (p. 5). Symmetry does not induce the splitting; it removes the competing antisymmetric term (βj = 0) so that the field-induced splitting is not mixed away. The phenomenon also needs the top and bottom states to overlap: the k·p wave functions in Fig. 3(b,c) extend across the whole 70 nm layer. "Spin splitting" names a pseudospin: the paper says isoparity is "not equal to proper spin or to total angular momentum" (p. 6). The experimental support is the even plateaus and avoided crossings at the symmetric line (B-06, B-07), the k·p calculation (C-03, C-04) and a fit whose field dependence was not tested (D-08).

**Literature.** [19] derives that a perpendicular field lifts the isoparity degeneracy [C-001], i.e. the field is the agent and symmetry the protection. In BiSbTeSe2 at matched densities only odd plateaus were seen [C-003], so equal density alone does not produce the splitting; that configuration was single-gated and need not have had a symmetric potential, so it is not a counter-example, but it shows that the effect depends on the material and geometry.

**Alternatives.** A B-independent tunnelling coupling between the surfaces through the thin, small-gap layer would give the same avoided crossings at one field (D-08). The paper's own framework would call this hybridisation of isoparity partners too; the distinction is the field dependence, which is not analysed (P-32).

**Standard practice.** P-9, P-11: for a tier-3 mechanism, a field-dependence test and a second device would be expected.

**Strongest reading.** At symmetric gating, a magnetic-field-induced splitting between Landau levels of opposite isoparity is not quenched by an antisymmetric potential, and this gives the even plateaus; mirror symmetry protects, but does not induce, the splitting.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2; p. 5; p. 6; Eq. (5); C-001
- **Would settle it:** the B dependence of the eye width at P–Q from the existing 0.75, 1 and 2 T maps, compared with k·p.

### F-03: Eigenstates are symmetric and antisymmetric combinations

**Claim (verbatim).** "and forces the eigenstates to be symmetric and antisymmetric linear combinations of the top and bottom surface states." (Abstract)

**Internal evidence.** The k·p eigenstates at ΔV = 0 have definite isoparity and extend across both interfaces (Fig. 3b,c; C-04). The experiment does not measure the eigenstates; the inferred isoparity in Fig. 4(c) is a model output (D-07). Mirror symmetry by itself guarantees that any non-degenerate eigenstate of a symmetric Hamiltonian is even or odd, so once the levels are split (B-07) the eigenstates are necessarily symmetric or antisymmetric combinations; the experimental question is whether they are split, which B-07 establishes.

**Literature.** Consistent with [19] [C-001].

**Alternatives.** None for the statement about eigenstates once the splitting is accepted; the alternatives concern the mechanism (F-02).

**Standard practice.** Adequate for a statement derived from symmetry plus an observed splitting.

**Strongest reading.** Given the observed complete splitting at the symmetric line and the mirror symmetry of the potential, the eigenstates there are symmetric and antisymmetric combinations of top and bottom states; this is shown in k·p and inferred, not measured, in the device.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b,c); Fig. 4(c); C-001
- **Would settle it:** a layer-resolved probe (e.g. capacitance to each gate) of the states on either side of an even plateau at P–Q.

### F-04: Observation of symmetry-induced spin splitting

**Claim (verbatim).** "In this work, we report the observation of symmetry induced spin splitting in magnetotransport experiments on a dual-gate three-dimensional topological insulator device based on HgTe." (Abstract; title)

**Internal evidence.** What is observed is a complete sequence of integer plateaus and avoided crossings on the mirror line of the σxy map, in one device at 0.75 T (B-04 to B-07), and similar eyes at 1 T (Fig. S4a). The step from this to "symmetry induced spin splitting" carries the two qualifications of F-02: the splitting is field-induced and symmetry-protected, and "spin" is isoparity pseudospin. The field dependence that would distinguish it from a constant coupling is not analysed, and the 2 T map does not show the eye pattern clearly (P-32). One device and one cooldown (P-15).

**Literature.** [C-001] supports the theoretical expectation; [C-003] shows the effect is not generic to equal-density 3D TIs.

**Alternatives.** As for F-02.

**Standard practice.** P-9, P-10, P-15: a tier-3 claim normally rests on more than one device and on a test that only the proposed mechanism passes. Only one kind of measurement (dc magnetotransport at one field) supports it.

**Strongest reading.** The device shows a splitting of Landau levels between states of opposite isoparity when gated symmetrically, consistent with a field-induced, symmetry-protected pseudospin splitting predicted by k·p.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4, S4; p. 6; C-001; C-003
- **Would settle it:** the measured B dependence of the splitting at P–Q, and the pattern in a second device.

### F-05: The independent-carrier picture fails at symmetric density

**Claim (verbatim).** "The result demonstrates that the picture where the top and bottom states are treated as independent Dirac carriers is not valid when the carrier density is symmetric." (Abstract)

**Internal evidence.** Two uncoupled Dirac surfaces with degenerate LLs at equal density give only odd totals and crossing transition lines. The data show even plateaus on P–Q (B-07) and avoided crossings (B-06), while lines parallel to P–Q show the even-only and odd-only sequences expected for independent surfaces (B-10), which acts as the in-paper control. A quantized region between two transitions at the crossing requires a coupling of the two states; capacitive coupling of independent surfaces [C-004] changes how gates act on each surface but does not open such a gap. The data therefore exclude the uncoupled picture near the symmetric line in this device at 0.75 T. Scope: one 70 nm HgTe device, one or two fields; the general wording "when the carrier density is symmetric" extends beyond that, and in BiSbTeSe2 at matched density the odd-only sequence of the independent picture was observed [C-003].

**Literature.** C-003, C-004 as above.

**Alternatives.** Interaction-driven interlayer coherence could also give even totals; at d/ℓB ≈ 70 nm / 30 nm ≈ 2.4 and with HgTe's large dielectric constant this is unlikely, and the paper does not discuss it.

**Standard practice.** P-15: a second device would strengthen it; not needed for the statement about this device.

**Strongest reading.** In this HgTe device, near equal density, the top and bottom surface states cannot be treated as independent Dirac carriers.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a–c); C-003; C-004

### F-06: Contrast with two-dimensional systems

**Claim (verbatim).** "This is in contrast with two-dimensional systems, where spin splitting is caused by absence of inversion symmetry." (Abstract)

**Internal evidence.** The splitting in this paper is field-induced (p. 2: "The magnetic field induces a Zeeman-like splitting"). The like-for-like comparison in two-dimensional systems is Zeeman splitting of Landau levels, which needs no inversion asymmetry; only zero-field (Rashba or Dresselhaus) spin splitting requires broken inversion symmetry. The contrast as worded compares a field-induced splitting here with a zero-field splitting there. The main text (p. 2) gives the more precise contrast: in 2D, the gate potential acts "predominantly by the Rashba effect".

**Literature.** [12]–[16] concern Rashba splitting in HgTe quantum wells; not opened [unverified]; not needed, since the issue is internal.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** In 2D systems a gate-induced inversion asymmetry produces Rashba splitting, while here gate-induced asymmetry suppresses the observed splitting.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** rewording to compare like with like (field-induced splittings, or gate-induced asymmetry effects).

### F-07: No splitting at unequal densities

**Check.** Away from P–Q the transitions cross in lozenges (Fig. 2a), and the asymmetric k·p spectrum shows level crossings (Fig. 3d), consistent with states of different Landau index not mixing in the (axial) model. The SI says non-axial terms were included, which could produce small anticrossings; none is resolved in the data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-08: "a protected symmetry, i.e., structural inversion asymmetry"

**Claim (verbatim).** "The observed spin splitting at equal density is thus the result of a protected symmetry, i.e., structural inversion asymmetry, with isoparity as its conserved quantum number." (p. 2)

**Internal evidence.** "Asymmetry" contradicts the argument (it is structural inversion symmetry), and "protected" contradicts p. 4: "For the electrostatic part V(z), the symmetry is not protected by intrinsic properties of the system" and "requires precise tuning".

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 2; p. 4
- **Would settle it:** correcting the sentence to "a tuned symmetry, i.e., structural inversion symmetry".

### F-09: No Rashba splitting of a single surface state

**Check.** A single non-degenerate Dirac surface band has no spin partner to be split, so a Rashba-type splitting of that band cannot occur; this is standard. The abstract of [20] says the electric-field terms in surface-state Dirac models are "similar to Rashba spin-orbit coupling" [C-002], which is about the form of the term, not a splitting of one surface band; the two statements are compatible.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-10: Useful for device design

**Claim (verbatim).** "The quantitative estimate of the effects of the gates given a certain potential difference is an important piece of information in electrostatics simulations of such heterostructures, and aids the design of future devices." (pp. 8–9)

**Internal evidence.** The paper gives the gate voltages that reach u× (D-06) but no relation between gate voltages and a potential difference ΔV: the k·p crossover is in ΔV and the experimental one in u, with no mapping (D-09). The paper also says the gate values "are strongly device dependent". The "quantitative estimate ... given a certain potential difference" is thus not provided.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; Sec. II.C
- **Would settle it:** a stated ΔV for the measured u× from a self-consistent electrostatic model of this device.

## Group F summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02 (F-04)
- Registry changes made in this phase: none
