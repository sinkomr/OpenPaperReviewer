# Review of "Spectroscopic signatures of Kohn anomaly in a topological crystalline insulator"

| | |
|---|---|
| Paper | arXiv:2606.25381v2 (listing gives journal reference Phys. Rev. B 114, 225111 (2026); published version not opened) |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports terahertz reflection from Pb0.77Sn0.23Se between 40 and about 220 K and says a surface phonon near 1 THz softens, broadens and becomes Fano-like below about 120 K, which it calls a Kohn anomaly from coupling to topological surface states. The temperature dependence of the reflected signal and of the resonance amplitude is visible in the data. The central reading is not established. The most important reason is in the paper's own Fig. 4d: the measured frequency rises on cooling, smoothly through 120 K, and "softening" exists only relative to an extrapolated curve, which also does not continue the fitted curve it is drawn from. The linewidth shows no resolved change, the jump in the Fano parameter disappears when a constant baseline is allowed, and the cited surface-phonon study, on a neighbouring composition (x = 0.30), places the surface mode at about 1.9-2.2 THz, not 1 THz.

**In plain language.** The authors shine very short far-infrared pulses on a crystal and watch how a vibration changes with temperature. They say the vibration gets slower when the material enters a special electronic phase. Their own points show it getting slightly faster, and the "slowing" is measured against a guessed curve. Other signs they offer depend on how the data were fitted.

## 2. What the paper establishes

- The reflected transient changes with temperature: the main peak is larger and the ringing after it is stronger at low temperature (B-01), and the low-frequency reflectance, as plotted, rises on cooling (C-01).
- A resonance-like feature near 0.9 THz grows strongly on cooling in the x = 0.23 crystal (Figs. 4a, 7) and has no comparable counterpart in the x = 0.15 crystal (D-05). Its fitted frequency is 0.8-1.0 THz.
- The gap curve used for orientation matches a published parametrisation (A-03), and the detection is field-resolved (A-04), which is what makes an imaginary part available.
- Showing both the real and imaginary parts, a second composition, and fits over many temperatures is useful practice; the vector figures allowed the fits to be checked.
- A-01 and F-02 stand as routine statements.

## 3. Main problems

### 3.1 Critical

#### I-1: Softening and a change at 120 K are not established (E-04, E-05, E-06)

Fig. 4d: f0 = 0.80 THz at 180 K, 0.87 at 150, 0.93 at 120, 0.98 at 40. The frequency rises on cooling, with no dip and no feature at 120 K. The paper defines softening against an anharmonic baseline, and the points do level off below about 90 K, so a shortfall can be drawn. Its size is not fixed: the dashed curve reaches 2.07 THz at 40 K, but Eq. (4) fitted to the paper's own solid curve (T >= 130 K) gives 1.41, and refits to points above 120 K give 1.1-1.5. The quoted deviation above 50 % is therefore not established (0.1-0.35). With a background allowed in the line-shape fit, f0 is nearly flat at all temperatures. The central widths of Fig. 4c do turn near 125 K, but within their error bars. Resolution: an independently fixed bare-phonon baseline and a measured anomaly against it.

![Refits of Fig. 4](figures/refit_fig4.png)

*Panel (c): measured frequency (black), the paper's dashed extrapolation (dots) and the continuation of its own solid fit (orange). Panels (a), (b): see I-3. Redrawn by the reviewer from the vector data of Fig. 4 of Li et al., arXiv:2606.25381v2, with refits added.*

#### I-2: The linewidth deviation is not resolved (E-02)

Measured widths below 120 K (1.54-1.75) agree within errors with those above (1.49-1.96), and one constant fits all 13 points (chi-square 5.1, digitized error bars). The paper's dashed curve reads 0.99 at 40 K against a measured 1.75, and the central values do flatten below about 125 K. But the extrapolation carries an uncertainty of about 0.5 when refitted to the published points, and the rise above Tp that anchors it is flat in refits with no or a constant baseline. The added electron-phonon term (E-03, I-6) is smooth, has unreported constants and is also non-zero above Tp. Resolution: smaller uncertainties, a wider temperature range, and a trivial-phase control width.

#### I-3: The abrupt change of Fano asymmetry depends on the fit (D-04)

Eq. (1) is fitted without a background, and the cited source subtracts one [C-005]. The plotted trough-to-peak ratio changes smoothly (1.2 at 125 K to 1.7 at 40 K), and refits with a constant baseline give 1/q^2 = 0.89-0.97 at 40, 80, 110 and 125 K with much smaller residuals (panel b above; Topic 3). Refits without a baseline follow the paper at 40-110 K, but not at 125 K (1.46 against 1.02). The refits cover the seven plotted traces and not 120 K, and use plotted data whose own processing is unknown. Resolution: refit raw spectra with a stated background.

#### I-4: The mode is not identified as the surface phonon (D-01, E-09)

The identification rests on Ref. [23], which reports the shear-vertical surface resonance of Pb0.7Sn0.3Se at about 9.0 meV (2.18 THz) in the trivial phase and 7.8 meV (1.89 THz) at the zone centre in the topological phase, falling to 5.8 meV only at finite momentum [C-001]. Optical light probes the zone centre. Ref. [27] assigns a low-frequency branch to such modes only tentatively, and that branch softens on cooling [C-002]. The x = 0.15 control does not isolate topology, since the x = 0.23 feature is also present above Tp (I-7). Bulk polar modes, plasmon-phonon mixing, surface damage from polishing and processing are not excluded. Without the identification, the Fano shape does not show interference with Dirac fermions (E-09). The composition in [23] differs (0.30), so the point rests on a factor of about two that a change of x from 0.30 to 0.23 is not shown to produce or exclude. Resolution: zone-centre surface-phonon data for this composition and a surface-sensitivity test.

#### I-5: The Kohn anomaly and the proposed marker of the transition do not follow (E-07, F-01)

A Kohn anomaly is a feature in phonon dispersion near 2kF, seen in the cited work by momentum-resolved helium scattering [C-007, C-001]. No dispersion is measured here, and the three observations offered in its place fail for the reasons in I-1 to I-4. No observable locates the transition with a feature resolved above its uncertainty. Resolution: momentum-resolved measurements across the transition.

### 3.2 Major

#### I-6: Fits that do not discriminate (D-03, E-03)

The no-baseline Fano fits visibly miss the 40 and 80 K data. The combined width fit agrees with the data but so does a constant. Report residuals, parameters and errors, and compare models.

#### I-7: Bulk carriers, the reflectance scale and the control are not accounted for (B-05, C-02, C-04, D-06)

Transport on this composition from the same growth route shows a bulk electron density of 2.3-3.2 x 10^18 cm^-3, mobility rising steeply on cooling and a very small surface contribution [C-003]. That explains higher reflection and longer scattering time without surface states. The plotted reflectance (0.58 at 0.065 THz, levelling off) does not show Hagen-Rubens behaviour: for an absolute reflectance that transport implies about 0.9 or more (an estimate, assuming this crystal resembles those), and Appendix B suggests the plot is instead relative to a 240 K spectrum. The control comparison of D-06 also does not match carrier density.

#### I-8: The temporal weight does not locate a transition (B-04)

rho is undefined, sampled unevenly, measured once and has no uncertainty; its numerical derivative peaks at 120-125 K with a second steep interval at 130-135 K.

#### I-9: Two claims hold only in a narrower form (D-02, E-08)

The 220 K spectrum is single-peaked and the up-down feature grows strongly on cooling. A change from Lorentzian to Fano shape on entering the topological phase does not follow: by the paper's Fig. 4b, 1/q^2 is about 1 at 120-180 K, already a purely dispersive line in Eq. (1). Likewise the data give no sign of a structural instability, since the frequency stays finite and rises on cooling, but they do not show an electronic reconstruction.

## 4. Minor and cosmetic points

- A-02: 120 K is a model value; ARPES on this composition gives slightly below 100 K, and published estimates span 100-160 K.
- B-02: peak normalization does not give equal reflected power.
- B-03: the 1.0 ps modulus falls then rises; Fig. 2c's axis factor differs tenfold from Fig. 2b.
- C-03: "almost three-fold" depends on an unstated comparison temperature (1.7-3).
- C-05: temperature independence of the bulk mode is not shown.
- D-07: the plotted linewidth is an angular rate (2 pi times the frequency width) labelled THz.
- E-01: data above Tp do not test the anharmonic form.
- F-03: no light-field control is studied. F-04: "largely unexplored" overlooks cited work.
- G-01: Ref. [23] does not report SH modes appearing. G-02: the condition that the Dirac point sits at E_F is not stated.
- Fig. 4a and Fig. 7 have no y-scale values; "temporal weight over 0.2-2 THz" in the Fig. 2 caption should read ps; "desceased" and Eq. (10)'s self-reference are typos.

## 6. References

[22] supports the gap curve. [29] supports the formulae but its background step is not carried over. [18] supports growth and the transition, at a lower temperature than quoted. [27] gives only tentative support for the surface-mode assignment. [23] does not support a surface mode at 1 THz. [20] supports the background it is cited for. Others were checked for record only.

## 7. Methods

Reflection-to-conductivity processing is undescribed, Re sigma goes negative, and its scale is far below dc transport. The real and imaginary parts imply different linewidths below about 110 K (roughly a factor of two at 40 K). Fits omit the background; baselines for the extrapolations are unconstrained; the control differs in more than topology; error bars are undefined; no data are deposited. Sound: a control composition was measured and data and fits are shown across many temperatures.

## 8. What would settle the open questions

Smallest set for the Critical findings (first three):

1. Raw reference and sample transients, the inversion, and every subtraction; check against dc transport on the same crystal.
2. A single complex (Re and Im) fit with a stated background at all temperatures, with parameter errors.
3. Independent identification of the mode: zone-centre surface-phonon data or a surface-sensitivity test, and a bare-phonon baseline from a sample without surface states.
4. Controls matched in carrier density, a composition series, and repeat runs with dense temperature steps.
5. Momentum-resolved phonon data across the transition.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-04: pronounced softening across the transition | not established |
| D-01: 1 THz mode is the SV surface phonon | not established |
| D-02: Lorentzian at high T, Fano on cooling | holds in narrower form |
| D-04: abrupt change of 1/q^2 near Tp | not established |
| E-02: linewidth deviates from anharmonicity | not established |
| E-06: changes in frequency and width near 120 K | not established |
| E-07: Kohn anomaly and strong coupling | not established |
| E-08: electronic rather than structural origin | holds in narrower form (no instability seen) |
| E-09: interference with Dirac fermions | not established |
| F-01: spectroscopic route to the onset of a topological phase | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystals from vapour growth | 1 | Supported | none | Medium |
| A-02 | Transition at about 120 K | 1 | Partially Supported | Minor | High |
| A-03 | Calculated gap sign and curve | 1 | Supported | none | High |
| A-04 | Field-resolved detection | 1 | Supported | none | High |
| B-01 | Peak signal rises on cooling | 1 | Supported | none | High |
| B-02 | Normalization equals equal power | 1 | Contradicted | Minor | High |
| B-03 | Modulus at 0.5, 1.0 ps rises | 1 | Contradicted | Minor | High |
| B-04 | Slope change of temporal weight | 2 | Partially Supported | Major | Medium |
| B-05 | Weight from Dirac fermions | 2 | Unsupported | Major | High |
| C-01 | Reflectance rises on cooling | 1 | Supported | none | Medium |
| C-02 | Hagen-Rubens response | 2 | Unsupported | Major | Medium |
| C-03 | Threefold scattering time | 1 | Partially Supported | Minor | Medium |
| C-04 | Dirac fermions and hybridization | 2 | Unsupported | Major | High |
| C-05 | Bulk mode T-independent | 1 | Unsupported | Minor | High |
| D-01 | 1 THz mode is SV surface mode | 3 | Unsupported | Critical | Medium |
| D-02 | Lorentzian to Fano evolution | 2 | Partially Supported | Major | Medium |
| D-03 | Fano fits describe data | 1 | Partially Supported | Major | High |
| D-04 | Abrupt change of 1/q^2 | 2 | Unsupported | Critical | Medium |
| D-05 | Mode absent at x = 0.15 | 2 | Supported | none | Medium |
| D-06 | Control proves surface-state origin | 3 | Unsupported | Major | High |
| D-07 | Linewidth and frequency values | 1 | Partially Supported | Minor | High |
| E-01 | Anharmonic width above Tp | 2 | Partially Supported | Minor | High |
| E-02 | Width deviates below Tp | 2 | Unsupported | Critical | Medium |
| E-03 | Combined e-ph fit | 2 | Partially Supported | Major | Medium |
| E-04 | Pronounced phonon softening | 3 | Unsupported | Critical | Medium |
| E-05 | Deviation above 50 percent | 3 | Unsupported | Major | High |
| E-06 | Changes at 120 K | 2 | Unsupported | Critical | Medium |
| E-07 | Kohn anomaly | 3 | Unsupported | Critical | High |
| E-08 | Electronic, not structural | 2 | Partially Supported | Major | Medium |
| E-09 | Interference with Dirac fermions | 3 | Unsupported | Critical | Medium |
| F-01 | Route to identify onset | 3 | Unsupported | Critical | High |
| F-02 | Direct access to excitations | 1 | Supported | none | Medium |
| F-03 | Coupling manipulable | 2 | Unsupported | Minor | High |
| F-04 | Dynamics unexplored | 1 | Partially Supported | Minor | High |
| G-01 | SV and SH modes per Ref. 23 | 1 | Partially Supported | Minor | High |
| G-02 | e-ph expression derivation | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kalish et al., PRL 122, 116101 (2019) | full_text | confirmed |
| C-002 | Xiao et al., ACS Photonics 9, 765 (2022) | full_text | confirmed |
| C-003 | Dziawa et al., Nat. Mater. 11, 1023 (2012) | full_text | confirmed |
| C-004 | Krizman et al., PRB 98, 245202 (2018) | full_text | confirmed |
| C-005 | Xu et al., Nat. Commun. 8, 14933 (2017) | full_text | confirmed |
| C-006 | Woźny et al., New J. Phys. 26, 063008 (2024) | full_text | confirmed |
| C-007 | Zhu et al., PRL 107, 186102 (2011) | abstract | confirmed |

## Appendix C: Limits of this review

- The published journal version was not opened; all findings refer to arXiv v2.
- [23] was read as an accepted manuscript; [18], [22], [27], [29] as preprints. [39]-[41] were not opened; no finding relies on them.
- Several checklist benchmarks (reflection inversion, Kramers-Kronig, baseline constraint, control design) are the reviewer's judgement, not a verified source.
- Refits use values extracted from the vector graphics of Figs. 4 and 7, not raw data; amplitudes are in plot units. Error bars for the chi-square test were read from the same graphics.
- No data or code were available. No person has checked this review.
