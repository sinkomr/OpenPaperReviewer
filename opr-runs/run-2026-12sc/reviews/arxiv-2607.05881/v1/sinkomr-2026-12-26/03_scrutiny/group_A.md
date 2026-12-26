# Group A: Samples and structure

### A-01: Three superconductors and their Tc

**Claim (verbatim).** "Here we report three chiral-structured superconductors, RhGe4, IrGe4, and IrSi4, synthesized under high pressure, with Tc values of ~ 2.6 K, 1.1 K, and 2.5 K, respectively." (Abstract)

**Internal evidence.** Resistive transitions in Fig. 3a, diamagnetic onsets in Fig. 3b and the TDO steps in Fig. 5 give the same values within ±0.1 K (read at 300 dpi). The heat-capacity jumps sit slightly lower (about 2.4 K for RhGe4 and IrSi4, Fig. 4). The arXiv listing abstract says 1.6 K for RhGe4; the PDF and every figure say 2.6 K, so the listing is in error.

**Literature.** RhGe4 and IrGe4 superconductivity was reported earlier [C-001]; that bears on novelty (D-05), not on these values.

**Alternatives.** An impurity phase as the source is excluded by heat-capacity jumps of bulk size (B-01).

**Standard practice.** Agreement of four probes is good practice (P-7).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3b; Fig. 5
- **Summary:** Tc values agree across resistivity, magnetization and TDO.

### A-02: EDX stoichiometry

**Check.** Fig. S1 prints Ge 76.63 %, Rh 23.37 % (Ge/Rh = 76.63/23.37 = 3.28) and Ge 83.31 %, Ir 16.69 % (Ge/Ir = 4.99). Neither is 1:4; they miss it in opposite directions. Single-crystal refinements (Tables S1, S2; R1 = 0.034, 0.040) support the XGe4 structure of the crystals measured, so the phase identification does not hang on EDX. Possible ordinary causes (surface Ge, Ge inclusions, semi-quantitative standardless analysis) are not discussed (P-7).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1a, S1b
- **Would settle it:** Standards-based WDS or EDX on polished surfaces, with the number of points and scatter.
- **Summary:** The EDX numbers shown give about 1:3.3 and 1:5, not 1:4.

### A-03: All three in P3121

**Claim (verbatim).** "All three compounds crystallize in an IrGe4-type chiral structure with a space group P3121 (No. 152)." (p. 7)

**Internal evidence.** Powder refinements (Fig. 1g–i) fit the structure type. Single-crystal refinements for RhGe4 and IrGe4 give Flack parameters 0.044(16) and 0.06(5) (Tables S1, S2), which favour P3121 for those two crystals. For polycrystalline IrSi4 only powder data exist (Table S3).

**Literature.** Earlier single crystals of this family were enantiopure but of either hand depending on the ingot [C-001]. An independent study of polycrystalline IrGe4 assigned P3121 [C-002]. Powder diffraction cannot separate an enantiomorphic pair; single-crystal resonant scattering can [C-005].

**Alternatives.** IrSi4 could be P3221, or a mixture of both hands; nothing shown excludes this. Other RhGe4 and IrGe4 grains in the same batch could have the other hand.

**Standard practice.** Absolute structure needs a handedness-sensitive measurement on the material in question (P-9).

**Strongest reading.** All three have the IrGe4-type structure in the chiral pair P3121/P3221; the measured RhGe4 and IrGe4 crystals are P3121.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables S1–S3, p. 10; C-001; C-005
- **Would settle it:** Handedness-sensitive data on IrSi4 grains, and on several grains of each batch.
- **Summary:** Handedness is not established for IrSi4 and only per crystal for the others.

### A-04: Table I coordinates

**Check.** Applying the P3121 operations to the Table I IrGe4 Ge(3) position (0.2119, 0.7339, 0.3855) gives an Ir–Ge distance of 1.49 Å and a Ge–Ge distance of 2.05 Å, which are unphysical and do not match Table S4 (Ir–Ge3 2.506–2.595 Å). With the RhGe4-like position (0.5116, −0.2655, 0.2785) the distances come out as 2.50–2.51 Å. So the IrGe4 row is wrong. Table S4 also numbers Ge1 and Ge2 the other way round from Table I in the Ge–Ge entries (P-7).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Table S4
- **Would settle it:** Deposited CIF files.
- **Summary:** The listed IrGe4 Ge(3) position implies impossible bond lengths.

### A-05: Shortest Ge–Ge contact

**Check.** From the Table I RhGe4 coordinates the shortest Ge–Ge distance is 2.57 Å, as stated; the two Ge site labels are exchanged relative to Table I. The IrGe4 value in Table S4 (2.555 Å) is consistent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from the coordinates.

### A-12: Shortest Si–Si contact

**Check.** From the Table I IrSi4 coordinates and lattice constants the shortest Si–Si distance is 2.557 Å (computed with all six general positions of P3121 and neighbouring cells); no Si–Si pair lies near 2.43 Å, and Si(1)–Si(3) is at 2.78 Å. Ir–Si distances (2.34–2.48 Å) roughly agree with Table S4. Either the coordinates or the distance table is wrong. At 2.56 Å the contact would exceed the 2.36 Å Si bond by 8 %, weakening the covalent-dumbbell reading.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Table S4
- **Would settle it:** Deposited CIF for IrSi4.
- **Summary:** Coordinates in Table I do not give the 2.43 Å distance.

### A-06: IrSi3 impurity

**Check.** Table S3 and Fig. 1i show about 10 % IrSi3. The cited source reports no superconductivity in IrSi3 down to 2 K [C-003]; the paper says 1.8 K (p. 11). IrSi4 has Tc = 2.5 K, above that limit, and a heat-capacity jump of bulk size, so the impurity is not the source of the transition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S3; C-003
- **Summary:** The impurity is identified and cannot explain the transition.

### A-07: Diffraction said unable to assign handedness

**Claim (verbatim).** "conventional SXRD and PXRD alone cannot unambiguously assign the chiral space groups of RhGe4, IrGe4, and IrSi4 nanocrystals, because space groups P3121 and P3221 (No. 154) share identical Wyckoff position configurations" (p. 10)

**Internal evidence.** Tables S1 and S2 report single-crystal Flack parameters of 0.044(16) and 0.06(5), which is a diffraction determination of absolute structure that the text does not use.

**Literature.** Resonant (anomalous) scattering lets single-crystal X-ray diffraction determine absolute structure, quantified by the Flack parameter [C-005]; Rh, Ir and Ge scatter resonantly far more than the light atoms of that study. Identical Wyckoff letters do not make the two hands indistinguishable. The earlier crystal work assigned the hand of individual ingots [C-001].

**Alternatives.** For powder data the statement is correct: an enantiomorphic pair gives the same powder pattern.

**Standard practice.** P-9.

**Authors' reply considered.** The sentence says "nanocrystals", for which single-crystal work may be impractical. The reason it gives (shared Wyckoff positions) does not depend on size, and Tables S1, S2 give Flack values for RhGe4 and IrGe4 crystals.

**Strongest reading.** Powder diffraction, and diffraction analysed without resonant scattering, cannot assign the hand.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-005; paper: Tables S1, S2
- **Summary:** Single-crystal XRD can assign handedness, and the paper reports such values.

### A-08: STEM assigns RhGe4

**Claim (verbatim).** "This real-space imaging definitively assigns the chiral space group of RhGe4 as P3121" (p. 10, Fig. 2)

**Internal evidence.** Fig. 2 shows two tilt pairs (30° about c) with simulated insets for P3121. The text says both candidate groups were compared, but no P3221 simulation or mismatch is shown. The methods describe crushed flakes; the results say lamellae.

**Literature.** A tilt series with two images along suitable zone axes is sufficient to fix handedness [C-004]. In this family different ingots can have opposite hands [C-001].

**Alternatives.** Other grains or twin domains could be P3221; the number of flakes examined is not stated.

**Standard practice.** Report the number of particles imaged and show the rejected model (P-8, P-9).

**Authors' reply considered.** STEM (Fig. 2, p. 10) and the Flack parameter of an RhGe4 crystal (0.044(16), Table S1) agree on P3121 for what was examined, and no conclusion depends on the hand of other grains. A caveat suffices.

**Strongest reading.** The imaged RhGe4 flakes are consistent with P3121, in agreement with the Flack parameter of one crystal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-001; C-004
- **Would settle it:** Handedness statistics over many grains, or Flack values from several crystals.
- **Summary:** Establishes the hand of the examined pieces, not of RhGe4 as a compound.

### A-09: STEM of IrGe4

**Check.** Fig. S2 shows two HAADF images 30° apart with small simulated insets; this is the minimum pair of the method [C-004]. No diffraction pattern to fix the tilt sense, rejected P3221 model or flake count is given. The text points to "Figs. S2a and 2b".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2; C-004
- **Would settle it:** Show the tilt geometry and the P3221 comparison.
- **Summary:** Consistent with P3121 for one imaged piece.

### A-10: Direct confirmation of chirality

**Claim (verbatim).** "we directly confirm their chiral structure (space group P3121)." (Abstract)

**Internal evidence.** "Their" refers to three compounds. STEM images are shown for RhGe4 (Fig. 2) and IrGe4 (Fig. S2) only. IrSi4 is polycrystalline and has powder XRD only (Table S3), which by the paper's own argument (p. 10) cannot separate P3121 from P3221.

**Literature.** Single-crystal results elsewhere show either hand can grow [C-001].

**Alternatives.** IrSi4 may be P3221 or mixed; unexamined.

**Standard practice.** P-9.

**Strongest reading.** The imaged RhGe4 and IrGe4 pieces are P3121; all three compounds have a chiral IrGe4-type structure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10, Figs. 2, S2, Table S3; C-001
- **Would settle it:** STEM tilt series or resonant diffraction on IrSi4 grains.
- **Summary:** No handedness-sensitive measurement is shown for IrSi4.

### A-11: STEM overcomes diffraction ambiguity

**Claim (verbatim).** "This real-space imaging approach overcomes ambiguities in traditional diffraction-based methods." (Abstract)

**Internal evidence.** The argument rests on A-07.

**Literature.** STEM tilt series can give handedness locally [C-004]; single-crystal diffraction with resonant scattering can also [C-005].

**Alternatives.** Not applicable.

**Standard practice.** P-9.

**Authors' reply considered.** STEM does avoid the powder ambiguity, but it was not applied to IrSi4, the one compound with powder data only.

**Strongest reading.** STEM determines handedness locally, which helps where powder diffraction cannot, for example in small grains or polycrystals.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10, Tables S1, S2; C-004; C-005
- **Would settle it:** Apply STEM to IrSi4, where diffraction is in fact insufficient.
- **Summary:** The ambiguity is real for powder data, not for the single crystals used here.

## Group A summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-07
- Registry changes made in this phase: A-05 split into A-05 and A-12
