# Review of "The nature of the "pseudogap" in the insulating phase of highly disordered superconductors"

| | |
|---|---|
| Paper | arXiv:2608.12508v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports planar tunneling on amorphous indium oxide films across the disorder-driven superconductor-insulator transition, with quantum Monte Carlo (QMC) simulations of a disordered attractive Hubbard model. It claims that the gap survives into the insulator, more than doubles with disorder, fills rather than closes with temperature, pushes spectral weight to high energy, and agrees quantitatively with theory. The data show that a low-bias suppression survives into the insulator, is wider in the more resistive states, and fills on warming in the one film shown. The stronger statements do not hold as written. The gap values rest on fits that are not shown and carry no uncertainties, and the paper does not compare them with earlier tunneling, which found about 0.7 meV in a more weakly insulating film. The plotted simulated gaps disagree with the paper's own spectra and gap definition and with the cited calculations for the same model, and no comparison with experiment fixes a common energy scale. No finding is Critical: each headline claim survives in a narrower form.

**In plain language.** Electrons in these very disordered films still seem to be bound in some way even after the film stops conducting well. The measurements show a dip at low voltage that gets wider as the films get more disordered. How large the underlying energy gap is, and how well theory matches it in numbers, is not yet shown.

## 2. What the paper establishes

- A zero-bias suppression that depends on magnetic field is present on both sides of the transition (B-04), and is visibly wider in the more disordered of the two states of Fig. 1a (B-01, F-07).
- The films span superconducting to strongly insulating behaviour (A-03), and high-resistance planar junctions give spectra where a scanning tip would be hard to stabilize (A-01).
- In the simulations the gap has a minimum near the transition, rises at strong disorder, persists into the insulator and fills with temperature (C-01, C-04, C-05, C-06, D-04, D-07), and pairing alone produces a pseudogap (F-09, F-08). These agree qualitatively with earlier calculations.
- The 1.5 K conductance ratio exceeds one at high bias in the sample shown (E-06).
- Fig. 2c overlays the measured and simulated recovery of low-energy weight, with a chosen temperature scale (D-05, in part).
- Raw 0 T and 9 T spectra (Fig. 5) and a two-orientation field study (Fig. 6) are shown, which lets a reader judge the normalization at least partly.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The size and growth of the gap are not secured (B-02, B-03, B-05)

Every value in Fig. 1b is a fit to a fluctuation model, but no fit, fit function, parameter, fit range or uncertainty is shown, and the supplement referred to is absent. The values are not monotonic as plotted (6.1, 6.5, 6.7 kOhm give 1.51, 1.49, 1.35 meV). The superconducting side is two markers, one of them open and unexplained. Sherman et al. measured the same material by the same technique and found about 0.7 meV on both sides of the transition [C-001; C-002 restates it]. Their superconducting value agrees with the present one. Their insulating film is much less insulating at low temperature than the most disordered states here, so it does not test those; but states here that are less resistive at 10 K (4.0 to 6.7 kOhm) give 1.35 to 1.51 meV. Film thickness is not given. The paper cites that work without comparing. Narrower statement supported: the field-sensitive suppression is wider in the more resistive states (half-depth about 2.4 times wider between the two curves of Fig. 1a). Resolution: show the fits and a model-free width, and account for the earlier 0.7 meV.

#### I-2: The simulated gap values conflict with the paper's own spectra and with cited calculations (C-02, C-03)

App. B defines the gap from the separation of the coherence peaks, but Fig. 8a (U = 4t, V = 0.1t) has its peaks near +/-0.8t while Fig. 1d plots about 0.40t, close to where the spectrum first becomes non-zero. At U = 4t Fig. 1d gives about 0.40t at V = 0 and 0.45t at V = 3t; Bouadim et al., same model and method, give about 0.92t and 1.2t [C-003]. At U = 1.5t Fig. 1d gives 0.40t at V = 0 where mean field gives about 0.15t [C-004]; the mean-field curve of the same work rises by only about 1.3 times up to V = 8t. Fig. 1d gives 1.00t at V = 5t, above the strong-localization value U/2 = 0.75t (a flag from a limiting case, not a strict bound). The four U values give the same gap at V = 0. The filling is not stated and the gap definition of App. B does not match the plotted values. The qualitative rise survives. Resolution: state parameters, recompute gaps from imaginary-time decay and reproduce a published point.

![Fig. 1d of the paper](figures/fig1d.png)

*All four U curves start from one value at V = 0, and the U = 1.5t curve reaches 1.0t at V = 5t. From Fig. 1d of Nikolaevsky et al., arXiv:2608.12508v1; cropped.*

#### I-3: The temperature dependence is shown for one narrow-gap spectrum only (D-01, D-02)

Fig. 2a does show filling, much faster than thermal smearing of a fixed gap would give. But the sample is not identified, and its 1.5 K half-depth (about 0.5 mV) resembles the low-disorder curve of Fig. 1a (0.55 mV), not the high-disorder one (1.3 mV). No Delta(T) or T* is extracted, so a constant gap is not demonstrated. Resolution: the temperature series, with fits, of the states that carry the 2 meV values.

#### I-4: The high-energy redistribution is not established (E-01, E-02)

The evidence is an excess of 1 to 11 percent in a ratio of two spectra, with no integral or sum rule, where a field-dependent background or drift would do the same. The abscissa of Fig. 3d has no unit; read in volts it exceeds the stated sweep of 100 mV, so "nearly two orders of magnitude" cannot be checked. The high-energy part of the simulated spectra is the least reliable output of the analytic continuation [C-003]. Resolution: units, raw curves at both fields, and integrated deficit and excess.

#### I-5: Agreement with theory is qualitative (D-05, F-01)

No plot puts measured and computed gaps on a common energy axis, and disorder in kOhm is never related to V/t. The one overlay (Fig. 2c) implies t = 0.215 meV (T/t = T/2.5 K), at which the model gap edges of about 0.4 to 1.1t are 0.09 to 0.24 meV, several times below the fitted 0.65 to 2.15 meV. Resolution: one parameter mapping for all comparisons.

#### I-6: Interpretation and unification go further than the data (F-02, F-03)

Single-particle tunneling in these films is consistent with localized pairs but does not measure them, and the confirmation offered is not quantitative (I-5). No measured pseudogap above Tc of a superconducting film is shown, so the unified connection is a property of the model and of earlier work. Resolution: word both as consistency with the model, or add a two-particle probe and a temperature series of a superconducting film through its Tc.

## 4. Minor and cosmetic points

- A-04: the text says nine measured films; App. A and Fig. 7 give four samples with nine annealing-state curves. The caption already says points are annealing stages, so the trend stands as states of four films, which are not independent replicates.
- A-02: junction resistances are not listed, so the 100-fold criterion cannot be checked.
- A-05: the 9 T normalization is supported only at zero bias for one sample.
- B-06: Fig. 1a is described as two insulating samples in the text and as one sample with a superconducting-side state in the caption and inset.
- C-07: the localized-pair gap comes from enhanced attraction, not "repulsion energy".
- D-03: "similar to that observed at lower disorder" has no data behind it here.
- D-06: ref. [41] reports gap filling in an overdoped cuprate, not a fingerprint of strong coupling [C-007].
- E-03: the bandwidth explanation is not tested.
- E-04: at V = 6t the low-temperature curve, not the high-temperature one, is higher over much of the high-energy range.
- E-05: omega_max also grows from plain disorder broadening of the band.
- F-04: the abstract says spectroscopic confirmation was inaccessible; a gap in a weakly insulating InO film had been reported in ref. [37] [C-001]. The claim holds for films as strongly insulating as the most disordered states here and should say so.
- F-05: the priority statement was not checked.
- F-06: a field-orientation test does not address thermal filling at zero field.
- Text: Eq. B2's sign does not match Eq. B1; App. A cites "David et al." (a first name); ref. [1] has a scrambled author list and ref. [6] has no title.

## 6. References

Refs. [37] and [38] support gap survival and the method, not growth [C-001, C-002]; ref. [38] restates the fits of ref. [37]. Ref. [39] supports the qualitative theory but not the values of Fig. 1d [C-003]. Ref. [42] supports its use [C-004]. Ref. [40] gives a model but not the paper's numbers [C-005]. Ref. [20] supports its use [C-006]. Ref. [41] supports the statement only in part [C-007]. All were read as arXiv versions.

## 7. Methods

High-resistance planar junctions are a suitable way to reach the insulator, and raw data and a field-orientation control are shown. The gaps are: the normalization assumptions over the full bias range, unshown gap fits, an incomplete sample record, missing simulation parameters and continuation checks, no common energy scale, no uncertainties and no data statement.

## 8. What would settle the open questions

1. Fits behind Fig. 1b with uncertainties, plus half-depth widths, per film and annealing stage (with 2 and 3 below, addresses I-1 to I-6).
2. A sample table with thickness, resistances and which figure uses which sample.
3. Simulation parameters per panel, gaps from imaginary-time decay, and one reproduced published point; then one mapping to experiment.
4. Raw spectra at several fields over the full bias range, and temperature series for a 2 meV state and a superconducting state.
5. Integrated low-bias deficit and high-bias excess.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: fitted gap grows monotonically by more than two | established in part |
| B-04: gap survives across the SIT | established |
| B-05: gap more than twice the superconducting-side value | established in part |
| D-02: gap fills rather than closes | established in part |
| E-01: weight redistributes far above the gap | established in part |
| F-01: striking agreement of experiment and theory | established in part |
| F-02: confirmation of the Cooper-pair insulator | established in part |
| F-03: unified connection with the pseudogap above Tc | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | High-resistance junctions and current detection | 1 | Supported | — | Medium |
| A-02 | Equipotential criterion for the film electrode | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Range of samples | 1 | Supported | — | High |
| A-04 | Number of films | 1 | Contradicted | Minor | High |
| A-05 | Normalization by the 9 T spectrum | 2 | Partially Supported | Minor | Medium |
| B-01 | Wider dip in the more disordered state | 2 | Supported | — | High |
| B-02 | Monotonic growth of the fitted gap | 2 | Partially Supported | Major | Medium |
| B-03 | Gap extraction by the fluctuation model | 2 | Cannot Evaluate | Major | High |
| B-04 | Gap survives across the transition | 1 | Supported | — | High |
| B-05 | Gap more than doubles on the insulating side | 3 | Partially Supported | Major | Medium |
| B-06 | Which spectra Fig. 1a compares | 1 | Contradicted | Minor | High |
| C-01 | Simulated gap grows at large disorder | 2 | Supported | — | Medium |
| C-02 | Factor of two at weak coupling | 2 | Unsupported | Major | Medium |
| C-03 | Gap values in Fig. 1d | 2 | Contradicted | Major | Medium |
| C-04 | Non-monotonic gap near the transition | 1 | Supported | — | High |
| C-05 | Superconducting below, paired insulator above | 1 | Supported | — | Medium |
| C-06 | Fluctuations included in DQMC | 1 | Supported | — | High |
| C-07 | Mechanism of the gap growth | 1 | Partially Supported | Minor | High |
| D-01 | Gap energy constant up to T* | 2 | Unsupported | Major | High |
| D-02 | Gap fills rather than closes; coherence peaks suppressed | 2 | Partially Supported | Major | Medium |
| D-03 | Same evolution at lower disorder | 1 | Unsupported | Minor | High |
| D-04 | Simulated filling with temperature | 2 | Supported | — | Medium |
| D-05 | Quantitative comparison of filling | 2 | Partially Supported | Major | Medium |
| D-06 | Gap filling as a cuprate fingerprint | 1 | Partially Supported | Minor | Medium |
| D-07 | Simulated filling at weak disorder | 1 | Supported | — | High |
| E-01 | Weight redistributed far above the gap | 2 | Partially Supported | Major | Medium |
| E-02 | Extent of nearly two orders of magnitude | 2 | Unsupported | Major | Medium |
| E-03 | Bandwidth explains the scale mismatch | 2 | Unsupported | Minor | Medium |
| E-04 | Caption: more states at high energy at higher temperature | 1 | Partially Supported | Minor | Medium |
| E-05 | omega_max as a measure of redistribution | 2 | Partially Supported | Minor | Medium |
| E-06 | Measured increase at high energy | 1 | Supported | — | Medium |
| F-01 | Agreement between experiment and theory | 2 | Partially Supported | Major | High |
| F-02 | Confirmation of the Cooper-pair insulator | 3 | Partially Supported | Major | Medium |
| F-03 | Unified connection with the pseudogap above Tc | 3 | Partially Supported | Major | Medium |
| F-04 | Earlier confirmation was inaccessible | 2 | Partially Supported | Minor | Medium |
| F-05 | Priority statement | 3 | Cannot Evaluate | Minor | Low |
| F-06 | Vortices excluded as cause of filling | 2 | Unsupported | Minor | High |
| F-07 | Coherence peaks vanish while the gap stays | 2 | Supported | — | Medium |
| F-08 | Island picture | 1 | Supported | — | Medium |
| F-09 | Pairing alone can produce a pseudogap | 2 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sherman et al. 2012 [37] | full_text | confirmed |
| C-002 | Sherman et al. 2014 [38], preprint | full_text | confirmed |
| C-003 | Bouadim et al. 2011 [39] | full_text | confirmed |
| C-004 | Ghosal et al. 2001 [42] | full_text | confirmed |
| C-005 | Dentelski et al. 2018 [40] | full_text | confirmed |
| C-006 | Sacépé et al. 2011 [20] | full_text | confirmed |
| C-007 | Tromp et al. 2023 [41] | full_text | confirmed |

## Appendix C: Limits of this review

- The supplement the paper refers to was not available, nor raw data or code.
- All sources were read as arXiv versions; published versions were not opened.
- Plot values were read from 300 dpi renderings.
- Review calculations (clean mean-field gaps, thermal smearing of a fixed gap, temperature-axis mapping) are simple estimates, not reanalyses.
- No priority search was made (F-05).
- No person has checked this review.
