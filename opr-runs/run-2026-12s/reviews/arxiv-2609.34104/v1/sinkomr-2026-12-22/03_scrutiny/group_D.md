# Phase 3: Group D, Site-resolved localization

### D-01: No significant localization at 2.3°

**Claim (verbatim).** "we do not observe any significant localization either in the GW-BSE calculations or experiments despite the presence of three exciton peaks I-III" (p. 10)

**Internal evidence.** Fig. 4b peak I: density ≈1100 with the hole at AA against ≈450 and ≈400 at the Bernal sites, so a contrast of about 0.6. The Fig. 4e theory point at area ratio 2.8 carries a degree of localization of about 0.55. Fig. 4d shows nearly equal WSe2 intensity at the three sites. Three peaks are not seen in GW-BSE at 2.3° (C-04).

**Literature.** Ref. 12 (preprint) reports a single WSe2 A peak in its large-twist device [C-005].

**Alternatives.** Flat experimental contrast is also what delocalization of the loss signal gives (C-01).

**Standard practice.** A stated threshold for 'significant' is needed.

**Strongest reading.** At 2.3° the calculated site dependence is much weaker than at 0° but present; measured contrast is small.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b,d,e; Fig. 3b
- **Would settle it:** One localization metric with uncertainty, computed identically for both angles in theory and experiment.
- **Summary:** Localization is weaker at 2.3°, but the paper's own theory metric there is about 0.55, not zero.

### D-02: Strained 0°: WSe2 peaks localized at AA

**Claim (verbatim).** "Both peak I and II+III are localized at the AA sites (Fig 4c) which can be visualized by the blue shaded regions that represent the additional peak intensities at the AA sites" (p. 10)

**Internal evidence.** In Fig. 4c the AA curve exceeds the Bernal curves at 1.67 and about 1.75 eV, and also from 1.9 to 2.3 eV including the broad higher band. About 10 sites (2.5 cells) are averaged; no error bars or site-to-site scatter are shown. Raw spectra and background subtraction are in Figs. S17–S19.

**Alternatives.** A broad excess can come from the heavier AA columns (more elastic scattering and a different collected fraction), local thickness, or background subtraction. Nothing in the main text excludes these.

**Standard practice.** Normalization by a reference window or zero-loss intensity (P-25), and uncertainty across sites (P-20).

**Strongest reading.** In this region, the low-loss intensity is higher at AA than at Bernal sites, including at the WSe2 exciton energies.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Zero-loss-normalized site spectra with site-to-site errors, from more cells and a second region.
- **Summary:** AA spectra are stronger, but over almost the whole range, so exciton-specific localization is not isolated.

### D-03: Bernal intensity means weaker localization

**Claim (verbatim).** "However, there are also significant intensities of peak I-III at the Bernal sites, which suggests that there is a lower extent of exciton localization." (p. 10)

**Internal evidence.** Fig. 4c shows Bernal intensity at about two thirds to three quarters of AA.

**Literature.** Delocalization is at least about 1 nm [C-001] and can reach ~10 nm without aperture restriction [C-003].

**Alternatives.** Delocalized inelastic scattering, probe tails, drift and mask misregistration all put AA signal into Bernal masks; none is quantified. The calculation compared with it does not include the measurement's response.

**Strongest reading.** Measured contrast is lower than the calculated wavefunction contrast, for reasons not separated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-001; C-003
- **Would settle it:** A forward simulation of the EELS signal with the measured response, applied to the calculated excitons.
- **Summary:** Delocalization and background could put AA signal at Bernal sites; neither is quantified, so weaker localization is not shown.

### D-04: Unstrained region: 15% less Bernal intensity

**Claim (verbatim).** "The intensity at the Bernal sites reduces slightly (by approximately 15%) in the absence of external strain (Fig S20)." (p. 10)

**Internal evidence.** The statement gives no uncertainty. This strained-against-unstrained comparison is what would separate strain from delocalization and twist angle.

**Alternatives.** 15 % is comparable to what thickness or background choices could produce.

**Strongest reading.** Nothing that can be checked.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 10 (Fig. S20 not supplied)
- **Would settle it:** Fig. S20 with errors, region sizes and matched acquisition settings.
- **Summary:** The only experimental strain comparison for site contrast is not in the supplied material.

### D-05: Theoretical area ratio 2.8

**Claim (verbatim).** "In the theoretical case, this area is 2.8 ± 0.9 whereas in the experimental scenario, the observed values are approximately 2.2 and 2.5" (p. 10)

**Internal evidence.** The sentence compares with 0° strained and unstrained values, so the theory value should be the 0° one. Fig. 2d gives ≈3.65 (0°) and 2.8 (2.3°), with narrow bands, not ±0.9. Fig. 4e also places a theory point at 3.65.

**Alternatives.** A different definition of area may be meant; none is stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** State which calculation and definition gives 2.8 ± 0.9.
- **Summary:** Fig. 2d's 0° calculated ratio is about 3.65; 2.8 is its 2.3° value.

### D-06: WS2 theory: Bernal localization

**Check.** Fig. 4a bottom: density for BSe/W and BW/S holes, none visible for AA. Computational parameters are not available, so only internal consistency is checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** Fig. 4a shows WS2 density only for holes at Bernal sites.

### D-07: Strained WS2 localized at AA

**Claim (verbatim).** "in the presence of external strain, we observe a strong localization of WS2 excitons at the AA sites." (p. 11)

**Internal evidence.** Fig. 4c shows a clear AA maximum at the WS2 A energy, unlike the unstrained 0° calculation (Fig. 4a). But AA also shows more intensity than Bernal sites at 2.3° (Fig. 4d, against BSe/W), where the calculation (Fig. 4b) puts the least WS2 density at AA. No strained calculation of WS2 is shown and no unstrained experimental WS2 site spectra appear in the main text.

**Alternatives.** The same broad AA excess discussed under D-02; a theory–experiment difference unrelated to strain.

**Strongest reading.** In the strained 0° region the WS2 energy signal is largest at AA, unlike the calculation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,c,d
- **Would settle it:** Unstrained 0° WS2 site spectra and a strained GW-BSE calculation.
- **Summary:** AA-enhanced WS2 intensity is seen; strain as the cause is not shown.

### D-08: Peak at 2.3 eV on Bernal sites

**Claim (verbatim).** "There is also an appearance of a distinct peak at 2.3 eV at Bernal stacking sites." (p. 11)

**Internal evidence.** Fig. 4c has a broad hump near 2.3–2.4 eV in the Bernal curves, where the AA curve also has comparable intensity. It appears against a subtracted background with no error band.

**Alternatives.** Background subtraction.

**Strongest reading.** Bernal spectra have relative structure near 2.35 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 4c
- **Would settle it:** Unsubtracted spectra with the background model.
- **Summary:** A broad hump near 2.35 eV appears in Bernal spectra; distinctness is weak.

### D-09: 2.3° WS2 weakly localized at AA and W/S

**Claim (verbatim).** "In the partially-reconstructed lattice, the WS2 exciton appears weakly localized at AA and BW/S sites." (p. 11)

**Internal evidence.** Fig. 4d: AA and BW/S exceed BSe/W at 2.0 eV. Fig. 4b (WS2): hole at BSe/W gives the largest density (≈1100), BW/S ≈800, AA ≈350.

**Alternatives.** Elastic-scattering contrast between sites (P-25).

**Strongest reading.** Measured WS2 intensity is lower at BSe/W; theory disagrees.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,d
- **Would settle it:** Normalized site spectra with errors, compared explicitly with Fig. 4b.
- **Summary:** The spectra show this, but the paper does not say its theory gives the opposite ordering.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-04, D-06, D-07
- Registry changes made in this phase: none
