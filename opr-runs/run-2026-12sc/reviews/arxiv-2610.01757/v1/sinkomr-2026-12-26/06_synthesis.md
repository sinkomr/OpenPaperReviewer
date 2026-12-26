# Review of "Selective suppression of electronic orders via interlayer coupling in superconducting bilayer nickelate thin films"

| | |
|---|---|
| Paper | arXiv:2610.01757v1 |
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

The paper reports resonant soft x-ray scattering on La2PrNi2O7, La3Ni2O7 and La2SmNi2O7 films and argues that ozone annealing and rare-earth substitution strengthen interlayer coupling, which weakens the spin-density wave (SDW) and removes a second, "charge-like" order in superconducting films. What holds: a clear (1/4,1/4) reflection, its survival in an annealed La2PrNi2O7 film that shows a resistive superconducting transition, and a downward shift of the temperature scale of its intensity from the La to the Sm film. What does not hold as written: the second order is not shown to be charge-like, the La3Ni2O7 film (called superconducting) still shows it, the three transition temperatures have no stated criterion, and no measurement shows that the c axis shrinks or that rare-earth substitution changes the spectra. The single most important reason is that the headline mechanism rests on structural and electronic changes that were not measured for the substitution series.

**In plain language.** The researchers made very thin nickel-oxide films, some of which superconduct, and used x-rays to watch a magnetic pattern inside them. The pattern does get weaker when the films are treated with ozone or some lanthanum is swapped for smaller elements. The evidence for why this happens, and for a second pattern vanishing completely, is weaker than the paper says.

## 2. What the paper establishes

- A resonant superlattice reflection at (1/4,1/4) in these films, stronger for π than σ incident light by peak height (B-01), resonant near the La M4 / Ni L3 region (B-02), and present over the whole mapped film at 450 µm resolution (B-03).
- The superconducting transition of a companion La2PrNi2O7 film survives the three-day measurement window (A-01, A-02); the aging test is a useful control.
- Ozone annealing strongly reduces the peak on LaAlO3 (C-01) and changes the shape of the temperature dependence on SrLaAlO4 (C-05).
- The as-grown films show a non-monotonic σ intensity (C-06), which is removed on LaAlO3 by annealing (E-02).
- The π peak decreases from La to Pr to Sm (D-01) and is still present in the annealed Pr film (D-04). No σ peak is resolved for the Pr and Sm films (E-03).
- The half-intensity temperature, computed by this review from the plotted points, falls from about 102 K (La) to 63 K (Pr) to 37 K (Sm), so the downward trend does not depend on how an onset is picked.
- The background statements on bulk transition temperatures and pressure agree with the sources opened (D-03, H-05), and the data are compatible with a spin-spinless stripe (H-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The σ-channel signal is not shown to be a separate charge-like order (E-01, H-01, H-04)

Only the incident polarization is varied, and incident σ light also scatters from magnetic moments with components along the wavevector or the c axis. The identification is taken from an earlier La3Ni2O7 study that used azimuthal dependence, found magnetic-only models inadequate and inferred a "likely presence" of anisotropic charge, while leaving the origin of its roughly 200 K onset open [C-001]. That analysis was not repeated on the films here. The study cited by the paper as [29] sees the same non-monotonic σ intensity, peaking near 130 K, and reads it as magnetic, from moments rotated in domain walls [C-002]; the paper does not discuss this. The statements that two orders have different energy scales, and that correlations are needed because band theory cannot explain the disappearance, rest on the identification; no band calculation of the second order is shown. Azimuthal and outgoing-polarization analysis on these films would decide it.

#### I-2: "Completely eliminated in the superconducting state" conflicts with the La3Ni2O7 panels (E-04)

The text calls all three SrLaAlO4 films superconducting, and the La3Ni2O7 one retains a σ peak whose intensity rises from 1.54±0.48 at 20 K to 2.90±0.46 at 90 K and then falls, the non-monotonic form the paper says is suppressed once superconductivity is established. In the annealed La2PrNi2O7 film the σ points are individually near zero but have a weighted mean of 0.43±0.11 (20–90 K) against 2.3±0.14 as grown; a fitting bias could produce this, so it is an upper bound of roughly a fifth on the panel's own scale, not proof of a residual. The non-monotonic form also disappears in an annealed film that does not superconduct. What stands: no σ peak resolved for the Pr and Sm films, and a large reduction on annealing.

![Sigma-channel scans and La3Ni2O7 temperature dependence](figures/lno_sigma.png)

*Left: the La3Ni2O7 σ scan (red) has a peak at (0.25,0.25). Right: its σ intensity (blue, right axis) is non-monotonic. From Fig. 3b and 3c of Han et al., arXiv:2610.01757v1; cropped and placed side by side.*

#### I-3: Superconductivity and TSDW values behind "150 K to 70 K" (A-03, D-02)

Transport is shown for one La2PrNi2O7 film only; no Tc is given for the La3Ni2O7 or La2SmNi2O7 films. No criterion for TSDW is stated. At the marked 150 K the La3Ni2O7 intensity is still 10% of its 20 K value and six times its error; the Sm film's marked 70 K is where a signal about 30 times weaker at the peak reaches a noise floor of about ±10%. A uniform 7% threshold would move the La value toward 170 K. The trend stands; the numbers need a common criterion, uncertainties and R(T) for each film.

#### I-4: The substitution mechanism is not tied to measured structure or a sufficient calculation (G-01, G-03)

No c-axis lattice constant or XRD is shown for any film, so the "effective uniaxial pressure" is an expectation from ionic size. The calculation is a bare susceptibility: near the ordering peak it falls by about 7% (read from Fig. 3e), less than elsewhere in the zone, and no interaction or transition temperature is computed. The paper notes that Pr substitution in bulk, which also shrinks the ion, raises TN [C-006], and does not reconcile this. Differences in oxygen content or film quality are not excluded. XRD of each film and an interacting calculation with stated inputs would resolve it.

#### I-5: The XAS does not test the substitution route (F-05)

All four spectra are La2PrNi2O7, so the statement that both routes raise γ-band weight "as evidenced by" XAS holds only for annealing, and as an inference through a borrowed band assignment. Edge-normalized spectra for the La, Pr and Sm films are needed.

#### I-6: A missing anomaly at Tc does not exclude competition (E-07)

No kink is resolved in one film at about 5% precision, superconducting volume fraction is unknown, and the SDW does weaken as films become superconducting. Two cited studies report SDW absent or strongly suppressed in superconducting films [C-003] [C-004].

## 4. Minor and cosmetic points

- B-01: Peak heights agree, but for the annealed LAO film the plotted sigma integrated intensity exceeds the pi one.
- B-02: Resonant enhancement is clear, but the maximum (851.3 eV) disagrees with the 852.3 eV quoted as the edge and used for the scans.
- B-04: No electrode overlay or other check ties the variation to contacts.
- C-02: The curve shape changes clearly, but 150 K and 130 K follow no stated criterion and the annealed intensity stays nonzero to 210 K.
- C-03: Peak height falls about threefold, but the integrated panel for the same pair shows three times more intensity after annealing.
- C-04: The normalized curve clearly moves to lower temperature; the two onset values have no stated criterion or uncertainty.
- E-05: The data are only in Supplementary Note 6, which is not available.
- E-06: No anomaly is resolved in LPNO at about 5% precision; Tc of the other films is not given.
- F-01: The in-plane peak shifts by about 0.3 eV and changes height in the unnormalized spectra.
- F-02: Low-energy out-of-plane weight appears on annealing the LaAlO3 film, but the deepest part of the new dichroism is a 526.4 eV feature the caption assigns to an unknown phase, and vacancy filling is inferred, not measured.
- F-03: The dichroism dip grows, but the spectra are not normalized to each other.
- F-04: The calculated spectra are only in the missing supplement.
- G-02: The pockets shift as described, slightly; the c values and their link to "−2%, −4%" are not given.
- G-04: The strong-correlation branch is a verbal argument with no calculation or measurement of local moments.
- H-03: A proposed mechanism with no test; it is offered as speculation on a framework.
- Fig. 1b appears to show the same scan as the annealed panel of Fig. 2d, and the lower Fig. 2e the same points as the middle of Fig. 3c (compared by eye and by recovered values); the captions should say so.
- p. 3 says the La2PrNi2O7/LaAlO3 σ signal "drops sharply below 110 K" while Fig. 2c marks a maximum at 130 K.
- Film thicknesses read "∼26", "∼28" and "∼30 nm" for the LaAlO3 films; thicknesses of the Fig. 3 La and Sm films are not given.
- Figure labels "annel" for "anneal"; "LSAO" in the figures against "SLAO" in the text.
- The disagreement with [38] and [39], which report no or strongly suppressed SDW in superconducting films [C-003] [C-004], deserves discussion (D-04).

## 6. References

Sources [28], [29], [36], [38], [39], [43], [31], [48], [49], [30] and [37] were read as arXiv copies. [36], [43], [31], [48], [49], [30], [37] and [39] support their use. [28] supports a charge-anisotropy component as an inference ("likely"); it does not identify the origin of its roughly 200 K onset. [29] supports the robustness statement and offers a competing reading of the σ signal. For [38], suppression of intensity is reported; a statement that TSDW is unchanged by annealing was not located in the preprint. Other references were checked at most by record, or not at all.

## 7. Methods

- Polarization: incident only; enough to detect and follow the reflection, not to identify a second order.
- Temperature series: dense and with error bars that fit the scatter; no onset criterion, and panel normalizations are inconsistent with peak heights in places.
- Samples: a sound aging test; no XRD, oxygen content, or Tc for two compositions; one film per condition.
- XAS: unnormalized between films; one composition; an unexplained feature.
- Calculation: oxygen sites treated separately with core holes (spectra not shown); susceptibility without interactions; c values not given.
- Availability: data on request; Supplementary Notes 6 and 7 not supplied.

## 8. What would settle the open questions

1. XRD c-axis values and R(T) for every film measured by REXS, and an estimate of superconducting volume fraction (I-6). (With item 2 it addresses I-3; with item 5, I-4.)
2. One stated TSDW criterion with uncertainties, on a common intensity scale.
3. Azimuthal and outgoing-polarization analysis of the σ signal, and σ upper limits on several superconducting films including La3Ni2O7.
4. Normalized O K XLD on the La, Pr and Sm films, without the secondary-phase feature.
5. An interacting susceptibility calculation with measured structural inputs.
6. Release the supplement and scan data.

No finding is Critical; the major findings need items 1 to 5.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: Superconducting films with TSDW from 150 K to 70 K | established in part |
| D-02: TSDW of 150, 110 and 70 K | established in part |
| D-04: The SDW weakens but survives | established |
| E-01: The sigma signal is a charge-like anisotropy order | established in part |
| E-04: The charge-like order is completely eliminated on superconductivity | established in part |
| F-05: Both routes raise gamma-band weight, seen by XAS | established in part |
| G-01: Substitution applies c-axis uniaxial pressure | established in part |
| G-03: Reduced susceptibility suppresses the SDW | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SDW peaks coexist with a superconducting transition | 2 | Supported | none | Medium |
| A-02 | Superconductivity stable over the measurement window | 1 | Supported | none | High |
| A-03 | Superconducting films with TSDW from 150 K to 70 K | 2 | Partially Supported | Major | High |
| B-01 | Polarization dependence indicates magnetic origin | 1 | Partially Supported | Minor | Medium |
| B-02 | Energy profile and Ni L3 resonance | 1 | Partially Supported | Minor | Medium |
| B-03 | SDW signal across the whole film | 1 | Supported | none | Medium |
| B-04 | Intensity variation is extrinsic | 1 | Unsupported | Minor | Medium |
| C-01 | Annealing suppresses the peak on LAO | 1 | Supported | none | High |
| C-02 | Annealing shifts TSDW on LAO from 150 K to 130 K | 2 | Partially Supported | Minor | High |
| C-03 | SDW strongly suppressed in the superconducting SLAO film | 2 | Partially Supported | Minor | Medium |
| C-04 | Annealing shifts TSDW on SLAO from 150 K to 110 K | 2 | Partially Supported | Minor | High |
| C-05 | Change in the shape of the temperature dependence | 1 | Supported | none | High |
| C-06 | Non-monotonic sigma intensity in as-grown films | 2 | Supported | none | Medium |
| D-01 | Peak intensity falls from La to Pr to Sm | 2 | Supported | none | Medium |
| D-02 | TSDW of 150, 110 and 70 K | 2 | Partially Supported | Major | High |
| D-03 | Bulk Pr substitution barely changes TN | 1 | Supported | none | High |
| D-04 | The SDW weakens but survives | 2 | Supported | none | Medium |
| E-01 | The sigma signal is a charge-like anisotropy order | 3 | Partially Supported | Major | Medium |
| E-02 | Annealing removes the non-monotonic feature on LAO | 2 | Supported | none | High |
| E-03 | No sigma peak for Pr and Sm films | 2 | Supported | none | Medium |
| E-04 | The charge-like order is completely eliminated on superconductivity | 3 | Partially Supported | Major | High |
| E-05 | Hard XRD excludes a structural transition | 1 | Cannot Evaluate | Minor | High |
| E-06 | No anomaly in the SDW intensity at Tc | 2 | Partially Supported | Minor | Medium |
| E-07 | No direct SDW–superconductivity competition | 3 | Unsupported | Major | Medium |
| F-01 | In-plane pre-edge insensitive to annealing | 1 | Partially Supported | Minor | Medium |
| F-02 | Annealing fills vacancies and restores low-energy weight | 2 | Partially Supported | Minor | Medium |
| F-03 | More low-energy weight in the superconducting SLAO film | 2 | Partially Supported | Minor | Medium |
| F-04 | Low-energy weight comes from interlayer apical oxygen | 2 | Cannot Evaluate | Minor | High |
| F-05 | Both routes raise gamma-band weight, seen by XAS | 3 | Partially Supported | Major | High |
| G-01 | Substitution applies c-axis uniaxial pressure | 2 | Partially Supported | Major | High |
| G-02 | Calculated Fermi-surface change | 2 | Partially Supported | Minor | Medium |
| G-03 | Reduced susceptibility suppresses the SDW | 3 | Partially Supported | Major | Medium |
| G-04 | Enhanced coupling destabilizes SDW in either picture | 2 | Unsupported | Minor | Medium |
| H-01 | Two orders not set by a single energy scale | 3 | Unsupported | Major | Medium |
| H-02 | Consistency with a spin–spinless stripe | 2 | Supported | none | Medium |
| H-03 | Losing the anisotropic environment weakens the SDW | 3 | Unsupported | Minor | Medium |
| H-04 | Band theory cannot explain the sigma disappearance | 3 | Unsupported | Major | Medium |
| H-05 | TSDW robust to annealing and rising with pressure | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ren et al., La3Ni2O7 films [28] | full_text | corrected |
| C-002 | Gupta et al., spin stripe domains [29] | full_text | confirmed |
| C-003 | Chen et al., NSR 2026 [38] | full_text | confirmed |
| C-004 | Zhang et al., Nat. Mater. 2026 [39] | full_text | confirmed |
| C-005 | Khasanov et al., pressure muSR [36] | full_text | confirmed |
| C-006 | Khasanov et al., La2PrNi2O6.96 [43] | full_text | confirmed |
| C-007 | Plokhikh et al. [31] | full_text | confirmed |
| C-008 | Dong et al., Nature 2024 [48] | full_text | confirmed |
| C-009 | Dong et al., Nat. Mater. 2025 [49] | full_text | confirmed |
| C-010 | Yashima et al., NQR [30] | full_text | confirmed |
| C-011 | L. Chen et al., neutrons [37] | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Notes 6 and 7 were not available (E-05, F-04 Cannot Evaluate).
- All outside sources were read as arXiv preprints, by searching for and reading the relevant passages; published versions were not opened.
- Ref. [9] and the background references were not read; the substitution references [14], [15], [41] were not opened.
- Plotted values were recovered from the figures' vector paths; raw scan data are not available.
- Checklist benchmarks marked "unverified judgement" are the reviewer's judgement.
