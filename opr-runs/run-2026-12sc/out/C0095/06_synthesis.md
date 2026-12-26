# Review of "Band-Selective Coupling to Charge Density Wave Fluctuations in Kagome Superconductors AV3Sb5"

| | |
|---|---|
| Paper | arXiv:2611.31362, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses polarization-selective tr-ARPES on CsV3Sb5 and KV3Sb5, with frozen-phonon DFT, to argue that coupling to a 3.1 THz charge-density-wave (CDW) amplitude mode is strongly band-selective and bears on superconductivity. A coherent oscillation near 3.2–3.3 THz in the CsV3Sb5 β band is visible at two pump fluences, and the α and γ bands show nothing comparable above their noise. The numerical contrast (2.3 ± 0.5, 3.2 ± 0.2) is not established: the denominators are at noise level, no basis is given for the errors, and one ratio changes from about 2 to 6 with the integration window. The DFT ratios agree with the text, but are evaluated away from the measured energies. In KV3Sb5 the data do not resolve a second mode near 3.5 THz from the one near 3.1 THz, and nothing measured tests a role in superconductivity. The most important limitation is that the quantitative and comparative statements rest on single spectra without a noise or replication analysis.

**In plain language.** Laser pulses set the crystal's atoms vibrating, and the authors watch how strongly each group of electrons responds. In one compound, one group clearly responds more than two others. How much more is uncertain, the reported difference in the second compound is only tentative, and the link to superconductivity is a proposal.

## 2. What the paper establishes

- Light polarization separates the bands used in the analysis (A-01).
- A pump-induced band shift (B-01) and a β-band oscillation near the known amplitude-mode frequency (B-02, B-04), with a folded phonon at 1.3 THz (B-03).
- No γ peak near 3.1 THz in CsV3Sb5 (C-01).
- The β-band energy scale matches a feature reported by static ARPES (D-03).
- The KV3Sb5 folded phonon sits near 1.8 THz (E-01).

Showing the β-band dispersion, fit, residuals and a 70 K control, and repeating the β measurement at a second fluence, are sound practice.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The size of the band contrast is not established (C-02, C-03, C-04)

The γ and α "magnitudes" that form the denominators are what the noise of those spectra gives. The β/α result is essentially one β point at 3.33 THz; windows that include or exclude one neighbouring bin give about 2.0 to 5.8. The two ratios use different windows, no noise floor is subtracted, and the ± values have no stated origin (Figs. 3b,c; p. 3). A noise-level denominator does not by itself favour a smaller contrast: it acts as an upper limit on γ or α, so "about 2 or more" remains a fair reading of single runs, while the quoted values and errors do not. The qualitative contrast in CsV3Sb5 stands. Repeated runs with a noise estimate, quoting upper limits for γ and α, would resolve it.

#### I-2: The theory is sampled away from where the bands were measured (C-05)

The β shift is computed at E_F and the γ and δ shifts at about −0.28 eV, while the measured β window is about −0.18 to −0.09 eV (Figs. 2b, 3d). Shifts in the calculated bands depend strongly on energy near the gaps. Ratios evaluated over the experimental windows, with the frozen amplitude stated, would show whether the agreement holds.

#### I-3: The KV3Sb5 data do not show a distinct or β-specific channel (E-02, E-03, E-06)

The "3.5 THz" γ maximum is at 3.41 THz and the β maximum at 3.23 THz, closer than one Fourier bin. A single 3.32 THz oscillation reproduces both sets of points within their scatter, and the two bands carry similar power (0.043 and 0.046 meV²). Reflectivity work [35] does report a weak 3.45 THz mode beside a 3.04 THz one, but these data do not show that the γ peak is separate from the β one. What survives is a folded-phonon frequency difference and a tentative γ response that CsV3Sb5 γ lacks. Longer and equal delay windows would settle it.

![KV3Sb5 spectra of both bands](figures/fig4_k_spectra.png)

*Compare the β maximum in (b) near 3.2 THz with the γ maximum in (d) near 3.4 THz: they are less than one bin apart. From Fig. 4 of Moen et al., arXiv:2611.31362v1; the embedded figure image, resized.*

#### I-4: Family-wide and superconductivity conclusions go beyond the data (F-01, F-02, D-04)

Selectivity is shown only for CsV3Sb5; RbV3Sb5 was not measured. The link to pairing rests on an energy match with a static ARPES feature that its source does not assign to this mode. "Could contribute", as the body says, is supported as a proposal; "intimately contributes" is not. A mode-resolved coupling constant, or its change with Tc under Nb substitution, would test it.

## 4. Minor and cosmetic points

- The α and β insets of Fig. 3d appear to be labelled ten times too large in energy; with corrected labels the quoted ratios follow (C-06).
- The two temperatures alone do not exclude the cited reading [33] that the coherent 3.1 THz response sets in near 60 K; Raman work [30] disputes it, and the paper does not discuss it (B-05).
- The amplitude-to-matrix-element step holds only for q = 0 intraband coupling at the probed points (D-01).
- The sublattice argument (D-02), the calculated KV3Sb5 mode and temperature statement (E-04) and the K–Cs band reconstruction (E-05) could not be evaluated.
- The time resolution (about 280 fs) is close to the 3.1 THz period and would strongly reduce that amplitude; the paper does not discuss it (B-02).
- The loop-current link (F-03) is stated as a possibility only.

## 6. References

Refs. [23], [30], [31], [36], [43], [47], [49] support their use. [33] supports the 1.3 THz assignment but attributes the coherent 3.1 THz response to a different origin than the paper does. [35] supports the KV3Sb5 frequencies; the anomalous temperature dependence was not found in the preprint. [40] was read as an abstract only; [46] supports the sublattice classification. [34] and [48] were not read. All other entries in the paper's reference list were not opened either.

## 7. Methods

- Time resolution: adequate to detect, not to compare amplitudes across frequencies.
- Fitting and Fourier analysis: β processing is shown; windows and parameters are unstated and grids differ between spectra.
- Uncertainty and replication: the main gap.
- Controls: the 70 K run is sound but does not separate two onsets.
- Frozen phonon: ratios are internally consistent after the label correction; evaluation energies differ from the measurement.
- Availability: no data statement; supplementary material not posted.

## 8. What would settle the open questions

1. Repeated, matched β, γ and α runs with noise floors and upper limits (I-1).
2. Equal and longer delay windows for both KV3Sb5 bands (I-3).
3. DFT shifts against energy over the fitted windows, with amplitude and settings (I-2).
4. A temperature series through 60 K.
5. A per-band coupling constant for this mode (I-4).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: coherent oscillations at the amplitude-mode frequency | established |
| C-04: band selectivity by over a factor of 2 | established in part |
| C-05: DFT reproduces the results | established in part |
| E-03: additional γ response near 3.5 THz in KV3Sb5 | established in part |
| E-06: different coupling channels in K and Cs | established in part |
| F-01: highly band-selective in AV3Sb5 | established in part |
| F-02: contributes to CDW–SC interplay | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | polarization selects bands | 1 | Supported | none | Medium |
| B-01 | pump-induced shift | 1 | Supported | none | High |
| B-02 | 3.1 THz oscillations | 2 | Supported | none | Medium |
| B-03 | 1.3 THz folded phonon | 1 | Supported | none | Medium |
| B-04 | matches Raman mode | 1 | Supported | none | High |
| B-05 | temperature dependence | 2 | Partially Supported | Minor | Medium |
| C-01 | no γ peak | 2 | Supported | none | High |
| C-02 | β/γ = 2.3 ± 0.5 | 2 | Partially Supported | Major | Medium |
| C-03 | β/α = 3.2 ± 0.2 | 2 | Partially Supported | Major | Medium |
| C-04 | factor over 2 | 2 | Partially Supported | Major | Medium |
| C-05 | DFT reproduces | 2 | Partially Supported | Major | Medium |
| C-06 | inset energy scale | 1 | Contradicted | Minor | High |
| D-01 | ratio of g | 2 | Partially Supported | Minor | Medium |
| D-02 | sublattice argument | 2 | Cannot Evaluate | Minor | Low |
| D-03 | Eliashberg match | 1 | Supported | none | High |
| D-04 | significant contributor | 3 | Partially Supported | Major | Medium |
| E-01 | folded phonon ∼2 THz | 1 | Supported | none | Medium |
| E-02 | β band-specific in K | 2 | Unsupported | Major | Medium |
| E-03 | γ-only 3.5 THz | 2 | Partially Supported | Major | Medium |
| E-04 | anomalous T, calculated mode | 2 | Cannot Evaluate | Minor | Low |
| E-05 | K–Cs reconstruction | 2 | Cannot Evaluate | Minor | Low |
| E-06 | different channels | 2 | Partially Supported | Major | Medium |
| F-01 | selectivity in AV3Sb5 | 2 | Partially Supported | Major | Medium |
| F-02 | CDW–SC interplay | 3 | Partially Supported | Major | High |
| F-03 | loop-current possibility | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhong et al. 2023 [23] | full_text | confirmed |
| C-002 | Liu et al. 2022 [30] | full_text | confirmed |
| C-003 | He et al. 2024 [31] | full_text | confirmed |
| C-004 | Ratcliff et al. 2021 [33] | full_text | confirmed |
| C-005 | Deng et al. 2025 [35] | full_text | confirmed |
| C-006 | Dufresne et al. 2024 [43] | full_text | confirmed |
| C-007 | Oh et al. 2026 [49] | full_text | confirmed |
| C-008 | Azoury et al. 2023 [36] | full_text | confirmed |
| C-009 | Wu et al. 2021 [46] | full_text | confirmed |
| C-010 | Fu et al. 2025 [47] | full_text | confirmed |
| C-011 | Gerber et al. 2017 [40] | abstract | confirmed |
| C-012 to C-052 | the paper's other references, listed in citations.json (includes [21], [22], [34], [48]) | metadata or none | unverified |

## Appendix C: Limits of this review

- Supplementary material was not available (not in arXiv ancillary files; no published version). D-02, E-04, E-05 depend on it.
- No raw data. PSD and band-offset values were read from embedded figure images; the noise statements use off-peak scatter of single spectra.
- Sources were read as preprints except where noted; published versions were not opened. [40] abstract only. [21], [22], [34], [48] and the other background references not read.
- "partial" verification: the statement of a loop-current possibility cites [21], [22], unread.
