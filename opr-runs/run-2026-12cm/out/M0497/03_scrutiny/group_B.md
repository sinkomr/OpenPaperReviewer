# Phase 3: Group B, Low-temperature optics and uniformity

### B-01: hBN reference shows only X0 in reflectance

**Check.** Fig. 1c shows one dip (1.643 eV read from the vector curve). The PL trion (B-04) shows the density is not zero, which the wording 'low' allows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** One dip at 1.643 eV and no second feature.

### B-02: AP and RP in the nitride stack

**Claim (verbatim).** "The SiNx -encapsulated monolayer instead exhibits two ∆R/R resonances: a stronger one at 1.657 eV and a weaker one ∼31 meV below it, which we identify as the RP and AP polaron branches, respectively." (Results, p. 3)

**Internal evidence.** Both dips are visible in Fig. 1c and at all temperatures in Fig. 2a; extracted splittings are 30.9–32.4 meV. The absolute RP energy is 1.657 eV here and 1.660 eV in Supp. Fig. 4a and Note 4, within the 'few meV' systematic the paper states.

**Literature.** Attractive and repulsive polarons with carrier-dependent weight are established [C-014].

**Alternatives.** A second dip from a defect or a separate region is disfavoured by the PL dominance (B-05) and the maps (B-07); no gate sweep tests it.

**Standard practice.** A doping dependence would be the direct test (P-17); it is not required to report the two resonances.

**Strongest reading.** Supported as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two resonances seen at six temperatures, separated by about 31 meV.

### B-03: AP weight shows resident carriers

**Check.** Ground-state absorption at a trion-like resonance needs resident carriers [C-014, C-015]. Optics alone does not give their sign; n-type is taken from the literature on MoSe2 and nitride films.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Absorption by the lower resonance requires carriers; the sign of the charge is assumed.

### B-04: hBN PL: X0 and a weaker trion

**Check.** Read from the vector curves of Fig. 1d: X0 1.640 eV, X− 1.6145 eV, separation 26 meV. Ross et al. report neutral and charged excitons in MoSe2 with a 30 meV binding energy on SiO2 [C-005]. Ref. [33] concerns MoS2 [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read from the figure: 26 meV separation and about a quarter of the height.

### B-05: Nitride stack PL dominated by AP

**Claim (verbatim).** "The emission in the SiNx -capped monolayer is instead dominated by the AP: a single line at 1.6235 eV, with the RP barely visible in log scale at ∼1.655 eV." (Results, p. 3)

**Internal evidence.** Fig. 1d shows the line at ≈1.624 eV and a high-energy feature near 1.657 eV at the noise floor; Supp. Fig. 3a resolves it at all powers.

**Literature.** AP-dominated emission in doped MoSe2 is consistent with [C-005, C-014].

**Alternatives.** Emission from localized states at the AP energy is disfavoured by the linear power dependence (B-10) and by the matching reflectance resonance.

**Standard practice.** Nothing further is needed for an observation.

**Strongest reading.** Supported as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** One strong line in Fig. 1d, at all powers and across the mapped islands.

### B-06: Splitting larger than in hBN

**Check.** 31 > 26 meV. With equal εT the excess follows from the Fermi energy. The paper says 'consistent with', which holds; a different εT in the nitride could contribute (A-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 31 meV against 26 meV, as more carriers would give if εT is equal.

### B-07: AP dominates in several islands

**Check.** Supp. Fig. 2c shows the peak energy between 1.620 and 1.635 eV on all islands, far from the neutral exciton near 1.655 eV. All islands belong to one stack, which the paper states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The map shows emission at the AP energy on every island.

### B-08: Peak-energy window of the map

**Claim (verbatim).** "The peak energy (Supplementary Fig. 2c), lies within 1.625–1.632 eV everywhere" (Supp. Note 2, p. 15)

**Internal evidence.** Supp. Fig. 2c plots E_peak − 1.620 eV on a 0–15 meV scale. Much of the upper left island is at the pale end (about 1–4 meV, i.e. below 1.625 eV), and isolated pixels on the islands reach the dark end (about 14–15 meV). The measured spot is quoted at 1.6235 eV (p. 3).

**Literature.** Not a literature question.

**Alternatives.** The weighted-average energy used in the map may differ from the peak maximum; it would not move the plotted values into the stated window.

**Standard practice.** Quote the range as plotted or its percentiles.

**Strongest reading.** Emission stays at the AP energy, roughly 1.621–1.628 eV for most pixels.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Fig. 2c; Fig. 1d; p. 3
- **Would settle it:** The histogram of fitted peak energies from the map data.
- **Summary:** The colour map has many pixels below 1.625 eV and a few near 1.635 eV; the main spot itself is at 1.6235 eV.

### B-09: Uniform low-temperature linewidth

**Claim (verbatim).** "The low-temperature linewidth is the same over the whole scanned monolayers" (Results, p. 6)

**Internal evidence.** Supp. Fig. 2d (0–20 meV scale) has interior pixels from mid red (≈7–10 meV) to near white (≈15–17 meV), with a systematically broader centre on the lower left island; edge pixels are lower still and probably unreliable.

**Literature.** Not a literature question.

**Alternatives.** Pixel noise explains isolated outliers but not the broader patch.

**Standard practice.** Report a mean and standard deviation.

**Strongest reading.** Widths are typically about 10 meV across the islands; they are not the same everywhere.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Fig. 2d
- **Would settle it:** Mean and spread of the fitted FWHM per island.
- **Summary:** The map shows widths from roughly 7 to 17 meV inside the islands.

### B-10: Power independence

**Check.** Supp. Fig. 3b values span 10.0–10.4 meV; 0.265/0.015 = 17.7. The linear intensity supports a low-excitation regime.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Widths lie in 10.0–10.4 meV and intensity is linear (exponent 0.989 ± 0.068).

### B-11: RP/AP ratio with power

**Claim (verbatim).** "Its integrated intensity is smaller than that of AP by roughly two orders of magnitude at every power investigated, and the ratio does not change appreciably over the range studied." (Supp. Note 3, p. 15)

**Internal evidence.** The inset shows raw spectra whose offset changes with power, and Note 3 says no background was subtracted because it could not be determined reliably. The order of magnitude agrees with the ratio of heights in Supp. Fig. 7 (≈0.002 at 8.7 K).

**Literature.** Not a literature question.

**Alternatives.** Background drift would change an integrated ratio.

**Standard practice.** A ratio with uncertainty for each power (P-11).

**Strongest reading.** RP is at least two orders weaker than AP; constancy of the ratio is not shown quantitatively.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 3 and Note 3
- **Would settle it:** A plot of the background-subtracted RP/AP area against power.
- **Summary:** The inset shows a weak RP on a power-dependent offset; no RP areas or ratios are plotted.

## Group B summary

- Verdicts: 8 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
