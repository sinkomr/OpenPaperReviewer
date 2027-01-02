# Group A: Structure and bands

### A-01: Shastry-Sutherland Pb layers

**Check.** Wu et al. [C-003] report P4/nbm with Shastry-Sutherland Pb layers and Pt square nets, with a = 6.66 Å, c = 5.978 Å. The 6.73/6.08 Å values here are, per the text, theoretical. That this is the structure of the measured crystals is A-03. "Frustrated" is a geometric label; no frustrated degree of freedom (such as spins) is involved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a; C-003
- **Summary:** The tetragonal structure with Shastry-Sutherland Pb layers is the established description (Wu et al.).

### A-02: Band topology

**Claim (verbatim).** "the calculated topological invariants yield Z2 = 1 at kz = 0 and Z2 = 0 at kz = π, respectively, further confirming the strong topological character of PtPb4 (Figure S1)" (Results, p. 4; Abstract)

**Internal evidence.** Only Figure S1, which was not supplied. The DFT paragraph gives U = 3 eV without naming the orbitals and does not mention spin-orbit coupling (SOC).

**Literature.** Wu et al. [C-003] report the same values, Z2 = 1(0) at kz = 0(π), from DFT+U with U = 3 eV, where PtPb4 is a topological semimetal, and a strong topological insulator classification without U. Xu et al. [C-001] compute Z2 = (1;000), a strong topological insulator, for the tetragonal structure. Lee et al. [C-002] also cite that prediction.

**Alternatives.** The orthorhombic structure gives a weak index instead [C-001]; whether the measured crystals are tetragonal is judged in A-03.

**Strongest reading.** As written, for the tetragonal structure: independent published calculations agree. It is a bulk normal-state property and does not by itself show topological superconductivity (D-07).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; C-001; paper: Results, p. 4
- **Summary:** The stated Z2 values match published calculations for tetragonal PtPb4; Figure S1 was not supplied and the Methods do not mention spin-orbit coupling.

### A-03: Crystals are tetragonal, not the C2 polytype

**Claim (verbatim).** "The combined XRD and STEM analysis concludes that the PtPb4 crystal crystallizes in a C4 symmetry, distinct from the lower-symmetry orthorhombic phase of PtSn4." (Results, p. 5; Fig. 1)

**Internal evidence.** An (hk0) pattern (Fig. 1c), an (001) rocking curve (Fig. 1b) and HAADF-STEM along [001] and [110] (Fig. 1d,e) agree with a tetragonal cell. The polytypes differ in how Pb-Pt-Pb slabs are shifted along c, which an (hk0) section and (00l) reflections are poorly suited to detect. Figure S5 was not supplied.

**Literature.** Lee et al. [C-002] found AB-stacked (orthorhombic-type) PtPb4 with twofold electronic structure in crystals grown from a Pb-rich melt. Wu et al. [C-003] needed two weeks of annealing at 250 °C to obtain single-phase tetragonal crystals because as-grown ones had stacking faults. The growth recipe here lists no annealing.

**Authors' reply considered.** The text reports refined a = b = 6.695 Å (Figure S3, not supplied), and the Methods say single-crystal diffraction oriented the resistivity samples. No stacking result or refinement statistics are given for the transport or STM crystals.

**Alternatives.** Mixed stacking or orthorhombic domains in the measured pieces would give a structural twofold axis; nothing shown on those pieces excludes it. STEM samples a lamella-sized volume.

**Standard practice.** Single-crystal diffraction with reflections sensitive to stacking ((h0l)/(0kl) planes) on the very crystals used for transport (P-9).

**Strongest reading.** The imaged regions are consistent with P4/nbm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c-e; paper: Methods, Materials synthesis; C-002; C-003
- **Would settle it:** (h0l) and (0kl) diffraction maps, or side-view STEM along [100], on the measured transport and STM crystals.
- **Summary:** The imaged volume looks tetragonal, but stacking polytypes in the transport and STM crystals are not excluded.

### A-04: High crystalline quality

**Check.** Fig. 1b shows one sharp peak near ω = 7.65°. It supports good mosaic quality of that crystal; it says nothing about stacking order (A-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** The plotted (001) peak is single and of the stated width.

### A-05: Elemental mapping

**Check.** Fig. 1f shows distinct Pt and Pb columns. The text and Methods say EDS; the caption of Fig. 1 says EELS. One of the two is wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1f caption
- **Would settle it:** Correct the technique name.
- **Summary:** The maps show distinct Pt and Pb sites, but the text calls them EDS and the caption EELS.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
