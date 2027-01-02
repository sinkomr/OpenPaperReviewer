# Review of "Phonon scattering mechanisms in WTe2 observed by ultrafast coherent phonon spectroscopy"

| | |
|---|---|
| Paper | arXiv:2607.07087v1 |
| Notices on the paper | none found (arXiv listing checked) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures coherent phonons in a bulk Td-WTe2 crystal from 4.6 to 300 K and fits the temperature dependence of three modes. The data are dense, and the 2.4 THz mode's decay rate has a concave step that ordinary anharmonic decay cannot produce. The fits, however, put ħν where the phonon energy hν belongs: the printed coefficients reproduce the plotted curves only with that substitution, so all phonon energies in the analysis are too small by 2π. The quoted coefficients and the "~10%" four-phonon share do not stand. Refitting with hν (done here on digitized points) keeps the qualitative picture for the two high-frequency modes and still allows a phonon-electron term for the 2.4 THz mode, but with different numbers. That mechanism, its mode selectivity, the Lifshitz link and the screening explanation remain hypotheses.

**In plain language.** The authors watched how atoms in a crystal vibrate after a very short laser flash, at many temperatures. One vibration behaves unusually, and the measurement of that looks solid. The formulas used to interpret all the vibrations contain a factor-of-6.28 error in the vibration energy. The proposed explanations for the unusual behaviour are plausible but not shown.

## 2. What the paper establishes

- Seven A1 modes are resolved and persist from 4.6 to 300 K with no structural change (A-01, A-02), at a pump fluence far below the switching scale (A-03).
- The 2.4 THz decay rate departs from any positive-coefficient anharmonic law, and the shape repeats at five fluences (C-01). This is the firmest new result.
- The ω7 decay rate needs more than a three-phonon term (B-03); this survives the correction.
- The Fermi-factor linewidth form (C-04), the shared factor in the frequency shift for idealized parallel bands (C-05), the exclusion of the 565 K structural transition (D-01) and the single-pulse heating estimate (A-05) are sound.
- Methods done well: a fine temperature grid with small scatter, a fluence series at five values, and error bars on fitted quantities.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: Phonon energies in the fits are too small by 2π (B-01, B-04, F-01)

Eq. (1) uses cos(2πω_i t), so ω is an ordinary frequency ν and the phonon energy is hν. Eqs. (2)-(9) write ħω. With the printed ω7 coefficients and ħν, the terms at 300 K are −0.138 THz and 0.207 ps⁻¹, matching Fig. 3(c,d) (data changes −0.142 THz and about 0.21 ps⁻¹). With hν they give −0.014 THz and 0.0085 ps⁻¹. Least-squares fits to points digitized from the vector figure return the printed four coefficients to within about 2% only with ħ. The same substitution accounts for the Γ3ph values of Fig. 5(d) and the dashed curves of Fig. 3(f).

![Printed omega-7 coefficients evaluated with h-bar times nu and with h times nu, against points from Fig. 3](figures/omega7_refit.png)

*What to look at: the dashed curves, which use the physical phonon energy, miss the data by about an order of magnitude. Redrawn from points digitized from Fig. 3(c,d) of Akei et al., arXiv:2607.07087v1; curves computed by this review from the printed coefficients, with the unprinted offsets ω0 and Γ0 set to match.*

Refitting with hν: ω6 is still described by a three-phonon form; the ω7 decay rate still needs four-phonon (ω3ph ≈ −0.046, ω4ph ≈ +0.0003, Γ3ph ≈ 0.011, Γ4ph ≈ 0.0069), with a poorer frequency fit (rms 0.0034 against 0.0012 THz). All coefficients, ω_a and term sizes need refitting (B-01).

#### I-2: The four-phonon share is not "∼10%" over the measured range (B-05)

In Fig. 3(d) the "Three-phonon process" curve rises only 0.033 ps⁻¹ of a total rise of about 0.21 ps⁻¹ by 300 K, so four-phonon supplies about 84% of it. The ∼10% matches the T → 0 share, Γ4ph/(Γ3ph+Γ4ph) = 11%; with the printed coefficients the four-phonon part passes half of the anharmonic linewidth above about 60 K. Even with hν it would be 52% of the rise at 300 K.

#### I-3: The phonon-electron identification rests on one flexible fit (C-03, C-06)

The Fermi-difference form is standard for the linewidth [C-004], and for the paper's idealized parallel bands the frequency shift carries the same factor [C-011], as in ref. [32] [C-010]. But its energy ω_a, which sets where the feature appears, is free and unreported, and no band calculation, selection rule or control is offered. Refit with hν the decay rate is still described (ω_a ≈ 155 K), with a phonon-electron coefficient about six times smaller. A computed mode-resolved self-energy, or a doping control, would decide it.

#### I-4: Why only this mode couples is not shown (C-07)

No coupling constant or resonant density of states is computed for any mode. The tr-ARPES work cited sees band shifts for all four high-frequency modes [C-003] (C-08), the 1/√ω prefactor does not rank matrix elements (C-09), and a long total lifetime does not split channels (C-10).

#### I-5: The fluence analysis and screening explanation (E-01, E-02, E-03)

Only the decay-rate phonon-electron coefficient shows a resolved drop; the frequency coefficient is constant within its errors. The drop requires ω_a held fixed. The largest fluence effect, a nearly temperature-independent rise of 0.027 to 0.038 ps⁻¹ between 3 and 100 µJ/cm², is absorbed in Γ0 and not discussed. No carrier density or screened coupling is estimated, and heating, hot-carrier occupation and fit degeneracy are not separated from screening.

## 4. Minor and cosmetic points

- The 2.4 THz mode is called non-monotonic, but measured frequency and decay rate are monotonic in Figs. 3(e,f) and 5(a,b); only the fitted phonon-electron component turns over. The feature is a change of slope near 100 K, as p. 5 says (C-02).
- The Lifshitz link is not established: nothing measured on this crystal locates a transition, and the fitted model gives the slope change by thermal activation without one. Bulk-crystal ARPES places it near 160 K [C-001]; ref. [40], cited for ∼100 K in thick samples, could not be read (D-02, Cannot Evaluate; D-03). The paper words the link as a possibility.
- The 4.6 K fit departs from the data beyond about 30 ps (A-04).
- Cumulative heating at 80 MHz is not estimated, and neglecting diffusion does not bound it (A-06).
- A three-phonon law for ω6 does not identify the channel (B-02); the dispersion argument for ω7 excludes only the symmetric acoustic channel (B-06).
- Refs. [42] and [43] support less than stated (E-05, E-06); ref. [19] shows anharmonic behaviour for the frequency only (C-09).
- Dynamical Lifshitz control is a prospect resting on unestablished links (D-04).
- Run-to-run frequency difference at 4.6 K is about 0.005 THz, similar to the fitted anomaly (E-04).
- Cosmetic: the Fig. 3 caption cites Eqs. (6), (7) for a fit made with (8), (9); the text names ω_ph-ph and Γ_ph-ph, which the equations do not contain; ω7 at 300 K is 6.31 THz in the text and about 6.33 THz in Fig. 3(c); Γ_ph-e has no unit in Fig. 5(d).

## 6. References

Refs. [5], [24], [26] and [32] support their use. Refs. [14], [17], [19], [43] and [9] support it in part. Ref. [42] does not support the screening statement. Ref. [40] could not be read. Published versions of several were not opened; the preprint was read instead.

## 7. Methods

The measurement is sound for its main product. Gaps: steady-state heating, undisclosed spot sizes and residuals, the ħν substitution, unreported fit parameters, no derivation shown for the frequency-shift term, and no data or code statement.

## 8. What would settle the open questions

Smallest set that resolves the main findings (there are no Critical ones): items 1 and 2.

1. Refit all modes and fluences with exp(hν/n k_B T); report ω0, Γ0, ω_a, all coefficients, covariances and term sizes at 300 K.
2. Compute the electron-phonon shift and linewidth for ω2 to ω7 from the band structure.
3. Locate the Lifshitz temperature of this crystal (Hall, thermopower or ARPES).
4. Report spot sizes and a steady-state thermal estimate, or measure the local temperature.
5. Fit all fluences globally with shared ω_a and show Γ0(F).
6. Deposit traces and fit code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: anharmonic model describes the two high-frequency modes | established in part |
| C-01: the 2.4 THz mode departs from anharmonic decay | established |
| C-03: the departure is phonon-electron scattering | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | seven modes | 1 | Supported |  | High |
| A-02 | no new modes | 1 | Supported |  | High |
| A-03 | fluence below damage | 1 | Supported |  | Medium |
| A-04 | fit quality | 1 | Partially Supported | Minor | Medium |
| A-05 | heating estimate | 1 | Supported |  | Medium |
| A-06 | cumulative heating | 1 | Unsupported | Minor | Medium |
| B-01 | anharmonic description of ω6 and ω7 | 1 | Partially Supported | Major | High |
| B-02 | ω6 dominated by three-phonon | 1 | Partially Supported | Minor | Medium |
| B-03 | ω7 beyond three-phonon | 2 | Supported |  | Medium |
| B-04 | ω7 fit parameters | 1 | Contradicted | Major | High |
| B-05 | four-phonon share | 2 | Contradicted | Major | High |
| B-06 | kinematic argument | 2 | Unsupported | Minor | Medium |
| C-01 | ω2 departs from anharmonic decay | 2 | Supported |  | High |
| C-02 | non-monotonic behaviour | 2 | Contradicted | Minor | High |
| C-03 | phonon-electron interpretation | 2 | Partially Supported | Major | Medium |
| C-04 | Fermi-factor linewidth | 1 | Supported |  | High |
| C-05 | frequency-shift formula | 2 | Supported |  | Medium |
| C-06 | fit as support | 2 | Partially Supported | Major | Medium |
| C-07 | why only ω2 | 2 | Unsupported | Major | Medium |
| C-08 | tr-ARPES citation | 1 | Partially Supported | Minor | High |
| C-09 | g largest for lowest mode | 2 | Unsupported | Minor | High |
| C-10 | lifetime argument | 2 | Unsupported | Minor | High |
| D-01 | structural transition excluded | 1 | Supported |  | High |
| D-02 | thick-sample Lifshitz temperature | 2 | Cannot Evaluate | Minor | Low |
| D-03 | Lifshitz origin | 3 | Unsupported | Minor | Medium |
| D-04 | dynamical Lifshitz control | 3 | Unsupported | Minor | High |
| E-01 | opposite fluence trends | 2 | Partially Supported | Major | Medium |
| E-02 | phonon-electron share falls | 2 | Partially Supported | Major | Medium |
| E-03 | screening | 2 | Unsupported | Major | Medium |
| E-04 | run-to-run differences | 1 | Partially Supported | Minor | Medium |
| E-05 | Sohier citation | 1 | Unsupported | Minor | High |
| E-06 | Pan citation | 1 | Partially Supported | Minor | High |
| F-01 | general framework | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wu et al., Temperature-Induced Lifshitz Transition in WTe2, Phys. Rev. Lett. 115, 166602 (2015), doi:10.1103/PhysRevLett.115.166602 | full_text | confirmed |
| C-002 | Tao et al., Td to 1T′ structural phase transition in the WTe2 Weyl semimetal, Phys. Rev. B 102, 060103 (2020), doi:10.1103/PhysRevB.102.060103 | full_text | confirmed |
| C-003 | Hein et al., Mode-resolved reciprocal space mapping of electron-phonon interaction in the Weyl semimetal candidate Td-WTe2, Nat. Commun. 11, 2613 (2020), doi:10.1038/s41467-020-16076-0 | full_text | confirmed |
| C-004 | Osterhoudt et al., Evidence for dominant phonon-electron scattering in Weyl semimetal WP2, Phys. Rev. X 11, 011017 (2021), doi:10.1103/PhysRevX.11.011017 | full_text | confirmed |
| C-005 | He et al., Coherent optical phonon oscillation and possible electronic softening in WTe2 crystals, Sci. Rep. 6, 30487 (2016), doi:10.1038/srep30487 | full_text | confirmed |
| C-006 | Jiang, Gao, Wang, Raman fingerprint for semi-metal WTe2 evolving from bulk to monolayer, Sci. Rep. 6, 19624 (2016), doi:10.1038/srep19624 | full_text | confirmed |
| C-007 | Sohier, Calandra, Mauri, Two-dimensional Fröhlich interaction in transition-metal dichalcogenide monolayers, Phys. Rev. B 94, 085415 (2016), doi:10.1103/PhysRevB.94.085415 | full_text | confirmed |
| C-008 | Pan et al., Momentum-resolved signatures of carrier screening effects on electron-phonon coupling in MoS2, ACS Nano 19, 11381 (2025), doi:10.1021/acsnano.5c00744 | full_text | confirmed |
| C-009 | Akei et al., Role of interlayer shear phonons on lattice symmetry switching in the transition metal dichalcogenide WTe2, Phys. Rev. B 112, L140101 (2025), doi:10.1103/pg5k-2jmr | full_text | confirmed |
| C-010 | Hou et al., Probing anisotropic quasiparticle dynamics and topological phase transitions in quasi-1D topological insulator ZrTe5, Adv. Sci. 12, e04798 (2025), doi:10.1002/advs.202504798 | full_text | confirmed |
| C-011 | Lazzeri and Mauri, Nonadiabatic Kohn anomaly in a doped graphene monolayer, Phys. Rev. Lett. 97, 266407 (2006), doi:10.1103/PhysRevLett.97.266407 | full_text | corrected |
| C-014 | Luo et al., Nonlinear infrared photocurrent driven by Lifshitz transition, Infrared Phys. Technol. 152, 106244 (2026), doi:10.1016/j.infrared.2025.106244 | none | unverified |

## Appendix C: Limits of this review

- Refits used points digitized from figures (Fig. 3 from vector coordinates, reading about ±0.001 THz and ±0.002 ps⁻¹; Fig. 5 by eye, about ±0.002 ps⁻¹), unweighted, not the raw traces or the authors' code.
- Ref. [40] was not read; refs. [6], [33] and [36] were seen at most as abstracts or records and no finding rests on them; ref. [23] was not checked.
- Ref. [32] was read only through a fetch tool, which returns a processed rendering of the page.
- Read as preprints, not published versions: [5], [9], [14], [17], [24], [26], [42], [43].
- The heating and carrier-density numbers of this review are order-of-magnitude estimates with assumed values.
- No supplementary material exists; no data or code were available.
