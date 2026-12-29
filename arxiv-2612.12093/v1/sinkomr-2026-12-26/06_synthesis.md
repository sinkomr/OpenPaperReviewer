# Review of "Microwave-Induced Formation of Gold Nanoparticles on CVD-Grown Graphene for Flexible Transparent Electrodes"

| | |
|---|---|
| Paper | arXiv:2612.12093v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a few tens of seconds of microwave irradiation produces gold particles on AuCl3-treated CVD graphene and lowers the sheet resistance of monolayer films on PET from about 280 to about 170 ohm/sq at 30 s, while 60 and 90 s undo the gain. The measured values largely stand as reported, and the paper states several of its limits. The main weakness is the explanation of the rise at long times: the Raman spectra that show defects were taken on films on SiO2/Si, while the resistances were measured on films on PET, irradiated separately.

**In plain language.** Graphene is a one-atom-thick conductor that could replace brittle transparent electrodes. The authors briefly microwaved gold-salt-coated graphene and found it conducts better after 30 seconds and worse after 90. The measurements of this are reasonably clear. Why longer microwaving hurts is less certain, because the test for damage was done on different samples.

## 2. What the paper establishes

- Particles appear on AuCl3-treated graphene after microwave irradiation (A-01, A-02).
- AuCl3 treatment lowers monolayer sheet resistance, and the 30 s films have the lowest mean of the series at about 95.5 % transmittance (B-01, B-02, B-03, B-05).
- The Raman D band grows at 60 and 90 s on SiO2/Si, and the G band moves back toward its pristine position (C-01, C-02, C-04).
- A top-treated trilayer measures about 85 ohm/sq at 90 %, and one such film gains about 12 % bent and 6 % flat over 200 cycles (D-01, D-02, D-07).
- The figures of merit recompute, and the paper states correctly that they are below its electron-beam, roll-to-roll and nanowire comparisons (D-08, D-10, D-11, D-12).

## 3. Main problems

### 3.1 Critical

None found.

### 3.2 Major

#### I-1: Defect evidence and resistance data come from different specimens (C-05)

Raman was measured on films on SiO2(300 nm)/Si and sheet resistance on films on PET, each AuCl3-treated and irradiated after transfer (Experimental, p. 4). The two substrates need not reach the same temperature under 1000 W at 2.45 GHz, and the temperature was not measured. The D-band growth therefore shows damage on SiO2/Si, not on the films whose resistance rose. On PET, cracking or deformation, loss of dopant and particle coarsening are other routes to higher resistance; none is excluded. The 90 s mean (468 ± 37 ohm/sq) is within combined scatter of pristine (430 ± 35), so loss of the doping benefit alone would explain much of it.

Defects remain a reasonable contributor. An estimate from the 90 s D/G ratio (about 2e11 point defects per cm^2, using Cancado et al. 2011) could plausibly matter for transport (a judgement; no resistance was calculated from it), and it applies to the SiO2/Si film. The paper says the defect contribution could not be quantified and the temperature was not measured (p. 12), but does not raise the substrate difference. Raman on the PET films, or four-probe and Raman on one series of SiO2/Si films, would settle it.

## 4. Minor and cosmetic points

- **Transmittance (B-04).** The inset of Fig. 3(b) reads about 96.3 % (0 s) and 95.3 % (90 s) at 550 nm; the main panel plots 95.3 % and 96.2 %. The stated 1.7-point drop on doping is about 1.1 points in the inset. The 30 s value agrees, and the 30 s film still has the highest figure of merit.

![Fig. 3(b) with inset spectra](figures/fig3b_transmittance.png)

*Compare the 0 s and 90 s points of the main panel with the spectra where they cross the dashed 550 nm line. From Fig. 3(b) of J. Kim et al., arXiv:2612.12093v1; cropped.*

- **Eq. (1) (D-03)** lacks ln T. It should read Rs = -4 pi k / (G lambda ln T). The plotted curve is consistent with the correct form.
- **Graphite source (D-04).** Ref. [33] measured natural graphite crystals, not highly oriented pyrolytic graphite (abstract read).
- **Trilayer versus 35 (D-09).** 41 has an uncertainty of about ±12 from the plotted scatter.
- **Bridging (C-06).** The suggestion that particles bridge weak regions has no measurement; the paper says so.
- **Not checkable (A-05, E-02, E-03).** Details attributed to [13] and [16] are not in their abstracts, and the full texts were not reached.
- **Trilayer context (not a verdict).** One 170 ohm/sq sheet in parallel with two pristine 430 ohm/sq sheets gives 95 ohm/sq, so much of the 85 ohm/sq can follow from stacking. An undoped trilayer would show what the particles add.
- **Mechanism at 30 s (not a verdict).** The G band at 30 s gives no sign of stronger doping than at 0 s, and there is no microwave-only control, so why resistance falls from 280 to 170 ohm/sq is open. Removal of residue or adsorbates is one possibility.
- **Reporting.** No specimen counts; error bars for the same points differ between Figs. 3(a), 5(a) and 5(b); no data statement. The arXiv abstract and the PDF abstract differ in wording only.

## 6. References

The literature values in Table 1 match their sources as far as read ([7] in preprint; [13], [14], [16], [34] in abstracts). [20], [27] and [35] support their use. [33] supports in part. [32] could not be judged. Parameters and wrinkle or aging statements from [16] and [13] could not be checked. Two points from the sources bear on the paper: [14] reports that topmost-layer doping, the scheme used here for stacks, is less stable than layer-by-layer doping, and Shi et al. (ACS Nano 4, 2689, 2010), not cited, report Au particles forming on graphene from AuCl3 solution without irradiation.

## 7. Methods

Sound: a 0 s control and pristine reference, a time series, error bars on transport data, consistent arithmetic, and stated limits on Hall, XPS, temperature and stability. Gaps: different substrates for structure and transport; no microwave-only or undoped-stack control; no specimen counts or probe geometry; no composition analysis or particle statistics; no uncertainty on derived figures of merit.

## 8. What would settle the open questions

1. Raman and SEM on the PET films used for transport, across the irradiation times. This resolves I-1.
2. Microwave-only pristine films, and undoped bi- and trilayers.
3. Per-specimen table of Rs and T with counts, and spectra matching the plotted means.
4. EDS or XPS and particle size distributions.
5. Aging in air.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: particles formed by brief microwaving | established |
| B-01: AuCl3 lowers 430 to 280 ohm/sq | established |
| B-02: 30 s gives about 170 ohm/sq, lowest tested | established |
| B-03: about 95.5 % at 550 nm | established |
| B-05: Rs returns at 60 s, exceeds pristine at 90 s (means) | established |
| C-04: D band grows at 60 and 90 s | established |
| C-05: rise consistent with defect scattering | established in part |
| D-01: trilayer 85 ohm/sq at 90 % | established |
| D-07: bending 12 % and 6 % | established |
| D-12: best films below electron-beam result | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Au particles form on brief microwave irradiation | 2 | Supported |  | Medium |
| A-02 | No particles visible before irradiation | 1 | Supported |  | Medium |
| A-03 | Size uniformity at 90 s | 1 | Supported |  | Low |
| A-04 | Low D-band intensity in maps | 1 | Supported |  | High |
| A-05 | Lattice parameter from earlier work | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | AuCl3 alone lowers monolayer Rs | 1 | Supported |  | High |
| B-02 | 30 s gives the lowest Rs | 2 | Supported |  | Medium |
| B-03 | Transmittance at 30 s | 1 | Supported |  | High |
| B-04 | Transmittance drop on AuCl3 treatment | 1 | Partially Supported | Minor | High |
| B-05 | Rs at 60 and 90 s | 1 | Supported |  | High |
| C-01 | G-band trend | 1 | Supported |  | High |
| C-02 | Downshift and doping | 1 | Supported |  | Medium |
| C-03 | Direction of electron transfer | 1 | Supported |  | Medium |
| C-04 | D band grows at 60 and 90 s | 1 | Supported |  | High |
| C-05 | Rs rise read as defect scattering | 2 | Partially Supported | Major | Medium |
| C-06 | Particles bridging weak regions | 2 | Unsupported | Minor | Medium |
| C-07 | Consistency with p-type doping | 1 | Supported |  | High |
| D-01 | Trilayer performance | 2 | Supported |  | Medium |
| D-02 | Trend with layer number | 1 | Supported |  | High |
| D-03 | Equation (1) as printed | 1 | Contradicted | Minor | High |
| D-04 | Graphite conductivity and its source | 1 | Partially Supported | Minor | Medium |
| D-05 | Position relative to the model curve | 1 | Supported |  | High |
| D-06 | Uniformity within regions | 1 | Supported |  | Low |
| D-07 | Bending | 1 | Supported |  | Medium |
| D-08 | Highest figure of merit at 30 s | 1 | Supported |  | High |
| D-09 | Trilayer against the 35 benchmark | 1 | Partially Supported | Minor | High |
| D-10 | Lower than earlier electron-beam, roll-to-roll and nanowire results | 1 | Supported |  | High |
| D-11 | Comparison with AuCl3-doped graphene | 1 | Supported |  | High |
| D-12 | Best films below electron-beam result | 1 | Supported |  | High |
| E-01 | Earlier trilayer result | 1 | Supported |  | Medium |
| E-02 | Earlier beam parameters | 1 | Cannot Evaluate | Minor | Medium |
| E-03 | Wrinkle nucleation and aging in [13] | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | Prior microwave mechanism | 1 | Supported |  | Medium |
| E-05 | Possible applications | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kim et al., APL 102, 223116 (2013) | abstract | confirmed |
| C-002 | Kim et al., Nanotechnology 21, 285205 (2010) | abstract | confirmed |
| C-003 | Güneş et al., ACS Nano 4, 4595 (2010) | abstract | confirmed |
| C-004 | Bae et al., arXiv:0912.5485 | full_text | confirmed |
| C-005 | De et al., ACS Nano 3, 1767 (2009) | abstract | confirmed |
| C-006 | De et al., ACS Nano 4, 7064 (2010) | abstract | confirmed |
| C-007 | Lin et al., ACS AMI 3, 1652 (2011) | abstract | confirmed |
| C-008 | Soule, Phys. Rev. 112, 698 (1958) | abstract | confirmed |
| C-009 | Chen et al., Nano Lett. 11, 3519 (2011) | abstract | unverified |
| C-010 | Yu et al., arXiv:0909.0020 | full_text | confirmed |
| C-012 | Shi et al., ACS Nano 4, 2689 (2010) | abstract | confirmed |
| C-013 | Eastman, Phys. Rev. B 2, 1 (1970) | abstract | unverified |
| C-014 | Cançado et al., arXiv:1105.0175 | full_text | confirmed |
| C-015 | Das et al., arXiv:0709.1174 | full_text | confirmed |
| C-016 | Miccoli et al., J. Phys.: Condens. Matter 27, 223201 (2015) | full_text | confirmed |

## Appendix C: Limits of this review

- Full texts of [13], [14], [16], [20], [32], [33], [34], [35] were not opened (publisher not accessible; OpenAlex and arXiv gave no readable copy, or the host was not reachable). Findings rest on abstracts where so marked.
- [7] and [27] were read as arXiv versions.
- [28] gave no value in its abstract and no open copy was found; the gold work function (about 5.1 eV) is taken from general knowledge.
- Unverified: [28] (C-013, behind C-03) and [32] (C-009, the k and G values behind D-04). No Critical or Major finding rests on either.
- [1], [8], [23] and [31] were not record-checked (rate limit). Background references were not read.
- No raw data are available. Plot readings carry the reading uncertainty of the rendered figures.
