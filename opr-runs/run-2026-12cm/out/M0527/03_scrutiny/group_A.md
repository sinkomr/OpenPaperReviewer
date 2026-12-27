# Phase 3: Group A, Samples and structural characterisation

### A-01: Dose range

**Check.** The recipe (30 keV Ga+, Si(100), beam currents, defocused 3 µm spot on a 186 nm raster) is given. Figs. 3 and 4 show nothing below about 5.5×10^12 cm^-2, so the stated lower end has no data shown. No dose calibration uncertainty is given beyond the Faraday-cup check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Implantation recipe is stated; measured data begin near 5×10^12, not 2×10^12.

### A-02: Ga depth

**Check.** Fig. 2f shows the Ga trace falling to baseline near −70 nm with its maximum near 20 nm depth. This fits the expected range of 30 keV Ga in Si and the 60 nm a-Si layer drawn in Fig. 8b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The Fig. 2f profile shows Ga confined to about 70 nm.

### A-03: CBED verification

**Check.** This paper shows TEM contrast only (Fig. 2b). The companion preprint [C-001], Fig. 1b,c, shows diffuse rings in the surface layer and spots below it for a 5×10^15 cm^-2 lamella. That is a different dose from the 4×10^16 lamella of Fig. 2, and the paper should point to it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No pattern is shown here, but the companion preprint shows it for a 5×10^15 lamella.

### A-04: Literature critical dose

**Claim (verbatim).** "This coincides well with the critical dose near 1014 cm−2 reported for complete amorphization using similar energy ions [45]" (§III)

**Assessment.** Tamura et al. [C-013] is reached as a bibliographic record only, so neither the ion energy nor the dose it reports was checked. Reviewer estimate (calculation): a critical damage energy density of about 10 eV/atom, reported for Ar in Si [C-008], is 5×10^23 eV/cm^3; a 30 keV Ga ion putting about 20 keV into nuclear collisions over about 40 nm (assumed, recalled) gives 5×10^9 eV/cm per ion; the ratio is 1×10^14 cm^-2. This is consistent to a factor of a few and does not verify the citation.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-013
- **Would settle it:** The full text of Ref. 45, or a SRIM calculation plus TEM at 1–2×10^14 cm^-2.
- **Summary:** Ref. 45 could not be read; the order of magnitude is physically reasonable.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
