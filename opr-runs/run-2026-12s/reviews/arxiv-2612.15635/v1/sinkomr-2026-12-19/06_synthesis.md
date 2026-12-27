# Review of "Isospin-polarized Josephson junctions in bilayer graphene"

| | |
|---|---|
| Paper | arXiv:2612.15635, version v1 (9 December 2026) |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review; the run was automated and the intake question was not asked) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0–6). Phase 7 sub-agent: same model; effort: 10 (a numeric setting reported to it; no level was named) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: the seven sources the verdicts lean on were opened (four in full text, three at the abstract), and the four standard references used only as benchmarks (Anderson 1959, Ambegaokar–Halperin 1969, Dynes–Fulton 1971, Golubov et al. 2004) were checked at record level only.

## 1. Summary

The paper measures a dual-gated bilayer-graphene Josephson junction with MoRe leads and follows the supercurrent and its field-dependent interference pattern through the isospin-polarized phases PIP1 and PIP2. It reports a supercurrent in both phases, a density window in PIP1 in which the central lobe of the interference pattern disappears and returns, and from that infers a ballistic 0–π transition, a π-junction phase, spontaneous time-reversal-symmetry breaking and valley occupation in both valleys, and a short list of candidate order parameters. The supercurrent, the evolution of the interference pattern, the exclusion of a fully valley-polarized state and the equal-lobe, SQUID-like pattern at one density are established. The 0–π and π-phase identifications are inferences from the node structure of the interference pattern alone: no phase-sensitive measurement is shown, the same missing-central-lobe signature appears generically in PIP2 and is called unexplained by the authors, and no pair momentum is calculated to place the window where it is seen. These findings narrow three headline claims to "consistent with" and are the main reason for the Major findings.

**In plain language.** The authors cooled a graphene sandwich between two superconducting electrodes and measured how much current it can carry without resistance. In a magnetic material, that current can change sign as conditions change, and the way it changes with a small magnetic field shows up as a pattern of peaks. They see the central peak vanish and reappear as they tune the electron density, and they argue this means the graphene is spontaneously magnetic and that the junction flips sign. The data show the pattern change clearly, but the pattern alone cannot prove the sign flip, because other ordinary causes can look similar and the sign itself was not measured.

## 2. What the paper establishes

- **Supercurrent in the polarized phases (C-03, H-04).** Flux-modulated, thermally rounded Josephson supercurrent of 0.3 to 3 nA is shown in the regions labelled PIP1 and PIP2, supported by Ambegaokar–Halperin fits for the weak cases (Figs. 1d,g, 2d–f, S2–S4, S6). It is weak in PIP1 (dips of about 12 %, I_c ≈ 0.3 nA, never a zero-resistance state), so "robust" overstates it (H-04).
- **The pattern evolution itself (D-01, D-06, G-01, F-03).** The disappearance and return of the central lobe at D = −1.2 V/nm is directly visible, and it recurs along the PIP boundaries over many displacement fields (Figs. 2c–f, S3, S5, S6f). The model panel shows the central-lobe minimum at QW/π ≈ 0.45, about 10 % below the text's QW ≈ π/2. The anomalous pattern in PIP2 (ten consecutive densities) and the equal-lobe pattern at n = −2.90 are visible in the data.
- **Both valleys are occupied in PIP1 (E-02).** A pair momentum of order 2K over 0.3–0.7 µm would suppress I_c by orders of magnitude (my estimate), so the observed nA-scale supercurrent excludes a fully valley-polarized state under any reasonable contact.
- **Model algebra (C-07).** The identity that a time-reversal-invariant order gives an unpolarized response follows from the SI definitions.
- **Done well.** The raw (Fig. 4d) and the median-subtracted, normalized (Fig. 4a) maps are both shown; the SI is candid that the electron temperature in the graphene is inferred (10–50 mK from fits, an aluminium-SET reading described as probably an underestimate) and that the capacitance scale is uncertain; many interference patterns across 24 displacement fields are provided; and the SI gives the lobe-sign rule and the sign-placement ambiguity for the Dynes–Fulton inversion.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The 0–π, π-phase and time-reversal conclusions rest on node structure alone (D-02, D-03, D-05, E-01)

What is wrong. The paper identifies a ballistic 0–π transition (D-02), "a π-junction phase" (D-03), a second transition on the low-density side that makes the interior π (D-05), and spontaneous time-reversal breaking (E-01) from the shape of the I_c(B) pattern. An interference pattern is unchanged by the overall sign of the current, so the interior (central-lobe) state cannot be called π rather than 0 from its pattern; no asymmetric SQUID, current–phase relation, half-integer Shapiro step or I_c(T) is shown. The same missing-centre-lobe pattern is found over a wide density range in PIP2 (SI p. 11, Figs. S4, S6), where it cannot be a tuned node, and the authors say it is "not easily understood within conventional theories" (G-01, G-02); lateral inhomogeneity or edge-dominated current is shown to be present in PIP1 itself (F-03, F-04) and would give a minimum at zero field without a sign change. The low-density transition is the weakest evidence: about 10 Ω out of 460 Ω in the raw Fig. 4d near n ≈ −3.05, shown on a per-density normalization (Fig. 4a), and followed by a first-order jump after which the paper says the state is "either a 0 or π state" (p. 6). E-01 holds in the model and the Zeeman energy at the applied fields (≈ 0.35 µeV) is far too small to supply the pair momentum, but it depends on the 0–π reading.
Evidence. Figs. 2b–f, 4a,d; SI pp. 12–13; Fig. S6f; references [C-003] and [C-004] for the node logic and edge patterns.
What would resolve it. A phase-sensitive measurement (an asymmetric interferometer built on the same BLG region) across the transition, a second device, and the model overlaid on measured patterns with a computed Q(n).

#### I-2: No pair momentum is calculated to place the π window (D-07)

What is wrong. The key quantity, Q(n), is only sketched (Fig. 1c) and never computed, although the Hartree–Fock calculation could give it (Fig. S8). My order-of-magnitude estimate (isotropic bands; calculation in `07_verification.md`) shows that the observed π window of about 8 × 10¹⁰ cm⁻² needs a Fermi-surface density imbalance of only 1.7 to 3.9 × 10¹⁰ cm⁻² at its far edge, growing by about 0.13 to 0.31 per unit density across the window, whereas a minority surface as small as the sketch in Fig. 1c gives QW of tens of radians (many 0–π cycles). Which width enters QW (300 nm or 700 nm) is also not fixed (Q-1). Without Q(n) the claim that the isospin-split Fermi surfaces explain where the pattern changes remains a picture.
Evidence. Fig. 1c, Fig. S8, SI pp. 13–15; calculation in 07_verification.md.
What would resolve it. Q(n) from the Fermi surfaces at D = −1.2 V/nm for a single stated W, compared with the observed window.

## 4. Minor and cosmetic points

- A-02: [45] says one "or possibly more" smaller Fermi surfaces; the paper says it established exactly one minority surface.
- A-03, A-04: the cited work reports the neighbouring state's spin polarization under an applied field (A-03) and calls SP-IVC a computed quarter-metal state without naming PIP1 (A-04).
- A-05: the cited papers report further transitions in quantum oscillations; whether they are the Fig. 4d features could not be judged (Cannot Evaluate).
- B-02, B-03: the SI gives 10–50 mK against the text's 20–30 mK; the AH fits are shown for four curves; the 400 pA ac excitation is comparable to I_c in the weak regions and its handling is not stated; I_c in Fig. S7b (≈ 0.3 nA, or ≈ 0.5 nA with the caption's factor 1.6) is consistent with an AH inversion of the Fig. 4b dip at 25 mK (≈ 0.44 nA), but which correction is applied where is not stated.
- B-04: "ballistic" is asserted with no mobility or mean free path; R_N is within a few times a Sharvin estimate, so it is plausible. I_cR_N ≈ 1.8 µV is of order 0.1 of the model's E_T/e scale if the model's T/E_T is taken at 25 mK.
- C-02, C-04: "almost the entirety" for I_c ≠ 0 overstates a map in which about 28 % of the area has I_c ≈ 0; the clearest low-density pocket at D = −1.0 V/nm is at n ≈ −1.4 × 10¹¹ cm⁻², not at the pocket the text discusses, and its phase is not given.
- C-05, C-06, E-02: the valley-conservation condition on the contacts is stated in the SI and not tested; the etched edge contacts may violate it.
- D-04, F-01, F-02: no Fraunhofer side lobes are resolved in the interior pattern; the dispersion of the sharp transitions with D is not tracked; "reveal sub-dominant orders" is speculation.
- E-03, F-04, F-05: the SP-IVC or SVP list is not shown to be exhaustive; the edge-current reading has other two-region equivalents; the 1.1 µm spacing depends on an unstated W_eff and carries about ±0.3 µm.
- G-02, H-01, H-02, H-03: the PIP2 explanation is deferred to a forthcoming study; "subsumes a variety of phenomena" is untestable as written; the topological claims outrun what is measured, and Ref. 72 proposes a BLG/WSe₂ structure with in-plane field that this device does not have.
- Cosmetic: the SI cites "Fig. 3c of the main text" for the inversion (it is Fig. 4c); it writes "S-IVC" for the state called SP-IVC; the Fig. 1c caption makes the majority surface "spin down" while Fig. 3 and p. 5 take (K, ↑); the caption of Fig. S6b–e lists densities in the reverse order of the diamonds in S6a; Fig. S7 is labelled "across the IF side" although the main text says IF carries no supercurrent; the SI cites an unpublished manuscript with the placeholder "arXiv:XXX.XXXX" for its theory; data are "available upon request".

## 5. Concerns raised at intake

Not applicable: this was a standard review with no concerns given.

## 6. References

- Opened in full text: [45] Zhou et al. (supports in part: PIP1 is "one or possibly more" smaller surfaces; the neighbouring state's spin polarization is shown under in-plane field), [55] Koh et al. (supports in part: SP-IVC is a computed quarter-metal state; mapping to PIP1 is the paper's), [36] Hart et al. 2017 (supports: same node condition), [37] Hart et al. 2014 (supports in part: same pattern-to-current logic, different system).
- Opened at the abstract: [64] Baxevanis et al. (supports in part), [72] Xie et al. (supports in part: its conditions differ from the device), [63] Zhang et al. (could not judge the use).
- Checked at record level only: [44] Anderson, [56] Ambegaokar–Halperin, [65] Dynes–Fulton, [62] Golubov et al. Records match; their content was not opened.
- One placeholder citation: SI Ref. [7] (unpublished, "arXiv:XXX.XXXX"), the companion theory.

## 7. Methods

The device is well specified and the (n, D) calibration is explained, with a candid statement of its uncertainty. The thermometry is inferred from the fits, not measured on the graphene, and the extraction of I_c from the zero-bias resistance is sensitive to that temperature at the small E_J/k_BT of the weak regions. The interference maps are shown both raw and normalized, which is good practice. The Dynes–Fulton inversion states its assumptions but gives no resolution, W_eff or uncertainty. The quasiclassical algebra is consistent; the Hartree–Fock section reports no energies and no Q. The study is of one device.

## 8. What would settle the open questions

Smallest set that would resolve I-1 and I-2 is marked with an asterisk.

1. \* A phase-sensitive measurement across the central-lobe transition (an asymmetric SQUID using the same BLG region as one arm, or a current–phase relation), to show whether the interior is π.
2. \* Q(n) from the Hartree–Fock Fermi surfaces at D = −1.2 V/nm for a single stated W, compared with the observed window.
3. \* Overlay of model patterns (Fig. 2b slices) on measured I_c(H) with the fitted T and its uncertainty at those densities.
4. A second device or cooldown.
5. A direct probe of the broken symmetry (hysteresis or magnetization), or the interferometry repeated at a different lead geometry to separate edge from bulk.
6. Quantum-oscillation data on this device with the PIP boundaries marked at D = −1.2 and −1.0 V/nm.
7. Mean free path in the dual-gated region, and the AH fit residuals including the 400 pA excitation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: both PIP1 and PIP2 can be proximitized and support a supercurrent | established |
| D-02: the lobe merging is a ballistic 0–π transition at the high-density edge of PIP1 | established in part: the pattern sequence is shown and matches qualitatively; the identification as 0–π is not tested |
| D-03: a π-junction phase is identified | established in part: a window bounded by two central-lobe minima; its being π is inferred |
| D-05: a 0–π transition on both sides of PIP1, interior π | established in part: the low-density feature is weak and followed by a first-order jump |
| E-01: the observation implies spontaneous time-reversal symmetry breaking | established in part: it holds if D-02 holds; no independent probe |
| E-02: fully valley-polarized PIP1 is excluded | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | generally suffer from significant disorder, which suppresses unconventional pairing correlations that do … | 1 | Supported | none | Medium |
| A-02 | Previous quantum oscillations experiments [45] established that this phase has one majority … | 1 | Partially Supported | Minor | Medium |
| A-03 | In BLG, the PIP2 phase is believed to be spin-polarized [45] | 1 | Partially Supported | Minor | Medium |
| A-04 | while the predicted candidate order in PIP1 is a spin-polarized IVC (SP-IVC) … | 1 | Partially Supported | Minor | Medium |
| A-05 | While these subtle transitions were previously observed in transport studies [45, 63] | 1 | Cannot Evaluate | Minor | Low |
| A-06 | as was done for the case of a single-valley ferromagnet in Ref. … | 1 | Supported | none | Medium |
| B-01 | BLG is particularly advantageous for device integration, in that it is structurally … | 1 | Supported | none | Medium |
| B-02 | We estimate the temperature of electrons in our BLG JJ to be … | 1 | Partially Supported | Minor | Medium |
| B-03 | our data is quantitatively captured by the full Ambegaokar-Halperin theory [56] with … | 2 | Partially Supported | Minor | Medium |
| B-04 | Josephson devices realizing unconventional pairing in a ballistic and electrostatically tunable setting | 2 | Partially Supported | Minor | Medium |
| B-05 | Since these isospin symmetry-breaking phases are gate-controlled, the resulting unconventional pairing is … | 1 | Supported | none | Medium |
| C-01 | The map of RN reproduces the transport phase diagram of BLG, with … | 1 | Supported | none | Medium |
| C-02 | Surprisingly, we find that the critical current of the junction remains finite … | 1 | Partially Supported | Minor | Medium |
| C-03 | both PIP1 and PIP2 can be proximitized by the superconducting contacts and … | 1 | Supported | none | Medium |
| C-04 | the fully-polarized IF state is highly resistive and does not support supercurrent. | 1 | Partially Supported | Minor | Low |
| C-05 | an injected pair from the bulk SC necessarily converts into a pair … | 2 | Partially Supported | Minor | Medium |
| C-06 | a fully polarized single-flavor state cannot absorb an injected pair, and the … | 2 | Partially Supported | Minor | Medium |
| C-07 | the junction response is identical to that of an unpolarized junction | 2 | Supported | none | Medium |
| D-01 | illustrating the evolution from a conventional interference pattern to an anomalous pattern … | 1 | Supported | none | Medium |
| D-02 | This suggests that, starting from the symmetric state at high density which … | 2 | Partially Supported | Major | Medium |
| D-03 | Thus, we have identified a π-junction phase generated by spontaneous isospin-symmetry breaking … | 2 | Partially Supported | Major | Medium |
| D-04 | once the junction is deep into the π phase, the interference pattern … | 1 | Partially Supported | Minor | Medium |
| D-05 | Thus, we see a 0-π transition on both sides of PIP1, consistent … | 2 | Partially Supported | Major | Medium |
| D-06 | when the 0-π transition is approached at QW ≈ π/2, the outer … | 2 | Supported | none | Medium |
| D-07 | This reflects the non-monotonic evolution of the pair momentum Q induced by … | 2 | Unsupported | Major | Medium |
| E-01 | our observation of 0-π oscillations implies that PIP1 spontaneously breaks time reversal … | 2 | Partially Supported | Major | Medium |
| E-02 | The persistence of supercurrent into PIP1 excludes a fully valley polarized (FVP) … | 2 | Supported | none | Medium |
| E-03 | the order parameters compatible with our interferometry results are either a spin-polarized … | 2 | Partially Supported | Minor | Medium |
| F-01 | we attribute them to intrinsic transitions of the isospin-polarized BLG which disperse … | 1 | Partially Supported | Minor | Medium |
| F-02 | Thus, Josephson interference can both constrain the symmetry of isospin polarized phases … | 2 | Partially Supported | Minor | Medium |
| F-03 | the odd lobes of the interference pattern are missing in this phase | 1 | Supported | none | Medium |
| F-04 | These two features both suggest a non-uniform current distribution, with supercurrent transport … | 2 | Partially Supported | Minor | Medium |
| F-05 | the current is carried by two in-phase regions 1.1 µm apart | 2 | Partially Supported | Minor | Medium |
| G-01 | the anomalous interference pattern persists over the entire PIP2 state. | 1 | Supported | none | Medium |
| G-02 | This extended anomalous interference pattern in the PIP2 phase is not easily … | 2 | Unsupported | Minor | Medium |
| H-01 | This graphene-based platform subsumes a variety of phenomena across superconductor-semiconductor and superconductor-ferromagnet … | 1 | Unsupported | Minor | Medium |
| H-02 | provides a promising route to engineer topological Josephson junctions enabled by intrinsic … | 2 | Partially Supported | Minor | Medium |
| H-03 | this system has all of the necessary ingredients to realize a topological … | 2 | Unsupported | Minor | Medium |
| H-04 | our observation of robust supercurrent in the single-majority flavor PIP1 state | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhou et al., Science 375, 774 (2022), arXiv:2110.11317 | full text | confirmed |
| C-002 | Koh et al., Phys. Rev. B 110, 245118 (2024), arXiv:2407.09612 | full text | confirmed |
| C-003 | Hart et al., Nat. Phys. 13, 87 (2017), arXiv:1509.02940 | full text | confirmed |
| C-004 | Hart et al., Nat. Phys. 10, 638 (2014), arXiv:1312.2559 | full text | confirmed |
| C-005 | Baxevanis et al., Phys. Rev. B 91, 041409(R) (2015), arXiv:1411.6638 | abstract | confirmed |
| C-006 | Xie et al., Phys. Rev. Lett. 131, 146601 (2023), arXiv:2304.11807 | abstract | confirmed |
| C-007 | Zhang et al., Nature 613, 268 (2023), arXiv:2205.05087 | abstract | confirmed |
| C-008 | Anderson, J. Phys. Chem. Solids 11, 26 (1959) | metadata | unverified |
| C-009 | Ambegaokar and Halperin, Phys. Rev. Lett. 22, 1364 (1969) | metadata | unverified |
| C-010 | Dynes and Fulton, Phys. Rev. B 3, 3015 (1971) | metadata | unverified |
| C-011 | Golubov, Kupriyanov and Il'ichev, Rev. Mod. Phys. 76, 411 (2004) | metadata | unverified |

## Appendix C: Limits of this review

- No source behind a paywall (Anderson, Ambegaokar–Halperin, Dynes–Fulton, Golubov et al.) was opened; none is the sole basis of a Major finding. Several arXiv sources were read only in the passages relevant to the claim.
- The published Science version of [45] was not read; the arXiv version was.
- The companion theory (SI Ref. 7) is unavailable, so the quasiclassical model and its parameters could not be checked beyond the SI.
- Values read off plots have the uncertainties stated in `00_extraction.md`; the I_c-map fraction in C-02 comes from a pixel classification (±5 %).
- Interference patterns were assessed from the figures; the underlying data are available only on request.
- Some quotations in claim blocks could not be matched mechanically to the extracted text because of line-break hyphenation and figure text; they were checked by hand.
