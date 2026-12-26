# Phase 3: Group A, Sample, structure and provenance

### A-01: Preparation route

**Check.** Masses match the stated millimoles (269.3 mg, 79.2 mg, 166.1 mg) and 83 µL of 12 M HCl is 1.0 mmol, so the recipe is internally consistent. It states how a product was made, not what the product is (A-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2; SI S1
- **Summary:** Recipe and quantities are stated and arithmetically consistent.

### A-02: Identity of the compound

**Claim (verbatim).** "We report the synthesis and magnetic characterization of a mixed-metal Fe2Ni terephthalate metal–organic framework (MOF), Fe2NiH12(C8O5)3" (Abstract)

**Internal evidence.** PXRD (Fig. S1) and SEM (Fig. S2) are shown; no Fe:Ni ratio, elemental analysis, TGA or IR. Fig. S1 labels sample peaks as reflections of a contracted MIL-88B cell, without cell parameters or a refinement, and the paper says the packing is still 'to be settled by Rietveld comparison' (Sec. 3). The 72 h patterns with and without HCl differ (peaks near 10.1° and 11.1° appear only without HCl), and the magnetometry sample's condition is not stated.

**Literature.** Ref. 16 reports main Fe2Ni-MIL-88B peaks near 7.3, 8.9, 9.3, 9.9, 16.8, 17.7 and 21.9° (Cu Kα) [C-004]. Peaks near 8.8–9.0 and 17.7° here are compatible with a contracted MIL-88B-type cell.

**Alternatives.** A mixture of frameworks, Ni-rich or Fe-rich terephthalates, or oxide impurities would also give a crystalline solid. The excess moment (C-04) is a reason to take this seriously. Nothing in the paper excludes it.

**Standard practice.** P-10 and P-11 are not met. These are needed because the molar normalization and the trimer model depend on them.

**Strongest reading.** A solvothermal Fe/Ni terephthalate product, part of whose PXRD is compatible with a MIL-88B-type framework.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S1; Sec. 3; C-004
- **Would settle it:** Elemental analysis (ICP or EDX for Fe:Ni, CHN, TGA) and a Le Bail or Rietveld refinement of the batch that was put in the magnetometer.
- **Summary:** A solid was made and some PXRD peaks resemble MIL-88B, but composition, phase purity and the measured batch are not established.

### A-03: AI stability prediction validated

**Claim (verbatim).** "The stability of the candidate Fe2NiH12(C8O5)3 was predicted in silico by AI14 without prior knowledge of refs 15 and 16. The observed stability of Fe2NiH12(C8O5)3 is therefore a validation of the method." (Sec. 3, item i)

**Internal evidence.** No simulated pattern of the AI cell is compared with the data. From the cell of Fig. 1 (Cu Kα assumed, not stated) the reflections between 8° and 12° fall at 8.3° and 9.6°; the sample peaks are at 8.8, 9.0, 10.1 and 11.1°.

**Literature.** Ref. 14 [C-001], read in full, relaxed 149,420 substituted structures, tested dynamic stability only for the 100 with the largest total moment, and found 16 stable, plotted at 60–90 µB per cell in its Fig. 5a. A cell with two Fe2Ni units can carry at most about 24 µB (2 × (5 + 5 + 2)). The paper's candidate therefore is not one of the 16, and ref. 14 names no result for it.

**Alternatives.** The product forms because Fe2Ni-oxo terephthalates are known to form (refs. 15, 16), whatever a screening predicted. The authors could answer that ref. 14 relaxed every structure, which is not a dynamic-stability test, or that the platform tested this entry outside ref. 14, which the paper does not say.

**Standard practice.** A validation claim needs the predicted structure to be identified in the product.

**Strongest reading.** A framework of the same composition had been reported experimentally before.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3; Fig. 1; Fig. S1; C-001
- **Would settle it:** The database record showing a phonon or MD stability test for this entry, and a refinement showing the powder has that structure.
- **Summary:** Ref. 14 reports no stability test that this compound could have passed, and the predicted cell is not shown to be what was made.

### A-04: The trimer unit in the sample

**Claim (verbatim).** "Both structures contain the same Fe2Ni(μ3-O) trinuclear unit, which controls the magnetism analyzed below." (Sec. 3)

**Internal evidence.** The AI formula and MIL-88B both use M3(μ3-O) units. Sec. 6.5 allows a 'statistical metal distribution' giving Fe3 and FeNi2 trimers.

**Literature.** Ref. 17 [C-005] (abstract) describes the flexible MIL-88 family of Cr and Fe dicarboxylates; it says nothing on Ni substitution.

**Alternatives.** A statistical Fe/Ni distribution gives four trimer types in comparable amounts (Fe3 30 %, Fe2Ni 44 %, FeNi2 22 %, Ni3 4 % for random 2:1 occupancy), ignoring charge-balance preferences.

**Standard practice.** Speciation is needed before assigning one Hamiltonian to all clusters.

**Strongest reading.** If the product is MIL-88B-type, the magnetism comes from oxo-centred trimers of some metal mix.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3; Sec. 6.5; C-005
- **Would settle it:** Metal ratio and Fe/Ni speciation (ICP, Mössbauer, XAS).
- **Summary:** Both candidate structures are built on a trimer, but whether the powder holds ordered Fe2Ni trimers is not measured.

### A-05: Formula of the unit

**Claim (verbatim).** "The formula corresponds to M3(μ3-O)(BDC)3(OH2)2 with aqua hydrogens omitted" (Sec. 3)

**Internal evidence.** C24H12Fe2NiO15 gives 710.73 g/mol (recomputed). Sec. 3 also says a terminal ligand sits trans to the μ3-O on each metal of three octahedral metals.

**Literature.** No outside source needed.

**Alternatives.** One five-coordinate metal is possible but not what the text describes.

**Standard practice.** With three waters the formula mass is about 732.8 g/mol, which would raise the nominal molar moment by about 3 % and so enlarge the excess of C-04.

**Strongest reading.** A charge-neutral nominal formula; the true molar mass is uncertain and likely higher.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3
- **Would settle it:** State the number of terminal ligands and guests from TGA/CHN.
- **Summary:** Charge balances, but three octahedral metals each with a terminal ligand need three terminal ligands, not two.

### A-06: Prediction of magnetic character

**Check.** Ref. 14 [C-001] states that all 149,420 structures and predicted moments are in the M²OF database, but its text and figures name no Fe2Ni terephthalate. The database was not accessed in this review.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** The M²OF database entry for this structure.
- **Summary:** Ref. 14 shows no entry for this compound; its database was not examined.

### A-07: Priority of the magnetic data

**Claim (verbatim).** "No magnetic data have previously been reported for this framework, and the measurements presented here are the first characterization of its magnetism." (Abstract)

**Internal evidence.** Asserted, with refs. 15 and 16 as the prior work.

**Literature.** Ref. 16 [C-004] (full text) and the abstract of ref. 15 [C-003] report no magnetic measurement. Web and OpenAlex searches in this run found none for Fe2Ni-MIL-88B.

**Alternatives.** Unindexed theses or catalysis papers could report a magnetization curve.

**Standard practice.** A structured database search would be the normal support.

**Strongest reading.** No earlier magnetic study was located.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-003; C-004
- **Summary:** Nothing contrary was found; a limited search cannot prove a negative.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-04
- Registry changes made in this phase: none
