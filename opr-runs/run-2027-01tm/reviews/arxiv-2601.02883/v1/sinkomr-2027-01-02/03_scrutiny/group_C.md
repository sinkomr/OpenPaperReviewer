# Group C: Nodal lines

### C-01: Calculation matches dispersions

**Claim (verbatim).** "The calculated band structure aligns well with the measured band dispersions" (Sec. II, p. 5; Fig. 4a)

**Internal evidence.** Fig. 4a: the intensity is broad and several overlaid curves have no visible counterpart. The overlay differs from Fig. 4c: band bottom at X about -0.85 eV against -0.98 eV, M point -0.39 against about -0.44 eV, with the top at X the same (read ±0.02 eV). So 4a carries a rescaling or a different calculation that is not described.

**Literature.** Comparable overlays with similar DFT appear in [C-003].

**Alternatives.** A U value chosen to fit (U = 1 eV) and an unstated rescaling make the agreement partly adjusted.

**Standard practice.** State the shift or renormalization and show second-derivative or MDC peak positions (P-6, P-8).

**Strongest reading.** The main near-EF branches agree qualitatively.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,c
- **Would settle it:** Extracted peak positions over the calculation, with the scaling stated.
- **Summary:** Qualitative agreement only, with an undisclosed difference between the two calculations shown.

### C-02: Orbital character

**Check.** Fig. 4c shows the stated orbital weights; it is a model output and agrees with a later calculation that cites this paper [C-009]. The dxz/dyz assignment was not tested by polarization dependence here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-009
- **Summary:** Calculated orbital characters match a later calculation by another group.

### C-03: SOC gaps spinless lines only

**Claim (verbatim).** "gapping spinless nodal lines while leaving SVLNLs intact" (Sec. II, p. 5; Sec. III; Fig. 10)

**Internal evidence.** Same-spin crossing partners (dxy with dxz or dyz) have opposite Mz parity and, with moments along z, keep opposite total mirror eigenvalues under SOC; opposite-spin partners end up with equal eigenvalues and can mix. Fig. 10 shows a gap of about 7 meV (-0.160 to -0.167 eV) for the spinless crossing and none for the SVLNL crossing near -0.40 eV.

**Literature.** Mirror-protected same-spin nodal loops with SOC were derived by Antonenko et al. [C-004] and recalculated for this family [C-009].

**Alternatives.** None for the model statement. A real cleaved surface has no Mz, so protection need not hold in the top layer that ARPES probes.

**Standard practice.** State this surface caveat (P-13).

**Strongest reading.** In the bulk-like layer with Mz, the same-spin crossings are protected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 10; C-004; C-009
- **Summary:** Symmetry argument and calculation agree.

### C-04: Nodal lines observed

**Claim (verbatim).** "we observe the coexistence of both spinless and spinful nodal lines near the Fermi level" (Abstract; Sec. II, p. 6-7)

**Internal evidence.** Fig. 5b,c show dispersive branches with crossings marked by stars. The panels are drawn obliquely, so the stars appear at different energies left and right; after removing the shear they are symmetric in kx: about -0.14 to -0.17 eV (spinless) and -0.35 to -0.47 eV (SVLNL), ±0.02 eV. No EDC/MDC fits, gap bounds or uncertainties are shown. Energy resolution is quoted as 10-60 meV while the calculated spinless SOC gap is about 7 meV, so gapped and gapless cannot be told apart.

**Literature.** The crossing positions are consistent with DFT here and in [C-009].

**Alternatives.** Avoided crossings with unresolved gaps, or overlapping branches from different kz or terraces, give the same images.

**Standard practice.** MDC/EDC peak tracking through each crossing, with an upper bound on the gap (P-13).

**Strongest reading.** Band crossings consistent with the predicted nodal loops are seen on the cuts shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b-e, Fig. 10c,e; Sec. IV
- **Would settle it:** High-resolution cuts through representative points of each loop with fitted peak positions and a stated gap limit.
- **Summary:** Crossings are visible; gaplessness and the traced continuity are not demonstrated.

### C-05: Nodal lines are spin-valley locked

**Claim (verbatim).** "the spinful nodal lines exhibit uniform spin polarization within each valley, while displaying opposite spin polarizations across symmetry-paired valleys" (Abstract)

**Internal evidence.** The spin measurement is "near EF" on two cuts along Y-M and X-M (Fig. 3). The SVLNL crossings lie 0.35-0.47 eV below EF, and no spin-resolved data are shown there or anywhere along a loop. The spin label of each line comes from DFT.

**Literature.** The calculation is consistent with [C-004][C-009]. With G-type stacking the label would apply per layer and reverse between adjacent layers [C-001][C-002].

**Alternatives.** Bands at the nodal energy could carry different spin weight from those near EF through hybridization or background; not measured.

**Standard practice.** Spin-resolved spectra at the crossing energy in both valleys (P-7, P-11).

**Strongest reading.** The calculation assigns opposite spins to the X and Y loops, and near-EF spin-ARPES agrees with the signs of the parent bands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4c, 5; C-001
- **Would settle it:** Spin-resolved EDCs/MDCs at -0.35 to -0.45 eV in the X and Y valleys.
- **Summary:** Spin character of the nodal crossings is inferred from calculation, not measured.

### C-06: Lorentzian fits

**Check.** No fit, fitted position or width appears in the paper or its appendix.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 6; Fig. 5 caption
- **Would settle it:** The fitted MDCs with peak positions and uncertainties.
- **Summary:** The fits are announced but not shown.

### C-07: Narrow energy window

**Check.** From Fig. 5b,c (shear removed) the spinless stars span about 30 meV and the SVLNL stars about 120 meV. "Narrow" is not quantified, and one constant-energy surface cannot contain lines that disperse by 0.1 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c
- **Would settle it:** A table or plot of crossing energy against momentum.
- **Summary:** True for the spinless points; the SVLNL points disperse by about 0.1 eV.

### C-08: Loop positions extracted from slices

**Claim (verbatim).** "The positions of spinless nodal lines and SVLNLs are marked by color stars, directly extracted from the E–kx slices." (Sec. II, p. 6-7; Fig. 5d,e)

**Internal evidence.** Ten slices are shown: ky = 1.0 to 0.8 and 0 to -0.2 (π/a). Fig. 5e traces arcs reaching |ky| of about 0.34 at X and down to |ky| about 0.5 at Y, beyond those ranges, and the markers are mirror and fourfold symmetric. Other slices or symmetry replication must have been used; neither is stated. Fig. 5a also draws SVLNL1 (red) at X, while Fig. 4b draws SVLNL1 at Y, and red elsewhere means spin up, which in Fig. 4c and 10 belongs to Y.

**Literature.** No outside source is needed.

**Alternatives.** Symmetrized markers would look like closed loops even if only part was measured.

**Standard practice.** Say which points are measured and which are generated by symmetry (P-6).

**Strongest reading.** Some marked points come from the slices shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a-e, Fig. 4b,c
- **Would settle it:** All slices used, and the unsymmetrized point list.
- **Summary:** The figure marks more of the loops than the shown slices cover, and the line labels swap valleys between figures.

### C-09: A new nodal-line phase

**Claim (verbatim).** "we report the discovery of a new type of spin–valley–locked nodal line phase in the layered altermagnet Rb-intercalated V₂Te₂O" (Abstract)

**Internal evidence.** The evidence is C-04 and C-05.

**Literature.** Antonenko et al. predicted mirror-protected Weyl nodal loops from same-spin crossings of opposite sublattices that survive SOC in altermagnets [C-004], which the paper does not cite. Zhang et al. measured the C-paired texture of this compound [C-003] without discussing nodal lines. No earlier ARPES report of these loops in this family was found in the searches run.

**Alternatives.** The loops are a property of bands already reported; with G-type stacking they are layer-local.

**Standard practice.** Cite the prior theory and scope the novelty to the experiment.

**Strongest reading.** A first photoemission study of crossings consistent with predicted spin-valley-locked nodal loops in this compound.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; C-004; C-003
- **Would settle it:** Acknowledge the earlier theory and establish the experimental points under C-04 and C-05.
- **Summary:** The concept was predicted earlier; the experimental support is partial.

### C-10: No magnetic system used spin as an index

**Check.** Antonenko et al. [C-004] had already treated same-spin, sublattice-labelled nodal loops in altermagnets. As a statement about measured materials it may hold, but as written it includes theory reports.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** Scope the sentence to experiment and cite the theory.
- **Summary:** Holds at most for experimentally measured systems.

### C-11: Exclusive to altermagnets

**Claim (verbatim).** "a unique feature we term spin–valley–locked nodal lines, which is exclusive to altermagnets" (Abstract)

**Internal evidence.** No symmetry argument excluding other systems is given.

**Literature.** Spin-valley-paired nodal loops tied to crystal symmetry are derived in altermagnets [C-004][C-009]. Bulk G-type compounds of this family are reported to carry a layer-local altermagnetic spin texture in a PT-symmetric antiferromagnet [C-002], which is not a (global) altermagnet. [C-002] does not discuss nodal lines; that the loops would appear there layer by layer is this review's inference.

**Alternatives.** Layer-hidden versions in PT-symmetric antiferromagnets; other compensated magnets with spin-polarized nodal lines (not checked).

**Standard practice.** A classification argument (P-7).

**Strongest reading.** Nonrelativistic, crystal-symmetry-paired spin-valley locked loops are a characteristic of altermagnetic layer symmetry.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; C-002
- **Would settle it:** A symmetry classification showing no other magnetic class permits them, or a narrower wording.
- **Summary:** Exclusivity is asserted without a symmetry argument; by inference, layer-local loops could exist in a bulk PT-symmetric stacking.

### C-12: Citation for d-wave texture

**Check.** Reference [9] is the ARPES study of Weyl lines in the ferromagnet Co2MnGa [C-006]; it contains no altermagnetic d-wave texture. The texture itself rests on Fig. 2d.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-006; paper: Sec. II, p. 4
- **Would settle it:** Replace with the intended reference.
- **Summary:** The citation points to an unrelated ferromagnet study.

## Group C summary

- Verdicts: 2 Supported, 8 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
