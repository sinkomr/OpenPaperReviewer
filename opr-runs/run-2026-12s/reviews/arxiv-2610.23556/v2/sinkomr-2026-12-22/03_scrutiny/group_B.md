# Phase 3: Group B, Samples and structure

### B-01: Samples

**Check.** E1-E3 and their uses are consistent in Sec. II. E(2-3) and E(3-2) are named and the distance analysis speaks of five samples, but no data for them appear (P-8). One sample per neutron measurement and per TEM.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Summary:** Sample list is clear for E1-E3; two further samples are named but no data shown.

### B-02: Superlattice period

**Check.** The XRD scan is not shown, so the value and its 0.02 Å uncertainty cannot be checked. It agrees within 0.1 Å with the STEM set (3.75×2 + 4.20×2 + 4.06×2 = 24.02 Å) and with ref. [2]'s 24.28 Å for a similar stack at about 1 % [C-001].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, data not shown
- **Would settle it:** The 00l θ-2θ scan with its fit.
- **Summary:** The diffraction data behind the period are not shown.

### B-03: Crystalline order and absence of defects

**Claim (verbatim).** "High-resolution transmission electron microscopy, magnetization measurements, and neutron diffraction confirm their exceptional crystalline order and the absence of structural defects." (Abstract)

**Internal evidence.** Fig. 1 shows a coherent, well-ordered region at the film/STO interface of one sample (E3). The image is about 21 nm across and, with growth running horizontally, shows about 12 nm of film next to the substrate; the stack is 57.8 nm thick by its period, so the statement that the images span "the entire thickness of the sample" is not borne out by the figure shown. X-ray data are "not shown". Magnetisation does not measure crystalline order or defects, and the neutron data shown are one 00l scan and nulls, with no rocking curve, width analysis or structure refinement.

**Literature.** None needed.

**Alternatives.** Point defects, oxygen vacancies, La/Ba intermixing and local interface steps would not be excluded by a Z-contrast image in which La (57) and Ba (56) look alike. The paper itself later leaves "sample quality" open as a cause of the reduced moment (Sec. VI).

**Standard practice.** Full-thickness STEM, spectroscopic maps of intermixing, XRD with satellites and rocking width (P-5, P-9).

**Strongest reading.** The imaged region of E3 near the substrate is coherently epitaxial with no extended defect visible.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1; Sec. II; Sec. VI
- **Would settle it:** Full-thickness STEM with La/Ba/Mn/Ti maps, and the XRD scans with rocking widths.
- **Summary:** One interface image of one sample supports local order, not absence of defects; other listed techniques do not test it.

### B-04: In-plane lattice parameter

**Check.** 3.905 Å equals the STO value and Fig. 1 shows a coherent interface; no in-plane XRD or uncertainty is given (P-2).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Fig. 1
- **Would settle it:** A reciprocal-space map.
- **Summary:** Coherence is shown locally; the stated value is not backed by shown in-plane diffraction.

### B-05: Which interlayer distances entered the calculation

**Claim (verbatim).** "These measurements are more direct but less precise than the previous ones. We therefore will use the first set of values to compute the magnetic-structure form factor of the neutron diffraction peaks" (Sec. II, p. 2)

**Internal evidence.** Table II contradicts the statement. With c = 24.10 Å its z values give A-site spacings 3.75, 3.75, 4.20, 4.06, 4.09, 4.26 Å: the second (STEM) set, 3.75/4.20/4.06, not the first, 3.70/4.35/4.00. The z values for the first set would be 0.1535 for La2, not 0.1556. A further column of equally spaced ("commensurate") z is described by the Appendix text as the one used, while the table caption reads ambiguously. Table II also lists O2 and O3 (and the other oxygen pairs) with identical coordinates (0, 0.5, z); one of each should be (0.5, 0, z).

**Literature.** None needed.

**Alternatives.** A typing error in text or table. The magnetic intensities change little between the sets; the 10l and nuclear terms would depend on the oxygen coordinates if used as printed.

**Standard practice.** One stated structural model (P-8).

**Strongest reading.** A P4mm-type model with approximate distances was used; which one is unclear.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; Table II; Appendix A
- **Would settle it:** The FullProf input file.
- **Summary:** Table II uses the STEM distances (or equal spacing), not the XRD set the text says was used.

### B-06: Description of the bulk LSMO cell

**Claim (verbatim).** "This lattice corresponds to four times the perovskite-structure unit cell, doubled and rotated by 45◦ in-plane, and doubled out-of-plane, with respect to the simple perovskite mesh." (Sec. III, p. 2)

**Internal evidence.** Sec. III gives a = 5.5 Å and c = 13.3 Å for R-3c. √2 × 3.889 = 5.50 Å, but 2 × 3.889 = 7.78 Å, not 13.3 Å; 2√3 × 3.889 = 13.47 Å. The hexagonal cell volume (√3/2 × 5.5² × 13.3 = 348 Å³) holds 348/58.8 = 5.9, that is six perovskite units, not four. The R-3c c axis lies along the pseudocubic [111], not out of plane of a 45° rotated doubled cell.

**Literature.** The description given (four units, 45° rotation, doubled c ≈ 7.7 Å) is that of the tetragonal I4/m film cell of ref. [6] [C-002].

**Alternatives.** Two cells were probably conflated.

**Standard practice.** Not applicable.

**Strongest reading.** Bulk LSMO is rhombohedral R-3c with those hexagonal parameters.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; C-002
- **Summary:** Stated cell relation does not fit the stated R-3c parameters; no conclusion depends on it.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
