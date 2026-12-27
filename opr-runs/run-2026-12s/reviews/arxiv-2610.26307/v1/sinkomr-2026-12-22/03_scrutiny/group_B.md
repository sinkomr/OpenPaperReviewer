# Group B: Crystal structure and composition

### B-01: Composition of the compound

**Claim (verbatim).** "which results in an overall composition La14.33(CN3)8N." (p. 3; title, abstract, Table 1)

**Internal evidence.** The paper's own refinement gives La1 (36f) and La2 (36f) fully occupied and La3 (18e) at 0.853(3) (p. 3, Table S1). With Z = 6 this is 6 + 6 + 3×0.853 = 14.559(9) La per formula unit, not 14.333. La14.33 would need a La3 occupancy of 7/9 = 0.778, about 25 standard uncertainties from the refined value. Table 1's own numbers follow the refined model: formula weight 2468.86 and density 6.317 g/cm3 are those of La14.56 (2468.6, 6.317); La14.333 would give 2437.2 and 6.237. All other sites are fully occupied, so C8 and N25 follow from the multiplicities (computed from Table S1).

**Literature.** No outside source needed: the check is arithmetic on the paper's numbers.

**Alternatives.** (a) The occupancy is right and the composition is La14.56(CN3)8N: then charge balance with La3+, (CN3)5- and N3- fails by +0.68 per formula unit, which would need extra anions or reduced electrons. (b) The composition is La14.33 and the occupancy (or an unstated model detail) is wrong: the formula weight, density and R values then belong to a different model. The paper addresses neither. La occupancy can correlate with absorption correction (μ = 23.4 mm-1) and displacement parameters; the CCDC file was not opened.

**Standard practice.** Refined occupancy, stated formula, formula weight and charge balance should agree; independent elemental analysis is usual for a non-stoichiometric composition (P-16). None is reported.

**Strongest reading.** A La-deficient lanthanum trinitridocarbonate nitride, La15−x(CN3)8N, exists; the refinement as reported gives x = 0.44, not 0.67.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 3; Table 1; Table S1 footnote
- **Would settle it:** The CIF occupancies and a refinement with La3 fixed at 7/9 versus free, plus elemental analysis (La, C, N, O).
- **Summary:** The reported La3 occupancy gives La14.56, and Table 1's formula weight and density are those of La14.56.

### B-02: Charge neutrality from La vacancies

**Claim (verbatim).** "all lanthanum is trivalent; because (CN3)5− carries one unit negative charge less than (BN3)6−, overall neutrality is achieved by a slight deficiency on the lanthanum sublattice." (p. 3)

**Internal evidence.** The arithmetic 8×5 + 3 = 43 = 3×14.33 is right. The refined La content 14.56 gives +43.68 against −43 (B-01).

**Literature.** None needed.

**Alternatives.** Partial O or other anion substitution, reduced La (excess electrons, which could also darken the powder; speculation), or an occupancy error. None is tested.

**Standard practice.** Bond-valence or elemental analysis, or a discussion of the excess charge (P-16).

**Strongest reading.** La vacancies lower the charge toward neutrality but the refined amount does not reach it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-01
- **Basis:** paper: p. 3; Table S1
- **Would settle it:** Same measurement as B-01.
- **Summary:** With the refined occupancy the cell is not neutral for La3+, (CN3)5- and N3-.

### B-03: Structure solution and refinement

**Claim (verbatim).** "The crystal structure of La14.33(CN3)8N was determined from single-crystal X-ray diffraction data and refined in the centrosymmetric space group R3̄c." (p. 2)

**Internal evidence.** Table 1: R1 = 0.0148, wR2 = 0.0337, Rint = 0.0214, 797 unique reflections, 76 parameters. 797 is consistent with the number expected for this cell and θ range. Six restraints are used and not identified (P-2). R1 is the same for observed and all data, so all reflections exceed 2σ. The table writes the hexagonal angle as β.

**Literature.** CCDC 2512450 was not opened.

**Alternatives.** A lower-symmetry or differently ordered model is not discussed; the low R values argue against a gross error.

**Standard practice.** Restraints should be listed and the CIF checked (P-16).

**Strongest reading.** A well-fitting R-3c model for the heavy atoms and light-atom positions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1, Table S1
- **Summary:** The refinement statistics support the structure model; restraints are unstated.

### B-04: Two planar CN3 units

**Claim (verbatim).** "two distinct (CN3)5- ions are present in the structure, of which one (based on C1) is situated on a general (36f) position with C–N distances ranging from 1.372(8) to 1.404(7) Å" (p. 3)

**Internal evidence.** Recomputed from Table S1 with the cell of Table 1: C1–N 1.372, 1.389, 1.404 Å; C2–N 3×1.374 Å; angle sums 359.9° and 359.7°. Multiplicities give C1:C2 = 3:1.

**Literature.** Distances agree with about 1.40 Å average in La3O2(CN3) at ambient pressure [C-002].

**Alternatives.** Carbon versus boron or oxygen at these sites: no boron or separate oxygen source is in the reagents, and the distances are longer than C–O in carbonate. Protonation cannot be seen by X-rays but no N–H evidence is claimed or needed.

**Standard practice.** Restraints (6) may include C–N distances; if so, the agreement is partly imposed.

**Strongest reading.** Two planar trigonal CN3 units with C–N near 1.37–1.40 Å.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3, Table S1; C-002
- **Summary:** Distances and planarity reproduce from the listed coordinates.

### B-05: La coordination

**Check.** Recomputed from Table S1: La1 nine neighbours 2.490–2.965 Å, La2 eight 2.394–2.815 Å, La3 eight 2.482–2.789 Å; N5 has six La1 at 2.663 Å, close to 2.649 Å quoted for LaN.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2, Table S1
- **Summary:** All coordination numbers and distance ranges reproduce.

### B-06: Agreement of C–N distances with earlier work

**Claim (verbatim).** "These distances are in full agreement with previously reported trinitridocarbonate compounds." (p. 3)

**Internal evidence.** Distances 1.37–1.40 Å (B-04).

**Literature.** La3O2(CN3) has an average of about 1.40 Å at 1 bar [C-002]; SbCN3 is reported as a (CN3)5- compound [C-003]. Reference 40 (LaCN3 etc.) is described by the paper itself as built of CN4 tetrahedra [C-004], so it is not a trinitridocarbonate comparison.

**Alternatives.** None.

**Standard practice.** A table of values would make the comparison checkable.

**Strongest reading.** The distances are consistent with reported (CN3)5- units.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: p. 2–3; C-002; C-003; C-004
- **Would settle it:** Tabulate the literature C–N distances and drop the CN4 compound.
- **Summary:** Agreement holds with La3O2(CN3), but one cited source concerns CN4 frameworks.

### B-07: Isotypism with Ce15(BN3)8N

**Claim (verbatim).** "The crystal structure of La14.33(CN3)8N is isotypic to that of Ce15(BN3)8N." (Abstract)

**Internal evidence.** Table S1: same space group, same Wyckoff sites, coordinates differ by at most about 0.008 in fractional units.

**Literature.** Gaude et al. 1985 report Ce15B8N25; the bibliographic record matches [C-005], the full text was not opened.

**Alternatives.** A different setting or origin would not give such a site-by-site match.

**Standard practice.** Cell parameters of the Ce compound would help the comparison.

**Strongest reading.** The two structures share sites and topology, with different cation occupancy.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1; C-005
- **Summary:** Site-by-site coordinates match closely.

### B-08: Mixed-valence description of the Ce compound

**Check.** The charge count 6×4 + 9×3 = 51 = 8×6 + 3 is consistent, but reference 46 could not be read, so whether it describes the compound this way is not checked [C-005].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 3; C-005
- **Would settle it:** Read Gaude et al. 1985.
- **Summary:** The cited source was not accessible.

### B-09: Deficiency on the La3 site

**Check.** The refinement gives La3 an occupancy of 0.853(3) (p. 3, Table S1), and Table 1's formula weight follows it. That La3 is deficient is shown by the model; its amount is judged in B-01. The CCDC file was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3, Table S1
- **Summary:** The refinement shows a partly occupied La3 site.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: B-09 split from B-01 (site deficiency, separate from the stated amount)
