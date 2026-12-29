# Group E: Pressure refinements and methods

### E-01: Refinements in the SC dome

**Claim (verbatim).** "Within the superconducting dome, the quality of the X-ray diffraction data enables structural refinements" (Abstract)

**Internal evidence.** Two single-crystal refinements are tabulated: 3.5 GPa (below the dome) and 18.5 GPa (inside). The 18.5 GPa one (I4/mmm, 14 parameters, 94 observed of 124 unique reflections, Robs 5.69% in Table S4, GoF 4.4) gives sensible Ni-O distances (about 1.85 in plane, 1.90 and 2.10 Å apical, recomputed). Points at 15.5-17.5 GPa appear only in Fig. S7, with no tables. Nothing above 18.5 GPa, where Tc peaks. The paper states completeness below 75% and damage above 20 GPa.

**Literature.** Xu et al. report single-crystal structures of La3Ni2O7 to 15.4 GPa [C-007].

**Alternatives.** A tetragonal model refined at 18.5 GPa, where the paper says the transition is complete only at 21 GPa and half-integer reflections are still present (Fig. 5), averages over any remaining distortion.

**Standard practice.** P-13.

**Strongest reading.** One average tetragonal refinement at 18.5 GPa, 10 K, is usable with these caveats.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables S4, S5; Fig. S7
- **Would settle it:** Deposited CIFs for every dome pressure.
- **Summary:** Usable inside the dome only as one average model at one tabulated pressure.

### E-02: Doubling under pressure

**Check.** No reconstruction, reflection list or refinement under pressure in the doubled cell is shown; the text itself says superstructure reflections were too weak to refine.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** A reconstruction at low pressure showing the odd reflections.
- **Summary:** Asserted without data.

### E-03: Pressure tracking of bonds

**Claim (verbatim).** "From these refinements, we were able to track the pressure evolution of the apical Ni–Ni distances as well as the Ni-O-Ni angles along the c direction (see Fig. S7 of SI)." (p. 4)

**Internal evidence.** Table S3 (3.5 GPa, P21/m), recomputed with its cell and symmetry: Ni1 has planar Ni-O 1.73-1.74 Å, Ni2 2.02-2.08 Å; Ni2-O3 apical is 1.63 Å and Ni1-O3 2.28 Å. Displacement parameters at 10 K reach U11 = 0.119(9) Å² (La3) and U33 = 0.12(2) Å² (La2), far above the 0.001-0.008 Å² of the ambient tables. (Sm on La2 is 0.19(5) against 0.11(3) at ambient, a difference within about 1.4 combined standard uncertainties, so not itself evidence.)

**Literature.** A Ni-O bond of 1.63 Å is far from the roughly 1.9 Å or longer expected for these octahedra, as the paper's own ambient refinement (1.97-2.01 Å, recomputed) shows.

**Alternatives.** Absorption, DAC background, unmodelled twinning or a wrong origin or setting can give such a solution.

**Standard practice.** P-13: physical reasonableness is a basic test.

**Strongest reading.** Cell parameters at pressure are usable; the 3.5 GPa atomic coordinates are not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S3
- **Would settle it:** Restrained refinements or re-collection, with CIFs and checkCIF output.
- **Summary:** The tabulated low-pressure structure is physically implausible, so the points derived from such refinements cannot be relied on.

### E-04: Ni-Ni constant

**Check.** Fig. S7: 3.83-3.92 Å with about ±0.06 Å bars over 3.5-18.5 GPa, so constant to about 1.5%; changes expected from 2-3% axial compression are of that size. The refinements behind it are weak (E-03).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. S7; Table S3
- **Would settle it:** Distances with uncertainties several times smaller.
- **Summary:** No trend is resolved, which is not the same as independence.

### E-05: Ni-O-Ni angle to 180

**Claim (verbatim).** "it increases monotonously from 162◦ at ambient pressure to 180◦ at 21 GP a in the tetragonal phase." (p. 4)

**Internal evidence.** Fig. S7 (read ±0.5°): 167, 168, 168, 172, 172, 174.8, 174.5, 180° at 3.5 to 18.5 GPa. No point at 21 GPa. The 180° point is the I4/mmm refinement, where the angle is fixed by symmetry. 162° is the 15 K ambient structure (162.6° recomputed; 163.5° at 300 K), from a different dataset and model. The 3.5 GPa coordinates give 170°, and come from an implausible refinement (E-03).

**Literature.** Zhao and Botana compute 163.2° at ambient [C-010].

**Alternatives.** A step at the space-group change, set by the model rather than the data.

**Standard practice.** P-9, P-13.

**Strongest reading.** The angle tends to increase with pressure from about 163° at ambient to about 175° near 17.5 GPa, and is 180° by symmetry wherever the phase is tetragonal. The sentence stands with that caveat: the ambient value recomputes from Table S1 and the end value follows from I4/mmm (p. 4).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: Fig. S7, Table S3
- **Would settle it:** Angles refined in the lower-symmetry model across 15-21 GPa.
- **Summary:** The end value is imposed by symmetry at 18.5 GPa, not measured at 21 GPa.

### E-06: Reflections per point

**Check.** Table S5 gives 784 reflections measured (124 unique) at 18.5 GPa and 1902 at 3.5 GPa.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S5
- **Summary:** The table gives about half the stated number at 18.5 GPa.

### E-07: Pressure wavelength

**Check.** Table S5 gives 0.40255 Å. With the Fig. 4a cell, (135) falls at 15.07° for 0.40255 Å (observed 15.01°) and at 15.6° for 0.4165 Å, so the powder data also match 0.40255 Å.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S5; Fig. 4b
- **Summary:** The tables and peak positions indicate a different wavelength.

### E-08: Fig. 4 settings

**Claim (verbatim).** "for a sake of simplicity we kept the P 21 /c setting for this curve until 18 GP a." (Fig. 4 caption)

**Internal evidence.** Fig. 4a plots c_tet ≈ 20.24 Å at 18.9 GPa (20.03 at 26.5), continuous with the monoclinic c. Table S4 gives I4/mmm c = 19.537 Å at 18.5 GPa. The ratio 0.965 equals sin β. So the points labelled c_orth and c_tet are the monoclinic-setting c, not the interlayer period c sin β; V = a² c_tet would be 553 Å³ against about 535 Å³ in Fig. S6. The caption says the P21/c setting was kept only until 18 GPa.

**Literature.** Zhao and Botana compute tetragonal c ≈ 19.5 Å at 21 GPa [C-010].

**Alternatives.** Temperature (300 K vs 10 K) cannot produce a 3.5% difference.

**Standard practice.** P-8, P-9.

**Strongest reading.** a and b are usable; c above 15 GPa must be multiplied by sin β. The correct tetragonal c is in Tables S4 and S5 and the volumes of Fig. S6 are consistent with it, so this is a mislabelled curve that changes no conclusion.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Table S4
- **Would settle it:** A table of powder cell parameters in the stated setting.
- **Summary:** The plotted tetragonal c axis is about 3.5% too long for the cell it is labelled with, in parameters offered for modelling.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
