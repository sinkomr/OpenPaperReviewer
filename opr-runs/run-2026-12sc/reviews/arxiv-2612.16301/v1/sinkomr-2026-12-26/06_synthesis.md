# Review of "Orientation-dependent interfacial ferroelectricity coupled to superconductivity at LaAlO3/KTaO3 interfaces"

| | |
|---|---|
| Paper | arXiv:2612.16301v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares amorphous LaAlO3 on KTaO3(100), (110) and (111) and argues that the two superconducting orientations are ferroelectric, that a tip bias switches both polarization and superconductivity, and that polar strength and depth track Tc. The contrast between orientations is real in the data shown: hysteretic PFM and resistance loops at (110) and (111), none at (100), and a superconducting or resistive channel at (110). Ferroelectricity as the cause is consistent with the data but not isolated from charge or oxygen-vacancy effects. The single most important reason is that no retention or reference control is shown. In addition, the (111) R(T) curves presented as the two remanent states match curves in the group's earlier paper, where the low one is the never-written state. No finding is rated Critical; thirteen are Major.

**In plain language.** The authors find that writing on the surface of two of three crystal cuts with a charged needle changes how well the buried layer conducts, and can turn superconductivity off. They explain this as a switchable electric polarization. The changes are real as plotted, but the paper does not rule out that moving charges or missing oxygen atoms do the work, and some of what it shows comes from an earlier publication without saying so.

## 2. What the paper establishes

- Superconductivity near 1.8 K at (111) and 0.8 K at (110), none seen at (100) down to about 0.3 K; carrier density and mobility alone do not order Tc (A-01, A-03, A-04; A-02 in part).
- An SHG signal with a quadratic power law at all three orientations, ordered (111) > (110) > (100) (B-02, B-06).
- Butterfly-shaped PFM loops at (110) and (111), and no detected switching, written contrast or resistance change at (100) even at larger bias (C-02, C-03, C-06).
- Large hysteretic resistance loops at (110) and (111) (F-01), and at (110) a low state that superconducts while the high state does not (F-03, in part).
- The cited earlier and related work is described as its sources report it (G-05, G-06, G-07).

The (100) sample run through every probe as an internal null is a well-chosen design. The SI also states plainly which spectroscopy failed on beam-sensitive samples.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The non-volatile switching shown rests partly on earlier data, and the five-order ratio is not retained (F-02, F-03, F-04)

*Reuse.* For (111), Fig. 3g,h match Fig. 4f,g of the group's published paper [C-001] (also in its preprint [C-002]). The high state is its −21 V curve. The low state in Fig. 3g is its **pristine** curve, never written, down to the shape of the noise floor. The present paper calls these the remanent states and does not say they were published before. In the source, the state written back at +50 V is different: a two-step transition that completes near 0.7 K instead of about 1.7 K. So this paper does not show that (111) returns to the curve plotted.

*Retention.* Read at zero bias, Fig. 3c,d give high/low ratios of about 1e5 for (110) and 8e5 for (111) (factor 2 reading error). The R(T) curves give, at 300 K, about 60 (Fig. 3f) and 700 (Fig. 3h). The source says the written resistance decays over hours, loop values were read about 3 s after writing and R(T) was started 10 h after. This paper mentions no decay and states no delay.

**Resolve with:** which data are reused and what state each curve is; R(T) of the written-back state; resistance against time for both states at (110) and (111).

![The (111) R(T) curves of this paper and of ref. 34](figures/fig3gh_vs_ref34.png)

*Top: Fig. 3g,h of Dong et al., arXiv:2612.16301v1 (CC BY-NC-ND 4.0). Bottom: Fig. 4g,f of Dong et al., arXiv:2506.15062 (CC BY-NC-ND 4.0), the preprint of ref. 34. Panels cropped, resized and rearranged, with a heading added above each row; the data are unchanged. Compare the red curve at top left with the curve of the same colour (Pristine) at bottom left.*

![Write loops and R(T) of the two states](figures/fig3_states.png)

*Compare the separation of the two plateaus in c, d with that of the two curves at 300 K in f, h. From Fig. 3 of Dong et al., arXiv:2612.16301v1; CC BY-NC-ND 4.0; panels c, d, f, h cropped and rearranged.*

#### I-2: Ferroelectricity is not separated from charge and vacancy effects (C-04, C-05, G-01, G-02, G-04)

The paper's argument against extrinsic causes is that only two orientations respond. Orientation also changes mobility and may change the vacancy and trap population. No off-field loop, retention, electrostatic-force image or non-ferroelectric reference is shown. Such loops and contrast can arise in non-ferroelectric films, LaAlO3 among them [C-010]. The same group's (111) study found partial decay of written PFM contrast, assigned that part to oxygen vacancies, and saw written contrast on LaAlO3/MgO that vanished within 48 h [C-001]. It also offers EFM, long-time persistence and SHG of written areas in favour of a ferroelectric part at (111). The present paper shows none of these, and nothing of the kind exists for (110). At (110), the inner square was written at −10 V although the Fig. 2b loop switches back near −30 V. The abstract's wording, "consistent with", is supported; "observed" and "established" (Discussion) are stronger than the evidence. **Resolve with:** those controls on (110) and (111), same-area PFM and resistance, and a second sample.

#### I-3: The stated (110) polarization direction cannot give the SHG shown (B-05)

Derivation. A (110) face with polarization along its normal has symmetry mm2. Its non-zero elements are d15, d24, d31, d32, d33 (z normal). At normal incidence Ez = 0, so Px = 2 d16 Ex Ey = 0 and Py = d21 Ex^2 + d22 Ey^2 = 0. So "polarization oriented along [110]" cannot produce the (110) signal of Fig. 1h; an in-plane component is required. The authors could mean an inclined member of the <110> family, but the paper draws [110] as the surface normal (Fig. 4b). Assumption: negligible longitudinal field from focusing; the objective is not stated. **Resolve with:** the axis in crystal coordinates from angle-resolved SHG, and bare substrates.

#### I-4: The structural evidence and the correlation with Tc are thin (D-02, G-03)

- (110) has no displacement profile or values, and the Fig. 4b axis labels ([110], [100], [010]) are not mutually perpendicular (D-02).
- The (111) comparison series repeats published values (D-05).
- Polarization "strength" is never measured; "extent" is three points, one of them 0.4 ± 0.4 nm (G-03).

**Resolve with:** δ(N) with uncertainties for all three orientations and corrected axes.

#### I-5: The DFT does not show the origin of ferroelectricity (E-01, E-02)

The vacancy gradient is put into the slabs, up to 100%, without a vacancy-free control, energies or computational settings. Static offsets are not switchable polarization, no potential is plotted, and the Discussion's TaO6 distortion sits uneasily with the Results' rigid octahedra. **Resolve with:** settings, structures, controls and a switching path.

## 4. Minor and cosmetic points

- An ideal (100) interface (4mm) gives no normal-incidence SHG, so the up–down asymmetry alone cannot explain the (100) signal; a lower-symmetry reconstruction or miscut could, and neither is tested (B-08).
- The text reports no resolvable displacement at (100), Fig. 4d gives 0.4 ± 0.4 nm (D-01).
- Oxygen deficiency is described for (110) and (111) with no data here; the SI says these samples became amorphous during EELS and EDS. Earlier (111) data exist [C-001]; none for (110) (D-03).
- (100) R(T) is shown only to about 0.3 K, not 0.1 K (A-02).
- The (110) SHG series starts near 25 K; no SHG below Tc (B-01, B-07).
- No bare-substrate SHG for (100) or (110) (B-03).
- The (111) fit in Fig. 1i misses some points by about 1.5 times; no coefficients (B-04).
- tdp has no noise floor or criterion (D-04).
- The "Expt." δ(N) series of Fig. 5b and SI Fig. 2 (0.54, 0.51, 0.43, 0.36, 0.29, 0.13, 0.00 Å) equals Fig. 1f of the published (111) paper [C-001] and is not identified as such (D-05).
- Interdiffusion is "one unit cell" in the text and "one atomic layer" in the SI (D-06, Cosmetic).
- Separate K and Ta displacements are not shown (E-03).
- The soft-phonon scenario is untested, and ref. 44 describes polar nanoregion fluctuations (G-08).
- Methods and SI describe the SHG analyzer differently (fixed axes against co-rotating).
- Ref. 44 prints "Rasha"; ref. 35 is cited as 2026, its record says 2025.

## 6. References

Refs. 25, 28, 35 and 38 support their use. Ref. 34 supports the citing sentence but reports decay and controls the paper does not repeat, and holds the δ(N) values of Fig. 5b and the (111) curves of Fig. 3g,h. Ref. 44 supports in part. Record checks: 42 of 44 match, ref. 35 differs in year, and ref. 44's lookup timed out (opened directly).

## 7. Methods

Same growth recipe, a (100) null and dry-N2 PFM are sound. Gaps: no sample counts; no PFM artefact controls or calibration; no retention or stated delays; up to 200 V implied between the voltage contacts by the 10 nA read current, not discussed; earlier data not identified; no substrate control or coefficients in SHG; no displacement procedure in STEM; no DFT settings; data only on request.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. A statement of what in Fig. 3 and Fig. 5b was published before, then retention of resistance and PFM contrast for (110) and (111) with delays (I-1, I-2).
2. The same protocol on a-LaAlO3 on a non-polar substrate, plus off-field loops and EFM/KPFM (I-2).
3. PFM of the measured Hall-bar area along the resistance loop, and Hall data for both states (I-2).
4. Displacement profiles with uncertainties for all orientations; oxygen data (I-4, D-03).
5. Bare-substrate and angle-resolved SHG (I-3, B-08).
6. DFT controls and switching barrier (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: no detectable switching at (100) | established |
| D-02: K displacements at (110) and (111) | established in part |
| F-04: non-volatile switching between superconducting and resistive states | established in part |
| G-01: polarization switched, with resistance hysteresis | established in part |
| G-02: ferroelectricity at (111) and (110) | established in part |
| G-03: strength and depth correlate with Tc | established in part |
| G-04: intimate connection with superconductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tc of (111) and (110) | 1 | Supported | none | High |
| A-02 | (100) not superconducting to 0.1 K | 1 | Partially Supported | Minor | High |
| A-03 | Carrier densities and mobility | 1 | Supported | none | High |
| A-04 | n and μ alone do not set Tc | 1 | Supported | none | High |
| B-01 | SHG present from 4 to 300 K | 1 | Partially Supported | Minor | High |
| B-02 | Quadratic power dependence | 1 | Supported | none | High |
| B-03 | Inversion breaking at all three interfaces | 2 | Partially Supported | Minor | Medium |
| B-04 | Point group m fits | 2 | Partially Supported | Minor | Medium |
| B-05 | Polarization along [110] | 2 | Contradicted | Major | Medium |
| B-06 | Orientation ordering of SHG | 1 | Supported | none | High |
| B-07 | Persistence to low-temperature ground state | 1 | Partially Supported | Minor | High |
| B-08 | Origin of (100) SHG | 2 | Unsupported | Minor | High |
| C-01 | N2 environment | 1 | Supported | none | Medium |
| C-02 | Butterfly loops and phase reversal | 2 | Supported | none | Medium |
| C-03 | No switching at (100) | 2 | Supported | none | Medium |
| C-04 | Extrinsic origin argued away | 3 | Unsupported | Major | High |
| C-05 | Written ferroelectric domains | 2 | Partially Supported | Major | Medium |
| C-06 | No written contrast at (100) | 1 | Supported | none | High |
| D-01 | No displacement at (100) | 2 | Partially Supported | Minor | Medium |
| D-02 | K displacements at (110) and (111) | 2 | Partially Supported | Major | Medium |
| D-03 | Oxygen deficiency profile at (110)/(111) | 2 | Unsupported | Minor | High |
| D-04 | Polar depths | 2 | Partially Supported | Minor | Medium |
| D-05 | Experimental comparison series | 1 | Partially Supported | Minor | High |
| D-06 | Interdiffusion at (100) | 1 | Partially Supported | Cosmetic | Medium |
| E-01 | Distortion governed by coordination | 2 | Unsupported | Major | Medium |
| E-02 | DFT origin of ferroelectricity | 2 | Partially Supported | Major | Medium |
| E-03 | Ta moves less than K | 2 | Unsupported | Minor | High |
| F-01 | Hysteretic resistance | 2 | Supported | none | High |
| F-02 | Five-order resistance ratio | 3 | Partially Supported | Major | High |
| F-03 | Superconducting and resistive states | 2 | Partially Supported | Major | Medium |
| F-04 | Non-volatile switching | 3 | Partially Supported | Major | High |
| G-01 | Switchable polarization with resistance change | 2 | Partially Supported | Major | Medium |
| G-02 | Ferroelectricity at (111) and (110) | 3 | Partially Supported | Major | Medium |
| G-03 | Strength and depth correlate with Tc | 3 | Partially Supported | Major | High |
| G-04 | Intimate connection | 2 | Partially Supported | Major | Medium |
| G-05 | Prior work on (111) | 1 | Supported | none | High |
| G-06 | Gating evidence below 50 K | 1 | Supported | none | Medium |
| G-07 | Orientation dependence from literature | 1 | Supported | none | Medium |
| G-08 | Soft-phonon scenario | 3 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dong et al., Nat. Commun. 17, 2805 (2026) | full_text | confirmed |
| C-002 | Dong et al., arXiv:2506.15062 | full_text | confirmed |
| C-003 | Zhang et al., Nat. Commun. 17, 219 | abstract | confirmed |
| C-004 | Cao et al., PRL 136, 256002 | abstract | confirmed |
| C-005 | Liu et al., Science 371, 716 | abstract | confirmed |
| C-006 | Chen et al., PRL 126, 026802 | abstract | confirmed |
| C-007 | Liu et al., Nat. Commun. 14, 951 | abstract | confirmed |
| C-008 | Chen et al., Nat. Commun. 15, 7704 | abstract | confirmed |
| C-009 | Liu et al., Nat. Commun. 17, 9764 | abstract | confirmed |
| C-010 | Gruverman et al., Nat. Commun. 10, 1661 | full_text | confirmed |
| C-011 | Zhou, arXiv:2604.25805 | abstract | confirmed |
| C-012 | Denev et al., J. Am. Ceram. Soc. 94, 2699 | metadata | unverified |
| C-013 | Li et al., Sci. Adv. 8, eabm8550 | abstract | confirmed |

## Appendix C: Limits of this review

- C-012 (SHG tensor review) was not opened; the symmetry findings rest on the algebra written out, not on it.
- The match of Fig. 3g,h with ref. 34 was made on figure images, not raw data.
- Of the published (111) paper, the main text and main figures were read; its supplementary file was not (download incomplete). Statements about its controls come from its main text.
- Plot values were read from 400 dpi renders; ratios carry about a factor of 2.
- No raw data, sample records or DFT inputs are available.
- Most references were checked at record level only.
