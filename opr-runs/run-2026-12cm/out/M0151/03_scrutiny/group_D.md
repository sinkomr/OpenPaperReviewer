# Group D

### D-01: Filtering control above the particle

**Claim (verbatim).** "comparable features are not seen in reconstructed slices above the nanoparticle … supporting their assignment to the embedded inclusion rather than to Fourier-filtering artifacts." (p. 8)

**Internal evidence.** The mask shapes and widths are not given in the main text (P-2, P-4).

**Literature.** No outside source.

**Alternatives.** A slice above the particle has no SiC frequencies to distort, so even a shown control would not test what masking does to defects inside an overlapped, rotated lattice (P-14): removing Si reflections also removes SiC information at nearby frequencies.

**Standard practice.** Validate the filter on a ground truth with known faults, vacancies and antisites.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Figure S5 and Note 2, plus filtering of a simulated particle that contains the claimed defects.
- **Summary:** The one stated control against filtering artefacts is in Figure S5 and Note 2, neither supplied.

### D-02: Stacking faults in the Fig. 2f particle

**Claim (verbatim).** "Several stacking faults are also directly resolved within the buried SiC nanoparticle, as indicated by the black arrows in Figure 2f." (pp. 8–9, Fig. 2f)

**Internal evidence.** Fig. 2f has three solid black arrows at the lower and right edges and one white arrow. The text refers to "dashed black arrows"; none appear at 900 dpi. The fault planes are not drawn.

**Literature.** Faults in small 3C-SiC crystals are ordinary.

**Alternatives.** Filter-mask ringing and residual Si contrast can give line-like features; the control is D-01.

**Standard practice.** Mark planes and show the stacking letters (P-3, P-14).

**Strongest reading.** The particle is mainly 3C-SiC with local irregularities along some planes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; p. 9
- **Would settle it:** Fig. 2f with fault planes drawn and the stacking sequence labelled.
- **Summary:** Planar irregularities are plausible, but the faults are hard to trace and the dashed arrows the text cites are absent.

### D-03: Possible vacancy cluster

**Claim (verbatim).** "a possible vacancy cluster within the nanoparticle produces locally weakened contrast, as indicated by the white arrows in Figure 2e-f." (p. 9)

**Internal evidence.** The white arrows point to a locally weak area. The paper says "possible".

**Literature.** Depth resolution of 2-3 nm [C-008] mixes a slice with its neighbours.

**Alternatives.** Local amorphous or disordered material, a particle surface or facet within the slice, mistilt, or filter leakage. None is excluded.

**Standard practice.** Quantify the deficit against defect-free scatter (P-13).

**Strongest reading.** Contrast is locally weak at the marked place.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e-f; C-003
- **Would settle it:** Simulation of a vacancy cluster and of plain thickness or boundary variation at the experimental dose, compared with the patch.
- **Summary:** A weak patch is visible; a vacancy cluster is one of several causes and is not tested.

### D-04: Antisites and vacancies identified

**Claim (verbatim).** "Nearby, antisites and vacancies reduce or reverse the column contrast, respectively (arrows in Figure 3e and line profile in Figure 3f)." (p. 11; caption of Fig. 3)

**Internal evidence.** Peak heights traced from Fig. 3f (rad, +/-0.005), left/right of successive dumbbells: 0.067/0.028, 0.083/0.045, 0.099/0.056, 0.054/0.075 (marked), 0.025/0.101, 0.032/0.079, 0.065/0.041, 0.090/~0.03. The order is reversed at the marked site and, more strongly, at the next two, which are not flagged; the profile does not single out the marked site. Calculation: a column along <110> in a 2 nm depth window holds about 6 atoms per species (period 0.308 nm); with phase proportional to Z^0.68 one C on a Si site changes it by (14^0.68 - 6^0.68)/(6 x 14^0.68), about 7%. Reversing a dumbbell needs more than half the atoms of both columns exchanged. The vacancy (solid arrow) has no profile.

**Literature.** A simulation study of MEP on 4H-SiC without an overlapping matrix [C-003] finds C antisites "difficult to distinguish" from defect-free variation, at a dose of 1.8e7 e/nm^2; Si vacancies were easier (about 7 sigma) and C vacancies marginal. Depth resolution from one projection is 2-3 nm [C-008].

**Alternatives.** A local polarity reversal (inversion domain, which the paper reports elsewhere) would reverse several adjacent dumbbells; also dose noise, filter leakage, mistilt, milling damage or the disordered core. None is excluded (P-7, P-13).

**Standard practice.** Point-defect identification is normally backed by a contrast threshold from defect-free columns and simulation at matched conditions.

**Strongest reading.** Authors' best reply: two markers, a visible weak site and a disordered core make point defects likely. The profile and image do not separate the marked sites from unmarked irregular ones, so no antisite or vacancy is identified. What the figure shows, irregular contrast, is an observation and not a narrower form of the identification. The extended defects (D-05) carry the other half of the abstract's defect statement.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e-f; C-003
- **Would settle it:** Matched simulations (same thickness, Si overlap, dose, filtering) with and without one antisite or vacancy, and the distribution of site contrast over defect-free columns in this image.
- **Summary:** The marked dumbbell reversal also occurs, unmarked and stronger, in its neighbours; no antisite or vacancy is identified against scatter or matched simulation.

### D-05: Subdomains and stacking faults in Fig. 4

**Claim (verbatim).** "The larger contains three subdomains separated by stacking faults, and the smaller contains a single stacking fault." (p. 11, Fig. 4)

**Internal evidence.** Fig. 4a and its inset show a two-part particle with diagonal planar boundaries continuing across many columns and depths; Fig. 3a shows matching dashed lines.

**Literature.** Planar faults in 3C-SiC precipitates are ordinary.

**Alternatives.** Filter artefacts would not be expected to follow crystallographic planes through many slices; the general control (D-01) was not available.

**Standard practice.** Unfiltered images of the same boundaries would strengthen it (P-3, optional).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Planar boundaries run across many columns in the filtered slice and 3D rendering.

### D-06: Inversion domain boundaries and distorted rings

**Claim (verbatim).** "Inversion domain boundaries (yellow lines) appear at some sub-particle and subdomain interfaces, accompanied by bond distortions that form rings of varying sizes." (p. 11, Fig. 4b–e)

**Internal evidence.** Fig. 4b,c mark three rings, all five-membered and of different drawn size; the text says "rings of varying sizes". Polarity follows from which end of a dumbbell is heavier, but no per-site asymmetry is measured. Fig. 4d,e are schematics, not fits.

**Literature.** Polarity determination needs reliable intensity of the C column [C-003 for contrast limits].

**Alternatives.** Overlap of two variants along the depth window, residual Si columns, or filter ringing at a fault can mimic a reversed dumbbell. Not excluded (P-7, P-14).

**Standard practice.** Quantified polarity map.

**Strongest reading.** Some fault intersections show distorted column arrangements; inversion across them is plausible and not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b-e; Fig. 3a
- **Would settle it:** A map of dumbbell intensity asymmetry per site, with its noise, on both sides of each boundary, checked against simulation.
- **Summary:** Ring-like distortions are drawn, but the Si-C polarity on each side is not quantified.

### D-07: Single nucleus rather than coalescence

**Claim (verbatim).** "The subdomains in the larger particle share the same lattice orientation and differ at most in polarity, suggesting growth from a single nucleus rather than coalescence." (p. 11)

**Internal evidence.** The argument is the common lattice orientation of the subdomains.

**Literature.** No source opened.

**Alternatives.** Separate nuclei with the same orientation relation to the Si matrix would share orientation before merging; inversion boundaries, which the paper reports, are a usual mark of merged nuclei.

**Standard practice.** A distinguishing observable is needed (P-7).

**Strongest reading.** The subdomains share one lattice orientation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** Growth-series imaging, or statistics of orientation among separate particles.
- **Summary:** Shared orientation does not separate one nucleus from several nuclei that share the matrix epitaxy.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05
- Registry changes made in this phase: headline flag set to no for D-02
