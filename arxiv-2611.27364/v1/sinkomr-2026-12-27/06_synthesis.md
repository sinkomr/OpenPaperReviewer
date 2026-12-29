# Review of "Optimizing MHz X-ray photon correlation spectroscopy with burst-mode free-electron laser operation"

| | |
|---|---|
| Paper | arXiv:2611.27364v1 |
| Notices on the paper | none found on https://arxiv.org/abs/2611.27364v1 |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper gives a signal-to-noise formula for pulsed XPCS with fluctuating intensity, combines it with a dose limit to argue for fewer, brighter frames, and demonstrates a cycled three-pulse pattern at the European XFEL. The core dose argument holds: at fixed dose and train number, SNR at a given lag falls as (Nfr−1)^-1/2, and 100- versus 350-pulse data bear it out. The demonstration that three-pulse trains tolerate over ten times more photons per frame than full 350-pulse trains also holds, for one silica suspension. Three things need narrowing. The fluctuation penalty (1−CV²) belongs to giving every frame pair equal weight, not to fluctuating light itself. The data test that factor only where it is 3%, and the model matches them at count rates below about 0.5 (the paper states it for sparse data, ⟨k⟩ < 1). And the rolling scheme's SNR per minute is 59–82% of the full-train mode, and about half of the 100-pulse mode, at the one lag compared.

**In plain language.** The study asks how to get the clearest measurement of tiny particle motions with flashes from an X-ray laser before the flashes disturb the sample. Using fewer, brighter flashes helps, and a new three-flash rhythm lets each flash be much brighter. In the time available, though, the new rhythm does not yet beat the usual method. Some general advice about unsteady flash brightness depends on how the data are averaged.

## 2. What the paper establishes

- The dose-limited scaling and its sequential-mode check: C-01, C-02, D-08.
- Shortest-lag SNR of sequential data follows photon statistics to within about 8% for long runs at k ≈ 0.05–0.5 (narrow form of B-01; B-02, B-04), and SASE fluctuations of CV ≈ 0.16 cost only about 3% (B-03).
- The rolling pattern covers the same delays with three pulses (D-01), yields correlation functions (D-04, D-15), has the highest per-pair SNR (D-09), and keeps silica diffusion at the guide value to more than ten times the full-train count rate (D-07).
- The first-100/last-100 comparison is a clear internal demonstration of cumulative beam effects (D-06).
- The shortfall of the rolling mode is reported openly in the paper with its size (D-10), and fluctuations are correctly set aside as its cause (D-12).
- Raw data are identified by a DOI.

Also supported: A-01, A-02, A-06, C-05, E-02.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The fluctuation formula holds for one way of averaging, and its test does not reach it (A-03, B-01)

Eqs. 17–21 are correct for the equal-weight average of Eq. 11; a simulation run for this review reproduces (1−CV²)⁻². Weighting each pair by k_i k_(i+1) instead gives Var = g2/(Npix Σ k_i k_(i+1)), with no CV penalty (simulated normalised variance 0.92–1.04 for CV² from 0.008 to 0.5). On data, the factor is 0.97, smaller than the 1–8% spread between model and measurement, so the agreement tests photon counting and not the new term. The model also sits ≈2.5 times above the first point of Fig. 2a (Nrep ≈ 10) and, outside the paper's stated sparse regime, 9–42% above the rolling-mode results at k = 2–7.5. The paper does state the estimator (Eq. 11) and that the factor is 0.97, but not that the penalty comes from the weighting, and Sec. 4 calls the dependence "demonstrated". Resolution: state the estimator and noise assumptions, and compare weighted and unweighted analyses on data with differing CV.

#### I-2: "Close to the conventional scheme" per unit time (D-13)

From Table 1, rolling/350-pulse SNR per minute is 0.59–0.82 and rolling/100-pulse 0.39–0.58, at 443 ns only. Sequential runs deliver all their lags at once and gain from log binning, so the gap at long lags is likely larger. Resolution: tabulate SNR per minute against τ, and state the ratio.

## 4. Minor and cosmetic points

- "Inserting a monochromator can reduce the SNR" rests on Eq. 21's penalty, so it needs the condition of equal pair weighting; no monochromatic or seeded data are shown, and lost flux, not treated, would count under any weighting (E-01).
- Fig. 7a plots the reciprocal of its labelled quantity; caption says (1−CV²), legend (1−CV²)² (A-04). Eq. 20 omits 1/((Nfr−1)Nrep).
- The CV → 1 singularity is a property of the equal-weight gamma model (A-05).
- "Irrespective of the sample" holds only for dose-only limits (C-03). The normal-pattern points test the scaling coarsely (C-04).
- Eq. 27 threshold: 0.975 g2⁰ ≈ 0.997 is not reached near k = 3.61 in Fig. 4a; applying it to g2−1 matches the figure. The exponent is written (−k/κ)^γ (D-03).
- The ferritin decrease of g2 shows a beam effect, not specifically damage (D-02); no count rate is given for the conventional ferritin comparison (D-05).
- Contrast is up to ≈10% lower in rolling mode, not identical, and the extra scatter is roughly independent of k (≈0.003–0.005 per pair at q ≥ 0.012 Å⁻¹; a calculation from rounded table values). Beam motion is not excluded (D-11).
- The weakly-scattering benefit is an expectation (D-14).
- "Nfr = 100" data are the first 100 pulses of 350-pulse trains (D-08).
- Missing: silica size and concentration, ferritin concentration and solvent, temperature, doses, the equilibrium criterion. The ferritin decay implies D ≈ 4–5 nm²/µs, against 30 nm²/µs for dilute ferritin in water.
- Off-correlation train differs between App. B and Sec. 3.1. Fig. 3 caption "⟨k⟩ < 0.003 is required" should read ">". Table 1 q labels are unevenly rounded against Fig. 6. The colour bar of Fig. 3 is a natural logarithm, not stated. The g2/g2−1 axis labels of Figs. 4d and 6 are inconsistent.

## 6. References

All 30 listed references match their records; Decking et al. 2020 has a published correction; it is background, and no finding rests on it. Dallari 2021a, Reiser 2022, Hoshino 2026, Chèvremont 2026, Leonau 2026, Lehmkühler 2020, Cao 2020 and Rauer 2026 support their use (the last three from abstracts). Girelli 2025 and Dargasz 2026 support the comparison only in part, giving no matching count rate. Geloni 2010 supports the gamma distribution only in part: for the linear SASE regime, not near saturation. Falus 2006 and Jakeman 1971 could not be checked for the specific statement.

## 7. Methods

Sequential noise accounting is sound over the range tested, the off-train subtraction and exclusions are largely described, and the pulse-subset split is a good control. Gaps: one estimator only, one threshold choice, no equilibrium criterion, sparse sample description, no code statement.

## 8. What would settle the open questions

There are no Critical findings. In order of weight:

1. Reanalyse the existing trains with count-weighted and equal-weight averages over subsets of differing CV (I-1, E-01).
2. Tabulate SNR per minute against τ for 350, 100 and rolling modes (I-2).
3. Vary the rolling cycle length and record shot-resolved beam position (D-11).
4. State the equilibrium and threshold criteria and show sensitivity to them (D-03, D-07).
5. Give sample details and an independent D0.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: SNR formula including fluctuations | established in part |
| B-01: validated against measurements | established in part |
| B-03: fluctuations negligible in this mode | established |
| C-02: fewer, brighter frames at fixed dose | established |
| D-07: over tenfold per-pulse intensity at equilibrium | established |
| D-13: SNR per time close to conventional | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | photon-statistics variance | 1 | Supported | — | High |
| A-02 | fluctuations can cost SNR | 1 | Supported | — | Medium |
| A-03 | SNR formula with fluctuations | 2 | Partially Supported | Major | High |
| A-04 | numerical check of the CV factor | 2 | Partially Supported | Minor | High |
| A-05 | behaviour as CV approaches 1 | 2 | Partially Supported | Minor | High |
| A-06 | log binning helps long delays | 1 | Supported | — | Medium |
| B-01 | model matches sequential data | 2 | Partially Supported | Major | High |
| B-02 | correction costs √2 | 1 | Supported | — | High |
| B-03 | fluctuations negligible here | 2 | Supported | — | High |
| B-04 | SNR over 100 in ten minutes | 1 | Supported | — | High |
| C-01 | intensity at fixed dose | 1 | Supported | — | High |
| C-02 | fewer brighter frames win at fixed dose | 2 | Supported | — | High |
| C-03 | independent of sample | 2 | Partially Supported | Minor | Medium |
| C-04 | normal-pattern thresholds follow scaling | 2 | Partially Supported | Minor | Medium |
| C-05 | rolling point is less steep | 2 | Supported | — | Medium |
| D-01 | three pulses keep the delay range | 2 | Supported | — | High |
| D-02 | ferritin damage onset | 2 | Partially Supported | Minor | Medium |
| D-03 | threshold definition | 2 | Contradicted | Minor | High |
| D-04 | ferritin correlation function assembled | 2 | Supported | — | High |
| D-05 | brighter frames than before | 2 | Unsupported | Minor | Medium |
| D-06 | diffusion rises above a threshold, sooner for late pulses | 2 | Supported | — | High |
| D-07 | tenfold intensity at equilibrium | 2 | Supported | — | Medium |
| D-08 | fewer pulses confirmed by data | 2 | Supported | — | Medium |
| D-09 | rolling gives highest per-pair SNR | 2 | Supported | — | High |
| D-10 | rolling falls short of expectation | 2 | Supported | — | High |
| D-11 | beam motion excluded | 2 | Unsupported | Minor | Medium |
| D-12 | fluctuations do not cause shortfall | 2 | Supported | — | High |
| D-13 | time efficiency close to conventional | 2 | Partially Supported | Major | Medium |
| D-14 | benefit for weak scatterers | 2 | Partially Supported | Minor | Medium |
| D-15 | encouraging for twin-bunch work | 1 | Supported | — | High |
| E-01 | monochromators and seeding | 2 | Partially Supported | Minor | Medium |
| E-02 | XFEL oscillators | 1 | Supported | — | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cao et al., The effect of intensity fluctuations on sequential X-ray photon correlation spectroscopy at the X-ray free electron laser facilities, Crystals 10, 1109 (2020) | abstract | confirmed |
| C-002 | Dallari et al., Microsecond hydrodynamic interactions in dense colloidal dispersions probed at the European XFEL, IUCrJ 8, 775 (2021) | full_text | confirmed |
| C-003 | Hoshino and Tang, Non-uniform interval-pulse X-ray photon correlation spectroscopy for reduced exposure, J. Synchrotron Rad. 33, 382 (2026) | full_text | confirmed |
| C-004 | Girelli et al., Coherent X-rays reveal anomalous molecular diffusion and cage effects in crowded protein solutions, Nat. Commun. 16, 10814 (2025) | full_text | confirmed |
| C-005 | Dargasz et al., Depletion-induced interactions modulate nanoscale protein diffusion in polymeric crowder solutions, PNAS 123, e2524733123 (2026) | full_text | confirmed |
| C-006 | Lehmkühler et al., Emergence of anomalous dynamics in soft matter probed at the European XFEL, PNAS 117, 24110 (2020) | abstract | confirmed |
| C-007 | Leonau et al., A pipeline for megahertz X-ray photon correlation spectroscopy on soft matter samples at the MID instrument of European XFEL, J. Synchrotron Rad. 33, 725 (2026) | full_text | confirmed |
| C-008 | Reiser et al., Resolving molecular diffusion and aggregation of antibody proteins with megahertz X-ray free-electron laser pulses, Nat. Commun. 13, 5528 (2022) | full_text | confirmed |
| C-009 | Falus, Lurio and Mochrie, Optimizing the signal-to-noise ratio for X-ray photon correlation spectroscopy, J. Synchrotron Rad. 13, 253 (2006) | abstract | unverified |
| C-010 | Jakeman, Pike and Swain, Statistical accuracy in the digital autocorrelation of photon counting fluctuations, J. Phys. A 4, 517 (1971) | abstract | unverified |
| C-011 | Geloni et al., Coherence properties of the European XFEL, New J. Phys. 12, 035021 (2010) | full_text | confirmed |
| C-012 | Chèvremont et al., XPCS-Echo and broad relaxation measurements using a bunch-mode data acquisition scheme, arXiv:2609.02645 (2026) | full_text | confirmed |
| C-014 | Rauer et al., Lasing of a cavity-based X-ray source, Nature 650, 93 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- Raw data and analysis were not opened or repeated; the Table 1 and simulation checks use printed values and synthetic data.
- Falus 2006 (publisher refused; no arXiv copy) and Jakeman 1971 (no open copy) are unverified for the statements cited. Cao 2020 and Lehmkühler 2020 were read as abstracts after the publisher or repository hosts could not be reached.
- Girelli, Dargasz, Leonau and Reiser were read as arXiv versions, in the relevant passages.
- The core-card benchmark sources of the checklist were not opened in this run and no finding rests on them.
- Plot readings carry the uncertainties stated; contrast differences of a few percent are near reading precision.
