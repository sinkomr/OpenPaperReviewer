# Phase 3: Group C, Layer-selective doping and weights

### C-01: Sequential filling of the two layers

**Check.** Fig. 2a shows the XA(L2) AP from onset and the XA(L1) AP only above V_G of about 3 V, above the 0.4-0.9e12 cm⁻² window used for the weights. The field maps (Fig. 3b, c) mirror this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** XA develops polaron branches first for one layer and at higher gate voltage for the other.

### C-02: No sequential filling under hole doping

**Check.** Fig. 2a shows a single XA AP+ on the hole side. Deb et al. [C-006] find Γ valence states delocalised over both layers in MoS2 multilayers; Sung et al. [C-007] find the same for a MoSe2 bilayer. Neither measures this device, which the paper's 'may' allows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The observation is visible and the hedged explanation agrees with calculations of delocalised Γ valence states.

### C-03: Electron-layer doping: AP becomes dominant

**Claim (verbatim).** "For the IX↓, the AP branch (IX↓AP−) becomes substantially stronger than the RP branch (IX↓RP−) with increasing electron density" (p. 6; abstract; Fig. 2b, d)

**Internal evidence.** Fig. 2d: 0.64 ± 0.06 against 0.30 ± 0.15 at 0.89e12. Below 0.5e12 the RP is as large or larger, within very wide RP error bars. The claim says 'with increasing density', which is what is shown. The AP trace continues to 3.4e12 while the RP trace ends near 1.4e12.

**Literature.** Flow of weight from RP to AP is the standard polaron behaviour [C-001].

**Alternatives.** Energy-dependent B-exciton admixture: the two branches move by only -6 and +9 meV, changing their ratio by about 25 % (RP 0.26, AP 0.70 after correction; see Methods topic 2), which does not remove the dominance.

**Standard practice.** The definition of spectral weight should be given (P-8); it does not affect the ordering here.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, 2d
- **Summary:** AP exceeds RP above about 0.6e12, and persists to 3.4e12 while the RP fades.

### C-04: Hole-layer doping: response predominantly repulsive

**Claim (verbatim).** "the IX↑ spectrum is dominated by the RP branch (IX ↑RP−), with no discernible AP resonance in this spectral region" (p. 6; abstract; Fig. 2b)

**Internal evidence.** Fig. 2b shows a single blueshifting branch from IX↑. Fig. 2d gives 0.79 to 0.68 up to 0.89e12. Correcting for B-exciton admixture lowers 0.68 to about 0.57, still more than half.

**Literature.** The concurrent study [C-005] also finds a strongly blueshifting repulsive branch for this configuration.

**Alternatives.** An AP exists at much lower energy (D-01); the claim is limited to 'this spectral region'.

**Standard practice.** Adequate for the measured window; the RP↑ is not traced above about 1.8e12.

**Strongest reading.** As written, up to the densities measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b, 2d
- **Summary:** The RP keeps 0.68-0.79 of the parent weight and no AP is visible in the window shown.

### C-05: Values of the normalised spectral weights

**Claim (verbatim).** "The normalised spectral weight of IX RP−↓ decreases markedly from 0.89 to 0.30, whereas that of IX RP−↑ decreases only slightly from 0.79 to 0.68" (p. 6; Fig. 2d)

**Internal evidence.** The values match Fig. 2d. RP↓ starts at 0.89 with an error of about ±0.4, so the size of its decrease is poorly fixed (0.59 ± 0.40). AP↓ + RP↓ = 1.39 at 0.38e12 and 0.94 at 0.89e12, against a two-branch sum of at most 1 for a redistributed parent. The paper does not say how weight is computed from the fit parameters.

**Literature.** Absorption strength of hybridised IX and B lines depends on detuning [C-003].

**Alternatives.** Fit correlation between overlapping broad lines; admixture changes (estimate: RP↓ ratio about 1.15, RP↑ about 1.19).

**Standard practice.** Raw spectra with fits, the weight formula, and a sum over branches (P-8, P-12).

**Strongest reading.** RP↓ loses much more of its weight than RP↑ by 0.9e12 (difference 0.38 ± 0.16).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; C-003
- **Would settle it:** Publish the fitted spectra and parameters and normalise each branch to the neutral IX strength at the same energy, taken from Fig. 3a.
- **Summary:** Values match the plot, but the extraction is undefined and the RP↓ uncertainties are very large.

### C-06: Only a small fraction transferred from IX↑

**Claim (verbatim).** "The persistence of the dominant IX ↑RP− suggests that only a small fraction of its original oscillator strength is transferred to the AP" (p. 6)

**Internal evidence.** 1 - 0.68 = 0.32 of the parent weight has left RP↑ by 0.89e12. No IX↑ AP weight is reported, so where it goes is not measured.

**Literature.** Sponfeldner et al. [C-003]: IX absorption strength depends on detuning from the B exciton, with coupling 35.8 meV.

**Alternatives.** RP↑ blueshifts 8 meV towards X_B (about 2.10-2.11 eV) and gains strength from that alone. A two-level estimate gives a factor 1.17-1.23, so the intrinsic RP↑ weight is about 0.55-0.58 and the loss about 0.42-0.45 (hypothesis: two-level mixing, B exciton unchanged by doping). The AP↑, about 80 meV further from X_B than IX↑, would also appear weak for this reason.

**Standard practice.** Measure AP↑ weight and correct all branches for admixture (P-15).

**Strongest reading.** RP↑ loses less weight than RP↓ (about 0.57 against 0.26 retained after correction); the loss is not small.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 2d, 3a; C-003
- **Would settle it:** AP↑ and RP↑ weights against density, each normalised to the neutral IX strength at its own energy.
- **Summary:** The missing RP weight is about a third, or about 40 % after a B-admixture estimate, and the AP weight is not measured.

### C-07: Layer configuration governs the response

**Claim (verbatim).** "The contrasting redistribution of oscillator strength between the two IX configurations demonstrates that the optical response of IX polarons is governed not only by carrier density but also by the relative layer configuration" (p. 6; conclusion)

**Internal evidence.** Both configurations are read in the same spectra at the same density and field, so calibration errors cancel. The F_z < 0 halves of Fig. 3b, c mirror F_z > 0, as expected when the layers swap roles.

**Literature.** The concurrent study [C-005] also reports orientation-dependent dressing.

**Alternatives.** The two IX differ in energy by 41 meV at this field, and layer role and energy order are tied, so mirroring the field cannot separate them. The admixture estimate shrinks the contrast (0.68 vs 0.30 becomes about 0.57 vs 0.26) without removing it.

**Standard practice.** An admixture-corrected analysis (P-15) would strengthen it.

**Strongest reading.** As written, qualitatively.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 2d, 3b
- **Summary:** Two configurations at the same density in the same device behave very differently, also after the admixture estimate.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-05, C-07
- Registry changes made in this phase: none
