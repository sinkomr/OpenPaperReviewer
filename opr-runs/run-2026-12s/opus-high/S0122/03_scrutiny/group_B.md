# Group B: Electron-beam exposure (TEM, SAED, EDS)

Passages re-read: Sec. III (p. 4), Sec. IV.ii–iii (pp. 5–6), Figs. 3, 4, 5. Images were examined in their native resolution after extraction from the PDF.

### B-01: Mass loss in Fig. 4(a,b)

**Claim (verbatim).** "Upon first inspection, significant mass loss was observed in the sample as shown in Fig. 4(a, b)" (Sec. IV.ii, p. 5)

**Internal evidence.** Fig. 4(b) looks lighter and more transparent than 4(a), especially at the edges, with dark bend-contour-like lines. No intensity or thickness measurement is given, and the paper does not say the two images share illumination, exposure and contrast settings. The drop in all specimen EDS lines relative to the Cu grid line (B-10) also fits thinning.

**Alternatives.** Different imaging conditions or display contrast; contamination redistributing.

**Strongest reading.** The specimen visibly changes under the beam, consistent with thinning.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,b); paper: Fig. 5
- **Would settle it:** mean transmitted intensity or EELS log-ratio thickness for the same area under fixed imaging conditions
- **Summary:** A visible change consistent with thinning is shown, but not quantified or shown under matched imaging conditions.

### B-02: 0.35 nm "inter-layer separation" before exposure

**Claim (verbatim).** "The inter-layer separation before exposure is around 0.35 nm which is consistent throughout the sample (Fig. 4(c))." (Sec. IV.ii, p. 5)

**Internal evidence.** Calculation from the published image: the 10 nm scale bar of Fig. 4(c) is 205 px in the native 656 px image. A windowed FFT of two separate regions gives a fringe period of 6.55 px (range 6.37–6.74 px), i.e. 0.320 ± 0.010 nm, not 0.35 nm. The 9% difference exceeds the reading uncertainty (≈ 3%). Also, the interlayer separation of 1T-TiTe2 is c ≈ 0.65 nm [C-001]. A flake lying on the grid and viewed along [001] (as the SAED of A-10 states) shows in-plane fringes, d(100) = √3a/2 = 0.327 nm, not the interlayer spacing. The measured 0.32 nm matches d(100) (or d(002) = 0.325 nm in an edge-on region).

**Alternatives.** A measurement over few fringes, or an uncalibrated magnification; the published image may also have been rescaled. The scale bar was rescaled with it, so this does not change the result.

**Strongest reading.** Fig. 4(c) shows uniform fringes of ≈ 0.32 nm, consistent with TiTe2 {100} (or (002)) planes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c) (scale bar 205 px; FFT period 6.55 px); C-001
- **Would settle it:** the FFT/line-profile measurement behind 0.35 nm and its magnification calibration
- **Summary:** FFT of Fig. 4(c) gives 0.32 ± 0.01 nm, not 0.35 nm, and in-plane fringes are not the interlayer spacing (0.65 nm).

### B-03: Spacing "varies in the range 0.35 nm to 0.47 nm" after exposure

**Claim (verbatim).** "After exposure, the inter-layer spacing varies in the range 0.35 nm to 0.47 nm (Fig. 4(d))" (Sec. IV.ii, p. 5)

**Internal evidence.** Calculation (scale bar 147 px = 10 nm in the native 584 px image): FFT near the "0.35 nm" label gives 4.85 px = 0.33 nm. Near "0.39 nm" it gives 5.87 px = 0.40 nm, agreeing. Near "0.47 nm" it gives 4.85–5.49 px = 0.33–0.37 nm in four overlapping windows, and no 6.9 px (0.47 nm) periodicity. The zoomed region shows the annotated lines spanning fringes ≈ 5 px apart. The method of measurement is not stated (P-2).

**Alternatives.** A 0.47 nm periodicity in a region not covered by these windows; JPEG compression of the published image. A 6.9 px period is well above the 2 px Nyquist limit, so compression would not hide it.

**Strongest reading.** After exposure, fringe spacings of ≈ 0.33 nm and ≈ 0.40 nm coexist in different regions, a spread of about 20%.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d) (scale bar 147 px; FFT periods)
- **Would settle it:** FFTs of the raw HR-TEM frames with the regions marked
- **Summary:** In the published Fig. 4(d) the 0.39 nm label agrees, but no 0.47 nm periodicity is found at its label (0.33–0.37 nm).

### B-04: Distinct domains in HR-TEM

**Check.** Fig. 4(d) shows regions with different fringe orientations and spacings (≈ 0.33 and ≈ 0.40 nm by FFT), i.e. distinct domains. Fig. 4(c) shows a single fringe orientation over the field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4(d) shows regions of differing fringe orientation and spacing, unlike 4(c).

### B-05: Ethanol –OH as the cause of the beam-induced change

**Claim (verbatim).** "We attribute it to the solvent used in the sample preparation process, ethanol. As the high energy electron beam probes into the sample, it breaks the ordered nature of the sample and the -OH groups from the solvent, which are present on the surface, recombine with the sample potentially forming TiO2, Te(OH)6…" (Sec. IV.ii, p. 5)

**Internal evidence.** No measurement tests the solvent. There is no specimen prepared without ethanol, no dose or dose-rate series, and no identification of TiO2 or Te(OH)6 by diffraction (no indexing), EELS or spectroscopy. EDS (Fig. 5) shows O rising. It also shows strong rises of the line labelled "Cu" at ≈ 0.26 keV and of Si (≈ 1.74 keV), which the paper attributes to the grid and the detector. A line at ≈ 0.26 keV sits at the C Kα energy (0.277 keV), not at any Cu line (Cu L ≈ 0.93 keV, Cu K ≈ 8.04 keV). These line energies are from recall and were not verified in this run. If so, carbon (and Si, O) build up under the beam.

**Literature.** For TMDs including TiTe2, chalcogen displacement thresholds are 5–7 eV, and Te displacement in MoTe2 needs ≈ 270 keV electrons [C-004]. Calculation: the maximum energy a 190 keV electron transfers to Te is E_max = 2E(E + 2mc²)/Mc² = 2·190·(190 + 1022) keV² / (127.6 × 931494 keV) = 3.9 eV, below that range. So knock-on sputtering of Te is unlikely, and radiolysis, heating or contamination are the ordinary candidates. The paper considers none of them (P-27). No dose is reported [C-010, record only].

**Alternatives.** (i) Beam-induced hydrocarbon/siloxane contamination, as the C, Si and O lines rising together suggest. (ii) Radiolysis or heating damage without any solvent role. (iii) Oxidation by residual gas. Nothing in the paper excludes any of them.

**Standard practice.** Report dose; compare with a solvent-free control; identify product phases (P-6, P-8, P-27).

**Strongest reading.** The beam changes the specimen within minutes, and the O signal rises. The ethanol mechanism is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.ii, p. 5; paper: Fig. 5; C-004
- **Would settle it:** the same irradiation on a dry-transferred (solvent-free) flake, with dose recorded and products identified by EELS or indexed diffraction
- **Summary:** No control, dose or product identification tests the ethanol mechanism; contamination and radiolysis are not excluded.

### B-06: Hexagonal → "distorted monoclinic-like" after 1–2 min

**Claim (verbatim).** "Fig. 3(a) shows the perfectly ordered trigonal/hexagonal crystal structure with minimal exposure to e-beam which transitions to a distorted monoclinic-like structure (Fig. 3(b)) upon ~ 1-2 min of exposure." (Sec. IV.ii, p. 5)

**Internal evidence.** Fig. 3(b) has no scale bar, and no spot is indexed or measured. Calculation from the native image (autocorrelation): the three shortest spot-lattice vectors are 33.5, 36.8 and 41.0 px (± 1.5 px), at 2.8°, 63.4° and 132.8°. The lengths differ by up to 22% and the angles by 60.6° and 69.4°. For comparison, Fig. 3(a) gives a hexagonal lattice with one length and 60° spacing. Fig. 3(b) is therefore measurably distorted from hexagonal. Whether it is monoclinic cannot be read from one zone: a 2D section of a monoclinic, triclinic or tilted-hexagonal lattice can give such a pattern. The abstract credits "X-ray Diffraction (XRD) and Transmission Electron Microscopy (TEM)" with indicating the transition, but no XRD after exposure is shown (P-14).

**Literature.** The paper cites pressure-induced trigonal→monoclinic (C2/m) transitions at ≈ 8 GPa [C-003], a regime it says differs from its own (E-02).

**Alternatives.** Specimen tilt off the zone axis, or beam-induced bending or buckling, changes the projected pattern without any phase change. Elliptical lens distortion is usually far below 20%, so it is unlikely to be the cause. Nothing in the paper excludes tilt or bending.

**Standard practice.** Indexing with calibrated spacings, a tilt series or a second zone axis (P-28, P-8).

**Strongest reading.** After 1–2 min the single-crystal pattern becomes a distorted (non-hexagonal) spot lattice. Its symmetry is not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b) (autocorrelation lattice vectors); paper: abstract; C-003
- **Would settle it:** indexed SAED at two zone axes with calibrated camera length, compared with a monoclinic model
- **Summary:** Fig. 3(b) is measurably distorted from hexagonal, but no indexing or tilt control establishes a monoclinic phase.

### B-07: Polycrystalline after > 2 min

**Check.** Fig. 3(c) shows a ring with discrete spots on it, around the beam stop: a polycrystalline pattern. There is no scale bar, so the ring spacing cannot be compared with any phase. As written, the claim (polycrystalline) is shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3(c) shows a spotty ring pattern, i.e. polycrystallinity, after longer exposure.

### B-08: Further exposure will make it amorphous

**Check.** No data beyond Fig. 3(c) are shown; the statement extrapolates. The graphene source cited nearby reports amorphisation with dose [C-002], in another material.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.ii, p. 5; C-002
- **Would settle it:** SAED after longer exposure
- **Summary:** An extrapolation with no data beyond Fig. 3(c).

### B-09: Split spots "reminiscent of a super periodic structure"

**Claim (verbatim).** "The inset in Fig. 3(b) shows multiple lobes at each diffraction spot reminiscent of a super periodic structure, confirmed as not relating to the aberration that the TEM setup has." (Sec. IV.ii, p. 6; abstract "possible superlattice")

**Internal evidence.** The inset shows one spot split into three lobes. The main panel shows elongated spots, consistent with splitting in many spots. How the instrumental test was "confirmed" is not described. A superlattice produces additional spots at fractional positions between the fundamental reflections. The paper shows none; it shows only fundamental spots split into closely spaced lobes. The paper's next sentence offers the ordinary reading itself: "breaking down of the crystal into different diffraction planes … grain boundaries … domain formation" (p. 6), i.e. slightly misoriented domains, a mosaic.

**Alternatives.** Mosaic or rotated domains (supported by Fig. 4(d), B-04); bending. Nothing in the paper favours a superlattice over these.

**Standard practice.** Show and index superlattice reflections, with their spacing as a fraction of the fundamental (P-28).

**Strongest reading.** After 1–2 min of beam, diffraction spots split into a few closely spaced lobes, consistent with the onset of domain formation. A superlattice is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b) inset; paper: Sec. IV.ii, p. 6
- **Would settle it:** an SAED pattern with fractional-order reflections indexed, or dark-field images showing whether lobes come from separate domains
- **Summary:** Spot splitting is shown, but split fundamental spots indicate misoriented domains; no superlattice reflection is shown.

### B-10: Ti and Te lines fall relative to O

**Check.** Fig. 5 shows Te Lα falling from ≈ 0.61 to ≈ 0.13 and Ti Kα from ≈ 0.52 to ≈ 0.06 (axis fraction), while O rises from ≈ 0.05 to ≈ 0.17. Cu Kα (8.04 keV) falls less, ≈ 0.29 → 0.17. The statement as written holds. The spectra are not normalised or quantified, and Ti Kα (4.51 keV) overlaps a Te L line; the overlap is from recall, unverified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 5 shows Ti and Te lines falling and O rising after exposure.

### B-11: EDS supports oxide and hydroxide formation

**Claim (verbatim).** "This supports our hypothesis of oxide and hydroxide formation after consistent e-beam exposure." (Sec. IV.iii, p. 6)

**Internal evidence.** EDS gives elemental, not chemical-state, information. It cannot distinguish an oxide or hydroxide of the sample from oxygen in a contamination layer. In Fig. 5 the O rise comes with a larger rise of the ≈ 0.26 keV line, which sits at the C Kα energy (from recall, unverified, see B-05), and of Si. That co-increase is what contamination produces. The paper notes that H cannot be detected (p. 6), so hydroxide specifically cannot be shown by EDS.

**Alternatives.** Carbonaceous/siloxane contamination with adsorbed O; thinning raising the relative weight of the support film.

**Strongest reading.** The oxygen signal in the analysed volume increases relative to Ti and Te after irradiation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Sec. IV.iii, p. 6
- **Would settle it:** EELS O-K and Ti-L2,3 fine structure (or indexed oxide reflections) from the irradiated area
- **Summary:** EDS shows more oxygen, not oxide or hydroxide bonding, and C and Si rise with it.

### B-12: Si peak from detector internal fluorescence

**Claim (verbatim).** "the Silicon peak is due to the internal fluorescence peak due to the detector." (Sec. IV.iii, p. 6)

**Internal evidence.** In Fig. 5 the Si peak (≈ 1.74 keV) is ≈ 0.20 of the axis after exposure and barely visible (≈ 0.01) before. An artefact of the detector scales with the total X-ray count, which is lower after exposure (all specimen lines and Cu K fall, B-10). It cannot grow twenty-fold when counts fall. The paper's own two spectra are inconsistent with the attribution.

**Alternatives.** Si from a contamination layer (siloxane) or from the support.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 (Si peak in the after spectrum only)
- **Would settle it:** EDS from the bare grid/support under the same conditions
- **Summary:** A detector artefact cannot appear only in the spectrum with fewer counts; Fig. 5 is inconsistent with this attribution.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-09 (E-06, E-07, E-13), B-05 (Summary on solvent sensitivity)
- Registry changes made in this phase: B-05 re-marked as not headline (registry note updated)
