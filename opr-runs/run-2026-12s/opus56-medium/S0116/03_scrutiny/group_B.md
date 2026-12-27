# Group B: Static ARPES and resonant photoemission

### B-01: p-type valence band

**Check.** Fig. 1d shows two hole-like branches reaching the Fermi level near ±0.2 Å⁻¹. Refs. [18] and [35] also report hole-type carriers [C-001, C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Bands reach the Fermi level on both sides of the zone centre in Fig. 1d, as expected for this p-type compound.

### B-02: Polarization dependence

**Check.** The arrowed branches are clear in Fig. 1d and not resolved in Fig. 1c. The two panels have different energy ranges and grey scales, which limits the comparison. The paper reads this as a matrix-element effect, which is the standard reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The arrowed branches are clear in the s-polarized panel and not resolved in the p-polarized one.

### B-03: Spectral-weight transfer in the FM valence band

**Claim (verbatim).** "With the intake of H+, we observe a transfer of spectral weight from EB =8.5 eV towards the bands next to the Fermi level and at the proximity of the Mn 3d band" (Sec. III, p. 2; Fig. 1e-g)

**Internal evidence.** The curves in Fig. 1g are vector graphics and were read out directly. Relative to the as-grown crystal, the hydrogenated curve holds about 12% more area between 0 and -3 eV, about 5% more between -3.8 and -6 eV, and about 10% less between -6 and -12 eV. The difference is therefore real as plotted, and has the sign stated. No uncertainty is given, no normalization is described, and one crystal of each kind is shown. The as-grown map (Fig. 1e) is visibly noisier than the hydrogenated one.

**Literature.** Quantitative use of photoemission intensity has to allow for matrix elements and for the background of inelastically scattered electrons [C-008].

**Alternatives.** (1) A different inelastic background or a different normalization between two cleaves tilts one curve against the other and gives gain at one end and loss at the other, as seen. (2) A small difference in alignment or in the averaged momentum range changes the weights. (3) Another region or termination of the crystal. (4) A real change caused by hydrogen. Nothing shown separates them. The AFM pair in Fig. 4b does show gains at the same two energies, V1 and V2, which favours (4), but it also shows a loss near -2.4 eV where the FM pair shows a gain.

**Standard practice.** A difference of this size is normally shown to exceed the variation between cleaves and between spots of untreated crystals (P-3, P-13). The claim needs that comparison. Raw spectra would be good to have.

**Strongest reading.** After an unstated normalization, the k-integrated valence band of one hydrogenated FM crystal differs from that of one as-grown crystal by about 10%, with relatively more weight above -3 eV and less near -8.5 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1e-g, p. 3; Fig. 4a,b, p. 6; C-008
- **Would settle it:** The same difference spectrum for several cleaves and spots of untreated and treated crystals, with the normalization stated.
- **Summary:** A 10% difference between one pair of normalized spectra is shown; that it is a transfer caused by hydrogen needs repeats and the normalization.

### B-04: Zero sum of the difference areas

**Claim (verbatim).** "The total sum of the areas below the integrated profiles equals zero (A1 + A2 + A3 = 0), indicating the conservation of the total spectral weight in the specific region of the Brillouin zone." (Sec. III, p. 2; Fig. 1g)

**Internal evidence.** From the plotted curves the total areas of the two spectra agree to 0.3% between 0.5 and -12 eV. Photocurrents from two separately cleaved crystals do not normally agree that closely without being scaled.

**Literature.** No source is cited.

**Alternatives.** If the spectra were scaled to equal area, which is common, the sum is zero by construction. The paper does not say whether they were.

**Standard practice.** State the normalization, and use one that does not depend on the quantity being tested, such as photon flux or a core level (P-5).

**Strongest reading.** The two plotted spectra have equal areas to within 0.3%.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g, p. 3; Sec. III, p. 2
- **Would settle it:** The normalization procedure, and the sum obtained with spectra scaled to photon flux.
- **Summary:** Two curves normalized to equal area give a zero-sum difference whatever the physics; the normalization is not stated.

### B-05: No band shift on hydrogenation

**Claim (verbatim).** "the valance band remains intact with respect to the Fermi level EF , with no evident shift in the band positions" (Sec. III, p. 2; Fig. 1e-g)

**Internal evidence.** The Mn 3d peak stays at -3.2 eV in Fig. 1g. The comparison is made on a 12 eV scale and no limit on the shift is quoted. In Fig. 4a the hydrogenated FM curve lies above the as-grown one through the Fermi edge.

**Literature.** Ref. [18] reports that hydrogen lowers the hole density while the crystal stays p-type [C-001], so some shift is expected.

**Alternatives.** A shift too small to see. For a parabolic band with an assumed mass of 0.3 electron masses, the Fermi energy is about 0.06 eV at 1e19 holes per cm³ and 0.26 eV at 1e20, so halving the density moves the band by about 0.02 to 0.10 eV. This is an estimate with an assumed mass and density.

**Standard practice.** A null result needs a stated detection limit (P-14).

**Strongest reading.** No shift larger than roughly 0.1 eV is visible in the FM pair.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e-g, p. 3; Fig. 4a, p. 6; C-001
- **Would settle it:** Momentum-resolved fits of the band positions near the Fermi level at 25 eV for both crystals, with uncertainties.
- **Summary:** No large shift is visible, but no upper limit is given, and the expected shift may be only tens of meV.

### B-06: Pinned chemical potential

**Claim (verbatim).** "H+ is distributed into the bulk and thus, no macroscopic field is built up at the surface, keeping the chemical potential pinned" (Sec. III, p. 2)

**Internal evidence.** The argument is that without surface band bending there is no shift. Band bending and bulk doping are separate effects: electrons added uniformly fill holes and raise the Fermi level relative to the bands with no surface field at all. The paper itself says, earlier in the same paragraph, that hydrogen donates electrons.

**Literature.** Ref. [26], the source of the hydrogenation protocol, reports that hydrogen in the bulk of Bi2Te3 shifts the Fermi level from the valence band to the conduction band [C-002]. Ref. [18] reports a lower hole density in hydrogenated MnSb2Te4 [C-001].

**Alternatives.** The shift is below the detection limit (B-05); the cleaved surface holds less hydrogen than the bulk; the dose was small. Any of these would explain the observation, and none is tested.

**Standard practice.** Hall carrier density on the same crystals, before and after treatment.

**Strongest reading.** No shift was resolved. The reason is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 2; C-001; C-002
- **Would settle it:** Hall density and Fermi wavevector measured on the same crystals before and after hydrogenation.
- **Summary:** Donors spread through the bulk move the chemical potential without any surface field; ref. [26] reports exactly that for hydrogen.

### B-07: Direction of the doping shift

**Claim (verbatim).** "manifesting as a rigid shift of the bands toward lower binding energies" (Sec. III, p. 2)

**Internal evidence.** The sentence describes electron doping. Adding electrons raises the Fermi level relative to the bands, so binding energies measured from the Fermi level increase.

**Literature.** Ref. [26] finds the Fermi level "upshifted into the BCB" on hydrogenation [C-002], which is a shift of the bands to higher binding energy.

**Alternatives.** A slip of wording is the simplest explanation.

**Standard practice.** Not applicable.

**Strongest reading.** Electron doping would shift the bands rigidly toward higher binding energy.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 2; C-002
- **Would settle it:** Correcting the sign, and confirming that the search for a shift was made in the right direction.
- **Summary:** Electron doping raises the Fermi level, so occupied bands move to higher, not lower, binding energy.

### B-08: Mn 3d partial density of states

**Claim (verbatim).** "revealing two main components, namely at 0.5 eV and 3.2 eV below EF , and a broad feature in the range between -6 eV and -9 eV of binding energies" (Sec. III, p. 3; Fig. 2a)

**Internal evidence.** Fig. 2a shows a strong resonance at -3.2 eV, a weaker feature near -0.4 to -0.5 eV and a broad shoulder from about -6 to -9 eV.

**Literature.** The -3.2 eV peak agrees with the flat band in Fig. 1e.

**Alternatives.** Part of the broad feature may be Auger emission, which appears above threshold at constant kinetic energy. This does not affect the two main peaks.

**Standard practice.** An on-minus-off difference spectrum would be good to have.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, p. 3
- **Summary:** On resonance near 640 eV, Fig. 2a shows a strong peak at -3.2 eV, a weaker one near -0.5 eV and a broad shoulder.

### B-09: Affected bands are Mn 3d related

**Claim (verbatim).** "it is now clear that the bands affected by hydrogen are the ones related to the Mn 3d states" (Sec. III, p. 3)

**Internal evidence.** Resonant spectra are shown for the as-grown FM crystal only, so the change in Mn 3d weight was not measured. The strongest Mn 3d feature, at -3.2 eV, is unchanged, as the paper says. The gain in Fig. 1g is spread from 0 to about -2.8 eV and is large near -1.5 to -2 eV, where Fig. 2a has no Mn 3d peak.

**Literature.** Calculations in ref. [9] find that, when Mn sits on Sb sites, Te p states dominate the change in the density of states near the valence band maximum [C-003]. The paper itself says that Te and Sb p states dominate the bands near the Fermi level (p. 2).

**Alternatives.** A change in Te 5p or Sb 5p weight at the same energies; a background difference (B-03).

**Standard practice.** Resonant and off-resonant spectra of the hydrogenated crystal (P-3). The claim needs them.

**Strongest reading.** The energies at which the spectra differ include two regions where Mn 3d weight is present.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g, p. 3; Fig. 2, p. 3; C-003
- **Would settle it:** Resonant photoemission at the Mn L3 edge on the hydrogenated crystal.
- **Summary:** The match is only in energy, the strongest Mn 3d peak does not change, and no resonant data exist for hydrogenated crystals.

### B-10: Local charge density inferred from the valence band

**Claim (verbatim).** "This suggests that hydrogenation modifies locally the charge density around specific lattice sites, altering the hybridization between the Mn 3d and the Te/Sb p orbitals." (Sec. III, p. 2)

**Internal evidence.** The inference follows from the zero sum of the areas (B-04). A momentum-integrated valence spectrum at one photon energy does not say which site has changed.

**Literature.** No source is cited.

**Alternatives.** As in B-03; also a uniform change in occupation.

**Standard practice.** Site-specific evidence comes from core levels, resonant spectra or calculation. The core levels are judged in D-02 to D-06.

**Strongest reading.** The valence spectrum is compatible with a change in hybridization. It does not show one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 2; Fig. 1g, p. 3
- **Would settle it:** A calculation of the valence spectrum with hydrogen at candidate sites, compared with resonant spectra of both crystals.
- **Summary:** A k-integrated valence spectrum carries no information on lattice site, and the zero-sum argument behind it is not independent.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05, B-08
- Registry changes made in this phase: none
