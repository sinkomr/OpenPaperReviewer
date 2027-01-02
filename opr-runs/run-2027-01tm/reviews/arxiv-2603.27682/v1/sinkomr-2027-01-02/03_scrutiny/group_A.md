# Phase 3: Group A, Composition and structure

### A-01: New compound, magnetic

**Claim (verbatim).** "Here we report the discovery of a novel material, Cs3V9Te13, which unexpectedly exhibits magnetism" (Abstract, p. 1)

**Internal evidence.** Single-crystal refinement (R = 0.0234, Table S1), EDS and (00l) XRD establish the phase; magnetisation and heat capacity show a magnetic-type response and a 47 K anomaly.

**Literature.** Two other preprints report the same compound with compatible lattice constants: Xiao et al., posted 9 Mar 2026, before this preprint [C-001], and Zhao et al., journal version Chin. Phys. Lett. 43, 060703 [C-002]. Neither is cited. The compound and its 47-48 K anomaly are therefore independently reproduced.

**Alternatives.** An impurity-dominated response is unlikely: the anomaly appears in transport, heat capacity and susceptibility, and in three groups' crystals.

**Standard practice.** Concurrent reports should be cited. Priority is not something this review judges.

**Strongest reading.** A new compound with a 47 K anomaly and Curie-Weiss-like susceptibility.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1, Figs. 2a, 3a; C-001; C-002
- **Summary:** Compound and its magnetic-type response are established; two uncited reports of the same compound exist.

### A-02: Space group P-62m

**Claim (verbatim).** "Cs3V9Te13 crystallizes in a hexagonal structure with the space group of P 6̄ 2 m (No. 189)." (Crystal Structure, p. 3)

**Internal evidence.** Table S1: a = 10.152(1), c = 8.204(3) A, Z = 1; the density recomputes to 5.706 g/cm3. One feature goes unmentioned: the in-plane Te (Te1) has U33 = 108(2) against U11 = 8(1) (x1e-3 A^2), a ratio of about 13.

**Literature.** P-62m is also found by Xiao et al. from 30 to 300 K [C-001] and by Zhao et al., whose corresponding Te site has U33/U11 of about 16 [C-002].

**Alternatives.** The elongated ellipsoid may reflect static disorder (a split site), a soft out-of-plane mode or a missed modulation along c. The paper tests none of these. The refinement residuals are small.

**Standard practice.** P-9 applies. A careful report would comment on the ellipsoid and say whether a split-site or lower-symmetry model was tried.

**Strongest reading.** P-62m average structure, with large out-of-plane displacement of one Te site.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1; C-001; C-002
- **Summary:** Refinement is sound and reproduced; the large Te1 U33 deserves comment.

### A-03: EDS composition

**Check.** Fig. S1a gives Cs:V:Te = 3.2(2):9.0(4):12.4(3). Te is about two standard deviations below 13, within what semi-quantitative EDS usually allows; the refinement supports 13.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1a
- **Summary:** EDS is compatible with 3:9:13.

### A-04: Two sets of V triangles

**Claim (verbatim).** "The crystal structure features two interpenetrating sets of vanadium triangles that can be linked with an ideal kagome lattice." (Abstract; Fig. 1d)

**Internal evidence.** Fig. 1c,d and the coordinates show V1 triangles (2.708 A) and V2 triangles (3.206 A); Fig. 1d relates them to the CsV3Sb5 kagome net by rotation.

**Literature.** Zhao et al. and Xiao et al. describe the same V net as a triangle-square-pentagon tiling [C-002, C-001].

**Alternatives.** Other descriptions of the net are possible; the shortest V2-V2 contact (3.126 A) is between triangles (see A-05).

**Standard practice.** Geometry only; no further test needed.

**Strongest reading.** A valid geometric description.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1, Table S1
- **Summary:** The geometric description follows from the refined coordinates.

### A-05: Wide V2-V2 spacing and narrow bands

**Claim (verbatim).** "the V2-V2 distance is remarkably large, implying narrow 3d electronic bands (Figure S4) that could give magnetism and electron correlations." (p. 3)

**Internal evidence.** Recomputing from Table S1 coordinates: V2 has two neighbours at 3.206 A (its own triangle), one V2 at 3.126 A (another triangle) and one V1 at 3.054 A. The intra-triangle distance is thus not V2's shortest V-V contact. Fig. S4 shows V2 bands, with no bandwidth compared against V1.

**Literature.** Xiao et al. make a similar distance argument [C-001]; it is not a calculation.

**Alternatives.** Bandwidth in a telluride depends also on V-Te-V paths, which the distance argument ignores. Fig. 5a,b shows V2 weight concentrated in low-dispersion bands near E_F.

**Standard practice.** A tight-binding or Wannier hopping analysis would show which hoppings set the width.

**Strongest reading.** V2-derived states near E_F are weakly dispersive in DFT; the distance alone does not show why.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1, Fig. 1d, Fig. 5b
- **Would settle it:** Wannier hopping amplitudes for V2-V2 (both distances) and V2-V1.
- **Summary:** V2 has closer V neighbours than its intra-triangle partners, so the distance argument is incomplete.

### A-06: V coordination

**Check.** Recomputed neighbours: V1 has one Te1 at 2.601 A and four Te2 at 2.732 A, as the text says; V2 has two each of Te1, Te2 and Te3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1
- **Summary:** Coordination follows from the coordinates.

### A-07: Bond-list multiplicities

**Check.** From the tabulated coordinates: V1-Te2 has multiplicity 4 (table: 2); V2-Te3 2 (table: 3); V2-Te1 one each at 2.666 and 2.688 A (table: 2 each); V2 has two neighbours at 3.206 A (table: 6). Distances themselves recompute correctly.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table S1 coordinates and bond list
- **Would settle it:** Regenerate the bond table from the CIF.
- **Summary:** Several multiplicities in the bond list do not follow from the coordinates.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
