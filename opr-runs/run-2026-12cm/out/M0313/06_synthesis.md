# Review of "The role of carbon layer nitriding in interface modification within Cr/C multilayer systems"

| | |
|---|---|
| Paper | arXiv:2612.05839v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies Cr/C multilayers for 4.47 nm optics, adding N2 during carbon growth or after it. The XPS series supports the qualitative chemistry: nitrogen bonds to carbon and to Cr, the carbide share of C 1s falls modestly, and top-layer oxidation is strongly reduced. The measured 4.47 nm peak reflectances (0.128 plain, 0.127 co-nitrided, 0.183 passivated) are the most useful result. The explanation built on them is not established. The narrowing of interfaces rests on a reflectivity fit whose tabulated parameters do not reproduce the plotted curves. No passivated sample was examined chemically, so where its nitrogen sits, and whether carbide is suppressed there, is not measured. Table 3, which carries the quantitative carbide and nitride numbers, disagrees with the paper's own spectra and equations.

**In plain language.** The authors added nitrogen in two ways to very thin mirror layers. One way gave a better mirror and the other did not. The measurements show this, but they do not show why.

The arXiv listing for v2 carries a different abstract from the PDF; it says nitriding "prevents the degradation of interface sharpness". This review assesses the PDF.

## 2. What the paper establishes

- Nitrogen added during carbon growth bonds to carbon and to Cr (B-02, B-03), and the carbide share of C 1s falls in order with N2 fraction (B-01).
- The Cr2O3 band of the top Cr layer is strongly reduced in nitrided stacks (B-04).
- Thicker carbon layers put a larger fraction of the nitrogen in the carbon (C-01).
- A passivated mirror reached 18% at 4.47 nm (D-05), consistent in direction with earlier work [C-001].
- Nitriding during carbon growth did not raise the peak reflectance (D-04).

Reference films made by the same process, matched-thickness XPS series with an undoped control, and reflectivity measured at the operating wavelength are good practice.

## 3. Main problems

### 3.1 Critical

#### I-1: Interface narrowing is not established (D-02, D-01)

The only evidence is σ in Table 4 (0.42-0.43 to 0.29-0.32 nm), without uncertainties. Recomputing from Table 4 with periodictable optical constants [C-003] gives 4.47 nm peaks of 0.147 (Cr/C) and 0.214 (Cr/C:N), while the plotted fits show 0.128 and 0.127; integrated areas disagree too, and by different ratios. With σ = 0.42 nm and the Cr/C thickness ratio, the Cr/C:N stack gives 0.133 at 4.47 nm and a Cu Kα second-order peak of about the observed size. This is a spot check, not a refit. A scale factor, or an a-CNx δ about 2.5 times the composition-based value, could restore agreement with σ = 0.29 nm; neither is reported. A posterior analysis of σ and Γ, or TEM, would resolve it.

#### I-2: The passivation mechanism has no chemical evidence (E-04)

No XPS of any passivated sample is shown. The ~0.3 nm C0.9N0.1 layer is assumed in the model, and relabelling it as carbon, or the whole spacer as C0.9N0.1, changes the computed 4.47 nm peak by about 3% or less (composition-based constants). XPS of a passivated stack is needed.

### 3.2 Major

#### I-3: Attenuation equations and Table 3 (C-02)

As printed, Eqs. (1)-(2) give F far above 1 (about 3-10 for 20 periods, 60-100 for 200); corrected readings do not reproduce all four tabulated values to the quoted precision with usual mean free paths, which are not reported. Including the carbon overlayer would change the 32% to 13% comparison.

#### I-4: The 25% to 6-7% carbide drop is contradicted by the spectra (C-05, E-01)

Stacks 1 and 4 have equal F, so Table 3 implies raw shares of 19.8% and 5.8%. The paper's own fit drawn for stack 1 in Fig. 5b puts the carbide component at about 8-9%. Digitized Figs. 5b and 4a give a ratio of about 1.1-1.8. The argument that the carbon matrix, not only an interfacial nitride, limits the reaction rests on this drop and compares shares of two different spectra.

![C 1s spectra of the four stacks](figures/fig5b_c1s.png)

*What to look at: the carbide peak near 283 eV in the bottom curve (stack 1, 5%) and top curve (stack 4, 10%), which Table 3 gives as 25.1% and 7.3%. The red area C1 is the paper's own fit. From Fig. 5b of Gaisin et al., arXiv:2612.05839v2; cropped, nothing else changed.*

#### I-5: Shares of a spectrum are read as amounts at the interface (C-03, C-04, C-06)

Thickening the carbon adds carbon and carbon-bonded N, lowering both the carbide and nitride shares. A simple estimate with unchanged nitride per interface predicts about 10% N1 share for the thick stack against 8% observed. Intensities ratioed to Cr 2p would decide it.

#### I-6: The explanation of the no-gain result is not established (E-02, E-03)

The measured peaks are equal (D-04). The explanation by changed optical constants moves the computed peak by only about 6% with composition-based constants; an a-CNx δ about 2.5 times larger would be needed, and no constants are given. The substitution of carbides by nitrides in the mirrors is not measured. The co-nitrided peak is also somewhat broader (about 13% more integrated reflectance after allowing for its higher angle).

#### I-7: Localization "rather than total amount" is not shown (E-05)

Supplying nitrogen only to the grown carbon surface gave a higher peak than supplying it during growth (one mirror each). Neither mirror's nitrogen dose or depth was measured, so amount and location are not separated. A measured dose for both mirrors, and a series varying one at a time, are needed.

## 4. Minor and cosmetic points

- Two carbide stoichiometries (A-02) and Cr2N in the 10% film (A-04) are not resolvable by binding energy.
- Formation energies lack a per-atom or per-formula basis (A-03); diffraction patterns are not shown (A-05).
- O 1s spectra normalized to their own area cannot exclude added oxygen (B-05).
- 18% is compared with [12], which reports 20.2% [C-001] (D-03).
- σ = 1.01 nm sits between optically near-identical layers and is unconstrained (D-06).
- Fig. 6 caption: "(b, e, f)" should be "(b, d, f)". The reference group on p. 14 is highlighted. Reference [39] year differs from the registry.

## 6. References

[12] supports the direction of the passivation result but reports a higher value. [27] supports caution in N 1s assignment (abstract). [50], the basis for the Cr2N/CrN sequence, could not be read, nor could [19]. The records of 65 of 68 DOI references matched; two SICI DOIs were resolved by hand and one year differs.

## 7. Methods

Sound: in-house reference films, matched XPS series with control, dual-wavelength reflectometry. Gaps: no uncertainties or replicates; attenuation correction not reproducible; reflectivity fit settings not reported; no chemistry on passivated samples; no data statement.

## 8. What would settle the open questions

1. N 1s and C 1s of a passivated stack, and N dose in both mirrors (smallest set for I-2).
2. Data and refnx script with posteriors for σ and Γ, or TEM (I-1).
3. λ values, correct equations, component areas, and intensities ratioed to Cr 2p (I-3 to I-5).
4. The fitted optical constants, and replicate mirrors at matched period and Γ (I-6).
5. N dose and depth in both mirrors (I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: carbide falls with nitrogen | established |
| B-02: C–N and C=N–C bonds | established |
| B-03: Cr2N-related N 1s peak | established |
| B-04: top Cr oxidation inhibited | established |
| C-06: N retained in spacer bulk | established in part |
| D-02: interfaces narrow | not established |
| D-04: no reflectance gain | established |
| D-05: passivation gives 18% | established |
| E-04: passivation confines N, suppresses carbide | not established |
| E-05: localization governs benefit | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Reference peak unchanged by etching | 1 | Supported | none | Medium |
| A-02 | Two carbide phases | 2 | Partially Supported | Minor | Medium |
| A-03 | Formation energies | 1 | Cannot Evaluate | Minor | Low |
| A-04 | Cr2N and CrN films | 2 | Partially Supported | Minor | Medium |
| A-05 | Layers amorphous | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | Intermixing limits mirrors | 1 | Supported | none | Medium |
| B-01 | Carbide falls with N | 2 | Supported | none | Medium |
| B-02 | C–N bonding | 1 | Supported | none | Medium |
| B-03 | Cr2N-related peak | 2 | Supported | none | Medium |
| B-04 | Oxidation inhibited | 2 | Supported | none | Medium |
| B-05 | Shoulder is C–N | 1 | Partially Supported | Minor | Medium |
| B-06 | Slight redistribution | 1 | Supported | none | Medium |
| C-01 | N2, N3 share grows | 1 | Supported | none | High |
| C-02 | F from Eq. (1) | 2 | Contradicted | Major | High |
| C-03 | Nitride suppressed | 2 | Unsupported | Major | Medium |
| C-04 | Carbide falls beyond attenuation | 2 | Unsupported | Major | Medium |
| C-05 | 25% to 6-7% | 2 | Contradicted | Major | High |
| C-06 | N retained in bulk | 2 | Partially Supported | Major | Medium |
| D-01 | Joint fit | 2 | Unsupported | Major | Medium |
| D-02 | Interfaces narrow | 2 | Unsupported | Critical | Medium |
| D-03 | Agrees with [12] | 1 | Partially Supported | Minor | Medium |
| D-04 | No gain | 2 | Supported | none | Medium |
| D-05 | 18% | 2 | Supported | none | Medium |
| D-06 | Width comparable to layer | 2 | Unsupported | Minor | Medium |
| E-01 | Matrix limits reaction | 2 | Unsupported | Major | High |
| E-02 | Optical constants offset | 2 | Unsupported | Major | Medium |
| E-03 | Carbide to nitride | 2 | Unsupported | Major | Medium |
| E-04 | Confinement and suppression | 2 | Unsupported | Critical | High |
| E-05 | Localization rule | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shaposhnikov et al. 2026 [12] | abstract | confirmed |
| C-002 | Andreev et al. 2013 [7] | abstract | confirmed |
| C-003 | periodictable 2.1.0 | full_text | confirmed |
| C-004 | Artyushkova 2020 [27] | abstract | confirmed |
| C-005 | Filatova et al. 2024 [19] | metadata | unverified |
| C-006 | Garzon-Fontecha et al. 2018 [50] | metadata | unverified |
| C-007 | Tanuma et al. 2003 [70] | abstract | confirmed |
| C-008 | Nelson and Prescott 2019 [22] | abstract | confirmed |

## Appendix C: Limits of this review

- [12], [27], [7], [70], [22] were read as abstracts only. [19] and [50] could not be read (publisher refused or paywalled; the SSRN preprint of [19] was unreachable). [63] has an open repository copy that the session's network did not allow. [11], [47], [48], [57], [63], [66] were not read; formation energies and densities were not checked.
- No raw data, fit script, optical constants or mean free paths are available. Figure values were digitized from raster images.
- The reflectivity recomputation is this review's own code, without resolution or scale fitting; it is not a refit.
- No person has checked this review.
