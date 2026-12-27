# Review of "Ultrafast Hole Transport and Electron Localization in Superatomic Re6Se8Cl2"

| | |
|---|---|
| Paper | arXiv:2611.13363v1 (cond-mat.mtrl-sci, submitted 9 Nov 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-19; no correction, expression of concern or retraction) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transient XUV reflection–absorption spectra of a Re6Se8Cl2 single crystal at the Re O2 and Se M4,5 edges after 400 nm excitation at ≈9 mJ/cm² (≈4 × 10^21 cm^-3, about one electron–hole pair per unit cell), interprets them with a BSE "state-filling" model and an SVD, and concludes that electrons barely relax (flat conduction bands), that holes transfer from Re to Se, and that a 3.6 THz coherent phonon is displacively driven in a hole-mediated way. What holds: the Re-edge spectrum is dominated by a hole state-filling response that decays on ≈1 ps, a similar hole-like response exists at the Se edge, and the Re-edge trace at 45.9–46.3 eV shows a weak modulation. What does not hold as written: the stated 270 fs (3.6 THz) period disagrees with the fit plotted in Fig. 4a (≈0.55 ps, ≈1.8 THz), no phase, response function or energy-resolved analysis supports "displacive" or "hole-mediated", the flat-band and hole-transfer inferences come from visual matching of a coarse cutoff grid at a single, very high excitation density, and the SVD and "band-gap renormalization" assignments are not supported by calculation. No Critical finding was recorded; 13 claims are Major. The most important single reason is that the headline interpretations rest on an unquantified model comparison and a single oscillation trace whose frequency is inconsistent between the text and the figure.

**In plain language.** The authors shine a short ultraviolet laser pulse on a crystal and watch, with an ultrashort X-ray-like probe tuned to two kinds of atoms, how the light-created charges move and relax. They see changes at both atoms on a one-picosecond scale and a faint wiggle in one trace, and they interpret these as holes moving from one atom type to the other and a lattice vibration being driven by them. The data show real, element-specific changes, but the key interpretations are not yet tested against other explanations, and the wiggle's frequency is stated inconsistently.

## 2. What the paper establishes

- A crystal growth recipe and an experimental method that measure both the Re O2 and Se M4,5 edges in one broadband probe (A-01, A-03); the technique is able to detect hole state filling and electron blocking in principle (A-04).
- The Re-edge ΔOD has a strong positive band between ≈44 and 46.5 eV whose weight decays on ≈0.8 ps and whose maximum moves from ≈45 to ≈46.3 eV (C-01, C-03, C-06 in part), and a negative dip near 48 eV (C-04 in part). The envelope is reproduced qualitatively by a BSE state-filling model with hole cutoffs that decrease with time (C-02).
- The Se-edge spectrum changes from a single positive band near 56.6 eV (with a negative band at ≈59.3 eV) to one with a second peak near 57.6 eV by 2.3 ps (D-06), with the negative band at 59.3 eV approximately constant in position but reduced in size (D-04).
- The DFT band structure (indirect gap, Γ–T, Fig. 1) is as plotted (B-02); the paper states clearly that its BSE model does not include carrier density and that the cutoff energies are phenomenological (SI p. 19), and the weaker SVD components are reported as an order of magnitude smaller than the first (SI p. 17).
- A weak modulation is visible in the 45.9–46.3 eV trace (F-08, narrowed form).

## 3. Main problems

### 3.1 Critical

None. No headline claim was found to fail in every form that its evidence supports.

### 3.2 Major

#### I-1: Flat conduction bands, electron localization and "minimal electron thermalization" are not shown (C-05, E-05, E-06, E-07)

What the data show is that no electron energy relaxation was resolved. The inference to flat bands (E-05) and delocalized valence states (E-06), and the title's "Electron Localization" (E-07), rest on one fixed electron cutoff per edge (2.0 eV at Re, 3.1 eV at Se, never fitted; Figs. 2b, 3b, S4–S5), on SVD electron components that are ≈5–8% of the hole component (Fig. S2a,b; ratios 0.05 and 0.08 read from the panels), and on a Se electron trace that decays by about half with τ = 0.8 ± 0.4 ps (Fig. 3d) that the model does not explain. A lack of resolved relaxation also follows from low sensitivity, excess energy carried by holes, polaron formation (a ≈1.5 ps spectral redshift is reported in this material [C-001]) or carrier loss (Auger recombination, cubic density dependence [C-007]) at ≈1 pair per cell. The paper's own DFT bands show comparable widths for the top valence band and the lowest conduction bands (≈0.3–0.4 eV, Fig. 1c), and the paper's reference [40], not cited in the text, reports an ARPES valence-band-edge bandwidth of ≈10 ± 20 meV at 300 K [C-006], opposite to "much more dispersive". The measurement temperature is not stated. The paper's statement that the 47.8 eV dip "does not shift spectrally or experience a decrease in amplitude" (p. 5) is not borne out by Fig. S2a, where that dip, held at a fixed energy by the rank-one component, falls by ≈38% between 0.07 and 1.5 ps. What would resolve it: fitted Ee(t), Eh(t) with uncertainties at both edges, a fluence series, the sample temperature, and a direct dispersion measurement.

#### I-2: The Re→Se hole transfer and "dominated by charge transfer between metallic sites" are not isolated (E-03, G-02)

The evidence is a one-step (3.1 versus 2.5 eV) difference in best-agreeing hole cutoffs at 0.07 ps on a four-point grid, and time constants (0.8 ± 0.2, 0.9 ± 0.2, 0.7 ± 0.3, 0.8 ± 0.4 ps) that agree within error, which any common process including carrier loss would also give. The Se-edge doublet is internally inconsistent: the 3d3/2→VB feature rises while the 3d5/2→VB feature decays (Fig. 3d), and the "rise" can come from the decay of the neighbouring 58.1 eV bleach (D-01). The step from energy-dependent orbital character in a band structure to site-to-site transfer is a model inference, and the orbital weights are given only as a colour map (B-03). "Dominated by" has no quantitative partition of the signal. What would resolve it: a doublet-constrained global fit of both edges with a kinetic model including loss, fluence dependence and numerical Re/Se weights.

#### I-3: The phonon frequency, phase and "hole-mediated displacive" attribution are unsupported (F-01, F-04, F-05, F-06, F-08)

The stated period of 270 fs (3.6 THz) is not the period of the dashed fit in Fig. 4a: its maxima at ≈0.05, 0.59, 1.17, 1.73 ps give 0.55 ± 0.03 ps (≈1.8 THz), about twice the stated period; seven cycles would be expected in the plotted range for 270 fs against four shown (F-01, Contradicted). Fig. 4b's 3.5 THz point does not rescue the stated value: data points read from Fig. 4a carry ≈1.1 × 10^-4 at 1.8 THz and ≈0.3 × 10^-4 at 3.6 THz. The FFT point at 3.5 THz is not clearly above those at 6.1 THz (≈0.85 of it) or 5.1 THz (≈0.77) (F-02); the mode window quoted (1.69–5.25 THz) is too wide to identify a mode (F-03). The "cosine character at t0" has no phase value, no response function and no t0 uncertainty: at a 0.07 ps step, a half-step t0 error of 0.035 ps is 45° at 3.6 THz, i.e. half of the 90° separation between cosine and sine phases (F-04). "Hole-mediated" rests on one 45.9–46.3 eV window and the sign of the signal (F-05); that window lies next to the ≈46.5 eV feature assigned to band-gap renormalisation, and the cited source [39] reports coherent coupling to both holes and electrons and a launch that is not purely displacive (weakly so: a phase variation of 0.05π rad) [C-002]. What would resolve it: fit parameters with uncertainties using the measured response, energy-resolved amplitude and phase over 40–49 eV, and a fluence series.

#### I-4: The SVD and band-gap-renormalisation decomposition is not supported (C-08, G-01)

SVD component 1 has a fixed spectral shape (Fig. S2a; height ratio 45.2/46.3 eV ≈0.86 at all four delays), so it cannot represent a thermalization-driven line-shape change, and it also holds the 48 eV electron-blocking dip, so holes and electrons are not separated by component (C-07, Minor, because the hole-thermalization conclusion itself rests on the lineouts and BSE of Figs. 2a–2c, p. 5 and p. 7); components 2+3 are shown only as an unspecified weighted average at ≈5–8% of component 1; the "BGR" at ≈46.5 eV is negative in Fig. S2b, positive in the Fig. 2a label, already reproduced as a state-filling peak at ≈46 eV by the BSE, and the cited [35] reports a screening-induced blue shift and ≈4 meV transition-energy renormalisation, not a gap-shrinkage red shift [C-003] (C-08). The "decomposition into electron, hole, band gap, and phonon dynamics" (G-01) is therefore established only for the hole component. What would resolve it: singular values and weights, a BSE calculation with a reduced gap, and a fluence series.

## 4. Minor and cosmetic points

- A-02: fluence-to-density conversion not shown; ≈1.2 pairs per cell (4.1 × 10^21 × (6.67 × 10^-8)^3); polaron saturation in the same material is ≈2,000–9,000 times lower in density [C-001].
- A-05: reflectivity (80° incidence) versus absorption conversion not stated; theory curves normalised and offset arbitrarily.
- B-01: DFT gap 1.2 eV versus 1.6 eV reported [C-001].
- B-03: Re and Se weights of the VB top given only as colours, with two statements in tension.
- C-02: BSE at 0.07 ps peaks at ≈44.0 eV where the experiment peaks at ≈44.9 eV; theory has a trough at 44.9 eV.
- C-07: the sentence assigning SVD component 1 to "hole thermalization" is a wording problem for the hole-thermalization conclusion, which stands on Figs. 2a–2c (see I-4).
- C-03, C-04: density-dependent effects are not excluded; only the ≈48 eV dip is an electron feature in the model.
- C-06: the 0.4 eV shift quoted with Fig. 2d is not shown in any figure; the meaning of "±" is not defined.
- D-01, D-03, D-05, E-01, E-02, E-04: Se-edge assignment is reasonable for the static bands; best-match cutoffs are visual on a coarse grid; the "different CBs at Se" explanation has no calculation; the "diffusion" statements have no measurement; Fig. 3 text refers to Fig. 3c where Fig. 2c seems meant (p. 9).
- D-02: reference [36] concerns Ir L-edge branching ratios, not Se 3d splitting (C-005).
- F-03, F-07, G-03: mode assignment by window only; no energy-transfer measurement; a generic impact statement.
- The text says at 1.7 ps "Ee and Eh of 2.0 eV" (p. 6) but the Fig. 2 caption says electrons 2.0 eV and holes 1.5 eV, and the colour code in the caption differs from Fig. 2c; SI Note 4.B defines "Ee" twice and the text writes "CMB" for CBM; Eqs. S1–S2 are garbled in print.
- References [40] and [41] are listed but not cited in the text; "(Fig. 3c)" on p. 9 likely means Fig. 2c.
- No data or code availability statement; sample temperature, crystal count, scan count and instrument response are not given.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Opened in full text: [17] (supports the context cited; its polaron and density results are not discussed in the paper), [24] (supports the band-structure statement, VBM at Γ and CBM at T2; its DFT gap is ≈1.1 eV against ≈1.6 eV from tunnelling and hybrid calculations), [33] (describes the BSE approach with photoexcited-state effects that the paper builds on), [39] (supports in part: coherent hole–electron coupling in Te, not "hole-mediated" in the sense used), [35] (supports in part: carrier-induced screening, but a blue shift and negligible transition-energy renormalisation), [34] (supports in part: state filling in Si). Abstract only: [36] (does not support the Se 3d spin–orbit use), [18] (supports existence of a twisting phonon; frequencies not checked), [40] and [6] (not cited in the relevant text; bear on dispersion and on Auger loss). Not opened: [5], [27], [37], [38] and all others; their records match the paper's reference list for those looked up by identifier (Phase 1), except one lookup that failed and one not located.

## 7. Methods

Sound: clear growth recipe; a broadband probe covering both edges; edge-pixel referencing; ground-state BSE at the Re edge agrees well in position; the model's limits (no carrier density, phenomenological cutoffs) are stated. Gaps: no fluence, temperature, crystal or scan statistics; no instrument response or t0; no fit functions or uncertainty definitions; a BSE comparison without a misfit measure; SVD without singular values; a single oscillation trace analysed without phase or noise treatment; no data or code deposit (05_methods.md, Topics 1–10).

## 8. What would settle the open questions

Most decisive first; the first three together would resolve the Major findings:

1. Fluence series (at least one decade below 9 mJ/cm²) of both edges and of the oscillation, with sample temperature stated.
2. Fitted oscillation parameters (frequency, damping, phase, uncertainties) with the measured instrument response and t0, and energy-resolved amplitude/phase maps over 40–49 eV.
3. A global fit of both edges with free Ee(t), Eh(t), amplitudes and shifts, a defined misfit measure and uncertainties; doublet-constrained at the Se edge.
4. SVD singular values, V(t) and residuals; a BSE calculation with a reduced gap for the BGR assignment.
5. Replicate scans or crystals; XRD/composition; data deposition.
6. For flat bands: ARPES or two-photon photoemission of both band edges at the measurement temperature.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-03: identify hot hole transfer from Re to Se atoms | established in part |
| E-05: we infer the existence of flat conduction bands | established in part |
| E-07: title, Ultrafast Hole Transport and Electron Localization | established in part |
| F-08: phonon oscillations driven by hole-mediated displacive excitations | established in part |
| G-01: decomposition into electron, hole, band gap and phonon dynamics | established in part |
| G-02: photodynamics dominated by charge transfer between metallic sites which drives phonon coupling | established in part |


## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | yielding ~1–3 mm single crystals at the top section of the tube | 1 | Supported | none | Medium |
| A-02 | The excitation fluence used in transient XUV experiments was ~9 mJ/cm2, resulting in an … | 1 | Partially Supported | Minor | Medium |
| A-03 | The XUV pulse simultaneously measures the Re O2 and Se M4,5 edges, revealing the … | 1 | Supported | none | Medium |
| A-04 | Transient XUV reflection-absorption spectroscopy measures element-specific core-to-valence transitions and can separate electron and hole … | 1 | Supported | none | Medium |
| A-05 | a positive signal (Fig. 2a, yellow) represents a transient decrease in XUV reflectivity, which … | 1 | Partially Supported | Minor | Medium |
| B-01 | predicts an indirect band gap (Eg) of 1.2 eV as shown in Figure 1b, … | 1 | Partially Supported | Minor | Medium |
| B-02 | Re6Se8Cl2 has an indirect band gap between the valence band maximum (VBM) at the … | 1 | Supported | none | High |
| B-03 | the hole states have strong Re orbital contributions, particularly near the top of the … | 2 | Partially Supported | Minor | Medium |
| C-01 | The positive signal at ~45 eV shifts to higher energies (blueshift) with concomitant decreases … | 1 | Supported | none | Medium |
| C-02 | This theoretical assignment agrees well with experimental spectra immediately following photoexcitation | 2 | Partially Supported | Minor | Medium |
| C-03 | the increased absorption between ~44–46.5 eV is primarily due to the photoexcited hole population … | 2 | Partially Supported | Minor | Medium |
| C-04 | the decrease in absorption from ~46.5–49 eV is well described by photoexcited electrons occupying … | 2 | Partially Supported | Minor | Medium |
| C-05 | significant thermalization of holes at the Re O2 edge following photoexcitation, but minimal thermalization … | 2 | Partially Supported | Major | Medium |
| C-06 | The spectral shift associated with hole thermalization in the VBs occurs on a timescale … | 1 | Partially Supported | Minor | Medium |
| C-07 | The first component is best described by hole thermalization in the VBs, as demonstrated … | 2 | Partially Supported | Minor | Medium |
| C-08 | SVD reveals that BGR is observed around ~46.5 eV | 2 | Unsupported | Major | Medium |
| D-01 | We assign the transient reflectance changes at ~57.5 eV and ~59.3 eV to an … | 2 | Partially Supported | Minor | Medium |
| D-02 | two spin-orbit separated Se 3 core levels, 3d3/2 and 3d5/2, with ~ 1 eV … | 1 | Partially Supported | Minor | Medium |
| D-03 | For lineouts following carrier thermalization (Fig. 3b, blue dashed line), BSE state-filling of an … | 2 | Partially Supported | Minor | Medium |
| D-04 | The lack of a clear Se M4,5 edge thermalization signal and our BSE modeling … | 2 | Partially Supported | Minor | Medium |
| D-05 | this suggests the Se M4,5 edge’s is sensitive to different CBs than the Re … | 2 | Unsupported | Minor | Medium |
| D-06 | At longer pump-probe time delays, the reduced absorption at ~58.1 eV disappears, and an … | 1 | Supported | none | Medium |
| E-01 | hot holes occur predominantly at the Re sites after photoexcitation | 2 | Partially Supported | Minor | Medium |
| E-02 | This spectral crossing at Se edge could be intuitively understood as a transient increase … | 2 | Partially Supported | Minor | Medium |
| E-03 | identify hot hole transfer from Re to Se atoms | 2 | Partially Supported | Major | Medium |
| E-04 | the hole transfer from Re to Se atoms slows down overall hole diffusion at … | 2 | Unsupported | Minor | Medium |
| E-05 | we infer the existence of flat conduction bands | 2 | Partially Supported | Major | Medium |
| E-06 | suggesting that the VBs are much more dispersive, with more delocalized electronic states than … | 2 | Unsupported | Major | Medium |
| E-07 | Ultrafast Hole Transport and Electron Localization in Superatomic Re6Se8Cl2 | 2 | Partially Supported | Major | Medium |
| F-01 | The kinetic profile and a fit curve display a time-dependent modulation of intensity with … | 2 | Contradicted | Major | Medium |
| F-02 | The highest amplitude oscillation frequency is indicated with an asterisk. | 1 | Supported | none | Medium |
| F-03 | The periodicity aligns with a coherent phonon motion associated with the twisting of superatomic … | 2 | Partially Supported | Minor | Low |
| F-04 | The oscillation has a cosine character at t0 that suggests the mechanism of this … | 2 | Unsupported | Major | Medium |
| F-05 | this coherent oscillation is only present in the positive absorption signal at the Re … | 2 | Unsupported | Major | Medium |
| F-06 | photoexcited holes transporting through metallic sites from Re to Se atoms in Re6Se8Cl2 single … | 2 | Unsupported | Major | Medium |
| F-07 | hole transport from Re to Se atoms displacively excites coherent cluster twisting phonons, which … | 2 | Unsupported | Minor | Medium |
| F-08 | We observe phonon oscillations driven by hole-mediated displacive excitations. | 2 | Partially Supported | Major | Medium |
| G-01 | enabling decomposition of excited-state dynamics into the contributions of electron, hole, band gap, and … | 2 | Partially Supported | Major | Medium |
| G-02 | The measurements highlight that the photodynamics are dominated by charge transfer between metallic sites … | 2 | Partially Supported | Major | Medium |
| G-03 | This work provides insights into the optoelectronic applications of superatomic crystals for future tuning … | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tulyagankhodjaev et al., Science 382, 438 (2023) [17], arXiv:2306.07808 | full_text | confirmed |
| C-002 | Adelman et al., Phys. Rev. B 111, 184315 (2025) [39], arXiv:2411.09035v2 | full_text | confirmed |
| C-003 | Rossi et al., Commun. Mater. 6, 191 (2025) [35], arXiv:2412.01945v2 | full_text | confirmed |
| C-004 | Molesky et al., J. Phys. Chem. C 125, 9319 (2021) [34], arXiv:2104.05825v1 | full_text | confirmed |
| C-005 | Clancy et al., Phys. Rev. B 86, 195131 (2012) [36], arXiv:1205.6540 | abstract | confirmed |
| C-006 | Li et al., J. Chem. Phys. 152, 171101 (2020) [40] | abstract | confirmed |
| C-007 | Kim et al., Appl. Phys. Lett. 116, 201109 (2020) [6] | abstract | confirmed |
| C-008 | Lee et al., Adv. Mater. 31, 1903209 (2019) [18] | abstract | confirmed |
| C-009 | Zhong et al., Nano Lett. 18, 1483 (2018) [5] | metadata | unverified |
| C-010 | Stevens, Kuhl, Merlin, Phys. Rev. B 65, 144304 (2002) [38] | metadata | unverified |
| C-011 | Zong et al., Nat. Rev. Mater. 8, 224 (2023) [27] | metadata | unverified |
| C-012 | Zeiger et al., Phys. Rev. B 45, 768 (1992) [37] | metadata | unverified |
| C-013 | Shih, Berkelbach, J. Chem. Phys. 160, 204705 (2024) [24], arXiv:2401.14312 | full_text | confirmed |
| C-014 | Klein et al., J. Phys. Chem. C 127, 1077 (2023) [33], arXiv:2209.06347 | full_text | confirmed |
| C-015 | Vinson et al., Phys. Rev. B 83, 115106 (2011) [32], arXiv:1010.0025 | abstract | confirmed |
| C-016 | Xing et al., Phys. Rev. X 12, 041034 (2022) [19] | metadata | unverified |
| C-017 | Mozafari, Stafström, J. Chem. Phys. 138, 184104 (2013) [41] | metadata | unverified |

## Appendix C: Limits of this review

- The papers behind [5], [18] (full text), [27], [37], [38], [19] and [41] and the published (not preprint) versions of [35], [34], [33] and [24] were not opened; [36], [40], [6], [18] and [32] were read at abstract level only (in Phase 7 the publisher and repository hosts for the full texts of [40], [6] and [18] refused the connection and no preprint exists). Statements resting on them are marked (F-03 Low confidence; A-04, B-01, D-02 Medium).
- Values from figures were read from the embedded images with the reading uncertainties given in `00_extraction.md`; the period of the Fig. 4a fit was obtained from the pixels of the plotted red curve. The authors' raw data and fit parameters are not available, so the Contradicted verdict on F-01 rests on the figure as printed; an error in the plot rather than in the stated frequency is possible and would change F-01 and the oscillation discussion.
- Re 4f/other overlapping core-level edges in the 40–49 eV window were not assessed (recollection of 5d-metal edge energies only, not verified; Q-16 in the extraction).
- No supplementary material was missing. No one was asked questions (automated run); no human checked the review.
