# Phase 3: Group B: PL maps and spectra

### B-01: PL intensity gradient

**Claim (verbatim).** "There is a gradual decrease in intensity in the bottom region, with a continuous gradient over a relatively short distance of 15 µm." (Results, p. 4, Fig. 2a; abstract sentence 5)

**Internal evidence.** Fig. 2a: median A-exciton intensity 195 counts in the top third and 148 in the bottom third (read here), a drop of about 25 %. Bottom-left (160) differs from bottom-right (138), so the gradient is not purely vertical.

**Literature.** Non-uniform PL within CVD flakes is known; Kim et al. report it in sulfur-poor growths [C-005].

**Alternatives.** Focus tilt across the flake or drift during the map could produce an intensity slope; no reflected-light or Si-peak reference is shown. The differing Raman mode separation (Fig. 3c) argues against a purely optical cause for the spectral changes as a whole.

**Standard practice.** One flake, no repeat or rotated scan (P-6, P-17). These limit generality, not the observation on this flake.

**Strongest reading.** As written, for the one flake shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** The A-exciton map shows a clear monotonic-looking decrease toward the bottom edge in the one flake shown.

### B-02: Which component dominates

**Claim (verbatim).** "PL is dominated by A exciton in the pristine region, while A- trions are dominant in the defective region." (Results, p. 4, Fig. 2b)

**Internal evidence.** Colour-matching Fig. 2b gives a median A−/A ratio of 0.70 (top third) and 0.87 (bottom third); only about 30 % of bottom-third pixels exceed 1. A rise is shown; dominance of the trion in the defective region is not. Fig. 2e (height ratio 1.77) is above the top of the map's colour scale (1.4).

**Literature.** Trion weight growing with electron density is established [C-003][C-004].

**Alternatives.** If the map plots area ratios rather than heights, the values would differ, because the trion peak is broader. The paper does not say which; an area ratio would be larger than a height ratio, and Fig. 2d/e heights (0.54, 1.77) show the two spectra span more than the map medians either way.

**Standard practice.** State the ratio definition and region averages (P-18).

**Strongest reading.** The trion-to-exciton ratio is higher, by about a quarter, in the lower part of the flake.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; paper: Fig. 2d,e
- **Would settle it:** Region-averaged ratios (height and area) with uncertainties, from the fit results.
- **Summary:** The ratio map has a median below 1 in the bottom third.

### B-03: A-exciton red shift and gap narrowing

**Claim (verbatim).** "The energy of the A exciton is mapped in Fig. 2c). This demonstrates a red shift in the bottom region, indicating bandgap narrowing." (Results, p. 4, Fig. 2c)

**Internal evidence.** Fig. 2c: medians 1.8301 eV (top) and 1.8267 eV (bottom), a 3 meV red shift (5 meV bottom-left, 2.5 meV bottom-right). The "characteristic" spectra of Fig. 2d,e show the opposite sign, about 12 meV blue (B-04).

**Literature.** Under electron doping the neutral exciton blue-shifts while the trion stays nearly fixed [C-003]. An A-exciton position is the gap minus the binding energy, both of which depend on doping and screening, so it does not measure the gap.

**Alternatives.** Tensile strain (C-01); fit covariance between overlapping A and A− peaks, which can move the A centre by more than 3 meV; heating at 10 mW.

**Standard practice.** Uncertainties on a 3 meV shift from a three-peak fit are needed (P-3).

**Strongest reading.** The fitted A energy is a few meV lower, in the median, toward the bottom edge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; paper: Fig. 2d,e; C-003
- **Would settle it:** Fit uncertainties and region-averaged A and A− energies; a reflectance measurement for the optical gap.
- **Summary:** A red shift of a few meV is mapped; gap narrowing does not follow.

### B-04: Are the example spectra characteristic

**Claim (verbatim).** "Fig. 2d) and 2e) show characteristic PL spectra from opposite sides of the gradient" (Results, p. 4, Fig. 2d,e)

**Internal evidence.** Read from Fig. 2d/e: A height 201 → 97 counts, but the map medians are 195 → 148. The defective value, 97, sits at or just under the floor of the map's scale (100), which only about 1.5 % of bottom-third pixels reach. A−/A height ratio 0.54 → 1.77, against map medians 0.70 → 0.87; only about 4 % of bottom-third pixels reach 1.38 or more. A energy 1.821 → 1.833 eV (blue shift), while the map and text give a red shift. Trion 1.782 → 1.796 eV.

**Literature.** A blue shift of A with more electrons would match [C-003], so the spectra and the maps cannot both support the text.

**Alternatives.** Spectra taken from extreme pixels, or from different points than the labels suggest, or swapped labels for energy. The paper does not give the positions.

**Standard practice.** State how examples were chosen (P-18).

**Strongest reading.** Some pixels show the contrast of Fig. 2d,e; they are not typical of the two regions.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a-e
- **Would settle it:** Replace with region-averaged spectra, or state which pixels were chosen and why.
- **Summary:** Fig. 2d,e disagree with the maps in size and, for the energy, in sign.

### B-05: Trion binding energy

**Claim (verbatim).** "The A- trion binding energy is estimated from the energy separation between the A- trion and the A exciton as Eb,A- ≈ 40 meV." (Results, p. 4)

**Internal evidence.** Splitting read from Fig. 2d, 39 meV; from 2e, 37 meV.

**Literature.** The splitting is the trion binding energy plus the Fermi energy; Mak et al. obtain 18.0±1.5 meV in the zero-density limit [C-003]. Larger values are reported as apparent splittings in doped samples.

**Alternatives.** Fit constraints can fix the splitting.

**Standard practice.** Call it the splitting, or extrapolate (P-21).

**Strongest reading.** The fitted trion–exciton splitting is about 40 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d,e; C-003
- **Would settle it:** Extrapolate the splitting to zero carrier density.
- **Summary:** The splitting is 37–39 meV; it equals the binding energy only at zero doping.

### B-06: Exciton binding energy of 140 meV

**Claim (verbatim).** "This gives the exciton quasiparticles a large binding energy of Eb ≈ 140 meV, making them stable at room temperature." (Results, p. 4)

**Internal evidence.** Asserted. The preceding sentence derives it from valence-band spin-orbit splitting, which sets the A–B separation, not the binding energy; the binding comes from Coulomb interaction with weak 2D screening (as the Introduction itself says).

**Literature.** Klots et al. find E_bind ≥ 570 meV for suspended monolayer MoS2 [C-008]. A substrate lowers it, so this does not fix the value on SiO2.

**Alternatives.** Not applicable.

**Standard practice.** Cite it (P-12). Nothing downstream uses it.

**Strongest reading.** Excitons in monolayer MoS2 are stable at room temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-008
- **Would settle it:** Cite a measured value for MoS2 on SiO2, or remove the number.
- **Summary:** No source or measurement is given, the causal link to spin-orbit splitting is wrong, and suspended samples give at least 570 meV.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
