# Group D: Symmetry analysis and models

### D-01: Single-arm MSSG

**Check.** The group R3.1′(0,0,g)ts (No. 146.1.22.2.m11.2) is a tabulated type, with the hexagonal setting in Eq. 1 and S5. The paper tests the conversion numerically: matched R3 and constrained P1 (cubic axes) refinements of H2 agree to the printed precision of 0.01 counts, with χ² = 1.1693 and 1.1833 in the two settings (Table S7). I could not run ISODISTORT; I take the group label as given by the tool the paper names. The numerical equivalence shows that the two coordinate settings describe the same model, not that the group is right.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A tabulated group with a numerical check of the setting conversion.

### D-02: Orbit splitting and parameter count

**Check.** The orbit 4a of P2₁3 has four Mn per primitive cell and twelve per R-centred hexagonal cell (three primitive cells), which splits into 3a (3 atoms) and 9b (9 atoms). On the 3a site S7 gives Cz = Sz = 0 and Sx, Sy fixed by Cx, Cy: two free coefficients; the general 9b site has six; so eight, and seven after fixing the common phase. The counts follow from the stated constraints.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The counts (2 + 6 = 8, then 7) follow from Eq. S7.

### D-03: The cubic 3+4D operators close

**Claim (verbatim).** "The superspace operators were verified to close under composition modulo lattice translations." (Sec. IV B, p. 7)

**Internal evidence.** The twelve operators are listed in Table I. I transcribed the table (spatial part, permutation of the four internal coordinates, and their translations) and checked all 144 products numerically on generic points, requiring each product to equal one of the twelve operators modulo integer translations in all seven coordinates. All 144 products close. I also recomputed the sum of the internal translations of each operator: 0 for operators 1, 2, 11, 12; 2/3 for 3, 4, 5, 7; 1/3 for 6, 8, 9, 10. These agree with S9C (ΔΣ = 8/3 ≡ 2/3 and 4/3 ≡ 1/3). The claim that the operators are the correct ones for the irrep mLD2LE2 with the order parameter (a, b; a, b; a, b; a, b) rests on the construction described on pp. 7–8 and on the private communication [29] for the key observation. I could not check that with the representation matrices; the paper gives the operators and the reduction to the ISODISTORT group (D-06), which is an independent check of the fixed-Σ subgroup.

**Literature.** [29] (private communication) cannot be read. [18]–[21] were not opened.

**Alternatives.** An error in transcription of Table I would break closure; none was found.

**Standard practice.** P-32: the constraints that define the family are derived from symmetry. Table I is explicit, so the reader can verify them.

**Strongest reading.** The twelve operators of Table I form a group modulo lattice translations. That the group is the correct one for the stated order parameter is supported by its reduction to the tabulated orthorhombic group (D-06), and for the cubic extension is not checked independently of the authors.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I; S9C; Tables S10, S11
- **Summary:** I reproduced closure of all 144 products from Table I and the ΔΣ values of S9C.

### D-04: Eight against 24 parameters

**Claim (verbatim).** "Both descriptions have eight symmetry-allowed real magnetic parameters. The lower-symmetry 3 + 2D and 3 + 3D MSSGs considered here permit 24 coefficients." (Sec. VIII, p. 16)

**Internal evidence.** S9A derives 12 complex (24 real) coefficients for the lower-arm and fixed-section groups and 8 real for Eq. 3. The last paragraph of S9C states that the ISODISTORT exports for three and four arms list "eight real magnetic modes from each of mLD2LE2, mLD1LE1 and mLD3LE3", so the 24 includes the modes of the other two irreps, while the eight of Eq. 3 are those of the one selected irrep mLD2. The comparison 8 against 24 is therefore a comparison between one irrep and three, and does not show that the cubic construction has fewer free parameters than the 3+3D group restricted to the same irrep. The main text says the "inherited relations impose additional parameter constraints beyond those of the respective MSSG" (Sec. IV B), which is correct at the level of the MSSG, but it is the irrep choice that supplies them. The conclusion states the two numbers without that qualification.

**Literature.** None needed.

**Alternatives.** None for the counting; the statement is true of the groups as defined.

**Standard practice.** P-30: parameter counts should be compared within the same irrep.

**Strongest reading.** Within the selected irrep mLD2, the single-arm and four-arm descriptions each have eight real parameters; the MSSGs alone, without irrep selection, permit 24.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S9A; last paragraph of S9C; Sec. IV B
- **Would settle it:** the number of free parameters of the 3+3D orthorhombic group restricted to the mLD2LE2 irrep, stated next to the eight.
- **Summary:** The 24 counts modes of three irreps and the 8 one irrep; the contrast does not show a symmetry advantage.

### D-05: Cubic symmetry of the family of phase sections

**Check.** Verified in D-03: operators 3 to 10 change the phase sum by 2/3 or 1/3 modulo one and so map a section to a different section; operators 1, 2, 11, 12 and the time-reversal operator with a half shift (ΔΣ = 2 ≡ 0) preserve it. The statement is accurate and the paper states the consequence (the fixed-Σ symmetry is orthorhombic).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ΔΣ bookkeeping agrees with Table I and S9C.

### D-06: Reduction to the tabulated orthorhombic group

**Check.** Operators 1, 2, 11 and 12 with the time-reversal centring operation give eight magnetic operations modulo lattice translations (Table S11), the content of group 19.3.146.7.m26.2 with basic group P2₁2₁2₁. Table S11 lists the reduced operations (with x7 = −x4 − x5 − x6) next to the ISODISTORT export entries. I checked that the four reduced operations follow from Table I by substituting x7; I did not run ISODISTORT, and the group identifier is taken from the paper's FINDSSG output.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The reduction follows from Table I; the tabulated identifier is the paper's.

## Group D summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-05, D-06
- Registry changes made in this phase: none
