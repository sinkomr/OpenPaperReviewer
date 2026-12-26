# Phase 3, group D: Superconducting gap

### D-01: Pair-breaking features in B1g and B2g at 19.5 GPa

**Check.** Figs. 1e, 3b,c and 3i,j show depletion below about 100-150 cm-1 and maxima near 200-210 cm-1 at 3 K that disappear on warming; A1g (Fig. 3a) is flat at the 0.01 level. B1g depletion is strong, B2g weaker.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3a-c, 3i-j
- **Summary:** The features are plainly visible in raw spectra and follow temperature.

### D-02: Temperature dependence of the pair-breaking peaks

**Check.** Figs. 3i,j show the maxima weakening and moving down on warming to 50 K and absent at 56 K, with the low-energy slope recovering, most clearly in B1g. Heating by the laser is not estimated (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3i-l
- **Summary:** Raw spectra show the expected gap closing.

### D-03: Slight deviation from BCS

**Check.** At 50 K (t = 0.89), ∆(t)/∆0 ≈ tanh(1.74·sqrt(1/t − 1)) = 0.54, giving 4.9 and 6.6 meV; Fig. 3k plots ≈6.7 and ≈8.6 meV, 30-40% higher. The deviation is real in the figure but not slight near Tc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3k
- **Would settle it:** Fit uncertainties near Tc including broadening.
- **Summary:** The deviation near Tc is 30-40%.

### D-04: Field suppression of pair-breaking peaks

**Check.** No figure or table shows these data. It also matters for B-06: a similar loss of the whole signal with field would give the same number.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** Raw B1g and B2g spectra against field, cycled back to zero.
- **Summary:** No data are shown.

### D-05: Direct determination of the gap structure

**Claim (verbatim).** "symmetry-selective pair-breaking excitations provide direct determination of the gap structure in pressurized bulk La3 Ni2 O7" (Abstract)

**Internal evidence.** The raw observables are two similar broad maxima (≈200 and ≈210 cm-1) with shoulders near 150-160 cm-1. The gap structure comes from a fit with an assumed tight-binding band structure, effective-mass vertices, two gap forms and a subtracted background. Eq. (1) has no broadening, yet the α and β components in Fig. 3b start near 100 and 150 cm-1, below the model's own thresholds 2∆min = 131 and 178 cm-1 (from ∆0 = 9.0, 12.2 meV and r = 0.05), so a broadening enters that the main text does not give.

**Literature.** Effective-mass Raman analysis is standard [C-001]; in multiorbital nickelate calculations the response depends on the treatment and pairing state [C-002].

**Alternatives.** Other gap forms (accidental nodes, sign-changing multiband states, different per-pocket anisotropy) and other band structures.

**Standard practice.** Show fit sensitivity to broadening, background and band parameters, with uncertainties (P-4, P-10).

**Strongest reading.** A model-dependent estimate of two gap scales on α and β.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 3b-c, p. 7
- **Would settle it:** Secs. D-F plus a sensitivity analysis of the fit.
- **Summary:** The gap structure is inferred through a model, not measured directly.

### D-06: Gap values and ratios

**Check.** Recomputed with Tc = 56 K (kBTc = 4.83 meV): 18.0/4.83 = 3.73 and 24.4/4.83 = 5.06, as stated. No uncertainties on ∆ from the model choice; the assignment of the smaller scale to α follows from the fit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 3k
- **Would settle it:** Uncertainties including broadening and background.
- **Summary:** Arithmetic is right; values are model-dependent and carry no stated uncertainty.

### D-07: Nodeless gaps

**Claim (verbatim).** "reveals nodeless ... multiband s-wave gaps on the resolved Fermi-surface pockets" (Abstract; Sec. II C, p. 8)

**Internal evidence.** B1g falls to about 0.008-0.013 cts s-1 mW-1 below 100 cm-1 at 3 K, against about 0.05 at 56 K. B2g keeps a floor near 0.018-0.022, against about 0.025-0.035 at 56 K. The fitted backgrounds do not go to zero at zero frequency (≈0.008 in B1g, ≈0.018 in B2g) although a Raman susceptibility must; this residual is unexplained and is absorbed by the background, which is itself 'depletion-corrected'.

**Literature.** A clean d(x2-y2) gap also gives a strongly depleted B1g response (Ω³), so B1g depletion does not show the absence of nodes; B2g is the sensitive channel (linear) [C-001] [C-002].

**Alternatives.** Nodes where both vertices are small, accidental nodes, or a gapless γ pocket, which the paper says it cannot probe.

**Standard practice.** Low-frequency power-law analysis with the zero offset characterised (P-9, P-10).

**Strongest reading.** The spectra are compatible with fully gapped α and β pockets and show no evident linear rise in B2g.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 3c, 3i, 3j; C-001; C-002
- **Would settle it:** Low-energy B2g data with the dark/luminescence offset removed, and fits including nodal forms with free parameters.
- **Summary:** Compatible with nodeless gaps, but the residual low-energy signal is left to the background.

### D-08: Weak anisotropy r = 0.05

**Claim (verbatim).** "The anisotropy for α and β pockets is approximately r = 0.05." (Sec. II C, p. 8; abstract "weakly anisotropic")

**Internal evidence.** With ∆(θ) = ∆0[1+r cos4(θ+θ0)]/(1+r), r = 0.05 is a min/max ratio of 0.905. r, ∆0 and the unlisted broadening all set the width and onset of the peaks. θ0 and uncertainties are not given, and one value serves both pockets. The channel difference that constrains angular variation is about 10 cm-1 between broad maxima.

**Literature.** Thin-film and point-contact gaps spread widely (Fig. 3h) and do not fix r.

**Alternatives.** Larger anisotropy with smaller broadening, or higher harmonics.

**Standard practice.** A χ² map of r against broadening (P-10).

**Strongest reading.** Under the assumed form, the two channels are compatible with a small r.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7-8, Fig. 3b-c
- **Would settle it:** A joint uncertainty contour for r and the broadening.
- **Summary:** The value has no uncertainty and may trade off with broadening.

### D-09: The d-wave state is disfavored

**Claim (verbatim).** "disfavors the proposed d-wave state" (Abstract)

**Internal evidence.** The comparison offered is the pink curves of Fig. 3b,c, whose shape is not that of the stated gap ∆0 cos2θ (D-10). The raw data still say something: a clean d(x2-y2) gap requires a B2g response linear in Ω, reaching about 0.4 of its peak value by 50 cm-1 (my model calculation, Methods topic 3), and the 3 K B2g trace only creeps from about 0.018 to 0.024 between 12 and 100 cm-1.

**Literature.** Power laws: B1g Ω³, B2g linear for d(x2-y2), reversed for dxy [C-001] [C-002]. A point-contact study reports a d-wave-like gap [C-003].

**Alternatives.** Disorder is not expected to remove the linear B2g slope [C-001]; a different harmonic content has not been fitted, and the unexplained B2g floor limits how sharply a linear rise can be excluded. For dxy the linear rise would be in B1g, which is also flat and low.

**Standard practice.** Fit each candidate with the same freedom (background, broadening, per-pocket amplitude) and report the goodness (P-10).

**Strongest reading.** The low-energy spectra argue against a clean d-wave gap on the α and β pockets; the plotted model comparison does not add to that.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 3c; C-001; C-002
- **Would settle it:** Refit with a d-wave curve that obeys the symmetry power laws, with broadening as a stated free parameter.
- **Summary:** Raw data weigh against clean d-wave, but the plotted d-wave curve is not a valid test.

### D-10: The plotted d-wave curve and its incompatibility

**Claim (verbatim).** "The d-wave form produces excessive low-energy spectral weight and different positions of the pair-breaking peaks in the B1g and B2g symmetries that is incompatible with our observed Raman response (pink curves in Figs. 3(b) and 3(c))." (Sec. II C, p. 7)

**Internal evidence.** Read from Fig. 3b: at 50 cm-1 the pink B1g curve is ≈0.043 over a ≈0.010 background; at its maximum ≈0.089 over ≈0.035. The excess at 50 cm-1 is about 0.6 of the excess at the peak. In Fig. 3c the pink B2g excess peaks near 35 cm-1, not near 150-200 cm-1.

**Literature.** For a d(x2-y2) gap the B1g vertex vanishes on the same lines as the gap, and the clean response varies as Ω³ [C-001] [C-002]. The same review states that disorder changes the B1g exponent to 1, while the B2g slope is insensitive to it [C-001]. My calculation for ∆0 = 73 and 98 cm-1 gives B1g(50)/B1g(peak) = 0.004-0.18 (Lorentzian HWHM 0-40 cm-1), and a clean B2g peak near 116 and 156 cm-1.

**Alternatives.** The strongest reply is a disordered or broadened d-wave, which can rise linearly in B1g. Eq. (1) has no such term and the main text states none. Another angle convention in Secs. E-F is possible; dxy would make B2g cubic, which the pink curve is not.

**Standard practice.** Model curves should obey the selection rules of the vertex used (P-9).

**Strongest reading.** A d-wave gap is incompatible with the B2g response. The B1g mismatch is not established: a clean d-wave has no excess low-energy weight there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b-c, p. 7; C-001; C-002
- **Would settle it:** The code, broadening and disorder parameters behind the pink curves.
- **Summary:** B2g disfavors d-wave, but the pink B1g curve is not the clean d-wave response and its broadening is unstated.

### D-11: γ pocket undetermined

**Check.** Figs. 3d-f show very small B1g and B2g weight on γ; the limitation is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A stated limitation consistent with the vertices shown.

### D-12: Weak pressure dependence

**Check.** Fig. 3h shows gap values at 16.8, 19.5 and 22 GPa changing by about 1 meV; the text's range, 16.5-21 GPa, does not match. Spectra at 16.8 and 22 GPa are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3h, p. 8
- **Would settle it:** Correct the range and show the spectra.
- **Summary:** The trend holds; the pressure range is misstated.

### D-13: Literature converges on no symmetry-enforced nodes

**Claim (verbatim).** "these measurements broadly converge on a multigap superconducting state with weak anisotropy and no symmetry-enforced nodes" (Sec. II C, p. 8)

**Internal evidence.** Fig. 3h plots the value from ref. [20] among the others, and the introduction says [20] reported signatures of d-wave pairing.

**Literature.** Ref. [20] reports a predominantly d-wave-like, nodal gap from directional point-contact spectroscopy, 2∆/kBTc = 4.2 [C-003]. Ref. [18] reports s-like two-gap spectra of 23 and 6 meV [C-008].

**Alternatives.** The paper may set [20] aside as an outlier but does not say so.

**Standard practice.** State the dissenting result (P-6).

**Strongest reading.** On the paper's account most of the cited gap measurements report nodeless multigap behaviour, but not all; [12], [14], [15], [17] and [19] were not checked for this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; paper: p. 3, Fig. 3h
- **Would settle it:** Say that [20] disagrees and why.
- **Summary:** One of the compared studies reports a nodal d-wave gap.

## Group D summary

- Verdicts: 3 Supported, 9 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
