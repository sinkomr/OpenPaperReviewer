# Review of "Atomic layer etching of niobium via alternating O2 and H2/SF6 plasma exposures"

| | |
|---|---|
| Paper | arXiv:2611.26735v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a cyclic O2 plasma / H2-SF6 plasma etch of niobium, with an etch per cycle of 5–7 Å, smoother surfaces and superconducting properties largely kept. The half-step controls show that both steps are needed (synergy about 90%), fluorine is clearly present on the etched surface, and the film still superconducts at 9.01 K after about 4 nm is removed. The weakest part is the electrical comparison: the reported resistivities and thicknesses imply that the thinned film has a lower sheet resistance at 300 K than the thicker one, and no method is given for the 18.5 nm thickness. The smoothing result rests on one AFM image per state, and the fluorination step is not shown to self-limit.

**In plain language.** The authors have a recipe that shaves very thin layers off niobium, and it does remove material in small controlled steps. The film stays superconducting. Some of the numbers on how the electrical behaviour changed do not fit together, so "no harm to electrical properties" is not yet shown. How much the surface gets smoother also needs more measurements.

## 2. What the paper establishes

- An etch per cycle of about 5–7 Å on sputtered Nb, with chamber-dependent variation the paper states (A-02).
- Neither half-step alone removes much material, while the full cycle does; synergy about 90% (A-03, A-04).
- A useful window of gas ratio near 0.35 where oxide etches and metal barely does (A-06).
- Fluorine at about 18 at.% on the treated surface, and a larger Nb2O5-type signal than on the as-sputtered film (B-02, B-03).
- Midpoint Tc of 9.24 K and 9.01 K for the as-grown and ALE chips, with sharp transitions (D-02).
- Background and cited statements checked: E-01 to E-07.
- Methods done well: the native oxide is removed before etch-rate runs; half-step controls are shown; chamber conditioning and chamber-history variation are disclosed; XPS line shapes and constraints are stated; full R(T) curves are plotted.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The resistivity and thickness numbers do not fit together (D-01, D-04, D-09, D-10)

Table II gives ρ300 = 21.6 µΩ·cm at 22.5 nm and 16.6 µΩ·cm at 18.5 nm. Sheet resistance is ρ/t:

- before: 21.6e-6 Ω·cm / 22.5e-7 cm = 9.60 Ω/sq; after: 16.6e-6 / 18.5e-7 = 8.97 Ω/sq at 300 K;
- at 20 K: 1.73 → 1.84 Ω/sq.

Removing metal should not lower the 300 K sheet resistance. The temperature-dependent part, ρ300 − ρ20, falls from 17.7 to 13.2 µΩ·cm, below the 15.2 µΩ·cm total resistivity of bulk Nb at 273 K quoted in the film-growth paper [C-002]. RRR, which does not depend on geometry, falls from 5.71 to 5.02; if the phonon term stayed at 17.7 µΩ·cm, ρ20 would be about 4.4 and ρ300 about 22 µΩ·cm (Matthiessen's rule, an approximation here). The film-growth paper scales its R(T) curve to the van der Pauw sheet resistance times thickness [C-002]; this paper suggests but does not state the same. If so, the measured 300 K sheet resistance fell after etching, whatever the true thickness, and four-point geometry is not the cause. Possible explanations are a different thickness in the conversion than the one quoted, a van der Pauw error, or a real difference between the two pieces (the film was grown without substrate rotation [C-002]). The paper does not allow the cause to be identified.

The thickness is itself unsupported: the only method described uses a SiO2/Si model, but these films are on sapphire. In [C-002], 22.47 nm is a total that includes 2.70 nm of Nb2O5. The paper calls the lower resistivity surprising, yet the discussion and conclusion still state that resistivity is not disrupted and electrical properties are not degraded, while its own table shows RRR down 12% and transition width up 33%.

What survives: Tc above 9 K and modest changes in RRR and width. **To resolve:** van der Pauw on one chip with the same bonds before and after ALE, with XRR thicknesses.

#### I-2: Tc "as expected from thinning" rests on a borrowed trend and one chip pair (D-06)

The drop of 0.23 K is within the 0.2–0.4 K taken from ref. 8, and that range is a fair reading of those sputtered films [C-001]. Those films have Tc near 8 K at 22.5 nm, unlike the 9.24 K here. The as-grown values match those of one film in ref. 17, where a second nominally identical run gave 9.05 K and fell to 8.78 K on storage [C-002]. Thinning, aging, chip variation and process damage are not separated. What survives: a 0.23 K drop in one pair, no larger than published thinning trends. **To resolve:** several chips and cycle numbers against unetched TLE films of matched metal thickness.

#### I-3: Smoothing is shown by one image per state (C-01, C-02)

Sq falls from 370 to 190 pm between two 2 × 2 µm2 images. The as-grown image is dominated by pixel-scale speckle that the other lacks, and tip, mode, processing and noise floor are not given [C-012]. The film-growth paper reports 0.23 nm (500 nm scan) for an as-grown film with the same thickness and transport values [C-002]; the scan sizes differ, so this is not a direct contradiction. The ALE image is smoother; the size of the improvement is not established. **To resolve:** same-region imaging before and after, one tip, several scan sizes and locations.

#### I-4: The fluorination step is not shown to self-limit (A-01, A-08)

In Fig. 2d the etch per cycle goes 5.1, 5.5, 6.2, 7.0 Å at 40, 50, 60, 70 s. One interval is flatter; there is no plateau. The paper says the saturation is soft, but Sec. IV still attributes smoothing to self-limiting chemistry and Sec. V drops the qualification. What survives: a cyclic, synergistic etch with a time-controlled second step. **To resolve:** longer doses and replicated runs.

## 4. Minor and cosmetic points

- A-02: 5–7 Å/cycle fits the cumulative averages on sputtered Nb within the stated chamber variation; the 10–20 cycle interval gives 9.5 and the TLE chip about 8 Å/cycle, so a replicated value with spread is wanted.
- D-03: RRR is defined as ρ300/ρ20, but 21.6/3.89 = 5.55 and 16.6/3.40 = 4.88. The tabulated 5.71 and 5.02 are ρ300 over the 10 K value.
- D-05: 4 nm of 22.5 nm is 17.8%, not 15%; the Tc change is 2.5%.
- B-01: the Nb 3d model has no Nb–F component although F/Nb is about 1.1; "Nb2O5" likely includes oxyfluoride.
- B-04: the lower suboxide-to-pentoxide ratio can come from a thicker overlayer.
- A-05: the gas-ratio thresholds are sharper in the text than in Fig. 2b, and F radicals were not measured.
- A-07: the O2 plateau holds only to about ±0.7 Å/cycle.
- A-09, C-04: proposed mechanisms without a direct test.
- A-10: the 4–6 nm overlayer comes from a fit that is not shown.
- C-03: the PSDs overlap at the lowest frequencies, although the Fig. 4 caption says all frequencies.
- D-07: the expected Tc drop is for films grown differently.
- D-08: the width change is no larger than the run-to-run difference in ref. 17; the RRR change is larger than it, but thinning alone can lower RRR.
- The as-grown row of Table II appears to be the measurement already reported in ref. 17; saying so would help.
- XPS was measured on sputtered films, transport and AFM on TLE films.

## 6. References

Refs. 8, 16, 18, 35, 36 and 14 support their use. Ref. 30 gives a Tc scaling law, not a resistivity prediction. Ref. 17 supports the growth details but adds little independent evidence for the expected size of the Tc decrease. Ref. 27 was read only as a report abstract, which states the thickening tentatively. Refs. 16 and 14 were read as abstracts only.

## 7. Methods

Etch characterization has good controls but no run-to-run uncertainty. The TLE thickness method is missing. Transport lacks the conversion procedure and replication. XPS is well described but the Nb 3d model omits fluorine bonding. AFM acquisition and processing are not described. Data are available on request only.

## 8. What would settle the open questions

1. Same-chip van der Pauw and R(T) before and after ALE, with XRR thickness of metal and overlayer. This addresses I-1 and most of I-2.
2. Explanation of how 18.5 nm was obtained and how resistance was converted to resistivity.
3. Matched-region AFM with stated parameters and noise floor (I-3).
4. H2/SF6 doses to 120 s or more, with replicates (I-4).
5. An Nb 3d fit with an Nb–O–F component, or angle-resolved XPS.

There are no Critical findings; items 1–4 are the smallest set for the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: plasma ALE process for Nb | established in part |
| A-02: 5–7 Å/cycle | established |
| C-01: surface smoothing | established in part |
| D-06: Tc maintained up to expected decrease | established in part |
| D-09: no degradation of DC properties | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Plasma ALE process for Nb | 2 | Partially Supported | Major | Medium |
| A-02 | EPC 5–7 Å/cycle | 2 | Supported | none | Medium |
| A-03 | Half-steps etch negligibly | 1 | Supported | none | High |
| A-04 | Synergy about 90% | 1 | Supported | none | High |
| A-05 | Etch regimes vs gas ratio | 2 | Partially Supported | Minor | Medium |
| A-06 | 0.35 ratio most selective | 1 | Supported | none | Medium |
| A-07 | O2 step self-limiting | 2 | Partially Supported | Minor | High |
| A-08 | Soft saturation at 50 s | 2 | Partially Supported | Major | Medium |
| A-09 | First regime is oxide removal | 2 | Unsupported | Minor | Medium |
| A-10 | Extended modified region | 2 | Partially Supported | Minor | Medium |
| B-01 | Nb2O5 69%, suboxides 8% | 1 | Partially Supported | Minor | Medium |
| B-02 | Sputtered Nb2O5 31% | 1 | Supported | none | Medium |
| B-03 | 18 at.% fluorine | 1 | Supported | none | High |
| B-04 | Reduced suboxide fraction | 2 | Partially Supported | Minor | Medium |
| C-01 | Process smooths the surface | 2 | Partially Supported | Major | Medium |
| C-02 | Sq 370 → 190 pm | 2 | Partially Supported | Major | Medium |
| C-03 | PSD lower after ALE | 2 | Partially Supported | Minor | High |
| C-04 | Smoothing from self-limiting chemistry | 2 | Unsupported | Minor | High |
| D-01 | Thinned 22.5 → 18.5 nm | 1 | Unsupported | Major | High |
| D-02 | Tc 9.24 → 9.01 K | 1 | Supported | none | High |
| D-03 | RRR = ρ300/ρ20 | 1 | Contradicted | Minor | High |
| D-04 | Room-temperature resistivity lower | 2 | Unsupported | Major | High |
| D-05 | Thickness down 15% | 1 | Contradicted | Minor | High |
| D-06 | Tc drop as expected from thinning | 2 | Partially Supported | Major | Medium |
| D-07 | 0.2–0.4 K expected (ref. 8) | 2 | Partially Supported | Minor | Medium |
| D-08 | Some disorder introduced | 1 | Partially Supported | Minor | High |
| D-09 | No degradation of DC properties | 2 | Partially Supported | Major | High |
| D-10 | Overlayer does not disrupt Tc or ρ | 2 | Partially Supported | Major | High |
| E-01 | Prior Nb ALE used CF4/H2 and Ar+ | 1 | Supported | none | Medium |
| E-02 | Properties little investigated | 1 | Supported | none | Medium |
| E-03 | Possible applications | 1 | Supported | none | Medium |
| E-04 | Suboxides correlate with shorter T1 | 1 | Supported | none | High |
| E-05 | Nitridation reduces loss | 1 | Supported | none | High |
| E-06 | Nb films matter for devices | 1 | Supported | none | Medium |
| E-07 | ALE precision and smoothing | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. Pinto et al., Dimensional crossover and incipient quantum size effects in superconducting niobium nanofilms, Scientific Reports 8, 4710 (2018), doi:10.1038/s41598-018-22983-6 | full_text | confirmed |
| C-002 | Y. Yan, D. S. Catherall, F. B. Donachie, D. Najafipanah, A. J. Minnich, Thermal laser evaporation of superconducting Nb films, arXiv (2026), arXiv:2610.38070 | full_text | confirmed |
| C-003 | R. F. Walsh, M. B. Macera, J. R. Renzas, Atomic layer etch process for Nb and Ta using CF4/H2 plasma, J. Vac. Sci. Technol. A 44, 020403 (2026), doi:10.1116/6.0005119 | abstract | confirmed |
| C-004 | A. A. Hossain et al., Atomic layer etching of niobium nitride using sequential exposures of O2 and H2/SF6 plasmas, J. Vac. Sci. Technol. A 43, 042605 (2025), doi:10.1116/6.0004548 | full_text | confirmed |
| C-005 | Y. Ivry et al., Universal scaling of the critical temperature for thin films near the superconducting-to-insulating transition, Phys. Rev. B 90, 214515 (2014), doi:10.1103/PhysRevB.90.214515 | full_text | confirmed |
| C-006 | A. Premkumar et al., Microscopic relaxation channels in materials for superconducting qubits, Communications Materials 2, 72 (2021), doi:10.1038/s43246-021-00174-7 | full_text | confirmed |
| C-007 | K. Zheng et al., Nitrogen plasma passivated niobium resonators for superconducting quantum circuits, Appl. Phys. Lett. 120, 102601 (2022), doi:10.1063/5.0082755 | full_text | confirmed |
| C-008 | B. Giaccone, M. Martinello, J. Zasadzinski, Study of the niobium oxide structure and microscopic effect of plasma processing on the Nb surface (2021), doi:10.2172/1827124 | abstract | confirmed |
| C-009 | K. J. Kanarik, S. Tan, R. A. Gottscho, Atomic Layer Etching: Rethinking the Art of Etch, J. Phys. Chem. Lett. 9, 4814 (2018), doi:10.1021/acs.jpclett.8b00997 | abstract | confirmed |
| C-010 | K. J. Kanarik et al., Overview of atomic layer etching in the semiconductor industry, J. Vac. Sci. Technol. A 33, 020802 (2015), doi:10.1116/1.4913379 | abstract | confirmed |
| C-011 | G. H. Major et al., Practical guide for curve fitting in x-ray photoelectron spectroscopy, J. Vac. Sci. Technol. A 38, 061203 (2020), doi:10.1116/6.0000377 | abstract | corrected |
| C-012 | T. D. B. Jacobs, T. Junge, L. Pastewka, Quantitative characterization of surface topography using spectral analysis, Surf. Topogr.: Metrol. Prop. 5, 013001 (2017), doi:10.1088/2051-672X/aa51f8 | abstract | confirmed |
| C-013 | I. Miccoli et al., The 100th anniversary of the four-point probe technique: the role of probe geometries in isotropic and anisotropic systems, J. Phys.: Condens. Matter 27, 223201 (2015), doi:10.1088/0953-8984/27/22/223201 | abstract | confirmed |
| C-014 | G. Krieger et al., Atomic layer etching of TiN by oxidation and SF6-H2 plasma exposure: ALE window defined by HF, H, and F, Appl. Phys. Lett. 127, 191606 (2025), doi:10.1063/5.0285942 | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists; no raw data were available.
- Plot values were read from rendered panels, with the reading uncertainties given in the extraction.
- Refs. 14, 16 and 27 and several methods benchmarks were read as abstracts only. Refs. 1–7, 9–13, 15, 19–26, 28, 29 and 31–34 were checked at most for their record, not their content.
- Phase 7 (verification) was done in a separate context; its log is 07_verification.md.
- Preprint versions were read for refs. 8, 18, 30, 35 and 36.
- No literature search for other Nb ALE work was made.
