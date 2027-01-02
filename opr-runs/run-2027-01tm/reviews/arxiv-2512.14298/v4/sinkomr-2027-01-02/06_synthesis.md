# Review of "Chiral orbital current driven topological Hall effect in Mn3Si2Te6"

| | |
|---|---|
| Paper | arXiv:2512.14298v4 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a sharp low-field peak in the Hall resistivity of one bulk crystal and one nanoflake of Mn3Si2Te6, calls the excess over a fitted background a topological Hall effect (THE), and ascribes it to chiral orbital currents (COC). The peak is there. That it is topological, and that it comes from orbital currents, is not shown. The most important reason is that the signal is what is left after subtracting an anomalous Hall background that does not follow the field dependence of the resistivity, in a material whose resistivity falls a hundredfold or more in field; an estimate from the paper's own curves shows that such a background can itself peak at low field. The refit that is said to exclude this is in supplementary material that is not available (the reference gives a placeholder address). Separately, the contour maps of the extracted signal reach 2 Ω cm, more than the total Hall resistivity measured (0.2 and 0.8 Ω cm).

**In plain language.** The authors saw a bump in an electrical measurement made in a magnetic field. They argue it is caused by tiny circulating currents inside the crystal. The bump is real, but simpler causes have not been ruled out, and some of the summary plots do not match the underlying curves. No evidence is given for the suggested use in loss-free electronics.

## 2. What the paper establishes

- A low-field peak in ρxy near 0.5 T at 5 K in both samples (B-01), persisting to higher temperature in the bulk crystal than in the flake (C-02).
- Easy-plane ferrimagnetism with TC near 78 K, semiconducting resistivity and a large negative magnetoresistance for B ∥ c, consistent with earlier work (A-03, A-04).
- A consistent restatement of the published canted structure (E-04) and of the chiral-chiral and spin-chiral interaction forms (E-03).
- Sound practice that is shown: antisymmetrization of the Hall data and symmetrization of the MR are stated; the raw ρxy is plotted with the subtracted background (Fig. 2c,d), which is what makes the checks below possible; a temperature, current and two-sample comparison was made.

## 3. Main problems

### 3.1 Critical

#### I-1: The excess Hall signal is not shown to be topological (B-09, B-07, B-06, B-08, B-03, B-04)

The THE is defined as data minus background (Fig. 2c,d): for the bulk a steep segment joined to a line, for the flake a vertical step at B = 0 joined to a line (a form that [52]'s authors, in a related preprint, justify for soft ferromagnets, while B ∥ c is the hard axis here), with no device magnetization reported and the fit parameters in missing material (B-06). The paper argues that RS·Ms cannot produce a sharp low-field peak (B-07). With ρ(B)/ρ(0) read from Fig. 1b and M(B ∥ c) from Fig. 1a, (ρ/ρ0)^n·M for n = 1 or 2 is largest below about 1 T and one to three orders smaller at 5 T. This is a shape estimate from 100 nA data, not a fit, but it removes the stated reason. The paper's own ρxx-dependent refit is only in SM-Fig. 5 (B-08). High-field linearity does not exclude carrier effects, because the resistivity change is itself concentrated at low field (B-03), and the slope is not "unchanged": it changes with temperature, with a change of sign in the flake (B-04, Fig. 2a,b). At higher currents the same extraction leaves signal at 3-5 T (B-11, minor). **Resolve with:** a background built from ρxx(B) and the M(B) of each measured piece, plus a multiband or field-dependent ordinary term, with parameters, residuals and their spread.

![Fig. 2c-f: data, assumed background and mapped signal](figures/fig2_c-f.png)

*What to look at: the red background in (c) and (d), and the colour-bar values in (e) and (f) against the y axes of (c) and (d). From Fig. 2 of A. Das and S. Mukhopadhyay, arXiv:2512.14298v4; CC0 1.0; cropped to panels c-f.*

#### I-2: An orbital-current origin is not demonstrated (E-01, E-05, C-03, C-04, D-01)

No orbital moment, emergent field or current texture is measured or calculated. The case is co-variation with the CMR (D-01), which two quantities that both decay on heating and driving will show anyway; the plotted "conductivity" ratio is identically ρTHE/ρxy, and some of its values differ from the raw curves (about 50% against 70% for the bulk, 80% against 66% for the flake at 5 K). The Se-substitution control is not available (C-03), and substitution also changes TC, moments and anisotropy according to the authors' earlier preprint (C-04). The paper states that spin and orbital parts are not separated, yet concludes that the transport can be purely orbital (E-05). The decomposition ρc + ρa attributed to Denisov et al. has a different meaning there, charge-Hall and spin-Hall parts of scattering on spin textures (E-02, minor, since no result uses it). **Resolve with:** exclusion of the alternatives in I-1, then a signal that follows an independent measure of the orbital moment.

#### I-3: Current dependence is not separated from heating (C-06, C-05, C-07)

The low-field feature is suppressed at high current (C-05), but the state said to be destroyed is not observed (C-06); what stands is the loss of the Hall feature. ρ(5 K, 0 T) is about 500 Ω cm at 100 nA, and the magnetoresistance lowers it by roughly 10^2 to 10^3. If ρ stayed within that range, ρJ² at 1020 A cm^-2 would be 5×10^5 to 5×10^8 W cm^-3; either the sample was far from the cryostat temperature or its resistivity was far lower than any value shown. No thermometry or pulsed measurement is reported. Published studies of this compound attribute current-induced changes to Joule heating (arXiv:2412.01518, arXiv:2502.11048); the proponents of the orbital-current state dispute this for currents near 1 A cm^-2 (arXiv:2509.05492). The cited study [41] reads about 5 A cm^-2 at 30 K as already destroying the state, far below currents at which Fig. 3 still shows bulk signal. The flake currents of Fig. 3 and Fig. 4c,d are in different ratios and are not related. A trend with thickness from two samples of unstated thickness does not identify a mechanism (C-07). **Resolve with:** pulsed ρxy(B) with a thermometer on the sample, stated geometry, and several thicknesses.

### 3.2 Major

#### I-4: Map amplitudes do not match the data they come from (B-10)

Figs. 2e,f and 3a,f reach about 1.9-2.0 Ω cm. The excess in Fig. 2c,d is about 0.10 Ω cm (bulk) and 0.61 Ω cm (flake), and the total ρxy is 0.20 and 0.77 Ω cm. The two factors differ, so a single unit slip does not explain both. The flake map also has about 1.8 Ω cm at 30 K, where Fig. 2b shows no visible peak. The headline results can be read from the line data without the maps, except for the bulk current dependence. **Resolve with:** the line cuts behind every map, and a corrected scale.

#### I-5: Nothing measured bears on dissipationless transport (E-06)

Nothing in the paper shows dissipationless or quantized transport. The bulk resistivity at the Hall peak is several hundred ohm-centimetres (100 nA) against a ρxy of 0.2 Ω cm. The paper words this as a prospect ("suggesting", "points toward"), so it is rated Major: the wording should be reduced to speculation. **Resolve with:** saying so, or a measurement of vanishing longitudinal dissipation.

#### I-6: "Strengthens from bulk to nanoflake" holds only for the absolute excess (C-01)

The excess in Ω cm at 5 K is larger in the one flake (0.61 against 0.10), but the normalized measure in Fig. 4a,b is not (66, 50, 41, 18% against 70, 46, 35, 14%). No thickness or flake resistivity is given. **Resolve with:** several flakes of measured thickness, compared by Hall angle.

## 4. Minor and cosmetic points

- A-01: cannot be judged; Fig. 1 of the [43] preprint shows EDS and single-crystal XRD, and the published version could not be opened.
- A-02: space group written P-3m; the accepted one is P-31c (No. 163).
- B-02: no up and down sweeps are shown; Ref. [41] reports strong hysteresis.
- B-11: at higher currents the extraction leaves patches at 3-5 T; state a noise floor.
- E-02: [15] defines ρc and ρa as charge-Hall and spin-Hall parts of spin-texture scattering, not orbital and spin parts.
- B-05: the flake peak is gone by 30 K, not dying out above it.
- D-02: the conversion concern cancels algebraically; the background is the route to test.
- D-03: zero-field resistivity against current is not plotted.
- D-04: the warmer-sample trend rests on two temperatures.
- E-03 (note only): ECCI is written without its minus sign.
- Ref. [49] gives the address "www.xyz.com"; no data-availability statement; no uncertainties on any quantity.

## 6. References

Read in preprint form (relevant passages): [54] supports the structural statements; [41] supports a current-sensitive Hall peak and the orbital-field proposal but not a topological Hall effect, and reports hysteresis; [39] proposes the orbital-current state from transport; [16] supports the interaction forms in other materials; a related preprint by the authors of [52] uses a step-function background for a soft ferromagnet; [43] supports retained easy-plane order but not an unaffected magnetic state or a powder pattern; [15] does not support the use made of it. [48] reports a low-field Hall feature and attributes it to the anomalous Hall effect. [49] could not be read. [52] itself and the published [43] were not opened.

## 7. Methods

- Background subtraction: the decisive step; needs ρxx(B), measured M and residuals.
- The "topological Hall conductivity" ratio is exactly ρTHE/ρxy.
- Heating: geometry, excitation and thermometry are missing.
- Contour maps: interpolations over few temperatures with amplitudes that disagree with the line data.
- Antisymmetrization: ρxy is about a hundredth of ρxx or less, so hysteresis and contact misalignment matter; raw data are not shown.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1, 3, 4 and 5.

1. Background fits using ρxx(B) and M(B) of each sample, with a multiband term, and residuals (I-1).
2. Line cuts and numbers behind the maps, with corrected amplitudes (I-4).
3. Pulsed current-dependent ρxy and ρxx with sample thermometry and geometry (I-3).
4. The MSTS30 data with matched thickness, current and magnetization (I-2).
5. An independent probe of the orbital moment, or a calculation of Bc and its Hall contribution (I-2).
6. Several flakes of known thickness (I-6).
7. Up and down field sweeps and the supplementary material.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: a sharp low-field Hall peak exists | established |
| B-09: the excess is a topological Hall effect | not established |
| C-01: signal stronger in nanoflake | established in part |
| C-05: signal decreases with current | established in part |
| C-06: COC state destroyed at high current | not established |
| D-01: strong correlation with CMR | established in part |
| E-01: THE originates from COC | not established |
| E-05: purely orbital topological transport | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | powder XRD attributed to Ref. [43] | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | space group of the refinement | 1 | Contradicted | Minor | High |
| A-03 | magnetic anisotropy and Curie temperature | 1 | Supported | none | High |
| A-04 | semiconducting resistivity and CMR | 1 | Supported | none | High |
| B-01 | a sharp low-field Hall peak exists | 2 | Supported | none | High |
| B-02 | absence of hysteresis | 2 | Unsupported | Minor | Medium |
| B-03 | carrier effects would persist to high field | 2 | Unsupported | Major | High |
| B-04 | unchanged high-field slope | 2 | Contradicted | Major | Medium |
| B-05 | temperature up to which the peak persists | 1 | Partially Supported | Minor | Medium |
| B-06 | how the anomalous Hall term was separated | 2 | Cannot Evaluate | Major | Medium |
| B-07 | RS·Ms cannot make a low-field peak | 2 | Contradicted | Major | Medium |
| B-08 | excess survives a ρxx-dependent AHE fit | 2 | Cannot Evaluate | Major | High |
| B-09 | the excess is a topological Hall effect | 2 | Unsupported | Critical | High |
| B-10 | amplitudes of the extracted signal | 2 | Contradicted | Major | High |
| B-11 | confined to a narrow low-field window | 2 | Partially Supported | Minor | Medium |
| C-01 | stronger signal in the nanoflake | 2 | Partially Supported | Major | High |
| C-02 | bulk signal persists to higher temperature | 2 | Supported | none | Medium |
| C-03 | Se-substituted flake has no THE | 2 | Cannot Evaluate | Major | High |
| C-04 | substitution leaves the magnetic state unaffected | 2 | Partially Supported | Major | Medium |
| C-05 | extracted signal decreases with current | 2 | Partially Supported | Major | Medium |
| C-06 | the orbital-current state is destroyed at high current | 3 | Unsupported | Critical | High |
| C-07 | thickness dependence of the critical current shows a coherence-based state | 3 | Unsupported | Major | High |
| D-01 | THE correlates with CMR | 2 | Partially Supported | Major | High |
| D-02 | check against magnetoresistance entering the conversion | 2 | Partially Supported | Minor | High |
| D-03 | zero-field resistivity and CMR fall with current | 1 | Partially Supported | Minor | High |
| D-04 | suppression at lower current when warmer | 2 | Partially Supported | Minor | Medium |
| E-01 | the THE originates from chiral orbital currents | 3 | Unsupported | Critical | High |
| E-02 | decomposition into orbital and spin contributions | 2 | Contradicted | Minor | High |
| E-03 | roles of CCI and SCI | 1 | Supported | none | High |
| E-04 | canted structure with opposite c-components | 1 | Supported | none | High |
| E-05 | topological transport purely from orbital degrees of freedom | 3 | Unsupported | Critical | High |
| E-06 | platform for dissipationless transport in 2D magnets | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Das and Mukhopadhyay, arXiv:2502.08384 | full_text | confirmed |
| C-002 | Ye et al., arXiv:2209.13664 | full_text | confirmed |
| C-003 | May et al., arXiv:1706.01925 | full_text | corrected |
| C-004 | Zhang et al., arXiv:2309.06610 | full_text | confirmed |
| C-005 | Denisov et al., arXiv:1807.07396 | full_text | confirmed |
| C-006 | Grytsiuk et al., arXiv:1904.02369 | full_text | confirmed |
| C-007 | Zhang et al., arXiv:2209.08672 | full_text | confirmed |
| C-008 | Ran et al., arXiv:2302.13735 | full_text | confirmed |
| C-009 | Zhang, Jin, Li et al., arXiv:2412.01518 | full_text | confirmed |
| C-010 | Fang et al., arXiv:2502.11048 | full_text | confirmed |
| C-011 | Cao et al., arXiv:2509.05492 | full_text | confirmed |
| C-012 | Nagaosa et al., arXiv:0904.4154 | full_text | confirmed |
| C-013 | Bera and Mukhopadhyay, arXiv:2502.00170 | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary material was not available: the reference gives a placeholder address and the arXiv listing has no ancillary files. Claims resting on it are Cannot Evaluate.
- Outside sources were read as arXiv preprints, mostly in the relevant passages; published versions were not opened (the publisher refused access to [43]). "All" in the citation line refers to the preprints the review cites. [52] was not read.
- Numbers read from plots carry the reading uncertainties stated; no raw data are available.
- The heating and anomalous-background arguments are order-of-magnitude or shape estimates, not fits.
- References [3]-[14], [17]-[38] and [46] were not checked.
