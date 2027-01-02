# Phase 3: Group E, Symmetry and electronic structure

### E-01: magnetic space group

**Claim (verbatim).** "Symmetry analysis of the AFM1 state (magnetic space group I4′1 m′ d" (Abstract; p. 2)

**Internal evidence.** I41md places m perpendicular to <100> and d perpendicular to <110>. I4'1m'd (primed 4 and m, unprimed d) is what udud moments along c give: a mirror flips mz, so the sublattice-preserving m must be primed and the exchanging glide unprimed. Moments along [010], used for the Weyl points (p. 11), break the fourfold screw, so no tetragonal magnetic group applies.

**Literature.** The earlier study finds the ab plane easy, with [010] lowest [C-001].

**Alternatives.** A typing error in the label would still leave the moment direction of the symmetry analysis unstated.

**Standard practice.** State the moment axis with the magnetic group. Checklist: P-2, P-18.

**Strongest reading.** The spin-space analysis without SOC (pp. 2-3), on which the sign reversal rests, holds for any moment axis; the magnetic group does not describe the SOC calculation. The consequence for the claim with SOC is judged in E-06, so the label itself is a correction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, p. 11
- **Would settle it:** Give the magnetic space group for moments along [010] and redo the symmetry statements for it.
- **Summary:** That group describes moments along c; the SOC results use moments along [010].

### E-02: splitting of 146 meV

**Claim (verbatim).** "spin splitting of up to ∼146 meV is observed at certain kpoints" (p. 2, Figs. 1e-g, S6; Abstract)

**Internal evidence.** Figs. 2a,b show separations of roughly 0.1-0.2 eV between the channels near N. The maximum is not tied to a band, k point or energy window.

**Literature.** Nag et al. compute about 230 meV for collinear GdAlSi [C-003].

**Alternatives.** The value depends on U and on the assumed order; Fig. S4 shows U = 0 without a number.

**Standard practice.** Quote where the maximum occurs. Checklist: P-2.

**Strongest reading.** The calculation for AFM1 gives a maximum splitting near 0.15 eV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1e-g, 2a,b, S6
- **Summary:** Splittings of this order are visible in the plotted bands; the k point and band are not given.

### E-03: sign reversal of splitting

**Claim (verbatim).** "These relations require the spin splitting to reverse sign between symmetry-related momenta." (p. 2, Figs. 2a,b; Abstract)

**Internal evidence.** The listed exchanging operations give ΔE(gk) = -ΔE(k), and Figs. 2a and 2b are exact exchanges of red and blue. This holds for the assumed AFM1 order.

**Literature.** This is the defining property of altermagnets, which have split but equally populated channels [C-009].

**Alternatives.** None for the symmetry statement.

**Standard practice.** Met. Checklist: P-18.

**Strongest reading.** For AFM1 order without SOC the splitting alternates in sign.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b
- **Summary:** The operations exchange the sublattices and Fig. 2a,b show exchanged spin channels.

### E-04: rotated Fermi sheets

**Claim (verbatim).** "90◦ -rotated spin-split Fermi surface sheets" (Abstract; p. 4, Fig. 2c,d)

**Internal evidence.** In Fig. 2c a red arc encircles the left and right pocket pairs and none the top and bottom pairs. A 90° rotation would put such arcs at top and bottom in Fig. 2d; none appear. Rotating panel d and laying it beside panel c shows the mismatch. Fig. S8b and f also differ (small pockets present in one only).

**Literature.** Rotation-related, equally populated channels are required [C-009].

**Alternatives.** Different plotting thresholds or energies for the two panels could cause it; the caption states neither.

**Standard practice.** Overlay one channel on the rotated other (P-18). Checklist: P-13, P-18.

**Strongest reading.** Symmetry predicts rotated sheets for AFM1; the figures as shown do not display it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d, Fig. S8; C-009
- **Would settle it:** Recompute both channels with one Wannier model and energy, and plot the overlay.
- **Summary:** Symmetry requires it, but the plotted spin-down sheets are not the spin-up sheets rotated by 90°.

### E-05: velocities and DOS by spin

**Claim (verbatim).** "with a clear difference between the spin-up and spin-down channels reflecting the momentum-dependent spin splitting" (SI, Spin-polarized bulk Fermi surface; Fig. 8a; SI 4.1)

**Internal evidence.** Fig. 8a totals differ (near EF about 1.1 against 0.7 states/eV). SI 4.1 gives 3.59 against 4.62e5 m/s and 2.14 against 2.80e5 m/s for the two channels of a pocket. The momentum-dependent splitting cannot survive a Brillouin-zone average when a rotation maps one channel onto the other. The main text also gives different velocities and calls the third sheet three-dimensional where the SI calls it two-dimensional.

**Literature.** Channels are equally populated [C-009].

**Alternatives.** A calculation that broke the sublattice equivalence (structure, initial moments or Wannier fit) would produce this; the total moment is not reported.

**Standard practice.** Report total and sublattice moments and check up/down DOS. Checklist: P-11, P-18.

**Strongest reading.** Nothing spin-selective about DOS or average velocity is established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-009; paper: Fig. 8a; SI 4.1
- **Would settle it:** Report the total moment and the up and down DOS from a converged run.
- **Summary:** A compensated altermagnet has identical DOS and pocket-averaged velocities for both spins.

### E-06: robust against SOC

**Claim (verbatim).** "remain robust against spin–orbit coupling." (Abstract; p. 4, Fig. S4c)

**Internal evidence.** Fig. S4c plots unprojected bands. No spin expectation values or Fermi contours with SOC are given for the bulk.

**Literature.** No outside test.

**Alternatives.** With moments along [010] (p. 11) the fourfold screw is broken once SOC is on, so the two sets of sheets need not remain 90° copies; spin mixing and noncentrosymmetric SOC splitting could also alter the pattern.

**Standard practice.** Spin-resolved bulk bands or sheets with SOC. Checklist: P-10.

**Strongest reading.** The band dispersion near EF is similar with and without SOC.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4c
- **Would settle it:** Spin-projected bands and Fermi contours with SOC.
- **Summary:** Band dispersions change little with SOC; spin polarization and split sheets with SOC are not shown.

### E-07: paramagnetic degeneracy

**Check.** I41md is polar, as the paper states, so there is no PT. Without SOC and without moments the two spins are degenerate by spin rotation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI, space group has no inversion
- **Would settle it:** a corrected value or statement from the authors' own files.
- **Summary:** The crystal has no inversion centre; the degeneracy comes from spin-rotation symmetry without SOC.

### E-08: Fermi-surface pockets and Hall

**Claim (verbatim).** "the relatively larger size of the hole pockets suggests a larger contribution from hole-type carriers, consistent with the experimentally observed Hall resistivity." (p. 8)

**Internal evidence.** p. 7 calls the first two sheets hole-type and the last two electron-type. p. 8 and Fig. 4e put the large butterfly pockets third (electron), but Fig. S8 plots them second (hole). No pocket volumes are given.

**Literature.** Not applicable.

**Alternatives.** A different sheet order between Fig. 4e and Fig. S8 would explain it, and would make the hole reading possible.

**Standard practice.** Compute carrier volumes and compare with the densities. Checklist: P-10.

**Strongest reading.** Both electron and hole pockets occur.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7-8, Figs. 4e, S7, S8
- **Would settle it:** Label each sheet by carrier type and give Luttinger volumes.
- **Summary:** Sheet numbering differs between figures and no volumes are given, so the larger pockets cannot be identified as hole-type.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03
- Registry changes made in this phase: none
