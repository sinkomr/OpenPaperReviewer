# Review of "Atomic scale visualization of edge photocurrent in topological crystalline insulator Pb1-xSnxSe"

| | |
|---|---|
| Paper | arXiv:2612.39436v1 |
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

The paper maps a delay-dependent light-induced current (ΔI) with an ultrafast STM at surface steps of Pb1-xSnxSe. The central observation holds: on x = 0.3 samples ΔI is larger at step edges, by about 45% at the conditions of Fig. 3, and dies away within about a picosecond; it appears on three samples. The link to the topological edge mode is much weaker than stated. The paper's own supplement shows that even steps, which lack the Dirac-point mode, give comparable or larger contrast. The bias peak at the Dirac point exists only in the edge/terrace ratio: the absolute excess current at the edge, computed from the paper's values, is about 2.7 times larger at -200 mV than at -80 mV. The trivial control is one step at one bias. The proposed hole-diffusion mechanism is untested, and its cited sources report electron, not hole, dynamics.

**In plain language.** The team shone very short laser pulses on a crystal while probing it with an extremely fine needle, and saw a stronger fleeting signal at tiny surface ledges than on flat areas. That part is convincing. It is not yet shown that this is caused by the special "topological" states that live on some of those ledges, because similar ledges without those states light up as well. The explanation offered for the signal is a guess that still needs testing.

## 2. What the paper establishes

- A pair-pulse STM signal at step edges, enhanced over the terrace and decaying within about 1 ps, on x = 0.3 samples (C-02, C-03).
- The static edge state at an odd step in dI/dV (A-03), consistent with earlier work (A-02).
- The edge/terrace ratio does not depend on laser polarization type or in-plane direction (B-04, B-06).
- Atomic resolution in topography survives illumination (B-07).
- The terrace signal per setpoint current rises below the Dirac point (D-06).
- A working capability for nanometre-scale, delay- and bias-dependent measurements (F-01). Delay-time modulation, which keeps the thermal load constant, and constant-height setpoints across bias are sound choices.

## 3. Main problems

### 3.1 Critical

None. The primary observation stands, and each other headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The evidence does not single out the topological edge mode (D-04)

Supp. Fig. 9c,d (sample S3): odd-step ratios 1.28, 1.42, 1.52, 1.32, 1.11 and even-step ratios 1.35, 1.47, 1.60, 1.53, 1.37 at -200, -100, -80, -60, +40 mV (read from the plot, about ±0.02). The even step is higher at all five biases and peaks at the same -80 mV. On S4 the two are comparable (1.78 odd, 1.62 even). The paper states that the even step has no mode confined at the Dirac point. Its cited source saw no even-step spectral enhancement [C-001]; a related study saw an unprotected one [C-002]. Either way the contrast does not require a topologically protected mode. The main text does not report this. A test: static dI/dV and ΔI on the same odd and even steps with one tip.

#### I-2: The Dirac-point maximum holds for the ratio only (D-01)

Calculation from Fig. 4c,d and the caption setpoints: terrace ΔI is 4.95×10^-3 × 300 pA = 1.49 pA at -200 mV and 1.9×10^-3 × 149 pA = 0.28 pA at -80 mV. The edge excess (ratio - 1) × terrace is 0.24 × 1.49 = 0.36 pA and 0.46 × 0.28 = 0.13 pA. So the edge-enhanced current itself is largest far from the Dirac point; the ratio peaks where the terrace signal is smallest, which is also where the terrace static density of states has its minimum (Fig. 1f). The abstract's wording should be "edge-to-terrace contrast".

#### I-3: One step at one bias does not show "completely absent" (D-02)

Fig. 3c,d is one odd step on one x = 0.1 sample at -110 mV, flat within about ±8%, with a signal about five times smaller than on S1. On x = 0.3 the ratio itself ranges from about 1.0 to 1.5 with bias. No S2 spectrum is shown, and the cited work measured x = 0, not x = 0.1 (A-05) [C-001]. The equal step height does argue against simple field enhancement at the step (D-03, Minor), but does not exclude tip or electronic causes unrelated to topology.

#### I-4: The mechanism is not identified (E-02, E-05)

The assignment to hot-carrier relaxation and diffusion rests on an overlay with reflectance on independent axes (E-01). The hole-diffusion model predicts neither the sign (B-02) nor the size of ΔI, does not address the edge suppression at +40 mV (D-05) or the even-step contrast, and its cited sources report electron dynamics in Bi2Se3 and Bi2Te3 [C-003, C-004, C-005]. A size estimate (calculation, assuming the current lives about 1 ps as in Fig. 2b): 5 pA over a 2 µs pair period is about 60 electrons per pair, or about 10 µA within that picosecond, against a 200 pA static current. A process such as photoemission or a longer-lived current needs to be considered. Tip-height, bias-zero and through-zero-delay scans would discriminate.

#### I-5: "Atomic scale" visualization is at the nanometre scale (C-01)

The ΔI edge feature is about 8 to 10 nm wide and no ΔI image shows atomic periodicity; atomic resolution appears only in static topography. The width agrees with the static edge state reported before [C-001], but the step topography in Fig. 3b is also spread over about 10 nm, unlike Supp. Fig. 1d, so tip resolution may contribute. The measured quantity is a pair-pulse component of the current.

## 4. Minor and cosmetic points

- τ = 0.33 ps does not match the plotted Fig. 2h data with their near-zero baseline, which give 0.16 to 0.24 ps. About that value comes out only if an early-window fit is given a large negative offset (C-05). "Within a picosecond" stands.
- The decay is not a simple exponential before about 0.5 ps (C-04); identical curve shapes do not show an identical mechanism, and in Fig. 2f the edge/terrace ratio rises from 1.45 to about 1.9 between 0.4 and 0.7 ps (C-06).
- ΔI ~ FL^2 holds only with an unexplained constant offset of about 0.04 to 0.06 pA; the raw points scale as FL^1.26 (terrace) and FL^1.43 (edge). The edge/terrace ratio grows from about 1.29 to 1.64 with fluence (B-03).
- No pulse cross-correlation and no delays below 0.4 ps (B-01). Fig. 2b,c show a negative ΔI; all data are positive; no sign convention is given (B-02).
- Fig. 4c is not the edge "maximum": at +40 mV it shows 0.97 while the maximum is 1.10, and Supp. Fig. 9c gives 1.11; the profile has a dip to 0.77 (D-05).
- No S3 spectrum supports its Dirac point of -80 meV (D-07). Edge density of states is not measured for Supp. Fig. 9 (D-08).
- Circular dichroism: RCP sits about 10% above LCP, with no uncertainty (B-05). Polarization independence does not identify edge density of states (E-06).
- Reflectance overlay: free axes, few points, caption colours swapped relative to the plot (E-01).
- The 0.6 ps figure and the valence-band bottleneck are not what refs 44-46 report (E-03, E-04).
- Even-step states: the cited source saw no even-step enhancement (A-04).
- Ref. 22, a telluride study by its title, is cited for the lattice constant (A-01; only the record was read [C-010]). Supp. Fig. 1c and 1d are swapped in the text; 0.35 nm is high for a half unit cell (A-06).
- Supp. Fig. 8 labels -120 mV where Fig. 4 has -100 mV.
- The Floquet outlook is not tested here (F-02).
- Data are promised without a repository identifier.

## 6. References

Sessi et al. supports the odd-step states and their absence in PbSe, but did not measure x = 0.1 and saw no even-step enhancement [C-001]. Iaia et al. supports the odd-step mode and reports an even-step one [C-002]. Refs 44-46 support sub-ps to ps electron redistribution, not hole transfer [C-003, C-004, C-005]. The method preprint supports the lock-in scheme, in another material and contact mode [C-006]. xc and the TCI phase are supported [C-007, C-008]. Ref. 22 was not read [C-010].

## 7. Methods

Sound: delay-time modulation, constant-height bias series, replication of the odd-step effect on three samples, polarization tests, showing even steps. Gaps: no sign convention, instrument response, fit description or uncertainties; ratio-only presentation; thin trivial control; no spectra on the steps mapped for x = 0.1 and S3; data not yet deposited.

## 8. What would settle the open questions

1. dI/dV and ΔI on odd and even steps of x = 0.1 and x = 0.3 with one tip over the same biases (I-1, I-3).
2. Absolute ΔI edge, terrace and difference against bias from existing data (I-2).
3. ΔI through zero and negative delay, a pulse cross-correlation, and dependence on tip height and zero bias (I-4).
4. A rate or transport model that reproduces sign, bias, fluence and step-type dependence (I-4).
5. ΔI maps with a sharp tip at sub-lattice pixel size, or narrowed wording (I-5).

There are no Critical findings; items 1 to 3 are the smallest set that addresses the Major ones on interpretation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: atomic-scale visualization of edge photocurrent | established in part |
| C-02: edge-enhanced current decaying within a picosecond | established |
| D-01: most prominent near the Dirac point | established in part |
| D-02: completely absent in x = 0.1 | established in part |
| D-04: related to the edge states | established in part |
| E-05: bulk-to-boundary diffusion as possible mechanism | established in part |
| F-01: capability with spatial, temporal, energy resolution | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | lattice parameter | 1 | Partially Supported | Cosmetic | High |
| A-02 | odd-step states, prior work | 1 | Supported | none | High |
| A-03 | static edge mode in dI/dV | 1 | Supported | none | High |
| A-04 | even-step states | 2 | Partially Supported | Minor | High |
| A-05 | x=0.1 has no edge modes | 2 | Partially Supported | Minor | Medium |
| A-06 | odd step height | 1 | Partially Supported | Cosmetic | High |
| B-01 | sub-ps timescale | 2 | Partially Supported | Minor | Medium |
| B-02 | second pulse gives smaller current | 2 | Unsupported | Minor | Medium |
| B-03 | quadratic fluence | 2 | Unsupported | Minor | Medium |
| B-04 | polarization type | 1 | Supported | none | Medium |
| B-05 | no circular dichroism | 2 | Partially Supported | Minor | Medium |
| B-06 | in-plane polarization direction | 1 | Supported | none | High |
| B-07 | atomic resolution under light | 1 | Supported | none | High |
| C-01 | title | 2 | Partially Supported | Major | Medium |
| C-02 | edge-enhanced sub-ps current | 2 | Supported | none | High |
| C-03 | 40% enhancement | 2 | Supported | none | High |
| C-04 | simple exponential decay | 2 | Partially Supported | Minor | Medium |
| C-05 | decay constant 0.33 ps | 2 | Contradicted | Minor | Medium |
| C-06 | same relaxation mechanism | 2 | Partially Supported | Minor | Medium |
| D-01 | most prominent near the DP | 2 | Partially Supported | Major | High |
| D-02 | absent in trivial compound | 2 | Partially Supported | Major | High |
| D-03 | not geometric | 2 | Partially Supported | Minor | Medium |
| D-04 | related to edge states | 2 | Partially Supported | Major | High |
| D-05 | plotted edge maximum | 2 | Contradicted | Minor | High |
| D-06 | terrace current vs bias | 2 | Supported | none | High |
| D-07 | Dirac point of S3 | 1 | Cannot Evaluate | Minor | High |
| D-08 | bulk-gap enhancement, both steps | 2 | Partially Supported | Minor | Medium |
| E-01 | overlap with reflectance | 2 | Partially Supported | Minor | Medium |
| E-02 | origin in hot carriers | 2 | Unsupported | Major | Medium |
| E-03 | 0.6 ps in sister material | 2 | Partially Supported | Minor | High |
| E-04 | bottleneck at valence-band top | 2 | Unsupported | Minor | High |
| E-05 | proposed diffusion mechanism | 2 | Partially Supported | Major | Medium |
| E-06 | polarization points to edge DOS | 2 | Partially Supported | Minor | Medium |
| F-01 | capability demonstrated | 2 | Supported | none | Medium |
| F-02 | route to Floquet edge modes | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sessi et al., Robust spin-polarized midgap states at step edges of topological crystalline insulators, Science 354, 1269 (2016) | full_text | confirmed |
| C-002 | Iaia et al., Topological nature of step-edge states on the surface of the topological crystalline insulator Pb0.7Sn0.3Se, Phys. Rev. B 99, 155116 (2019) | full_text | confirmed |
| C-003 | Sobota et al., Ultrafast optical excitation of a persistent surface-state population in the topological insulator Bi2Se3, Phys. Rev. Lett. 108, 117403 (2012) | full_text | confirmed |
| C-004 | Sobota et al., Ultrafast electron dynamics in the topological insulator Bi2Se3 studied by time-resolved photoemission spectroscopy, J. Electron Spectrosc. Relat. Phenom. 195, 249 (2014) | full_text | confirmed |
| C-005 | Hedayat et al., Ultrafast evolution of bulk, surface and surface resonance states in photoexcited Bi2Te3, Sci. Rep. 11, 4924 (2021) | full_text | confirmed |
| C-006 | Bae et al., Dynamic competition between phason and amplitudon observed by ultrafast multimodal scanning tunneling microscopy, preprint (2025) | full_text | confirmed |
| C-007 | Zeljkovic et al., Dirac mass generation from crystal symmetry breaking on the surfaces of topological crystalline insulators, Nat. Mater. 14, 318 (2015) | full_text | confirmed |
| C-008 | Dziawa et al., Topological crystalline insulator states in Pb1-xSnxSe, Nat. Mater. 11, 1023 (2012) | full_text | confirmed |
| C-009 | Iwaya et al., Externally-triggerable optical pump-probe scanning tunneling microscopy with a time resolution of tens-picosecond, Sci. Rep. 13, 818 (2023) | full_text | confirmed |
| C-010 | Agnihotri, Jain and Gupta, X-ray investigations on Bridgeman-grown Pb1-xSnxTe single crystals, Mater. Sci. Eng. 38, 33 (1979) | metadata | unverified |

## Appendix C: Limits of this review

- Ten outside sources were used. Those read were read as arXiv versions, not as published; ref. 22 was not read beyond its record. Ref. 34 (Terada) could not be opened (repository host blocked) and no finding rests on it.
- Values from plots were read by eye or pixel digitization from the PDF, about ±0.02 in ratios; raw data were not available.
- No data or code are deposited.
