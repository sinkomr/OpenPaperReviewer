# Group B: Reflectance and data reduction

### B-01: Measured range and method

**Check.** Fig. 2 shows the 5 K curve continuing to about 18 cm−1, where it rises to about 0.95, and another low-temperature curve starting near 20 cm−1. This is outside the stated range and not discussed. No reflectance uncertainty is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 2; Fig. 2
- **Would settle it:** State the true low-frequency cutoff and the noise below 25 cm−1, or trim the curves.
- **Summary:** Plotted curves extend below the stated 25 cm−1, with an unexplained rise at 5 K.

### B-02: Low-frequency extrapolation

**Claim (verbatim).** "In the low-frequency region, we used a simple ε∞ + Drude approximation (ε∞ is the high-frequency dielectric constant), since the Hagen-Rubens approximation is valid for the samples with a pronounced metallic type of conductivity." (Sec. 2, p. 3)

**Internal evidence.** The reason given argues for Hagen-Rubens, not against it, and the paper calls the sample a poor metal; the sentence seems to have lost a negation. The dashed Drude curves follow the data. I checked their size: with σ = 70 Ω−1cm−1 the Hagen-Rubens value at 10 cm−1 is R = 1 − sqrt(8 ε0 ω / σ) = 1 − sqrt(8 × 8.85e-12 × 1.88e12 / 7000) = 0.86, matching the 0.87 in Fig. 2.

**Literature.** The authors' related paper (C-005) words the same choice as Hagen-Rubens being applicable only to pronounced metals.

**Alternatives.** Not applicable.

**Standard practice.** The effect of the extrapolation on σ1 is normally tested (P-21).

**Strongest reading.** A Drude extrapolation consistent with the data was used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 3; Fig. 2; C-005
- **Would settle it:** Correct the sentence.
- **Summary:** The choice is reasonable, but the stated reason says the opposite of what is meant.

### B-03: Low overall reflectance

**Check.** Fig. 2 gives R ≈ 0.4-0.47 from 300 to 5000 cm−1, falling to about 0.1 at 30000 cm−1 and rising to 0.6-0.8 below 100 cm−1. In the mid-infrared the statement holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Fig. 2 shows mid-infrared reflectance near 0.4.

### B-04: Difference from all other iron-based superconductors

**Claim (verbatim).** "This behavior is different from that of all other IBS as well as FeTe." (Sec. 3, p. 4)

**Internal evidence.** No comparison data are shown.

**Literature.** Other iron selenides of this family show the same low reflectance: K0.83Fe1.53Se2 (C-001), K0.75Fe1.75Se2 (C-003), K0.8Fe2-ySe2 (C-002) and the authors' own K0.8Fe1.7(SeS)2 (C-005). C-001 makes a similar statement, but in comparison with iron pnictides and FeTe.

**Alternatives.** 'All other IBS' may have been meant as all iron-based superconductors outside the A-Fe-Se family; as written, the words include other members of that family.

**Standard practice.** A comparison needs named data.

**Strongest reading.** The reflectance is lower than in iron pnictides and FeTe, and is typical of A-Fe-Se crystals with a majority insulating phase.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-003; C-005
- **Would settle it:** Reword to 'iron pnictides and FeTe'.
- **Summary:** Several opened reports show the same low reflectance in other iron-selenide superconductors.

### B-05: Temperature dependence at high frequency

**Claim (verbatim).** "Moreover, in contrast to other iron-pnictide compounds and, e.g., K0.8Fe1.7(Se0.73S0.27)2 [36], the high-frequency reflectance also shows noticeable temperature dependence." (Sec. 3, p. 4; Fig. 2)

**Internal evidence.** Above 10000 cm−1 the curves at different temperatures separate by a few hundredths in Fig. 2, and there is a step where FTIR and ellipsometry data meet.

**Literature.** The authors' related compound shows temperature-independent ellipsometry (C-005).

**Alternatives.** Adsorption or surface reaction on an air-cleaved sample in the ellipsometry cryostat would also change R with temperature; no warm-up repeat is reported.

**Standard practice.** A thermal-cycle repeat would be shown (P-7).

**Strongest reading.** The measured high-frequency R differs between temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-005
- **Summary:** The spread is visible, though no repeat excludes a surface or drift origin.

### B-06: Plasma edge and phonons in the far infrared

**Check.** The phonons are clear. The fall of R between 80 and 150 cm−1 is gradual and merges with the phonon structure; with ωpl ≈ 590 and γ ≈ 80 cm−1 a heavily damped edge is expected, and a sharp edge is not resolved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Fig. 6
- **Summary:** A damped free-carrier edge region and phonons are visible.

### B-07: Onset of metallic response

**Check.** The 200 and 300 K curves coincide and R rises at 150, 100 and 40 K, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Fig. 2 shows the increase below 200 K.

### B-08: Sharp edge near Tc

**Claim (verbatim).** "At temperatures approaching Tc, the reflectance below ∼ 150 cm−1 exhibits steep increase with the formation of a relatively sharp plasma edge." (Sec. 3, p. 5; Fig. 2)

**Internal evidence.** R at 50 cm−1 rises from about 0.70 (100 K) to 0.76 (40 K). No separate sharp edge appears, and the 40, 20 and 5 K curves nearly coincide above 25 cm−1.

**Literature.** Related superconducting crystals show an abrupt change below Tc (C-002) or a sharp Josephson edge below 30 cm−1 (C-003).

**Alternatives.** Ordinary sharpening of a Drude response on cooling.

**Standard practice.** A ratio plot R(5 K)/R(40 K) would show any change at Tc (P-17).

**Strongest reading.** Low-frequency R increases on cooling to about 40 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-002; C-003
- **Would settle it:** Plot R(T)/R(40 K) below 200 cm−1.
- **Summary:** R rises on cooling, but Fig. 2 shows no sharp edge forming near Tc.

### B-09: Why R does not reach unity

**Claim (verbatim).** "However it does not reach unity in the measurement range which may be explained by the low volume fraction of the SC phase." (Sec. 3, p. 5)

**Internal evidence.** The 5 K and 40 K spectra and the fitted Drude terms (Fig. 5) are essentially equal, so no superconducting response is resolved at all in the stated range. No volume fraction is measured.

**Literature.** C-002, C-003 and C-004 report a visible superconducting response in phase-separated crystals of related compounds.

**Alternatives.** The air-cleaved surface may not be superconducting (the paper itself says Tc vanishes within minutes in air); or the condensate response lies below 25 cm−1. The same ambient cleave did give a gap signature in the authors' related crystals (C-005), so degradation is not the only reading. The sentence is hedged and no headline rests on it.

**Standard practice.** A control of the surface state is needed (P-17).

**Strongest reading.** R stays below unity; a small superconducting fraction is one possible reason.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Fig. 5; Sec. 2, p. 3; C-002; C-005
- **Would settle it:** Optics on a UHV- or glovebox-cleaved surface, plus a susceptibility check of the measured crystal afterwards.
- **Summary:** No superconducting optical response is resolved, and a non-superconducting surface is not excluded.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: B-08
- Registry changes made in this phase: none
