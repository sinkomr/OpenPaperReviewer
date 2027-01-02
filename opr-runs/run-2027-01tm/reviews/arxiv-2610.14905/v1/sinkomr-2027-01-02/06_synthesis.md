# Review of "Spiral Edge States in Topological 2D Sb2Te3 Crystals"

| | |
|---|---|
| Paper | arXiv:2610.14905, v1 |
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

The paper proposes that twinned, spiral Sb2Te3 crystals carry continuous topological edge channels joined through dislocations, and that this geometry produces two isolated in-gap states seen as a 0.155 eV edge-localized excitation. The spiral morphology is shown, and a loss feature near 0.16 eV is seen in some spectra. The topological claims are not established. The main reason is that no measurement isolates an edge channel or a discrete state: the currents are nanoamps at volts, the two dI/dV curves do not reproduce each other and have structure narrower than room-temperature broadening would allow for density-of-states features, the 0.16 eV peak is resolved best just off the crystal, and the one MFM image has no control that would show the contrast is a current.

**In plain language.** The authors grew tiny spiral-shaped crystals and argue that electricity runs along their spiral edges in a special protected way. The pictures show the spirals, but the electrical, magnetic and electron-microscope measurements can each be explained by ordinary effects, and some numbers in the text do not match the plots. The idea may be worth testing, but it has not been shown.

## 2. What the paper establishes

- Solution-grown Sb2Te3 crystals form faceted spiral terraces in two shapes (Fig. 1); mirror twinning with opposite handedness has published support (A-02).
- The transport devices conduct, respond to a back gate as a p-type material (C-06), and the four-probe curve has two slopes (C-09).
- A loss feature near 0.16 eV appears in spectra at and around a crystal edge (part of E-01), and an edge-related shoulder near 1.3 eV is seen (part of E-03).
- One force-microscopy image shows contrast at a crystal's outer edge (part of B-01).
- Sound practice shown: three contact metals compared, raw and processed low-loss spectra shown side by side, and the capacitive and contact-metal caveats stated.

## 3. Main problems

### 3.1 Critical

#### I-1: Transport does not show metallic edge channels (C-02)

The currents in Figs. 6 and 9 correspond to 0.2–5 GΩ. One edge channel, e²/h, is 38.7 µS (26 kΩ), and the paper's own bulk resistivity would give kilo-ohms for a plausible geometry (assumed: L = 2 µm, w = 1 µm, t = 10 nm, giving 4–20 kΩ). Even with an assumed 10 nm inelastic scattering length an edge channel would be megohms. The smooth, roughly symmetric curves within ±0.5 V (C-03) are what barriers or leakage would also give. Contacts or interfaces may well dominate, and nothing locates the current at edges. A length series, non-local measurements and a flat-plate control would resolve it.

#### I-2: The two isolated in-gap states are not established (D-01, D-02, D-03, D-04)

dI/dV of a lateral two-contact path is not a density of states: the bias is not a tunneling energy. At 293 K a spectroscopic feature would be broadened by about 88 meV, while the maxima in Fig. 10a are 10–25 meV wide. The second spiral (Fig. 10b) has a minimum at −0.055 eV and one broad maximum at +0.125 eV where the first has four or five maxima. The paper notes that (b) is less finely sampled, but its spacing would still show the +0.061 eV peak. The ±0.1 eV "band edges" are not seen as edges. Low-temperature tunneling spectroscopy on several spirals and a flat plate would decide it.

![Fig. 10 of the paper](figures/fig10_didv.png)

*Compare the positions of maxima within ±0.13 eV in (a) and (b); note the different axis ranges. From Fig. 10 of T. Carlson et al., arXiv:2610.14905v1; extracted from the PDF and reduced in size.*

#### I-3: The dI/dV states do not match the 0.155 eV energy (D-05)

The text says the higher-energy members of the doublets come close to 0.155 eV. They are at −0.05 and +0.06 eV, 0.11 eV apart. Neither the energies nor their difference is 0.155 eV.

#### I-4: Edge localization of the 0.16 eV excitation is not shown (E-04, E-01, E-06)

The peak is resolved best in the spectrum taken just off the crystal, labelled "TEM Grid" (Fig. 12), and grid traces in Fig. 14d are nearly as high as the brightest ones. The paper reads this as off-edge excitation of an edge state; at this energy that reaches far enough (textbook estimate, about 0.7 µm) that these spectra cannot separate an edge state from residue or support. The maps integrate 0.1–0.5 eV with the zero-loss tail still in, so they follow thickness and scattering. PVP residue from synthesis has a reported band at 0.159–0.161 eV [C-008] and no washing of the EELS specimens is described. A peak shape does not show a transition between discrete states. E-01 survives as "a loss near 0.16 eV at and around the edge". Bare-grid controls, washed specimens and normalised fitted maps would resolve it.

![Fig. 12 of the paper](figures/fig12_eels.png)

*Right panel: the red trace (labelled "TEM Grid", taken just off the edge) has the resolved p1 peak; blue (edge) has a shoulder. From Fig. 12 of T. Carlson et al., arXiv:2610.14905v1; extracted from the PDF and reduced in size.*

#### I-5: The 2D topological premise and the dislocation connection are assumed (A-04, A-05, A-03, A-07, C-05)

No thickness is reported. The paper gives 3–6 layers on the top and on the bottom; read per side the centre is at least 6–12 QL, beyond the 4 QL at which Sb2Te3 films are already 3D topological insulators with surface states [C-001], and read as a total it straddles that limit. The line dislocation is postulated. The cited criterion for protected dislocation modes [C-002] gives none for Sb2Te3's indices (1;000) [C-003]; the same source's picture of modes in a stack of 2D insulators would apply only if the layers were decoupled, which is not shown. The cited textbook for edge states in flat 2D Sb2Te3 reports none [C-004]. The selection-rule argument counts four patterns where charge conservation allows more. Thickness measurements, habit-plane microscopy and spectroscopy on the defects would resolve it.

#### I-6: Magnetic imaging does not show a continuous current (B-02, B-01, B-04, B-06)

Fig. 3 is one image. Contrast follows the outer outline, changes sign between top and bottom edges, and resolves no inner spiral step. No lift-height series, tip reversal or non-magnetic tip is shown, although the cited earlier work examines non-magnetic contributions and estimates that electrostatic phase shifts can be of the observed order [C-005]. The argument that electrostatics cannot produce the lines rests on an expression with wrong units. A dislocation-linked loop is not needed for a local or single-terrace induced response.

#### I-7: Continuous edge channels and modified dispersion are not shown (F-01, F-02)

Both abstract claims rest on I-1, I-2, I-5 and I-6. No state is followed along an edge or across the centre, no dispersion is measured, and no flat plate is compared.

### 3.2 Major

#### I-8: The low-bias IV shape does not indicate edge states (C-03)

Within ±0.5 V the traces of Fig. 6 are smooth, finite and only roughly symmetric, with the slope lowest near zero. Barriers or leakage give the same shape at 293 K. Temperature-dependent linear-response data with a control would separate them.

#### I-9: The external IR correspondence cannot be checked (E-07)

Only the abstract of ref. 14 could be read; it reports free-carrier domains in platelets and no resonance energy [C-006].

#### I-10: Path families and room-temperature stability (C-04, F-04)

T3T2 and T3T4 differ by a factor of 2.7 at +2 V although described as similar. Stability at room temperature cannot be concluded for states not yet shown, from data at one temperature.

## 4. Minor and cosmetic points

- C-01: 100–500 S/cm is 2–10 mΩ·cm, not 0.2–1.0 mΩ·cm.
- B-05: the second term of the magnetic phase expression is dimensionless only if ρ is a sheet resistance, which is not stated.
- C-07: the Fig. 7 caption calls V_sd values gate voltages; I_d/V_sd is not a transconductance.
- A-01, A-06: terrace height and thickness-dependent gap values are not checked.
- B-03: the substrate comparison is not shown.
- C-08, C-10, C-11: contact chemistry, capacitive offset and flux-locking are untested.
- D-06: Umklapp scattering does not bear on van Hove singularities.
- E-02, E-03, E-05: plasmon and exciton assignments need narrower wording.
- F-03, F-05: speculative outlook, labelled as such.
- Ref. 22 is cited for the BHZ model; ref. 59 repeats ref. 4 with a different initial.

## 6. References

Supports: ref. 45 (edge plasmon modes). Supports in part: refs. 3/22, 7, 19, 20, 44. Does not support the use made: ref. 12. Could not access: refs. 14, 27, 33, 34. Jiang et al. [C-001] is not cited and bears on the premise.

## 7. Methods

Sample thickness and defects are not characterized. MFM lacks the controls used in the group of cited studies. Transport lacks length, temperature and replication. dI/dV processing is not described. EELS shows raw and processed spectra, which is sound, but has no grid control or normalisation. Data are available on request only.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. Thickness of each measured crystal and low-temperature STS along a terrace edge, the interior and the centre, with a flat plate of equal thickness.
2. Transport with a length series and non-local contacts on several devices, with temperature dependence.
3. EELS on washed crystals suspended over holes, with bare-support spectra and fitted, thickness-normalised p1 maps.
4. MFM lift-height and amplitude series, tip reversal and non-magnetic tip on one crystal with resolved steps.

Also useful: habit-plane diffraction-contrast TEM; raw I(V) and the differentiation code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: crystals are 2D topological insulators | not established |
| A-05: protected dislocation channels join the spirals | not established |
| B-02: induced current flows continuously along steps | not established |
| C-02: metallic edge-channel conduction | not established |
| D-03: pair of isolated doublet states | not established |
| D-05: doublets match 0.155 eV | contradicted |
| E-01: distinct ~0.155 eV excitation in the spiral | established in part |
| E-04: state localized to crystal edges | not established |
| F-01: continuous edge states in two knotted channels | not established |
| F-02: geometry modifies edge dispersion | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Terraces one quintuple layer high around a screw dislocation | 1 | Partially Supported | Minor | Medium |
| A-02 | Mirror-twinned spirals of opposite handedness | 1 | Supported | none | Medium |
| A-03 | A line dislocation through the basal plane | 2 | Unsupported | Major | Medium |
| A-04 | The crystals are 2D topological insulators | 2 | Unsupported | Critical | Medium |
| A-05 | Dislocations carry protected channels joining the edge spirals | 3 | Unsupported | Critical | Medium |
| A-06 | Gap varies from ~1 eV to 0.21 eV with thickness | 1 | Cannot Evaluate | Minor | Low |
| A-07 | Edge states known in flat 2D Sb2Te3 | 2 | Unsupported | Major | High |
| B-01 | Magnetic contrast along the terrace step edges | 2 | Partially Supported | Major | High |
| B-02 | Induced current flows continuously along each step | 3 | Unsupported | Critical | High |
| B-03 | Substrate makes no difference | 1 | Unsupported | Minor | High |
| B-04 | Electrostatic contrast cannot produce the lines | 2 | Unsupported | Major | High |
| B-05 | Magnetic phase-shift model | 1 | Partially Supported | Minor | Medium |
| B-06 | No closed loop, no magnetic response | 2 | Unsupported | Major | High |
| C-01 | Expected conductivity and resistivity | 1 | Contradicted | Minor | High |
| C-02 | Transport shows metallic edge channels | 3 | Unsupported | Critical | High |
| C-03 | Smooth symmetric IV through the gap | 2 | Unsupported | Major | High |
| C-04 | Two current-path families differ | 1 | Partially Supported | Major | High |
| C-05 | Only four current patterns allowed | 2 | Unsupported | Major | High |
| C-06 | Transconductance shows p-type material | 1 | Supported | none | Medium |
| C-07 | Jump in transconductance at 0.75–1.0 V | 1 | Contradicted | Minor | High |
| C-08 | Barriers set by chemistry, not work function | 2 | Unsupported | Minor | Medium |
| C-09 | Four-probe IV has two slopes | 1 | Supported | none | High |
| C-10 | Intercept offset is capacitive | 1 | Unsupported | Minor | Medium |
| C-11 | Flux locks injection direction into the edge channel | 3 | Unsupported | Minor | High |
| D-01 | dI/dV measures the 1D density of states | 2 | Unsupported | Critical | High |
| D-02 | Both spirals show distinct in-gap states | 2 | Contradicted | Critical | Medium |
| D-03 | A pair of isolated doublet states | 3 | Unsupported | Critical | High |
| D-04 | Upturns at ±0.1 eV are band edges | 2 | Unsupported | Minor | High |
| D-05 | The doublets match the 0.155 eV features | 3 | Contradicted | Critical | High |
| D-06 | States cannot be van Hove singularities | 2 | Unsupported | Minor | High |
| E-01 | A distinct excitation near 0.155 eV in the spiral | 2 | Partially Supported | Major | High |
| E-02 | Bulk plasmons at ~6, 10 and 15 eV | 1 | Partially Supported | Minor | Medium |
| E-03 | f2 is an edge-associated feature | 1 | Partially Supported | Minor | Medium |
| E-04 | The 0.16 eV state is localized to the spiral edge | 3 | Unsupported | Critical | High |
| E-05 | p2 at 0.38 eV is a surface exciton | 2 | Unsupported | Minor | Medium |
| E-06 | p1 is a transition between states within the gap | 3 | Unsupported | Major | High |
| E-07 | p1 matches a known IR resonance of spiral crystals | 2 | Cannot Evaluate | Major | Medium |
| F-01 | Spatially continuous edge states in two knotted channels | 3 | Unsupported | Critical | High |
| F-02 | Geometry modifies the edge-state dispersion | 3 | Unsupported | Critical | High |
| F-03 | Selection rules and a spin-1/2 anomalous Hall object | 3 | Unsupported | Minor | High |
| F-04 | States stable at room temperature | 3 | Unsupported | Major | High |
| F-05 | Route to room-temperature topological circuits | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Jiang, Y. Wang, M. Chen, Z. Li, C. Song, K. He, L. Wang, X. Chen, X. Ma, Q.-K. Xue, Lan | full_text | confirmed |
| C-002 | Y. Ran, Y. Zhang, A. Vishwanath, One-dimensional topologically protected modes in topologi | full_text | confirmed |
| C-003 | C. Pauly et al., Probing two topological surface bands of Sb2Te3 by spin-polarized photoem | full_text | confirmed |
| C-004 | J. K. Asbóth, L. Oroszlány, A. Pályi, A Short Course on Topological Insulators (2015) | full_text | confirmed |
| C-005 | T. W. Carlson et al., Anomalous Edge Contrast in Magnetic Force Imaging of 2D Topological  | full_text | confirmed |
| C-006 | M. Lewin et al., Sb2Te3 growth study reveals that formation of nanoscale charge carrier do | abstract | confirmed |
| C-007 | C. Dun et al., 2D chalcogenide nanoplate assemblies for thermoelectric applications, Advan | abstract | confirmed |
| C-008 | R. U. Ahmad, N. Javed, F. Sher, PEG- and PVP-assisted wet-chemical synthesis of ZnS nanocr | full_text | confirmed |
| C-009 | E. N. Lima, T. M. Schmidt, R. W. Nunes, Topologically protected metallic states induced by | full_text | confirmed |
| C-010 | H. B. Zhang, H. L. Yu, G. W. Yang, Experimental evidence of the nanoscaled topological met | abstract | confirmed |
| C-011 | I. A. Nechaev et al., Quasiparticle spectrum and plasmonic excitations in the topological  | abstract | confirmed |
| C-012 | J. A. Hachtel, A. R. Lupini, J. C. Idrobo, Exploring the capabilities of monochromated ele | abstract | confirmed |
| C-013 | M. Mirhosseini, S. Kadaba, A. Swyt, D. L. Carroll, Geometry-tunable magnetic edge contrast | full_text | confirmed |
| C-014 | P. Moradifar et al., Nanoscale mapping and defect-assisted manipulation of surface plasmon | full_text | confirmed |

## Appendix C: Limits of this review

- Ref. 14 (abstract only) and refs. 27 and 34 (not read); refs. 7, 33 and 44 and the ZLP reference read as abstracts. Open-copy searches are in `04_references/`.
- Several sources were read as preprints or repository manuscripts.
- Thermal broadening, electromagnetic induction, the range of off-edge EELS excitation and van Hove statements are textbook judgements not checked against a source.
- The institutional repository record for ref. 14 could not be reached from this session (host not allowed).
- No raw data or supplementary material exists for this paper; values were read from figures.
- The geometry used for the resistance estimate is assumed.
