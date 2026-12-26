# Review of "Resilient j=3/2 superconductivity in topological semimetal YPtBi"

| | |
|---|---|
| Paper | arXiv:2607.00765v1 |
| Notices on the paper | none found on arXiv or in the Crossref record of the linked PNAS article (10.1073/pnas.2620879123), whose text was not read |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews arXiv v1; the later journal version may differ.

## 1. Summary

The paper reports that the superconducting transition of YPtBi stays near 1 K across crystals that are purer, more disordered, Ca-doped or Nd-substituted, and reads this as phase-stiffness-limited superconductivity and a new form of protection. The data support a useful observation: resistive transitions lie between about 0.6 and 1.1 K with no systematic trend while Hall density spans nearly three orders of magnitude. The interpretation goes well beyond that. Bulk superconductivity is not shown across the series, the "disorder" axis is a resistivity that mixes in carrier density, and nothing measured supports phase stiffness setting Tc: the paper's own oscillation data give a Fermi energy of tens of meV, a few hundred times the gap, where the text says they are comparable.

**In plain language.** The authors changed this crystal in several ways and the temperature at which its electrical resistance vanishes hardly moved. That is interesting. But vanishing resistance can come from a small part of a crystal, and no other measurement checks the whole crystal for the altered samples. The proposed explanation is not tested by any measurement in the paper.

## 2. What the paper establishes

- Crystals of five kinds were grown and measured; Ca substitution raises the hole density strongly (B-02, B-03, C-08), high-purity crystals have lower density (B-06, C-01), and Au-flux growth raises scattering with little change in density (B-07, B-04, C-07).
- Quantum oscillations were observed up to 41.5 T in disordered and Ca-doped crystals (C-06, C-08), and the angular amplitude pattern appears in high-purity and (Y,Nd) crystals (C-10).
- The quoted effective masses are reproduced from the inset traces when each whole field range is analysed; the Ca mass is heavier (C-04).
- Resistive transitions near 1 K occur in all five kinds of crystal (the supported core of D-01, D-02 to D-04).
- The cited electron-phonon estimate and theory on disorder-tolerant states are reported fairly (E-01, E-02, E-03).
- Methods done well: many crystals per type, Hall and oscillation densities plotted together, raw high-field traces shown.

## 3. Main problems

### 3.1 Critical

#### I-1: Phase-stiffness interpretation and its premise (E-07, E-09, E-08, E-10)

The paper says the Fermi energy is "comparable to or moderately larger than" the gap (p. 5). Its own F and m* give E_F = 37-57 meV against a gap of about 0.13 meV, a ratio of 270-440; the paper's reference [12] states k_B T_F = 35 meV [C-004]. The abstract's suggestion that phase stiffness governs Tc has no stiffness measurement behind it. An estimate from the penetration depth quoted in [C-004] puts the stiffness temperature near 80 K for standard crystals, and roughly 6 K or more even if scaled down for the most resistive ones, above Tc (recalled formula, order of magnitude only). The statement that stiffness is insensitive to disorder is at odds with the dirty limit, in which these samples lie and where superfluid density falls as resistivity rises (a standard relation, recalled rather than checked). By the paper's own account, a Tc that no longer follows n_s/m* indicates the pairing-limited side. The strongest argument for crossover physics is the short coherence length in [C-004], which the paper does not use; it keeps the question open but does not show that phase coherence sets Tc. Resolving it needs penetration depth across the series.

### 3.2 Major

#### I-2: Bulk superconductivity and the meaning of the flat Tc (D-01)

Tc comes from resistivity alone apart from two undescribed susceptibility points. A filament, surface layer or minority phase would also give a Tc indifferent to bulk density and disorder, and non-bulk superconducting signals have been reported in this compound [C-005]. Standard crystals do show a diamagnetic response [C-001]; the doped and substituted ones are the open case. Heat capacity or shielding fraction on a high-density Ca, a disordered and an (Y,Nd) crystal would settle it.

#### I-3: The disorder range is a resistivity range (D-06)

rho_0 spans a factor of 70, but its low end is the high-density Ca crystals. Converting with rho = m*/(n e^2 tau) gives hbar/(k_B tau) from about 13 K to about 270 K, a factor of about 20, and the Ca crystals may scatter as fast as or faster than the disordered ones. The pairing of rho_0 with n is not given per crystal, so this is approximate. Robustness against scattering remains notable: the rate exceeds k_B Tc many times over.

#### I-4: Novelty and uniqueness (E-04, E-05, F-01)

"Unprecedented", "fundamentally distinct from any other known superconductor" and "a new form of protection" rest on one flat resistive Tc and two comparison cases (SrTiO3 and layered nitrides). No measurement ties the insensitivity to j=3/2 pairing or topology. Partial disorder protection for such states was already proposed [C-006], and irradiation of the related compound LuPdBi changed Tc by no more than 15 % [C-010], a study the paper does not cite.

## 4. Minor and cosmetic points

- (C-02, C-03, C-05) The field window for the mass fits is not stated, differs between samples and reaches into featureless low field. The quoted values are reproduced that way, but higher-field windows give up to two to three times more, and "high purity is lighter" does not survive a common window. No conclusion above depends on the masses; frequencies are unaffected.
- (B-05, C-09) The (Y,Nd) oscillation frequency implies 1.1e18 cm^-3, not the 2.63e18 said to be confirmed by both methods, and the Hall density is not reduced.
- (D-02, D-03, D-04) Captions say "no change"; values spread 0.57-1.13 K without a trend. Fig. 4c (Y,Nd) points at 1.11 and 1.13 K are absent from Fig. 4b.
- (D-05) 5 mOhm cm is a resistivity, not a scattering rate; no Tc is shown at 1e17 cm^-3.
- (A-01, A-02, A-04) Au absence has no detection limit; no susceptibility data for Nd content; Y0.39Nd0.61 exceeds the stated nominal maximum of 50 %.
- (C-11, C-12) No angle-resolved FFT; rotation shown for two sample types only.
- (E-06, E-11, E-12) Conditional on bulk; Uemura reports suppression as well as saturation [C-012]; SrTiO3 points in Fig. 4c have no source.
- Labels: (Y,Nd) mass 0.100 in the legend, 0.11 in the text; "Fig. 2(f)" for 2(e); Fig. 1c caption reverses the axes; Fig. 1a 1/RRR = 13 absent from Fig. 1c; microOhm units in Fig. 2a look wrong; "catetories"; reference [21] duplicates [13].

## 6. References

[4], [5], [6], [24], [30] support their use, [24] in part. [37] supports in part. [12] supports the nodal citation and contradicts the paper's statement about the Fermi energy. Two relevant studies are not cited [C-010, C-011]. [27], [28], [29], [31] were not checked.

## 7. Methods

Tc: many crystals, but no criterion or bulk probe. Disorder: no per-crystal scattering rate. Oscillations: high-field data are a strength and the quoted masses are reproducible; background and field window are not stated. Consistency: several small mismatches between panels and text. No data statement.

## 8. What would settle the open questions

1. Heat capacity or shielding fraction on Ca (high density), disordered and (Y,Nd) crystals.
2. Penetration depth across the density and disorder series, compared with Tc.
3. A per-crystal table of rho_0, n, mobility and Tc with the Tc criterion.
4. FFT windows, with masses refitted over a common window and given uncertainties.

Items 1 and 2 are the smallest set that addresses the Critical issue and the largest Major one.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-06: disorder and density varied by nearly two and three orders | established in part |
| D-01: Tc varies little across the span | established in part |
| E-09: phase stiffness may govern Tc | not established |
| F-01: new form of protection | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No Au in disordered crystals | 1 | Partially Supported | Minor | Medium |
| A-02 | Au acts only as a disorder source | 2 | Partially Supported | Minor | Medium |
| A-03 | Ca incorporation | 1 | Supported | none | Medium |
| A-04 | Nd content confirmed by susceptibility | 1 | Unsupported | Minor | Medium |
| A-05 | Structure retained | 1 | Supported | none | Medium |
| B-01 | Metallic versus non-metallic R(T) | 1 | Supported | none | High |
| B-02 | Ca is a hole donor | 1 | Supported | none | High |
| B-03 | Ca carrier-density range | 2 | Supported | none | Medium |
| B-04 | Disordered samples keep the carrier density | 2 | Supported | none | Medium |
| B-05 | (Y,Nd) density confirmed by both methods | 1 | Contradicted | Minor | High |
| B-06 | Lower density in high-purity crystals | 2 | Supported | none | Medium |
| B-07 | Au growth adds disorder | 2 | Supported | none | Medium |
| C-01 | Lower frequency in high-purity crystals | 2 | Supported | none | Medium |
| C-02 | High-purity mass is lighter | 2 | Partially Supported | Minor | Medium |
| C-03 | Disordered mass equals standard | 2 | Partially Supported | Minor | Medium |
| C-04 | Ca mass is heavier | 2 | Supported | none | Medium |
| C-05 | (Y,Nd) mass equals standard | 2 | Partially Supported | Minor | Medium |
| C-06 | Oscillations in disordered crystals | 2 | Supported | none | Medium |
| C-07 | Disorder does not move the Fermi level | 2 | Supported | none | Medium |
| C-08 | Ca raises the frequency threefold | 2 | Supported | none | High |
| C-09 | (Y,Nd) frequency matches reduced Hall density | 1 | Contradicted | Minor | High |
| C-10 | Angular variation of the amplitude | 2 | Supported | none | Medium |
| C-11 | Frequency independent of angle | 1 | Unsupported | Minor | Medium |
| C-12 | Same j=3/2 character in all samples | 2 | Partially Supported | Minor | Medium |
| D-01 | Tc is robust | 3 | Partially Supported | Major | Medium |
| D-02 | Normalized curves show no variation | 2 | Partially Supported | Minor | High |
| D-03 | No change with disorder | 2 | Partially Supported | Minor | Medium |
| D-04 | No change with carrier density | 2 | Partially Supported | Minor | Medium |
| D-05 | Range of insensitivity | 2 | Partially Supported | Minor | High |
| D-06 | Span of disorder and density | 2 | Partially Supported | Major | Medium |
| E-01 | Density is below the electron-phonon requirement | 1 | Supported | none | High |
| E-02 | Fully gapped or resilient unconventional state | 2 | Supported | none | Medium |
| E-03 | High-J states as a possibility | 2 | Supported | none | High |
| E-04 | Density insensitivity is unprecedented | 3 | Unsupported | Major | Medium |
| E-05 | Mechanism unlike any other | 3 | Unsupported | Major | Medium |
| E-06 | Not tied to density of states | 2 | Partially Supported | Minor | Medium |
| E-07 | Fermi energy comparable to the gap | 3 | Contradicted | Critical | High |
| E-08 | Near the BCS-BEC crossover | 3 | Unsupported | Major | Medium |
| E-09 | Phase stiffness governs Tc | 3 | Unsupported | Critical | Medium |
| E-10 | Stiffness explains the insensitivity | 3 | Unsupported | Major | Medium |
| E-11 | Cuprate precedent | 2 | Partially Supported | Minor | Medium |
| E-12 | SrTiO3 varies with doping | 1 | Partially Supported | Minor | Medium |
| F-01 | A new form of protection | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. P. Butch, P. Syers, K. Kirshenbaum, A. P. Hope, J. Paglione, Superconductivity in the topological semimetal YPtBi, Phys. Rev. B 84, 220504 (2011) | full_text | confirmed |
| C-002 | H. Kim et al., Beyond triplet: Unconventional superconductivity in a spin-3/2 topological semimetal, Sci. Adv. 4, eaao4513 (2018) | full_text | confirmed |
| C-003 | H. Kim et al., Quantum oscillations of the j=3/2 Fermi surface in the topological semimetal YPtBi, Phys. Rev. Res. 4, 033169 (2022) | full_text | confirmed |
| C-004 | H. Kim et al., Campbell penetration depth in low carrier density superconductor YPtBi, Phys. Rev. B 104, 014510 (2021) | full_text | confirmed |
| C-005 | E. Persky et al., Possible unconventional surface superconductivity in the half-Heusler compound YPtBi, Phys. Rev. B 111, 245417 (2025) | full_text | confirmed |
| C-006 | D. C. Cavanagh and P. M. R. Brydon, Robustness of unconventional s-wave superconducting states against disorder, Phys. Rev. B 101, 054509 (2020) | full_text | confirmed |
| C-007 | J. Yu and C.-X. Liu, Spin susceptibility, upper critical field, and disorder effect in j=3/2 superconductors with singlet-quintet mixing, J. Appl. Phys. 128, 063904 (2020) | full_text | confirmed |
| C-008 | M. Meinert, Unconventional superconductivity in YPtBi and related topological semimetals, Phys. Rev. Lett. 116, 137001 (2016) | full_text | confirmed |
| C-009 | X. Lin, Z. Zhu, B. Fauqué, K. Behnia, Fermi surface of the most dilute superconductor, Phys. Rev. X 3, 021002 (2013) | full_text | confirmed |
| C-010 | K. Ishihara et al., Tuning the parity mixing of singlet-septet pairing in a half-Heusler superconductor, Phys. Rev. X 11, 041048 (2021) | full_text | confirmed |
| C-011 | Y. Nakajima et al., Topological RPdBi half-Heusler semimetals: A new family of noncentrosymmetric magnetic superconductors, Sci. Adv. 1, e1500242 (2015) | full_text | confirmed |
| C-012 | Y. J. Uemura et al., Universal correlations between Tc and ns/m* in high-Tc cuprate superconductors, Phys. Rev. Lett. 62, 2317 (1989) | abstract | confirmed |
| C-013 | M. N. Gastiasoro, J. Ruhman, R. M. Fernandes, Superconductivity in dilute SrTiO3: A review, Ann. Phys. 417, 168107 (2020) | full_text | confirmed |
| C-014 | S. A. Kivelson, Making high Tc higher: a theoretical proposal, Physica B 318, 61 (2002) | full_text | confirmed |

## Appendix C: Limits of this review

- The PNAS version was not read (publisher returned HTTP 403). arXiv v1 has no supplement; the journal version may include more.
- Sources were read as arXiv preprints, except [37] at abstract level.
- Values read from plots carry reading uncertainty; the mass checks use the PDF's inset traces, not the authors' data or background subtraction.
- The Emery-Kivelson stiffness form and the dirty-limit relation were used from recall and not checked against a source.
- No search for counter-examples to the "unprecedented" statement. Raw data are not available.
