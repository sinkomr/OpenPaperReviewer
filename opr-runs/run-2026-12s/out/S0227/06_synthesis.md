# Review of "Out-of-plane interference effects in the angle-resolved photoemission of epitaxial graphene"

| | |
|---|---|
| Paper | arXiv:2611.12733v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES of epitaxial monolayer graphene on SiC from 20 to 200 eV. The measured Dirac-cone intensity shows several clear resonances, and the replica-to-main-band ratio rises over the range. The central interpretation, that resonances come from interlayer interference and give the layer spacings, is not established. The multiple-scattering model is a freestanding layer, the three spacings need unstated interference orders 3, 2 and 1, and the 3.48 Å literature value used for the graphene-buffer comparison is the graphene-graphene spacing of a bilayer.

**In plain language.** The measurements show that the brightness of graphene's signal goes up and down as the light energy changes. The paper says some of these ups and downs measure the distances to the layers underneath. That has not been shown: the calculation used has no layers underneath, and the simple formula was applied with a different whole number for each peak.

## 2. What the paper establishes

- Multiple photon-energy resonances in the π-band intensity, seen across binding energies (A-04), on a sample characterized by AFM and LEED (A-01).
- A plane-wave final state reproduces only the first peak (B-01); a step-barrier model also fails (B-02); the phase-term algebra is correct (B-11).
- A freestanding-layer multiple-scattering model lands within a few eV of several peaks (B-03, in part).
- The replica-to-π ratio rises overall between 27 and 180 eV (C-01, in part).
- Fitted feature energies do not move with photon energy (D-01, D-06).
- Methods done well: wide, finely sampled photon-energy range; a stated masking procedure; second-order Si 2p identified with XPS; polarization checked in the simulations.

## 3. Main problems

### 3.1 Critical

#### I-1: The interlayer origin of the resonances is not shown (B-05, B-06)

The abstract says the resonances originate from interlayer interference, confirmed with a multiple-scattering model. That model is "A free-standing MLG sheet" (Sec. III B), and the conclusion credits it with reproducing most features. It cannot confirm interlayer interference. For 27, 38 and 100 eV the only support is that this model lacks them, plus the spacing formula of I-2. Which peak pairs with the model peak at 42 eV (38 or 45 eV) is not settled. What would resolve it: a calculation including buffer and SiC, and the same scan on a sample with a different interface.

#### I-2: The layer distances and their agreement with the literature (B-07, B-08, B-09, B-10, E-02)

With V0 = 15.95 eV the stated distances follow only for n = 3 (27 eV), 2 (38 eV) and 1 (100 eV), which the paper does not say; n = 1 would give 1.16 and 0.99 Å for the first two. The same spacings predict further orders that are not tracked (for 3.48 Å near 112 and 153 eV, for 1.97 Å near 87 and 154 eV, where no peak is listed). The comparison value 3.48 Å is the graphene-graphene spacing of a bilayer in [C-001]; its graphene-buffer spacing is 3.24 ± 0.20 Å, the number in the paper's own Fig. 1 caption. The 2.0 Å value was an assumption of that study. The derived 3.49 Å is still within about 1.2 combined standard uncertainties of 3.24 Å. The inner potentials 16.2, 14.8 and 10.0 eV are what the chosen orders require, not a depth profile. The scattering phase is set to zero on the grounds of low atomic number; a phase of 1 rad would move the first distance by about 0.19 Å. What would resolve it: a stated order rule, all predicted orders, and a substrate-inclusive fit.

### 3.2 Major

#### I-3: Replica scaling and its mechanism (C-02, C-04, C-07, C-09)

The ratio rises, but I_R, its background and its errors are not defined, and geometry changes with photon energy. A constant ratio is not required for initial-state replicas; the initial-state study [C-003] reads replica intensity that does not follow a simple pattern as intrinsic. The statement that the carbon scattering factor rises with energy rests on a chapter not reached, so it could not be evaluated; backscattering from C is described as weak at 326 eV [C-001]. A final-state contribution remains plausible and was argued before [C-002].

#### I-4: Interface states (D-05, D-07)

The background spectra show a shoulder near −0.55 eV and a broad hump; l1, g2 and l2 are not separately visible, and fit constraints, widths and uncertainties are not given. Flatness with photon energy does not place a state in the buffer layer. A bare buffer-layer control and a component-number test would settle it.

#### I-5: General substrate statement (E-01)

Replicas and background show that the reconstruction affects the spectra. An effect of the SiC and buffer on the Dirac-cone resonances is not shown.

## 4. Minor and cosmetic points

- A-02: the mask leaves background under the bands; no width test.
- A-03: the 100 eV bump persists weakly, not quantified after Si 2p removal.
- B-03, B-04: matching tolerance not stated; in-plane dominance not measured against substrate terms.
- B-12: the scattering resonances of [32] are above-vacuum (final) states, not initial-state effects [C-005].
- C-01: the −1.25 eV series is not monotonic.
- C-03: priority claim cannot be checked.
- C-05: cited IMFP data stop near 100 eV [C-004].
- C-06: polarization effect on replicas not tested.
- C-08: θs at 27 eV is about 115° for V0 = 15.95 eV; 108° needs V0 near 10 eV.
- D-02: the maximum near −0.2 eV coincides in energy with the E2g kink but is not shown to be it. It lies between the Fermi cut-off and the Dirac-point minimum, the mask stripes start to overlap near −0.22 eV (v of about 7 eV·Å), and a dispersion kink [C-006] is not by itself a peak in integrated intensity.
- D-03: the introduction promises an optimal photon energy for electron-phonon coupling; none is given.
- D-04: 20-200 eV in 2 eV steps is 91 scans, not 81.
- D-08, D-09: orbital character and Si hybridization rest on qualitative intensity trends without error bars.

## 6. References

[20] does not support the use made of it (bilayer spacing; 2.0 Å assumed). [32] describes final-state, not initial-state, resonances. [41], [42], [44] support their use; [48] supports a dispersion kink, not an integrated-intensity peak. [46], the sole support for the scattering-factor trend, was not reached. [49] was not read. The −2.2 eV value cited from [55] was not located in its text.

## 7. Methods

Intensity extraction is finely sampled but its normalization and geometry handling are thinly described. The interference analysis lacks an order rule and phases. The multiple-scattering calculation is a sound freestanding baseline, not a test of the substrate. Replica and background decompositions lack stated regions, constraints and errors. One sample; raw data on request; no code.

## 8. What would settle the open questions

1. Multiple-scattering calculation on MLG/ZLG/SiC, compared with all eight peaks (smallest set for I-1 and I-2, with item 2).
2. The same photon-energy scan on quasi-free-standing (intercalated) graphene and on the bare buffer layer.
3. State n, E_B and how V0 was fixed; show all predicted orders.
4. Replica MDC fits with backgrounds, and calculations for both replica models.
5. MDC-based self-energy analysis for the −0.2 eV feature.
6. Deposit raw data and analysis code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: multiple photon-energy resonances | established |
| B-05: resonances originate from interlayer interference, confirmed by MS | not established |
| B-06: substrate interfaces give the 27, 38, 100 eV resonances | not established |
| B-07: three interlayer distances | not established |
| B-08: excellent agreement with structural literature | contradicted |
| C-02: replica intensity scales with kinetic energy | established in part |
| C-09: final-state scattering governs the scaling | established in part |
| D-05: four distinct interface states | established in part |
| D-07: the states originate from the ZLG | established in part |
| E-01: 3D substrate structure shows in the photoemission | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample morphology | 1 | Supported | none | Medium |
| A-02 | Mask isolates the π bands | 1 | Partially Supported | Minor | High |
| A-03 | 100 eV resonance survives the Si 2p artifact | 2 | Partially Supported | Minor | Medium |
| A-04 | Multiple photon-energy resonances are observed | 1 | Supported | none | High |
| B-01 | FSPW reproduces only the first peak | 1 | Supported | none | High |
| B-02 | Simple trLEED model fails | 1 | Supported | none | High |
| B-03 | Freestanding MS tracks the peaks | 2 | Partially Supported | Minor | Medium |
| B-04 | In-plane scattering dominates | 2 | Partially Supported | Minor | Medium |
| B-05 | Resonances originate from interlayer interference, confirmed by MS | 3 | Unsupported | Critical | High |
| B-06 | Substrate interfaces produce the 27, 38 and 100 eV resonances | 3 | Unsupported | Critical | High |
| B-07 | Three interlayer distances from three peaks | 3 | Unsupported | Critical | High |
| B-08 | Excellent agreement with the structural literature | 2 | Contradicted | Critical | High |
| B-09 | Inner potential decreases with depth | 3 | Unsupported | Major | High |
| B-10 | Scattering phase shift neglected | 2 | Unsupported | Major | Medium |
| B-11 | Geometric phase term | 1 | Supported | none | High |
| B-12 | Contrast with scattering resonances | 1 | Contradicted | Minor | Medium |
| C-01 | Replica ratio rises with photon energy | 2 | Partially Supported | Minor | Medium |
| C-02 | Replica relative intensity scales with kinetic energy | 2 | Partially Supported | Major | Medium |
| C-03 | Scaling not previously reported | 2 | Cannot Evaluate | Minor | Low |
| C-04 | Initial-state replicas would give a constant ratio | 2 | Unsupported | Major | High |
| C-05 | IMFP does not explain the trend | 2 | Partially Supported | Minor | Medium |
| C-06 | Polarization effects are minor | 2 | Unsupported | Minor | Medium |
| C-07 | Scattering factor rises with energy | 2 | Cannot Evaluate | Major | Low |
| C-08 | Scattering angle at 27 eV | 1 | Contradicted | Minor | High |
| C-09 | Final-state scattering governs the replica scaling | 2 | Partially Supported | Major | Medium |
| D-01 | Peak position is independent of photon energy | 1 | Supported | none | High |
| D-02 | The −0.2 eV maximum is the E2g coupling signature | 2 | Partially Supported | Minor | Medium |
| D-03 | Optimal photon energy for electron-phonon coupling | 2 | Unsupported | Minor | High |
| D-04 | Number of scans | 1 | Contradicted | Cosmetic | High |
| D-05 | Four distinct interface states | 2 | Partially Supported | Major | High |
| D-06 | State energies are constant with photon energy | 2 | Supported | none | Medium |
| D-07 | States originate from the ZLG | 2 | Partially Supported | Major | Medium |
| D-08 | Orbital character | 2 | Unsupported | Minor | Medium |
| D-09 | Si hybridization from a crossover | 2 | Unsupported | Minor | Medium |
| E-01 | 3D substrate structure shows in the photoemission | 2 | Partially Supported | Major | Medium |
| E-02 | Framework for heterostructures | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | I. Razado-Colambo et al. (2018) | full_text | confirmed |
| C-002 | C. Polley et al. (2019) | abstract | confirmed |
| C-003 | L. Huang et al. (2017) | full_text | corrected |
| C-004 | H. T. Nguyen-Truong et al. (2020) | abstract | confirmed |
| C-005 | V. U. Nazarov et al. (2013) | abstract | confirmed |
| C-006 | M. Calandra and F. Mauri et al. (2007) | abstract | confirmed |
| C-007 | T. Cavallucci and V. Tozzini et al. (2018) | full_text | confirmed |
| C-008 | K. V. Emtsev et al. (2008) | metadata | unverified |
| C-010 | C. S. Kern et al. (2023) | metadata | unverified |
| C-011 | K. Heinz et al. (Wiley, 2013), pp. 93-150 | none | unverified |
| C-012 | C. S. Fadley et al. (1984) | none | unverified |
| C-013 | J. J. Yeh and I. Lindau et al. (1985) | metadata | unverified |

## Appendix C: Limits of this review

- [46], Fadley (1984), Emtsev (2008), Kern (2023) and Yeh-Lindau (1985) were not read; several other sources only as abstracts.
- The expectations about scattering phases and about momentum-integrated spectra are judgement, not verified sources.
- No raw data or simulation files; values were read from figures (peak energies ±1 eV).
- No scattering calculation was run for this review.
