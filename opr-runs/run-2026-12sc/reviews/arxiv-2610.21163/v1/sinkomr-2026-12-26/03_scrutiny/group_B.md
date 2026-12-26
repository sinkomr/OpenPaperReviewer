# Phase 3: Group B, Electronic structure and method validation

### B-01: Bulk lattice constants

**Check.** Experimental a = √2 x 3.176 = 4.492 Å and c = 3.106 Å: differences 0.05% and 0.12%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed differences are below 0.2%.

### B-02: Calculated against measured c′

**Claim (verbatim).** "We notice that the differences between the calculated and experimental lattice constant 𝑐′ are less than 0.6 % (see Table I and Table II)." (Sec. IV, p. 6)

**Internal evidence.** c′ = 2d(110). Table II gives 6.5100 Å for 20 nm; Table I gives 2 x 3.230 = 6.460 Å: difference 0.77%. The strain column of the same row (1.591%) corresponds to about 6.457 Å, and the 3 nm row (2.418%) to about 6.510 Å, while its listed c′ is 6.4590 Å. The c′ entries of the 3 and 20 nm rows therefore appear swapped. The Fig. 2 caption (b′ < c′ for 3 nm, b′ > c′ for 20 nm) agrees with the swapped-back values. After the swap the differences are 0.02% (20 nm) and 0.59% (3 nm).

**Literature.** No outside source needed.

**Alternatives.** A real calculated value of 6.51 Å for 20 nm would be non-monotonic in strain and contradict the strain column; whether the 20 nm calculation used it cannot be told from the paper.

**Standard practice.** Tables checked against each other (P-6).

**Strongest reading.** With the two c′ entries exchanged the statement holds; as printed it does not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Table II; Fig. 2 caption
- **Would settle it:** The input structures used for the 3 and 20 nm phonon calculations.
- **Summary:** Table II gives 0.77% for 20 nm; the 3 and 20 nm c′ values appear swapped.

### B-03: Flat-band shift with strain

**Claim (verbatim).** "the [001] compressive strain 𝜖[001] pushes the flat Ru 𝑑𝑧 2 -dominant bands towards the Fermi level (EF)" (Abstract; Sec. V.A; VII)

**Internal evidence.** Fig. 3 shows the flat bands moving from about -0.65 eV (bulk) to -0.31 eV (20 nm (110)) and -0.44 eV (28 nm (100)); Fig. 6 shows the shift growing steadily with strain for both orientations.

**Literature.** Ruf et al. (DFT+U, spin-orbit) and Uchida et al. find the Ru d states shifting toward EF under [001] compression [C-001; C-002].

**Alternatives.** Without U and spin-orbit coupling the absolute band positions may differ; the direction of the shift agrees with calculations that include them.

**Standard practice.** ARPES comparison would be optional; Ruf provides one for (110).

**Strongest reading.** Within the calculation, flat bands rise monotonically with [001] compression in both orientations.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 6; C-001
- **Summary:** Shown in the band structures and consistent with independent calculations.

### B-04: Distance of the flat bands from EF

**Claim (verbatim).** "Nevertheless, they remain about 0.5 eV below EF (see Fig. 3, Fig. S1 and Fig. S2), and thus the shift hardly modifies the DOS at EF" (Sec. V.A, p. 9)

**Internal evidence.** Fig. 3 puts the flat bands at about -0.31 eV for 20 nm (110) and -0.44 eV for 28 nm (100); with the Fig. 6 shift of 0.46 eV the 3 nm film is near -0.2 eV. "About 0.5 eV" matches only bulk (-0.65 eV) roughly and the (100) film. N(EF) changes by at most 5% (Table V).

**Literature.** No outside source needed.

**Alternatives.** Reading error is ± 0.05 eV, too small to reconcile -0.2 to -0.3 eV with 0.5 eV.

**Standard practice.** Quote the positions per film (P-6).

**Strongest reading.** The bands stay 0.2-0.45 eV below EF and N(EF) rises by only 2-5%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3, 6; Table V
- **Would settle it:** A table of flat-band energies per film.
- **Summary:** The bands reach about 0.2-0.3 eV below EF in (110) films, not 0.5 eV; the small N(EF) change holds.

### B-05: Raman frequencies

**Claim (verbatim).** "Table IV indicates that the calculated and measured frequencies of Raman active modes agree quite well with each other, with the differences being within 8 %." (Sec. V.B, pp. 9-10)

**Internal evidence.** Relative to the measured values: B1g 8.3%, Eg 6.9%, A1g 5.8%, B2g 5.1%. The B1g measured value (20.5 meV) is attributed to [41].

**Literature.** Chen et al. measured 400-800 cm-1 and report only three modes, Eg, A1g and B2g (526, 644, 714 cm-1 for the single crystal) [C-005]; a mode near 165 cm-1 (20.5 meV) is not in that source.

**Alternatives.** The B1g value may come from another Raman study that is not cited.

**Standard practice.** Cite the source of each value.

**Strongest reading.** Three Raman modes agree with [41] to within 7%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table IV; C-005
- **Would settle it:** The source of the 20.5 meV B1g value.
- **Summary:** Three modes are supported; the fourth value is not in the cited source.

### B-06: Validation against neutron data

**Claim (verbatim).** "we conclude that our ab initio calculations using the GGA [24] with the PBEsol parameterization [25] can describe well the ground state structural properties and lattice vibrations in the RuO2 system." (Sec. V.B, p. 10)

**Internal evidence.** In Fig. 4(b) calculated and neutron densities of states agree below about 37 meV. Between 38 and 50 meV the measured weight is higher, and above 60 meV measured peaks sit several meV above calculated ones (about 67 and 81 meV against about 62-65 and 75 meV). The text limits "quite well" mainly to below 50 meV.

**Literature.** Bohnen et al., the source of the neutron data, report that LDA describes the RuO2 phonons much better than a gradient-corrected functional [C-006] (abstract only; they did not test PBEsol as far as the abstract states).

**Alternatives.** Neutron weighting of O and Ru modes can change peak heights; it does not move peak positions.

**Standard practice.** A neutron-weighted calculated spectrum on the same energy axis.

**Strongest reading.** Low-energy lattice vibrations and lattice constants of bulk RuO2 are reproduced; high-energy oxygen modes are underestimated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); C-006
- **Would settle it:** Neutron-weighted comparison, and the same with a different functional.
- **Summary:** Good below about 40 meV; oxygen-mode peaks are several meV low.

### B-07: N(EF) in strained films

**Check.** Table V: 1.00 (bulk) to 1.05 states/eV/f.u., at most 5%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table values change by 5% or less.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-07
- Registry changes made in this phase: none
