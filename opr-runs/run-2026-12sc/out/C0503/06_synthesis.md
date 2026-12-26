# Review of "Facet-selective ballistic supercurrent in a weak topological insulator"

| | |
|---|---|
| Paper | arXiv:2607.00683v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Josephson junctions on ZrTe5 flakes (two with Al, one with NbN) and claims a ballistic supercurrent confined to the side facets that carry topological surface states. The junctions work, their critical current oscillates periodically with out-of-plane field, and in Dev 1 the reconstructed current peaks near the flake edges. Ballistic transport is not shown: the exponential-looking temperature dependence is also what diffusive long junctions give, and thermal phase fluctuations act in the fitted range. Attribution to topological facets is not shown either, because nothing measured separates them from ordinary edge conduction. The plotted Dev 2 peaks sit well inside the flake in its image, on a length scale the main text does not give.

**In plain language.** The authors made tiny superconducting junctions on a crystal and saw that the supercurrent behaves as if much of it flows along two paths. That part is visible in the data. Whether these paths are special "topological" surfaces, and whether electrons cross them without scattering, has not been demonstrated.

## 2. What the paper establishes

- A supercurrent is induced in all three devices (B-01), and its critical current oscillates periodically in B_z with a slowly decaying envelope, unlike a uniform junction (C-01, C-08).
- Dev 1 has two current maxima near its edges, given the implied effective length (C-03).
- The patterns for B_z and B_y differ strongly (E-03).
- The crystal studied by STM has a gapped a-c surface of about 70 meV with enhanced states at a step (A-04 to A-06), as reported before. A Hall bar device shows a resistivity peak and angle-dependent quantum oscillations of a bulk pocket (A-01 to A-03).
- The paper states that interference cannot separate hinge from surface states and that widths are only bounds.

## 3. Main problems

### 3.1 Critical

#### I-1: Ballistic, high-transmission transport is not established (D-03, D-07, D-04, D-02, D-05)

The temperature evidence is the shape of I_c(T) (Fig. 3d). Diffusive long junctions give a form numerically close to an exponential over a limited interval [C-005], so the data do not choose, and the statement that exponential decay is incompatible with diffusive transport is contradicted. Fitting the diffusive form to the values read from Fig. 3d gives rms residuals in ln I_c of 0.10, 0.14 and 0.038 against 0.13, 0.075 and 0.037 for the exponential (Dev 1, 2, 3; the exponential is clearly better only for Dev 2); the diffusive high-temperature form is only valid for the upper points. In the fitted range E_J/k_B T falls to about 0.3 (Dev 1) and 0.1 (Dev 2), where thermal phase fluctuations can pull the measured switching current below the true critical current (phase diffusion has been observed in graphene junctions [C-010]). I_c R_N is about 1.3 to 1.6 µV, under 1% of the Al gap voltage; parallel normal conduction could cause this, but then no transparency has been measured. The long-junction fit implies v_F of about 2 to 4e4 m/s, using lengths read from the SEM images, 10 to 30 times below the bulk values along a and c [C-004]. The bulk mean-free-path estimate is in an unsupplied note.

Lobe shape does not fill the gap. Pointed lobes are seen only for the NbN device in B_z; the Al maps (Fig. 4a,b) and the side lobes of Fig. 5c are rounded, and no I_c(B) is extracted or fitted.

Would resolve it: a length series, excess current or a direct current-phase measurement, and switching statistics.

#### I-2: The link to bulk topology is not established (E-04, E-02, E-01, E-09)

The orientation contrast follows from geometry: B_z and B_y thread different cross-sections, and a trivial junction with conducting side surfaces would show paths in one view and a broad side face in the other. Trivial edge states in a non-topological InAs junction also give SQUID patterns [C-006], and edges made by the same processing reproduce across devices. No measurement changes the topology.

Would resolve it: follow the interference pattern while tuning strain, temperature or gate across the reported phase transition, with an edge-preparation control.

### 3.2 Major

#### I-3: Facet selectivity and the title claim are shown only in part (C-07, E-07)

Edge-enhanced current in projection is visible for Dev 1 and plausibly Dev 3. That the carriers are topological surface states of particular facets is an inference. "First demonstration of facet-selective ballistic supercurrent" combines this with I-1.

#### I-4: The device geometry and the field periods do not yet fit together (C-04, C-02)

Fig. 4e puts the Dev 2 maxima 0.97 µm apart, with 9.5 nA/µm between them, while the flake in Fig. 3b is about 1.8 µm wide. The plotted scale corresponds to an effective junction length of 2.2 µm for Dev 2 and about 0.5 µm for Dev 1. The authors could reply that the usual flux-focusing estimate, gap plus electrode width, is about 1.4 µm for Dev 2, which puts paths about 1.6 µm apart, near the edges; the Dev 2 data may therefore be sound and the plotted x scale wrong. The same rule (about 1.5 µm) would put the Dev 1 paths only 1.9 µm apart on a 6.3 µm flake, so no single simple rule fits all the devices. "Flux-quantum periodicity" and the peak positions cannot be checked without the stated lengths (Table S1, Notes 5 and 6).

![Dev 2 SEM image beside its reconstructed current profile](figures/dev2_width_vs_profile.png)

*What to look at. The flake (horizontal strip) against its 2 µm scale bar is about 1.8 µm tall, edges at about ±0.9 µm; the profile peaks near ±0.5 µm. The profile's x direction is vertical in the image, the two panels are not to a common scale, and voltage is measured across the two leftmost electrodes. From Figs. 3b and 4e of Rout et al., arXiv:2607.00683v1; cropped, rescaled and placed side by side.*

#### I-5: The weak-TI premise for the devices (A-07)

The STM signature fits a weak TI [C-001, C-002]. Other experiments conclude ZrTe5 is a strong TI [C-003, C-004], and the STM crystal is not a device flake, and a Hall bar of this material shows a bulk Fermi pocket.

#### I-6: Merged edge channels in B_y (D-09)

No fit is made, the flake thickness is not given, and field alignment is not described. A tilt of 0.04 degrees adds one B_z period (0.72 mT) over 1 T.

#### I-7: Platform statement (E-08)

Nothing probes topological or higher-order superconductivity.

## 4. Minor and cosmetic points

- D-01: the exponential holds over part of the range (Dev 1 at 15 mK, Dev 3 below 220 mK).
- C-05: the quoted 0.7-1.5 µm "half-widths" match the full widths of the plotted peaks (about 1.3 and 0.7 µm).
- C-06: the cited work [C-007] supports caution about widths, not a strict upper bound.
- D-10: hinge states are a hypothesis, labelled as such.
- E-05: reproducibility of the pattern does not show intrinsic origin.
- No data or code statement, and no uncertainties on I_c, periods or widths.

## 6. References

[23] supports the weak-TI reading of step-edge states; [22] supports the edge states, in part the phase. [38] supports the long ballistic law where ballisticity is established independently. [43] argues that such inversions are unreliable in detail, which supports part of the use made of it. [36], [37] and [44] could not be read. Relevant uncited work: strong-TI reports [C-003, C-004], trivial-edge SQUID [C-006], earlier spatially separated ballistic paths in bismuth [C-009].

## 7. Methods

Sound: the interference maps are shown directly over many periods; STM shows a clear gap and step-edge signal; angle-resolved quantum oscillations are consistent with an anisotropic pocket. Gaps: dimensions and effective lengths absent; I_c criterion, inversion details and field alignment not given; no discriminating control for trivial edges; no test separating ballistic, diffusive and fluctuation-limited behaviour; no data statement.

## 8. What would settle the open questions

The first three are the smallest set that addresses the Critical findings.

1. Several junction lengths on one flake, with I_c(T), I_c R_N, excess current or a current-phase measurement (I-1).
2. Interference patterns while tuning across the topological transition, with cleaved and milled edge controls (I-2).
3. Extracted I_c(B) with fits of both current-phase forms for all devices (I-1).
4. A table of L, W, t, electrode widths, periods and L_eff, and Js(x) replotted with the flake edges marked (I-4).
5. Tilt-compensated B_y sweeps and a quantitative profile fit (I-6).
6. Spectroscopy or gating on device flakes (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: ZrTe5 is in the weak-TI phase | established in part |
| C-02: SQUID-like oscillations with flux-quantum periodicity | established in part |
| C-07: supercurrent concentrated on topological facets | established in part |
| D-03: exponential I_c(T) shows ballistic high-transmission transport | not established |
| D-07: triangular lobes show ballistic transport | not established |
| E-04: current distribution linked to bulk topology | not established |
| E-07: first facet-selective ballistic supercurrent in a weak TI | established in part |
| E-08: platform for facet-resolved and higher-order topological superconductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The longitudinal resistivity of a ZrTe5 Hall bar device exhibits a pro… | 1 | Supported |  | Medium |
| A-02 | A single SdH frequency BF is observed for both field orientations, ind… | 1 | Supported |  | Medium |
| A-03 | The angular dependence of BF presented in Fig. 2d is well described by… | 1 | Supported |  | Medium |
| A-04 | This observation confirms that the exposed surface is the a–c facet. | 1 | Supported |  | High |
| A-05 | The differential conductance dI/dU, which provides information about t… | 1 | Supported |  | High |
| A-06 | The corresponding dI/dU map reveals a clear enhancement of the LDOS al… | 1 | Supported |  | High |
| A-07 | The coexistence of a bulk gap on the a–c facet and spatially extended … | 2 | Partially Supported | Major | Medium |
| B-01 | The observation of a well-defined critical current Ic demonstrates pro… | 1 | Supported |  | High |
| C-01 | Fig. 4a,b present the interference patterns of two Al/ZrTe5 junctions,… | 2 | Supported |  | High |
| C-02 | Superconducting quantum interferometry reveals SQUID-like critical cur… | 2 | Partially Supported | Major | Medium |
| C-03 | The reconstructed profiles show two pronounced peaks near the junction… | 2 | Supported |  | Medium |
| C-04 | The reconstructed profiles show two pronounced peaks near the junction… | 2 | Partially Supported | Major | Medium |
| C-05 | with Gaussian half-widths of 0.7-1.5 µm (Fig. 4d,e) | 1 | Partially Supported | Minor | Medium |
| C-06 | the extracted widths are upper bounds on the intrinsic width of the lo… | 2 | Partially Supported | Minor | Medium |
| C-07 | establishing that the supercurrent is spatially concentrated on specif… | 3 | Partially Supported | Major | High |
| C-08 | a NbN/ZrTe5 junction oriented along the c-axis produces SQUID-like osc… | 2 | Supported |  | High |
| D-01 | All three junctions exhibit this exponential temperature dependence. | 1 | Partially Supported | Minor | High |
| D-02 | In the long ballistic junction limit, the discrete level spacing δE of… | 2 | Unsupported | Major | Medium |
| D-03 | The exponential temperature dependence of the critical current and tri… | 3 | Unsupported | Critical | High |
| D-04 | the ballistic nature of the supercurrent, as evidenced by the exponent… | 3 | Contradicted | Major | High |
| D-05 | In a purely bulk scenario, the estimated mean free path is too short t… | 2 | Cannot Evaluate | Major | High |
| D-06 | in the long ballistic limit, we expect a sawtooth CPR [44], i.e., I ∼ … | 1 | Supported |  | Medium |
| D-07 | The sharp lobes observed in Fig. 5b,c indicate that the supercurrent i… | 3 | Unsupported | Critical | Medium |
| D-08 | The interference pattern for Bz qualitatively resembles the simulated … | 1 | Supported |  | Medium |
| D-09 | the experimentally observed interference pattern (Fig. 5c) is similar … | 2 | Unsupported | Major | Medium |
| D-10 | A plausible microscopic origin of these conducting edges is the emerge… | 3 | Unsupported | Minor | Medium |
| E-01 | First, SQUID-like patterns appear for two separate Al/ZrTe5 devices. M… | 2 | Unsupported | Major | High |
| E-02 | Such a field-orientation contrast is difficult to reconcile with a tri… | 3 | Unsupported | Major | High |
| E-03 | Rotating the magnetic field yields markedly distinct interference patt… | 1 | Supported |  | High |
| E-04 | linking the supercurrent distribution to the underlying bulk topology | 3 | Unsupported | Critical | High |
| E-05 | The reproducibility across two superconductors (Al and NbN), two junct… | 2 | Partially Supported | Minor | Medium |
| E-06 | Josephson coupling in a WTI has not been realized | 2 | Supported |  | Low |
| E-07 | Here we demonstrate, for the first time, facet-selective ballistic sup… | 3 | Partially Supported | Major | High |
| E-08 | These results establish weak topological insulators as a platform for … | 2 | Partially Supported | Major | High |
| E-09 | bulk topology can be read out directly from the spatial distribution o… | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wu et al., Evidence for Topological Edge States in a Large Energy Gap near the Step Edges on the Surface of ZrTe5, Phys. Rev. X 6, 021017 (2016) | full_text | confirmed |
| C-002 | Li et al., Experimental Observation of Topological Edge States at the Surface Step Edge of the Topological Insulator ZrTe5, Phys. Rev. Lett. 116, 176803 (2016) | full_text | confirmed |
| C-003 | Manzoni et al., Evidence for a Strong Topological Insulator Phase in ZrTe5, arXiv:1608.03433 | full_text | confirmed |
| C-004 | Jiang et al., Unraveling the Topological Phase of ZrTe5 via Magneto-infrared Spectroscopy, arXiv:2003.13500 | full_text | confirmed |
| C-005 | Dubos et al., The Josephson critical current in a long mesoscopic S-N-S junction, arXiv:cond-mat/0008146 | full_text | confirmed |
| C-006 | de Vries et al., h/e superconducting quantum interference through trivial edge states in InAs, arXiv:1709.03727 | full_text | confirmed |
| C-007 | Hui et al., Proximity-induced superconductivity and Josephson critical current in quantum spin Hall systems, Phys. Rev. B 90, 224517 (2014) | full_text | confirmed |
| C-008 | Borzenets et al., Ballistic Graphene Josephson Junctions from the Short to the Long Junction Regimes, Phys. Rev. Lett. 117, 237002 (2016) | full_text | confirmed |
| C-009 | Murani et al., Ballistic edge states in Bismuth nanowires revealed by SQUID interferometry, arXiv:1609.04848 | full_text | confirmed |
| C-010 | Borzenets et al., Phase diffusion in graphene-based Josephson junctions, arXiv:1109.0769 | full_text | corrected |

## Appendix C: Limits of this review

- No supplementary material (Figs. S1, S7, Table S1, Notes 2-7); the arXiv listing has no ancillary files and no published version was found.
- No raw data; all plotted values were read from the figures, and dimensions from SEM images (± 10 % or worse).
- [36], [37], [44] not read. The outside sources were read as arXiv versions, published versions not opened.
- [19], [20], [24]-[26], [34], [35] were record-checked only.
- The novelty search was brief.
