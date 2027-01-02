# Phase 3: Group E, Temperature-dependent photoemission and STM

### E-01: The positive difference sits in two spots near k = ±0.3 Å^-1, not alon

**Claim (verbatim).** "the low-temperature spectrum exhibits enhanced spectral weight associated with the flat 5f -derived feature, while the deeper valence bands remain largely unchanged" (p.7; Fig. 7c)

**Internal evidence.** In Fig. 7c red appears only near k ≈ ±0.28 Å^-1 within about 20 meV of E_F; around Γ the difference is near zero or negative. Maps are each scaled to their own maximum, so signs depend on that choice (P-10). Ordinary thermal narrowing would give the same red/blue pattern.

**Strongest reading.** Intensity sharpens near E_F on cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c
- **Would settle it:** Difference maps with common flux normalization.
- **Summary:** The positive difference sits in two spots near k = ±0.3 Å^-1, not along the flat feature at Γ.

### E-02: The intermediate-temperature Γ-integrated EDCs are said to be in the u

**Claim (verbatim).** "a corresponding peak approximately 10 meV below the Fermi level is clearly resolved by 72 K and strengthens upon further cooling" (p.7)

**Check.** The main-text Fig. 8b is Fermi-Dirac divided and does not label 72 K, so the raw statement cannot be checked (P-9).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.7
- **Would settle it:** The supplementary EDCs.
- **Summary:** The intermediate-temperature Γ-integrated EDCs are said to be in the unavailable supplement.

### E-03: W(E_F) in windows 1 and 2 has no visible step or kink at T_C

**Claim (verbatim).** "The low-energy spectral weight changes only weakly on cooling through TC = 118 K" (p.8; Fig. 8e)

**Internal evidence.** Fig. 9 gives W = 0.50, 0.52, 0.54, 0.55, 0.57 at 160, 131, 120, 111, 101 K: smooth through T_C. No error bars (P-3); the temperature calibration of the ARPES stage and the surface T_C are not stated (P-5).

**Alternatives.** A smooth thermal effect gives the same; that is consistent with the claim.

**Strongest reading.** No anomaly at T_C beyond the point-to-point scatter of about 0.02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.8; Fig. 8e
- **Summary:** W(E_F) in windows 1 and 2 has no visible step or kink at T_C.

### E-04: Weight rises continuously on cooling, faster at low T, but no onset at

**Claim (verbatim).** "temperature-dependent ARPES results reveal a redistribution of low-energy 5f spectral weight below approximately 90 K" (Abstract; Figs. 8, 9)

**Internal evidence.** Fig. 9 slopes (per 10 K): 101-91 K 0.057, 91-72 K 0.028, 72-50 K 0.050, 40-30 K 0.10. The slope just above 91 K exceeds that just below. The rise averaged below 91 K (0.005 per K) is larger than from 160 to 91 K (0.002 per K), but no feature marks 90 K, and the steepest part is below 40 K.

**Alternatives.** (i) Fermi-liquid-type sharpening of a peak near −10 meV into a ±10 meV window; no reference momentum window with a peak at E_F tests this (window 3 has none) (P-6). (ii) Dividing resolution-broadened data by a bare Fermi-Dirac function: our simulation of a T-independent density of states gives W(20 K)/W(160 K) = 1.3, 2.4, 5.6 for 5, 10, 20 meV resolution (FWHM), but under 1.05 above 91 K at ≤30 meV. The paper states neither the resolution nor the function used; the EDCs have dip-peak structure above E_F (Fig. 8b-d) that suggests trouble near E_F (P-24). This would affect mainly the rise below about 50 K. Two features of the paper's data argue against it as the main cause: window 3, processed the same way, stays flat (Fig. 8e), and the simulated artefact rises steeply from 30 to 20 K (at 10 meV, from 1.3 to 2.4) while W rises only from 0.94 to 1.00 (Fig. 9). It is an unstated processing step, not a demonstrated cause. (iii) Surface aging; no temperature cycling reported (P-25).

**Literature.** Chen et al. divide by a resolution-convolved Fermi-Dirac function [C-003].

**Strongest reading.** Low-energy intensity grows smoothly on cooling inside the ferromagnetic state, on average faster below about 90 K (the wording of p.8, "increases more rapidly"). What is not shown is a 90 K onset; the Discussion's "only below" overstates it, since about a quarter of the 160 to 20 K rise happens above 91 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 8, 9; C-003
- **Would settle it:** Raw and symmetrized EDCs, stated resolution, resolution-convolved division, error bars over repeated cleaves and a temperature cycle.
- **Summary:** Weight rises continuously, faster on average below 90 K, but no onset there is shown and processing is under-specified.

### E-05: Window 3 W(E_F) is flat while windows 1 and 2 rise

**Claim (verbatim).** "the spectra extracted from window 3 evolve only weakly with temperature, demonstrating that the electronic reconstruction is strongly momentum dependent" (p.8; Fig. 8d)

**Check.** Fig. 8e shows window 3 flat within scatter. Its EDCs do change near −50 meV, but much less at E_F. It serves as a partial internal control (P-6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.8; Fig. 8d
- **Summary:** Window 3 W(E_F) is flat while windows 1 and 2 rise.

### E-06: No STM data are available

**Claim (verbatim).** "preliminary scanning tunneling microscopy and spectroscopy (STM/S) measurements performed at T = 11 K" (p.9)

**Check.** All STM data are in the unavailable supplement; the paper calls them preliminary.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.9
- **Would settle it:** The supplement.
- **Summary:** No STM data are available.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: splits or merges, or none: none
