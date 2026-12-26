# Group E: Electronic structure and Raman

### E-01: cubic structure is metallic, SOC splits the t2 states

**Check.** Figures are in the SI. Kojima et al. independently compute (PBE) a narrow t2 band at the Fermi level split by SOC into four- and two-fold parts at Γ [C-001]. The 70 meV value is not checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An independent calculation agrees qualitatively.

### E-02: 1.28 eV trigonal splitting explains insulation

**Claim (verbatim).** "This shows a 1.28eV splitting of the triply degenerate T2 states … This significant charge gap explains the observed insulating behavior." (Sec. IV C)

**Internal evidence.** The 1.28 eV is a molecular-fragment result; Fig. 9's caption says the band calculation "captures" it. In Fig. 9 the highest filled bands lie about −0.05 to −0.2 eV and the lowest empty groups about +0.3 to +0.7 eV: an indirect gap of about 0.35 eV and group separations of about 0.5–0.7 eV. Levels near −0.7 and +0.6 eV are 1.3 eV apart but lie on either side of another filled band; without orbital character the T2 parentage cannot be checked. Methods describe the MO calculation as "DFT at the RHF level", which names two different methods.

**Literature.** Kojima et al. find a gap from a 3-in-1-out distortion in the ordered phase, and report transport activation energies of order 0.1 eV [C-001].

**Alternatives.** Correlation (no U) would widen the gap; the measured insulator does not require 1.28 eV.

**Standard practice.** Orbital-projected bands.

**Strongest reading.** A trigonal distortion opens a gap in the calculation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9, Sec. II; C-001
- **Would settle it:** orbital-projected bands and the fragment level diagram.
- **Summary:** A gap opens, but 1.28 eV is not identifiable in Fig. 9.

### E-03: the 600 cm⁻¹ peak is an SOC-split electronic transition

**Claim (verbatim).** "the peak at ν = 600cm−1 (75meV) corresponds to a transition between the pair of electronic energy levels split by spin-orbit coupling" (Sec. IV C)

**Internal evidence.** 600 cm⁻¹ = 74.4 meV. The 70 meV splitting quoted is for the cubic structure (t2 split into four plus two). For the trigonally distorted structure that the paper says is present, Fig. 9 has no filled-to-empty pair within 75 meV: the smallest gap is about 0.35 eV (about 2800 cm⁻¹). An electronic Raman transition from the ground state needs an empty final state. The text's later "uppermost filled states" split by 70 meV would be a transition between two filled states. The SI symmetry analysis concerns the matrix element, not occupancy. The peak is also given as 610 cm⁻¹ elsewhere.

**Literature.** None cited.

**Alternatives.** Two-phonon scattering (twice the 270–300 cm⁻¹ region is 540–600 cm⁻¹); luminescence (a laser-line or resonance test would tell); a vibration of an impurity phase. A many-electron (multiplet) excitation of the cluster, which band energies do not show. None tested.

**Standard practice.** A second excitation wavelength and polarisation analysis (P-20).

**Strongest reading.** A strong, temperature-dependent band near 605 cm⁻¹ exists; its origin is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9, Fig. 5, Sec. IV C
- **Would settle it:** excitation-wavelength dependence and a calculated level scheme containing an empty state 75 meV above a filled one.
- **Summary:** The paper's own distorted-structure bands contain no electronic excitation at this energy.

### E-04: 510 and 710 cm⁻¹ are phonon sidebands

**Claim (verbatim).** "The modes at ν = 510cm−1 and ν = 710cm−1 then correspond to sidebands from this electronic transition coupled to a low-energy, ν = 100cm−1 phonon mode." (Sec. IV C)

**Internal evidence.** 510 = 610 − 100 requires absorbing an existing 100 cm⁻¹ phonon (100 cm⁻¹ = 144 K). At 4 K nominal, or about 14 K with the stated heating, the occupation is 1/(exp(144/14) − 1) ≈ 3×10⁻⁵. Fig. 5 shows the band near 505 cm⁻¹ strong at 4 K and clearly stronger in height above background than the 710 cm⁻¹ band, the reverse of what this assignment needs (P-19). No 100 cm⁻¹ mode is shown.

**Literature.** None cited.

**Alternatives.** A separate excitation or multiphonon feature.

**Standard practice.** Compare sideband intensities with the Bose factor.

**Strongest reading.** 710 cm⁻¹ could be a combination with a 100 cm⁻¹ mode; the 505 cm⁻¹ band cannot be a phonon-annihilation sideband.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Would settle it:** anti-Stokes spectra and a different assignment for the 505 cm⁻¹ band.
- **Summary:** A lower sideband needing a thermal phonon is strong at 4 K.

### E-05: the calculations quantitatively reinforce the PDF structure

**Claim (verbatim).** "this analysis quantitatively reinforces the picture of the local structure … as the alignment of the structure in the calculations to that extracted from the PDF experiments was key" (Sec. IV C)

**Internal evidence.** No distortion amplitude is extracted from the PDF data (Fig. 6 uses manual displacements). Sec. IV C says the solid-state structure was "chosen to match the magnitude of the trigonal distortion predicted by the molecular fragment calculation", and Fig. 9 calls it "theoretical". So the amplitude is not shown to be tied to the PDF data; the trigonal symmetry is ("Our measurements show a local trigonal symmetry breaking", Sec. IV C). The Raman assignments they are meant to reproduce fail (E-03, E-04).

**Literature.** None.

**Alternatives.** A calculation with a trigonal distortion opens a gap regardless of whether the sample has exactly this one.

**Standard practice.** Use the refined experimental coordinates (P-7).

**Strongest reading.** Calculations show a trigonal distortion would open a gap, which is compatible with the insulating behaviour.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Sec. IV C, Fig. 9 caption, Fig. 6
- **Would settle it:** calculations on coordinates refined from the PDF data.
- **Summary:** Only the distortion's symmetry is shown to come from experiment; no quantitative comparison with PDF data is made.

### E-06: sharp peaks imply degeneracy lifting, not disorder

**Claim (verbatim).** "the presence of sharp peaks at 210cm−1 and 270cm−1 suggests that the broadening seen in other excitations is not due to simple structural disorder" (Sec. III)

**Internal evidence.** Sharp and broad modes coexist in Fig. 5. No mode assignment or splitting count is given; fits are in the SI.

**Literature.** None.

**Alternatives.** Disorder and anharmonicity broaden modes unequally according to which atoms move, so sharp modes do not exclude them.

**Standard practice.** Mode assignment with polarisation and a phonon calculation.

**Strongest reading.** Some modes are broader than others.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** polarised spectra with calculated mode eigenvectors.
- **Summary:** Selective sharpness does not exclude disorder.

### E-07: phonon modes change across the transition

**Claim (verbatim).** "A change in the distribution of … distances at r = 4.6Å and to the phonon modes seen through Raman spectroscopy across the phase transition temperature further corroborate this structural model." (Sec. V)

**Internal evidence.** Sec. III says the peak shape "does not distinctly change as a function of temperature, further supporting the conclusion that we did not observe a simple structural phase transition". Fig. 5 spectra at 80, 90, 110 and 140 K (about 90–150 K with heating) show the same modes with smooth intensity change. No fit results are shown in the main text.

Against a flat contradiction: Sec. IV C says some modes remain narrow "while others broaden", and the bands above 500 cm⁻¹ change intensity strongly; the Sec. III remark concerns peak shape.

**Literature.** None.

**Alternatives.** Smooth thermal evolution explains what is visible.

**Standard practice.** Frequencies and widths against temperature with points around Tc (P-4).

**Strongest reading.** Intensities and widths vary with temperature; no change at 93 K is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. III, IV C, Fig. 5, Sec. V
- **Would settle it:** fitted mode parameters on a fine temperature grid through 93 K.
- **Summary:** Spectra vary with temperature, but smoothly; no change tied to 93 K is shown.

### E-08: phonon range agrees with cubic calculations

**Check.** No phonon calculation is shown or described. Kojima et al.'s harmonic calculation for the cubic structure has imaginary branches [C-001], which this claim does not discuss.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** the calculated phonon spectrum.
- **Summary:** The calculation referred to is not in the material.

### E-09: computation and Raman corroborate the electronic structure

**Claim (verbatim).** "A multi-modal computational approach, combined with Raman measurements of Nb4Se4I4, gives further corroborating information about its electronic structure." (Abstract)

**Internal evidence.** The calculations give a metal for the cubic cell and a gap for a trigonally distorted one (E-01, E-02), in line with the measured insulating behaviour. The link to Raman rests on the assignments that fail or are not established (E-03, E-04), and the distortion used is theoretical (E-05).

**Literature.** Kojima et al. reach the same qualitative picture: cubic flat-band metal, gapped when the tetrahedra distort [C-001].

**Alternatives.** Any sizeable symmetry-lowering distortion opens a gap, so insulation does not select this one.

**Standard practice.** Quantitative agreement between a calculated and a measured excitation (P-7).

**Strongest reading.** Calculations show that distorting the tetrahedra can account for insulating behaviour.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, 9; C-001
- **Would settle it:** a measured excitation reproduced by a calculation on measured coordinates.
- **Summary:** A gap from distortion is corroborated; the Raman link is not.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
