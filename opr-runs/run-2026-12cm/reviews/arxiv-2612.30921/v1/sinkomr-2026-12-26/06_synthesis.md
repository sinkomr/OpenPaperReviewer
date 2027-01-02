# Review of "Probing van der Waals interactions with halo state spectroscopy"

| | |
|---|---|
| Paper | arXiv:2612.30921v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports near-threshold binding energies of 162Dy2 from 0.9 to 21 G, follows one slowly varying, open-channel state to the broad resonance near 22 G, and compares its energy with coupled-channel calculations to constrain the anisotropic van der Waals coefficient. The measurement and the small differential magnetic moment stand, and the RMS analysis reproduces from the figures. Two headline conclusions need narrowing. The agreement is obtained with an anisotropy tuned to about 0.63 of the authors' own current prediction, which itself fits poorly. The inference that the background scattering length rises with field does not follow from the energies and does not separate the 22 G resonance. The most consequential is the second: the paper's own second parameter set reproduces the energy within a factor of two and gives scattering lengths of -82, 92 and 41 a0.

**In plain language.** The authors measured how tightly two dysprosium atoms can be bound into a very loose molecule as a magnetic field changes. Those measurements look useful. A computer model can follow them if one poorly known force strength is set to a particular small value. The further statement about how the atoms scatter off each other is not yet shown.

## 2. What the paper establishes

- A broad loss resonance near 22 G and a dense resonance spectrum (A-01, A-02).
- A slowly varying molecular branch followed over 0.9–21 G with average δμ about 0.11 μB (A-03; refit 0.110 μB), mostly in the entrance spin state (A-04; δμ alone bounds other spin states to under about 9 %).
- Eq. (4) has the correct coefficient, reproduced analytically and numerically (B-01).
- The RMS values and their minima reproduce from the plotted data and curves; on points kept by both, k = 0.625 (0.120 MHz) is favoured over k = 8.65 (0.245 MHz) (D-01 to D-04).
- A small-anisotropy solution exists, so these data do not require the large anisotropy, though they do not exclude it (D-05, D-07).
- The state is larger than the van der Waals length over the measured range, by the reviewer's single-channel calculation (A-05).
- A second slowly varying branch near -12 MHz at 20 G is plausible as a partly s-wave state (E-06).
- The point-selection rules of the comparison are disclosed.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The "recent predictions" the fit agrees with are not the current one (D-06)

The best fit is k = 0.625, |C6ani| about 3.3 a.u., at C6iso = 2250 a.u., with 0.12 MHz RMS. The companion paper's own preferred value, k = 1 (5.2 a.u.), gives 0.44 MHz, worse than the large-anisotropy k = 8.65 (0.236 MHz; different C6iso and point set) (Fig. 3); already at k = 0.95 the state is about 0.9 MHz off at 0.9 G (Fig. 2c). The misfit is mainly below 3.3 G, but the claim is for the full range. The k = 0.63 value is the companion's older "2 conf" method [C-001]; the preprint of Ref. [24] gives 1.36 a.u. (k ≈ 0.26) instead [C-004] (C-04; published version not opened). Also, C6iso and k are never fitted together. Resolving it: a joint fit with intervals, and a statement of which predictions lie inside them.

#### I-2: The scattering-length conclusion is not established (E-01, E-02, E-04)

- The second family, which follows the measured energy to 0.236 MHz, gives -82, 92, 41 a0 at 1.5, 5, 18 G. The first gives 110, 124, 270 a0. So the energy alone does not imply a rise.
- The state being tracked is the 22 G resonance, and a(B) rises towards that pole even with a constant background: with Δ = 1.9 G from Ref. [36] the factor (1 + Δ/(B0 − B)) is 1.09 at 1.5 G and 1.49 at 18 G [C-002]. Dividing it out of the first family still leaves 101, 112 and 182 a0, so the resonance accounts for part of the rise, not necessarily all. The paper makes no such separation.
- The authors can point to Eq. (4), which makes the entrance-channel potential field dependent. It gives no size for the change in a, and the second family does not show the trend.
- The literature values quoted as a "spread" are 122(10), 136(8), 140(7 to 20) and 220(50) a0 [C-006, C-007, C-008, C-002]; the last is a background with the resonance already removed.
- The values are "preliminary", with no method or curve.

Resolving it: a(B) from 0 to 30 G for both families, decomposed into background and poles.

## 4. Minor and cosmetic points

- Footnote [40] is wrong as stated (B-02): at r = a_dd = 129 a0, 6ħ²/(M r²) = h × 8.0 MHz, larger than gJ μB B below 4.6 G.
- The perturbative argument gives the sign of δμ, not its size; a dipole-only calculation by the reviewer gives a slope several times the measured one (B-03).
- No energy uncertainties are given; "below 10 kHz" refers to their contribution to the RMS uncertainty and has no stated basis. Also Ref. [36]'s energies for the same state are deeper by 0.05–0.09 MHz (about -0.65 against -0.58 MHz near 17.5 G) (A-06). Ref. [36]'s binding energies and δμ = 0.128(5) μB should be cited and compared.
- The universal halo regime (|E| ≪ E_vdW ≈ h × 3.5 MHz) holds only towards threshold [C-003]; the paper should give the computed size against B (A-05).
- C12 is not unique: two solutions per manifold exist [C-001]; the choice and the anchor point should be stated (C-01).
- Convergence with ℓmax is shown only at k = 0.8 (C-02).
- The k ≃ 0.63 attribution to Ref. [24] is not borne out by its preprint (C-04).
- Computed scattering lengths and the 136 and 143 G predictions cannot be checked (E-03, E-07).
- The attribution of the family difference to closed-channel coupling is untested (E-05).
- Ref. [45]: the DOI and page (62, 022505) belong to another article; [C-013]; the cited title is Phys. Rev. A 62, 022504, whose record lists three authors, without Kosloff [C-012].
- Ref. [30] still reads "arXiv:2612.XXXXX"; it is arXiv:2612.30919.
- 129 resonances here, 128 in Ref. [19] [C-005].
- p. 3: "agrees only partly with our measurements above ∼ 14 G" for k = 0.5; in Fig. 2a the larger deviations are at low field.
- No data or code availability statement.

## 6. References

Ref. [30] supports the open-channel dominance and convergence for the small-anisotropy parameters it tests. Ref. [36] supports the loss feature; its binding-energy data on the same state are not discussed. Ref. [32] supports the halo concept; its universal regime is not reached at low field. The preprint of Ref. [24] gives an anisotropy of 1.36 a.u., not the k ≃ 0.63 value.

## 7. Methods

Sound: a dense loss survey; bound-state spectroscopy over a wide field range; diagonalization at each field; disclosed selection rules and a block bootstrap. An independent dipole-only solver written for this review lands on the C12 value the paper's calibrations extrapolate to. Gaps: no spectra, energy budget or field calibration; no joint fit; no per-point energy uncertainties to judge the residuals against; no scattering-length method.

## 8. What would settle the open questions

1. a(B), 0–30 G, both families, with resonance poles separated (I-2).
2. A joint fit of C6iso, C6ani and C12 to all energies, both C12 branches, with intervals (I-1).
3. Computed ⟨r⟩ and channel fractions against B for the fitted model.
4. An energy table with uncertainties and a comparison with Ref. [36].

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: broad resonance near 22 G | established |
| A-03: δμ = 0.108(3) μB | established |
| A-04: dominated by the open channel | established |
| A-05: a halo state | established (universal regime only near threshold) |
| D-06: small anisotropy as recently predicted reproduces the energy | established in part |
| E-01: scattering length increases with field | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 129 resonances | 1 | Supported | | Medium |
| A-02 | broad resonance near 22 G | 1 | Supported | | High |
| A-03 | δμ = 0.108(3) μB | 2 | Supported | | High |
| A-04 | open-channel dominated | 2 | Supported | | Medium |
| A-05 | halo state | 2 | Supported | | Medium |
| A-06 | measurement errors add < 10 kHz to RMS uncertainty | 1 | Unsupported | Minor | Medium |
| B-01 | Eq. (4) | 2 | Supported | | High |
| B-02 | Zeeman dominance at a few gauss | 1 | Contradicted | Minor | High |
| B-03 | argument accounts for δμ | 2 | Unsupported | Minor | Medium |
| C-01 | two coefficients only | 2 | Partially Supported | Minor | Medium |
| C-02 | halo branch converged | 2 | Partially Supported | Minor | Medium |
| C-03 | anisotropy range 3–45 a.u. | 1 | Supported | | Medium |
| C-04 | k ≃ 0.63 from Ref. [24] | 1 | Unsupported | Minor | Medium |
| D-01 | minimum at k = 0.625 | 2 | Supported | | High |
| D-02 | k = 1 gives 0.44 MHz | 2 | Supported | | High |
| D-03 | fewer points at large k | 1 | Supported | | High |
| D-04 | one state follows at k = 0.625 | 2 | Supported | | High |
| D-05 | families not discriminated | 1 | Supported | | High |
| D-06 | small predicted anisotropy suffices | 2 | Partially Supported | Major | High |
| D-07 | large anisotropy not required | 2 | Supported | | Medium |
| E-01 | scattering length increases | 2 | Partially Supported | Major | High |
| E-02 | explains reported spread | 2 | Unsupported | Major | Medium |
| E-03 | computed scattering lengths | 2 | Cannot Evaluate | Minor | Medium |
| E-04 | general rule for lanthanides | 2 | Unsupported | Major | Medium |
| E-05 | closed-channel attribution | 2 | Unsupported | Minor | Medium |
| E-06 | second branch is next state | 2 | Supported | | Medium |
| E-07 | 136 and 143 G predictions | 2 | Cannot Evaluate | Minor | Low |
| E-08 | field variation seen in Er | 1 | Supported | | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Karam et al., arXiv:2612.30919 | full_text | confirmed |
| C-002 | Lucioni et al. 2018 | full_text | confirmed |
| C-003 | Chin et al. 2010 | full_text | confirmed |
| C-004 | Li et al. 2017 | full_text | confirmed |
| C-005 | Veschambre et al. 2026 | full_text | confirmed |
| C-006 | Tang et al. 2015 | full_text | confirmed |
| C-007 | Lecomte et al. 2025 | full_text | confirmed |
| C-008 | Böttcher et al. 2019 | full_text | confirmed |
| C-009 | Patscheider et al. 2022 | full_text | confirmed |
| C-010 | Maier et al. 2015 | full_text | confirmed |
| C-011 | Kotochigova and Petrov 2011 | full_text | confirmed |
| C-012 | Kokoouline et al. 2000, PRA 62, 022504 | abstract | confirmed |
| C-013 | Dzierżęga et al. 2000, PRA 62, 022505 | abstract | confirmed |

## Appendix C: Limits of this review

- Journal sources were read as arXiv versions; published versions were not opened. The HAL copy of Ref. [24] was blocked by the session's network policy.
- Ref. [20], [23], [37] and the background references were checked only as records.
- Data points and curves were read from the figure's vector graphics; Ref. [36] values were read by eye from its Fig. 3a (about ± 0.02 MHz).
- The size of the state (A-05) is from a single-channel s-wave calculation with C6 only.
- The reviewer's coupled-channel solver omits the anisotropic term (k = 0); its statements do not test k = 0.625 directly.
- No raw data, spectra or code were available. The computed scattering lengths could not be evaluated.
