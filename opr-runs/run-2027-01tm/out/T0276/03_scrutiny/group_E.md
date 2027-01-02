# Phase 3: Group E, Electronic structure and topology

### E-01: Hourglass dispersions

**Check.** Fig. 4(a–f) shows four-band groups with a crossing between the end points on S–R and S–K, and a symmetry argument is given for S–R. Related calculations for isostructural germanides report the same feature [C-005][C-006]. The calculation was not repeated here.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a–f); C-005
- **Summary:** DFT bands show the partner switching that Pnma symmetry allows.

### E-02: Dirac rings near the Fermi level

**Check.** Maps of the local gap show a closed ring around S for TaPtSi (Fig. 4(b) inset) and for TaOsSi and NbOsSi (Fig. S6). For TaPtSi the neck points in Fig. 4(a,b) lie near −0.09 and +0.12 eV, so the ring crosses EF, as the abstract says.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b) inset, Fig. S6
- **Summary:** Rings are shown for all three compounds and cross the Fermi level region.

### E-03: Dirac chains

**Claim (verbatim).** "The "necks" of these dispersions form Dirac nodal rings and chains that reside near or intersect the Fermi level" (Abstract; also the title and Sec. IV)

**Internal evidence.** A nodal chain is a set of rings that touch one another. The figures show a single ring around S (Fig. 4(b) inset, Fig. S6) and, without SOC, a single ring around Γ (Fig. S5). The results section speaks only of a "Dirac nodal ring". No second ring, touching point or symmetry argument for one is given.

**Literature.** The germanide relatives are described with Dirac chains [C-005], so a chain is plausible here; that is not a demonstration for these silicides.

**Alternatives.** Periodic images of elongated rings could touch; the paper does not show that they do.

**Standard practice.** Show the connected nodal network in an extended zone with the touching points.

**Strongest reading.** Each compound has a Dirac nodal ring around S in the kx = π plane.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b) inset, Figs. S5, S6
- **Would settle it:** The nodal structure in an extended Brillouin zone, with the protecting symmetry at the touching point.
- **Summary:** Rings are shown; no chain of touching rings is calculated or displayed.

### E-04: Two glide mirrors

**Claim (verbatim).** "a nonsymmorphic group characterized by three key symmetry operations: inversion symmetry I and the two glide-mirror symmetry Gx : {Πx | 1/2, 1/2, 1/2} and Gy : {Πy | 1/2, 1/2, 0}" (Sec. III a (printed with stacked fractions))

**Internal evidence.** The Hermann–Mauguin symbol Pnma states: an n glide normal to a, a mirror normal to b, an a glide normal to c. The operation normal to b has a translation only along its normal (origin choice), so it is not a glide with an in-plane shift of (1/2, ·, 0) as written for Gy. The argument for the hourglass uses Gx only, which is consistent with the n glide.

**Alternatives.** A non-standard setting or origin; none is stated.

**Strongest reading.** Gx is the operation the argument needs, and it is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II a, space group Pnma (No. 62)
- **Would settle it:** The operations as listed in International Tables for the setting used.
- **Summary:** In Pnma the plane normal to b is a mirror, not a glide of the form written.

### E-05: Z2 invariant

**Claim (verbatim).** "a well-defined Z2 invariant in the ky − kz plane (Z2 = 1) confirms the presence of robust (100) surface states [see SM [41]]" (Sec. III a)

**Internal evidence.** The Supporting Information, supplied in full in the same file, has sections on bands, nodal rings and the model, but no invariant: no parity table, Wilson loop or definition of the plane.

**Standard practice.** Give the parity eigenvalues or Wilson-loop spectrum.

**Strongest reading.** None can be stated from the material supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM pp.19–20
- **Would settle it:** The Z2 calculation.
- **Summary:** The SM referred to contains no Z2 calculation.

### E-06: Helical spin-textured surface states

**Claim (verbatim).** "the system also hosts well-separated Dirac topological surface states with helical spin textures that disperse across the Fermi level and remain distinct from the bulk" (Sec. I; repeated in Sec. IV)

**Internal evidence.** No figure or table in the main text or SM shows a spin-resolved quantity. Fig. 4(g–i) does not label a Dirac surface state, and near EF the bright branches lie largely against the bulk continuum; Sec. III b nevertheless calls them "energetically isolated from the bulk continuum".

**Literature.** The wording parallels the germanide preprint, which reports spin-textured states for a different material [C-005]; that does not carry over.

**Alternatives.** Surface resonances rather than isolated surface states.

**Standard practice.** Spin-resolved surface spectral function with the state identified and separated from bulk projections.

**Strongest reading.** The calculated (100) spectra contain surface-weighted branches near EF.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(g–l); SM pp.19–20
- **Would settle it:** A spin-resolved spectral plot with the Dirac point marked.
- **Summary:** No spin texture is shown, and the plotted surface features overlap the bulk continuum.

### E-07: Drumhead states

**Claim (verbatim).** "These arise from the bulk Dirac nodal loops, whose projections onto the surface Brillouin zone give rise to characteristic drumhead-like features" (Sec. III a, Fig. 4(g–l))

**Internal evidence.** Fig. 4(j–l) shows many surface-weighted contours. The projection of the bulk ring onto the (100) zone is not overlaid, so which contour is the drumhead state is not shown.

**Alternatives.** Other surface states or resonances.

**Standard practice.** Overlay the projected nodal ring on the surface contours.

**Strongest reading.** Surface states exist in the region of interest; their link to the ring is plausible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(g–l)
- **Would settle it:** The overlay.
- **Summary:** Surface features are present but are not traced to the projected ring.

### E-08: Slab compound named in methods

**Claim (verbatim).** "compute the Fermi surfaces and surface spectral functions of a semi-infinite SrPd2 As2 slab" (Sec. V, Methods)

**Internal evidence.** Figs. 3 and 4 are labelled TaPtSi, TaOsSi and NbOsSi. SrPd2As2 appears nowhere else. The SM likewise describes "coupled quintuple layers", a structural unit these orthorhombic silicides do not have.

**Alternatives.** A leftover from an earlier template; the calculations themselves may be correct.

**Strongest reading.** The surface calculations are presumably for MTSi slabs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V; Fig. 4
- **Would settle it:** Correct the compound and state the slab termination.
- **Summary:** Every calculated surface figure is for MTSi; the compound named is not in the study.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03, E-05
- Registry changes made in this phase: none
