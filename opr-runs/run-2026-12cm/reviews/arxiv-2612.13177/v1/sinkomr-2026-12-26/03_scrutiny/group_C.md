# Group C: BCDI strain measurement

### C-01: Strain distribution directly resolved

**Claim (verbatim).** "we directly resolve the internal cross-sectional strain distribution in these twisted macromolecular crystals" (Abstract)

**Internal evidence.** One (100) reflection gives u_x only (Sup. Eq. 2), so eps_xx (Fig. 3f) and du_x/dy are measured; eps_yy, eps_xy and the trace (Figs. 3g, 4c,e) are built by the threefold rule. BCDI is on one spicule (33 sections). No PRTF, spread over solutions, or strain uncertainty is given. Map pixels are about 75 nm, so a section 0.8-1.1 um wide spans roughly 11-15 pixels. Phase +-0.8 rad with |G| = 2 pi/5.13 nm = 1.22 /nm is a displacement of +-0.65 nm, consistent with strains of order 0.1-0.3 %.

**Literature.** BCDI of single protein crystals exists [C-012]; strain maps of these silica-filled crystals are new as far as this review found. The object is a silica-protein composite [C-001].

**Alternatives.** Reconstruction ambiguity and apodisation could shape fine structure; the two-scan repeat (Sup. Fig. 7) and the smooth evolution over 33 sections argue that the large-scale pattern is real.

**Standard practice.** Two or three non-collinear reflections are the usual route to a tensor (P-11); resolution and uncertainty are expected (P-10). The first is needed for 'the strain distribution'. Checklist: P-6, P-10, P-11.

**Strongest reading.** A spatially structured, evolving (100)-projected strain of order 0.1 % is resolved in one silica-protein filament.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sup. Sec. 5; p. 7; Fig. 3; C-001
- **Would settle it:** Measure at least one more non-collinear (100)-type reflection on the same sections and compare with the symmetry-built components.
- **Summary:** One in-plane projection is measured in one spicule; other components come from an assumed symmetry, without resolution or strain uncertainty.

### C-02: No prior strain mapping in a protein crystal

**Claim (verbatim).** "to the best of our knowledge, so far, real-space, spatially resolved mapping of lattice displacement or strain fields within a single protein crystal has not been achieved by any method" (p. 7)

**Internal evidence.** Hedged priority statement.

**Literature.** Boutet and Robinson [C-012] (abstract) reconstructed 2D shapes and inferred surface contraction, without strain maps. A 2026 4D-STEM study [C-007] maps continuous variations of local lattice orientation in lysozyme and myoglobin microcrystals in real space; orientation is part of the displacement gradient.

**Alternatives.** The search was limited; other work may exist.

**Standard practice.** Priority claims are best restricted to what was checked. Checklist: P-6.

**Strongest reading.** No prior quantitative in-plane strain map of one protein crystal was found in a limited search.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-012
- **Would settle it:** Restrict to quantitative strain mapping and cite orientation-mapping work.
- **Summary:** Real-space mapping of local lattice orientation inside protein microcrystals has been reported; no quantitative strain map was found.

### C-03: Symmetry completes the tensor

**Claim (verbatim).** "it is plausible to assume that phase reconstruction along the (010) and (−1−10) would yield the same phase data as the one obtained from analyzing the (100) reflection" (p. 7; Sup. 5)

**Internal evidence.** Sup. Eqs. 7-9 give a unique u for any measured u_x, whether or not the hypothesis holds (the supplement says so). Lattice symmetry constrains material tensors, not the strain of one specimen with its own boundary, loading and growth history. The measured sections are not exactly threefold (Figs. 3d,f).

**Literature.** No source measures it.

**Alternatives.** Growth-sector differences, one-sided drying, contact with the glass or a bent spicule would break the symmetry of the field and be folded into the reconstructed eps_yy, eps_xy and trace.

**Standard practice.** Measure the other reflections; at least show one for a few sections. Checklist: P-4, P-11.

**Strongest reading.** Under an assumption of threefold equivariance, a full in-plane field follows from u_x.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7; Sup. Eqs. 3-11
- **Would settle it:** BCDI on (010) or (-1-10) of the same filament.
- **Summary:** Threefold equivariance of the strain field is assumed, not measured; lattice symmetry does not impose it on the field of a particular specimen.

### C-04: Test of the threefold assumption

**Claim (verbatim).** "The measured displacement field is therefore close to threefold symmetric, which is unlikely to occur by chance for a displacement field with similar correlation length. This supports the threefold hypothesis used to build the displacement and strain fields" (Sup. Sec. 5, p. 19 of the supplement)

**Internal evidence.** Delta(r) = u_x(r) + u_x(Rr) + u_x(R^2 r) keeps only harmonics m = 0, 3, 6, ... of u_x about the centre, so S3 = 0 for any u_x without them, whatever u_y is. Counterexample, checked numerically here: the field u = (x^2 - y^2, +2xy) is not equivariant, gives S3 = 0, and Eq. 9 returns u_y = -2xy, the wrong sign, so eps_yy is inverted and the true trace 4x is returned as 0. Sup. Fig. 13 (raw against symmetrised eps_xx) differs from S3 only in form, since u_x(sym) = u_x - Delta/3. The single-section p is 0.056.

**Literature.** Algebra; no source needed.

**Alternatives.** A low S3 can come from a field dominated by low-order harmonics (m = 1, 2, 4), including mirror-symmetric or two-fold ones.

**Standard practice.** A test must use an independently measured second component. Checklist: P-4, P-5.

**Strongest reading.** u_x has less m = 0 mod 3 content than most random fields of the same smoothness (p = 0.056 for one section, 0.014 over 33): a necessary condition for equivariance is met, which is far from sufficient.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sup. Eqs. 9-11
- **Would settle it:** Compare the Eq. 9 u_y with u_y measured from a second reflection.
- **Summary:** S3 only detects angular harmonics of order 0, 3, 6 in u_x and cannot see u_y; a non-equivariant field can score S3 = 0.

### C-05: Structured, evolving strain

**Claim (verbatim).** "The resulting strain maps reveal a highly structured, non-random strain distribution. Rather than being localized at point defects or growth irregularities, the strain field extends continuously across the crystal and evolves systematically along the filament" (p. 8; Fig. 3f)

**Internal evidence.** Fig. 3e,f: smooth patterns with amplitude falling from about +-0.3 % (triangular) to about +-0.1 % (hexagonal). Reading Fig. 3f, rms eps_xx goes from about 0.10-0.13 % to 0.06-0.07 %.

**Literature.** No outside source needed.

**Alternatives.** Phase retrieval favours smooth solutions, so the smoothness is partly a property of the reconstruction; the repeat (Sup. Fig. 7, one hexagonal section) limits noise as a cause.

**Standard practice.** A reproducibility number would help (optional for this qualitative claim). Checklist: P-9, P-10.

**Strongest reading.** The (100)-projected strain is structured and evolves along the filament.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,f; Sup. Fig. 7
- **Summary:** The projected strain is smooth, repeatable between two scans of one section, and changes gradually along the filament.

### C-06: Intrinsic property of the crystal

**Claim (verbatim).** "suggesting that it is an intrinsic property of the crystalline state" (p. 8)

**Internal evidence.** The argument is that the field is continuous and evolves smoothly.

**Literature.** No source.

**Alternatives.** A shape-following eigenstrain (silica condensation or drying shrinkage, a radial water or composition gradient, mismatch with the glass sheath) is also continuous, follows the habit, and concentrates at edges and corners as Fig. 3g does. Nothing measured excludes it (P-3, P-4).

**Standard practice.** A control where twist or preparation differs is needed. Checklist: P-3, P-4.

**Strongest reading.** The strain is a property of the filament as prepared, not of isolated defects.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8; Sup. 1.1; Sup. Sec. 5
- **Would settle it:** Strain maps of an untwisted or differently twisted filament, and of one never dried or bleached.
- **Summary:** Continuity does not separate growth-related strain from strain set up by drying, chemistry or the surrounding glass.

### C-07: No beam damage

**Claim (verbatim).** "no damage effect of the beam is measured in the reconstructed strain" (Sup. Sec. 4)

**Internal evidence.** Two 225 s scans of one hexagonal section give similar strain maps (color range about +-0.1 %). No difference map or number is given.

**Literature.** Coughlan et al. [C-013] show that damage in protein microcrystals is assessed with several metrics.

**Alternatives.** The (100) signal may come mainly from the silica replica, which the paper says keeps the lattice after protein loss; dose before the first scan (alignment) is not stated.

**Standard practice.** A difference map and dose estimate would be expected. Checklist: P-13.

**Strongest reading.** The strain map of one section did not change visibly between two successive scans.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sup. Fig. 7; p. 5
- **Would settle it:** Quantify the difference between scans and report dose.
- **Summary:** Two scans of one section agree by eye; this cannot test protein damage if the silica replica alone holds the lattice.

### C-08: Two-dimensional reconstruction

**Claim (verbatim).** "Two-dimensional BCDI reconstruction is a common technique to probe local crystallographic properties of slices through slender wire-type crystals where the wire diameter (500–1200 nm) lies within the size of the beam but its length exceeds it" (p. 7)

**Internal evidence.** Images are summed along the vertical, which treats the object as invariant over the beam height. The beam is about 1.4 um; at 0.12 deg/um the lattice turns 0.17 deg across it. A 0.9 um wide crystal with d = 5.13 nm has rocking-fringe period d/W = 0.33 deg. Treating the beam as Gaussian with 1.4 um FWHM, the first fringe visibility is reduced to about 0.4. The kernel found by the partial-coherence correction is not shown.

**Literature.** Refs. 43 and 44 (untwisted InAs and GaN wires) were not opened; no statement rests on them.

**Alternatives.** A one-directional smearing can be partly absorbed by the partial-coherence correction, or can distort phase along one direction.

**Standard practice.** A simulation of a twisted prism through the same pipeline would settle it (P-12). Checklist: P-12.

**Strongest reading.** The 2D approach is applicable in principle; its error for a twisted object is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sup. 1.4
- **Would settle it:** Forward-simulate a twisted, strain-free prism with this beam and reconstruct it.
- **Summary:** Common for untwisted wires; here the twist rotates the lattice about 0.17 deg within the beam, about half a fringe period.

### C-09: Inhomogeneity and shape variation

**Check.** Fig. 3 shows non-uniform projected strain and a triangle-to-hexagon change of section. Evidence: Fig. 3d,f. Checklist: P-6.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d,f
- **Summary:** Fig. 3 shows non-uniform projected strain and a triangle-to-hexagon change of section.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
