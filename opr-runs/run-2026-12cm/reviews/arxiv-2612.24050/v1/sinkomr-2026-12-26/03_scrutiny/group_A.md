# Group A

### A-01: Structural transition

**Check.** (202)/(206) peaks split below 140 K (Fig. 2a), a and b separate (Fig. 2b), Cp has an anomaly near 145 K (Fig. 4a inset) and two THz modes appear. The 140/146 K wording difference is taken up in A-07. The space group P212121 rests on refinement, not tested against other subgroups.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2b, 4a
- **Summary:** Splitting, lattice parameters and a heat-capacity anomaly agree on a transition near 146 K.

### A-02: Two inequivalent Cu layers

**Check.** Loss of the 41 axis splits the Cu 8b site into two 4a sites (Table II), and each layer then contains one of them (layers at z = 0.25/0.75 and 0/0.5). Recomputed Cu-Cu distances from Table II: Cu1 5.435/5.711 Å, Cu2 5.371/5.781 Å, as in Fig. S3.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II, Fig. S3
- **Summary:** Follows from the orthorhombic site splitting; the listed coordinates reproduce two distinct nets.

### A-03: Size of the Cu-net distortion

**Claim (verbatim).** "distorted by ≈ 6 %" (Abstract; Fig. 2c)

**Internal evidence.** From the distances of Figs. S2-S3 the measure 2(l−s)/(l+s) gives 5.8 % at 300 K, 5.0 % (Cu1) and 7.3 % (Cu2) at 100 K; (l−s)/s gives 5.9, 5.1 and 7.6 %. Fig. 2c plots 6.4, 5.7 and 7.8 %. The definition of the plotted quantity is only "in analogy to δ".

**Literature.** No outside source needed.

**Alternatives.** A different definition could explain the offset; none is given.

**Standard practice.** Define the distortion and give its uncertainty (P-8).

**Strongest reading.** The two nets deviate from square by 5-8 %, and the deviation already exists in the tetragonal phase, so "≈ 6 %" holds only as a rough average that the transition does not create.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Figs. S2-S3
- **Would settle it:** State the formula used for Fig. 2c.
- **Summary:** Plotted values are not reproduced from the quoted distances, and the ≈6 % distortion predates the transition.

### A-04: CuCl4 square-planar description

**Claim (verbatim).** "Within the ab plane, these octahedra form a network of corner-sharing CuCl4 plaquettes that defines a quasi-square network of Cu ions" (Sec. III A)

**Internal evidence.** Recomputed from Table I: the Cu ligands are O at 1.92 Å (two, within 11° of ±c), Cl at 2.26 and 2.31 Å (two, in the ab plane, roughly opposite) and Cl at 3.19 and 3.52 Å (two, in the ab plane). Fig. S2d gives 2.268, 2.298, 3.315, 3.554 Å. The short, strongly bonded square is therefore CuO2Cl2 standing perpendicular to the layer, not a CuCl4 square in the layer. The same holds for Cu1 and Cu2 at 100 K (Table II). Each Cu-Cl-Cu bridge has one short and one long bond.

**Literature.** The square-lattice ferromagnet K2CuF4 has the analogous alternating arrangement of long bonds in the plane [C-004], and the paper's own Ref. [11] describes the same motif in its CuCl4 layers [C-002].

**Alternatives.** A dynamic or disordered Jahn-Teller average would give four equal in-plane bonds; the refined bonds are not equal.

**Standard practice.** The local axes and hole orbital should be read from the bond lengths (P-12).

**Strongest reading.** Cu forms a quasi-square net bridged by Cl, with two short and two long Cu-Cl bonds; the CuCl4 unit is not a nearly planar, strongly bonded plaquette.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Fig. S2d; C-002; C-004
- **Would settle it:** Show the bond lengths against the orbital assignment, ideally with a DFT orbital analysis.
- **Summary:** The net of corner-sharing Cl exists, and survives; the short-bond plane is CuO2Cl2 perpendicular to the layer (the orbital consequence is rated under D-07).

### A-05: Bridge angles and distances

**Claim (verbatim).** "exhibit bridging angles of 163.69(3)◦ and 172.94(8)◦ , respectively, resulting in a slight anisotropy of in-plane Cu–Cu separations of 5.444(5) and 5.767(4) Å" (Sec. III A, Fig. 1b)

**Internal evidence.** The two distances and two angles occur in Fig. 1b, but from Table I the 5.44 Å path (short label Cl1) has angle ≈172° and the 5.77 Å path (Cl2) ≈165°. The text assigns 163.69° to Cl1 and 172.94° to Cl2 while listing 5.444 before 5.767 Å, which is inverted with respect to "respectively" if read with Cl1, Cl2. Also, Cu-Cl lengths of Fig. S2d with 172.94° give Cu-Cu = 5.60 Å for the pair (2.298, 3.315), not 5.444 Å; my coordinates give 3.19 Å for that bond.

**Literature.** No outside source needed.

**Alternatives.** Rounding of coordinates changes distances by ≈0.01 Å, not 0.13 Å.

**Standard practice.** Bond lengths, angles and distances must close geometrically (P-8).

**Strongest reading.** Angles of about 163-173° and Cu-Cu of 5.44 and 5.77 Å are as stated; the pairing in the sentence and one bond length (3.315 Å) are wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 1b, Fig. S2d
- **Would settle it:** Re-export the bond table from the final refinement.
- **Summary:** Values exist but the angle-distance pairing is inverted and one Cu-Cl length does not close the triangle.

### A-06: Orthorhombicity

**Check.** 2(7.899−7.853)/(7.899+7.853) = 0.0058, i.e. 0.6 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1, Table II
- **Summary:** Recomputed value agrees.

### A-07: Transition temperature in the body text

**Claim (verbatim).** "the onset of an orthorhombic distortion, with the orthorhombic a and b axes aligned along the parent tetragonal axes" (Sec. III A (with Ts ≈ 140 K))

**Internal evidence.** Abstract, Fig. 2 caption, Sec. III C and conclusion give 146 K; Sec. I, Sec. III A, the THz discussion and supp. I give ≈140 K. Fig. 2b shows a ≠ b already at 140 K (7.881 vs 7.895 Å).

**Literature.** Not applicable.

**Alternatives.** Different criteria (heat-capacity peak vs first resolved splitting) would explain it; the paper does not say so.

**Standard practice.** One value with its criterion (P-8).

**Strongest reading.** An orthorhombic distortion sets in between 140 and 150 K with a and b along the tetragonal axes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. I, III A, III C, Fig. 2b
- **Would settle it:** State how Ts is defined and use one value.
- **Summary:** The onset is shown, but the temperature quoted beside it (140 K) disagrees with the 146 K used elsewhere.

### A-08: Cu1 net distortion released

**Claim (verbatim).** "the orthorhombic distortion in fact somewhat releases the distortion of the Cu1 square networks" (Sec. III A, Fig. 2c)

**Internal evidence.** In Fig. 2c the Cu1 values are 5.9 (140 K), 7.0 (130 K), 6.4, 5.6, 5.7 % against tetragonal values of 5.7-7.1 % with similar point-to-point jumps; plotted error bars are far smaller than this scatter. Oxygen positions were not refined below Ts (Table II) and the paper states the two layers are correlated with other positions.

**Literature.** No outside source needed.

**Alternatives.** Refinement correlation or a fixed oxygen framework could move both nets.

**Standard practice.** Uncertainties that include model correlations (P-3, P-9).

**Strongest reading.** At 100-110 K the refined Cu1 net is less distorted than Cu2 and than most tetragonal points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Table II
- **Would settle it:** Single-crystal diffraction below Ts.
- **Summary:** The trend rests on a few points whose scatter exceeds the plotted bars.

### A-09: THz modes

**Check.** Two lines marked in Fig. S4 are visible at 110 and 90 K and absent above; consistent with symmetry lowering. Regions near 2 and 3 THz are saturated, which the caption states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Summary:** New modes appear below the transition as described.

### A-10: EDS stoichiometry

**Claim (verbatim).** "Within the experimental uncertainty of the technique, the measured composition supports the expected stoichiometry of CCCVO." (Supp. III, Table III)

**Internal evidence.** Table III: Cu 15.82 at.% against nominal 7.69 (ratio 2.06), Cl 20.74 against 15.38 (1.35), O 35.53 against 46.15 (0.77), V 12.31 against 15.38 (0.80). Ratios independent of oxygen: Cu/Cs = 1.01 (nominal 0.50), Cu/V = 1.29 (0.50), Cl/Cs = 1.33 (1.00). Excess Cu is not a light-element effect.

**Literature.** No outside source needed.

**Alternatives.** Possible causes: Cu signal from a holder or grid, a Cu-rich surface phase (Fig. S5a shows small particles inside the analysed area), or poor standardless quantification. The paper tests none.

**Standard practice.** Area or point spectra on a clean cleaved face with standards (P-8).

**Strongest reading.** EDS detects the five expected elements; its numbers do not confirm the composition. Diffraction, not EDS, supports the structure, so the error leaves the paper's other conclusions standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table III, Fig. S5
- **Would settle it:** WDS/EPMA with standards, or ICP analysis, on cleaved crystals.
- **Summary:** Measured Cu is twice nominal and Cu/V is 2.6 times nominal, so the table does not support the stoichiometry.

### A-11: Crystal faces

**Check.** Fig. 1c shows only (00l), l = 4n, peaks, as expected for the 41 screw axis and a (001) face.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** Direct diffraction evidence.

### A-12: Rietveld refinements

**Claim (verbatim).** "Rietveld refinements are well described by the tetragonal space group P 41 21 2 (No. 92) above the transition" (Sec. III A; Tables I, II)

**Internal evidence.** Tables I (300 K) and II (100 K) list identical χ² ≈ 10.81, Rp ≈ 15 %, Rwp ≈ 14.5 %, Rexp ≈ 4.42 %; two datasets and two space groups should not give the same four numbers. (14.5/4.42)² = 10.8, so the set is self-consistent for one refinement only.

**Literature.** No outside source needed.

**Alternatives.** Copy error is the simplest reading; which table it belongs to cannot be told.

**Standard practice.** Refinement statistics per dataset and e.s.d.s on coordinates (P-8).

**Strongest reading.** Fig. S1 shows that both models describe their patterns to visual accuracy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables I-II
- **Would settle it:** Give the statistics of each refinement and the CIF files.
- **Summary:** Identical agreement factors at two temperatures show one table is wrong.

### A-13: Interlayer spacing and 2D character

**Claim (verbatim).** "resulting in an interlayer spacing of approximately 9 Å and a pronounced quasi-two-dimensional magnetic character" (Sec. III A)

**Internal evidence.** Cu layers sit at z = 0.127 + n/4 (Table I), so the spacing is c/4 = 34.714/4 = 8.68 Å, while Fig. 1a labels 9.14(1) Å. Quasi-2D behaviour is inferred from geometry here; no exchange ratio is measured.

**Literature.** No outside source needed.

**Alternatives.** The 9.14 Å label may be a different atom pair; not stated.

**Standard practice.** Quantify J⊥/J (P-7).

**Strongest reading.** Layers are about 8.7 Å apart, which makes weak interlayer exchange plausible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 1a
- **Would settle it:** Correct the label; estimate J⊥ from saturation fields.
- **Summary:** Spacing is 8.68 Å, not 9.14 Å; the qualitative 2D argument stands.

## Group A summary

- Verdicts: 5 Supported, 7 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-04
- Registry changes made in this phase: none
