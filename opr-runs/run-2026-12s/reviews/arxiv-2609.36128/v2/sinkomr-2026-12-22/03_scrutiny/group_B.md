# Group B: optical bands

### B-01: two PL bands

**Check.** Fig. 2a shows a strong band near 1.46 eV (with fringes) and a weak broad one near 2.05 eV, well below the 1.74 eV absorption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly visible.

### B-02: reproduction across labs

**Check.** The evidence is only in Supplementary Fig. 4a, not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.7
- **Would settle it:** the supplement, with sample count.
- **Summary:** Evidence not supplied.

### B-03: Fabry-Perot fringes

**Check.** Fringes are visible in Figs. 2a, 3c and 4a; the thickness and k-space tests are only in the supplement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.7
- **Would settle it:** the thickness-dependent data.
- **Summary:** Evidence not supplied.

### B-04: PLE follows the bright exciton

**Check.** The PLE points follow alpha from 1.59 to 1.82 eV and peak near 1.73 eV (Fig. 2a). The range stops above 1.56 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible agreement over the measured range.

### B-05: dark exciton at 1.56 eV

**Claim (verbatim).** "The photoluminescence (PL), absorption (𝛼), and photoluminescence excitation (PLE) measurements identify a spin-forbidden dark exciton at 1.56 eV." (p.4)

**Internal evidence.** No spectrum shows a line or edge at 1.56 eV. The value is the midpoint (1.46 + 1.66)/2 = 1.56 eV of the emission band and the Delta-alpha lobe (p.9: the shifts "locate" it). PLE starts at 1.59 eV and peaks at 1.74 eV, so it carries no information on 1.56 eV. No uncertainty is given.

**Literature.** In exciton-magnon spectroscopy the reference is normally the zero-magnon line (C-004). None is reported here.

**Alternatives.** Two unrelated features (a relaxed or localised emission, and a temperature-induced low-energy tail of the 1.74 eV peak) have a midpoint too (P-4).

**Standard practice.** An independent location of the pure exciton (P-12).

**Strongest reading.** If the two features are a magnon-sideband pair, their midpoint puts the parent state near 1.56 eV.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p.9, Fig. 2a, Fig. 3c; C-004
- **Would settle it:** detection of the zero-magnon (magnetic-dipole or weak defect-activated) line, or hot bands tying both features to one energy.
- **Summary:** 1.56 eV is the midpoint of two features whose pairing is what needs proof.

### B-06: 1.66 eV difference feature

**Check.** Fig. 3b shows a positive lobe near 1.66 eV (±0.02) growing with temperature, next to a larger negative lobe at 1.73 eV. It is a difference of two spectra of a broadening peak, so its position is not that of a separate band.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The difference feature is present as described.

### B-07: exciton-magnon absorption observed

**Claim (verbatim).** "Here, we report exciton-magnon emission and absorption: optical sidebands from a spin-forbidden dark exciton" (Abstract, absorption part)

**Internal evidence.** The only evidence is Delta-alpha (Fig. 3b). Fig. 3a shows the 1.74 eV peak losing height (3.4e3 to about 2.4e3 cm^-1) and broadening on the low side; a difference spectrum of that change has a positive wing below the peak whether or not a new band exists. No decomposition of alpha(T) into peak plus sideband is shown, and no 15 K absorption sideband is shown. On the paper's own mechanism, exciton plus magnon creation needs no thermal magnon and is present at T = 0, yet the chosen observable subtracts the low-temperature spectrum, and it keeps growing to 300 K, above TN where the emission it is paired with has nearly gone.

**Literature.** In a later study using this mechanism, the "cold" sideband, present at low temperature, lies on the high-energy side of the zero-magnon line (C-004); by energy conservation that side is exciton plus magnon creation. References 38 and 51, cited for thermal growth, were not opened.

**Alternatives.** Phonon broadening and a shift of the bright exciton (the paper says the high edge is unchanged but does not fit it; it says on p.14 that a tail contribution "cannot be excluded", but its conclusions then report the sideband without that reservation); thermally activated phonon-assisted absorption. Neither is excluded (P-4, P-5).

**Standard practice.** Lineshape decomposition and a non-magnetic or high-temperature reference (P-3, P-5).

**Strongest reading.** Spectral weight moves from the 1.74 eV peak to lower energy on heating.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Fig. 3a,b; p.9; p.14; C-004
- **Would settle it:** fits of alpha(T) with a broadening, shifting bright exciton, showing a residual that needs a separate band and has a magnetic temperature dependence.
- **Summary:** A broadening bright exciton can give the difference feature; no decomposition excludes it.

### B-08: mirror-image sidebands

**Claim (verbatim).** "Photoluminescence (PL) and absorption reveal mirror-image sidebands, Stokes-shifted in emission and anti-Stokes-shifted in absorption, symmetric about the dark exciton" (Abstract)

**Internal evidence.** Symmetry of the centres about 1.56 eV follows from choosing 1.56 eV as their midpoint (B-05), so it is not a test. The testable part is the shape, and Fig. 3c does not show it: the mirrored PL has two maxima (about +75 and +120 meV) and weight beyond +250 meV; Delta-alpha is one noisy lobe that drops to zero near +135 meV. Where the mirrored PL is about 0.5 near +155 meV, Delta-alpha is zero. The high-energy end of Delta-alpha is where it crosses into the negative lobe of the bright exciton (Fig. 3b), not an edge of a sideband. The two are also at 14 K and 300 K.

**Literature.** Not needed.

**Alternatives.** Coincidence of two broad features after choosing the mirror energy.

**Standard practice.** Overlay after independently fixing the mirror energy, same temperature (P-12).

**Strongest reading.** The rising sides of Delta-alpha and mirrored PL roughly overlap between 0 and +100 meV. Above that, Delta-alpha is the net of any gain and the loss of the bright peak (Fig. 3b, p.9), so a mirror-image sideband could be hidden there. The figure therefore neither shows nor excludes the mirror shape.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 3c, p.9
- **Would settle it:** the absorption sideband isolated at low temperature and compared with the emission about a measured zero-magnon energy.
- **Summary:** Shapes agree only on one flank; the symmetry of centres is by construction.

### B-09: PL band is an exciton-magnon emission sideband

**Claim (verbatim).** "Our key experimental observation is a pair of exchange-mediated exciton-magnon sidebands from the spin-forbidden dark exciton: a Stokes-shifted PL band (1.46 eV)" (p.13, emission part)

**Internal evidence.** The paper's support is: the energy shift and lineshape (C-04), the temperature law (D-03), field independence (D-06), power law (D-09) and exclusion of other mechanisms (D-11, D-12). The lineshape model needs a free reference energy and covers part of the band; the temperature law disagrees with the data; the other three tests do not discriminate. What remains: a broad emission far below the bright absorption whose intensity depends strongly on temperature.

**Literature.** Magnon sidebands of Mn2+ emission are well documented (C-001), usually with resolved structure referred to sharp exciton lines.

**Alternatives.** Franck-Condon emission from a Mn2+ d state or self-trapped exciton; defect or impurity emission; phonon-assisted emission from the dark state. None is excluded by measurement (P-4).

**Standard practice.** Time-resolved lifetime, a zero-magnon line, excitation-independent shape, comparison with a non-magnetic or diluted analogue (P-3).

**Strongest reading.** The band lies far below the bright exciton, changes slope at TN, and behaves unlike the 2.05 eV band (Fig. 4b,d), so an exciton-magnon origin is a reasonable hypothesis. These facts link the intensity to magnetism without identifying the radiative process.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-05, D-12
- **Basis:** paper: Figs. 3c, 4; C-001
- **Would settle it:** high-field or uniaxial tuning together with time-resolved PL, or a zero-magnon line with a magnon progression.
- **Summary:** Each discriminating test offered is inconclusive or disagrees; the assignment remains a hypothesis.

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 4 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-05, B-09
- Registry changes made in this phase: none
