# Review of "Experimental realization of loss-induced quadrupole topology from a gapped trivial insulator in RLC circuits"

| | |
|---|---|
| Paper | arXiv:2611.02435 v1 (2 Nov 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-18; no comment, journal reference, correction or retraction) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The Supplemental Material was not available (the PDF and the arXiv source hold the main text only) and the Code Ocean capsule could not be reached from this environment. Claims whose evidence is only in the SM are marked Cannot Evaluate. Two of the eleven outside sources the review cites ([59] and [58], C-006 and C-007) were reached as bibliographic records only and are marked unverified; the others were opened in this run (one at abstract level).

## 1. Summary

The paper reports impedance measurements on two 4×4-cell circuit boards that realize a square-octagon quadrupole model: a λ = 0.1 board that shows corner-dominated node impedances without loss, and a λ = 10 board that shows none without loss and shows a corner-enhanced response after resistors of 6.61 mΩ and 100 mΩ are added to half of the nodes. The model side is sound: I rebuilt the model from Fig. 1 and reproduced the loss threshold γ̄c = 2√(λ²−2) with gap closing and reopening at Γ. The data support a loss-switched corner response: absent at γ̄ = 0, corner-enhanced at γ̄ ≈ 1.5×10² (1.45 times the lossless noncorner mean) and clearer at γ̄ ≈ 2.3×10³ (3.9 times). They do not demonstrate a loss-induced topological transition: no gap, invariant or transition was measured, and the two loaded points lie 7.6 and 118 times above the predicted threshold of 19.8, with nothing in between. The title's "experimental realization of loss-induced quadrupole topology" is therefore established only as consistency between a predicted phase and a corner response.

**In plain language.** The authors built electronic circuits that imitate a type of material in which special states sit at the four corners. Without extra resistance, one circuit has no corner effect. After adding small resistors that leak current to ground at half the nodes, the corners respond more strongly than the rest, as the authors' theory says they should. What the measurements do not show is the switching-on point itself, or the underlying topological property; they show a corner response in the region where the theory says that property exists.

## 2. What the paper establishes

- The circuit design, the loss mapping and the numbers derived from the components are right (A-04 to A-06): I recomputed fc = 1.027 and 0.777 MHz, γ̄ = 2.3×10³ and 1.5×10², and the threshold 19.8.
- The model's bulk gap closes at γ̄c = 2√(λ²−2) and reopens, as stated; for γ̄ ≫ λ the retained sites form decoupled π-flux plaquettes with isolated corner sites (A-01 to A-03; my calculation).
- The unloaded boards behave as the model says either side of λc: a pronounced corner response at λ = 0.1 (corners about 110–140 Ω, everything else near zero, Fig. 4(a); B-03) and none at λ = 10 (all nodes ≤ 1.5 Ω, Fig. 4(b); B-04). The λ = 10 board before adding resistors is the control for the loss-induced result, and the reactive network is the same board before and after (A-05).
- After adding resistors the corner nodes become the largest at the stronger loss (42–58 Ω in Fig. 3(c), about 4 times the lossless noncorner mean) and the contrast is larger than at the weaker loss by a factor of about 2.7 (C-02, C-03, D-01, D-02, F-02). The paper reports this with the lossless-only comparison alongside the inflated one, and states that Fig. 4(c) has limited contrast.
- The strong-loss damping scales as λ²/γ̄, as the paper says (D-03; my numerical check), and the paper's mechanistic remarks are hedged.
- The paper separates response visibility from the bulk invariant in the text (p. 5–6), and the disorder claims are limited to the tested realizations.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The loss-induced topological transition is not observed; the title's claim is established only as consistency (F-01, F-04)

The data are a before/after comparison at two points deep in the predicted quadrupole region: R = 100 mΩ (γ̄ ≈ 1.5×10²) and R = 6.61 mΩ (γ̄ ≈ 2.3×10³), against γ̄ = 0 on the same board (Fig. 1(b), markers B, C, D). The predicted threshold is γ̄c = 19.8 (R_c = 0.78 Ω), so the loaded points are 7.6 and 118 times above it, and no point lies between 0 and 150. The bulk gap, its closing and reopening, and the invariant are computed (SM, not supplied), not measured; the abstract places the Wilson-loop sentence next to the measured results. The authors' best reply is that markers B (γ̄ = 0), C and D straddle the predicted boundary on one lattice and that the paper words its result as "consistent with" the phase; this establishes the loss-switched response below, not the transition. The paper itself says that its corner criterion "characterizes response visibility, not the bulk topological invariant" (p. 5). In the loaded regime (γ̄ ≫ λ) the lossy sites are clamped to ground and each corner site keeps a single bond to a grounded neighbour, so a corner response is expected from the model, but it is also what any lattice would show if the neighbours of a corner node were shorted: no negative-control termination (as in Imhof et al. [C-001], who include a corner without the mode) or perturbation of the corner node was used to tell the two apart. The circuit observable (corner impedance) is the accepted one in topolectrical work [C-001], and the route itself is established in theory [C-002]; what is new here is the gapped-trivial start in an RLC circuit, and for that the experiment supplies the loaded-versus-unloaded contrast and nothing else.

The strongest supported statement is: adding mΩ-scale grounding to four of the eight sublattices of a λ = 10 board that shows no corner response produces a corner-enhanced node impedance near ωc, in the region the authors' model assigns to q_xy = 1. What would resolve it: the same board with resistors swept across R_c ≈ 0.8 Ω (for example 0.1 to 6 Ω in a decade-spaced series), the corner ratio and its onset plotted against γ̄ with uncertainties, and a termination that the model says has no corner mode.

## 4. Minor and cosmetic points

- The grounding resistance is called "measured" (R = 6.61 mΩ) in one place and "component-based estimates" in another; the instrument, spread and uncertainty are not given (C-01). The conclusions are insensitive to it because R_c = 0.78 Ω.
- Measured and modelled spectra agree in envelope only: for the LC board the peak is 8 % high in frequency and about 20 times below the LTspice peak, and the sharp features of theory (Fig. 4(b), 4(d)) are not present in the data (C-05).
- The all-noncorner ratios (2.677, 7.671) are about 1.8–2 times larger than the lossless-only ones because 64 of the 124 noncorner nodes are grounded; the paper gives both, but the threshold of Fig. 1(b) is defined with the first. In my reconstruction the printed definition would be satisfied at any loss, and the diamonds follow the lossless-only version (D-04, Cannot Evaluate).
- No uncertainty, repeat or second board is given for any impedance or ratio; ratios are printed to four significant figures and a disorder ratio to five (12.007) from one realization (D-01, E-02).
- In Fig. 3(e) the normalisation P̃ hides that the measured contrast (peak about 2 times the baseline) is far below that of theory and simulation (about 12 times); the paper notes that normalisation does not imply quantitative agreement (C-04).
- In Fig. 4(c) several interior nodes are as large as the corners, so "corner-localized responses" (abstract) holds clearly for the 6.61 mΩ setting only; the paper's own text and conclusion state the limited contrast at 100 mΩ (F-02).
- The Fig. 3(c) map is at 1.04 MHz while the Fig. 4 maps are at ωc; the choice of 1.04 MHz is not explained (C-02).
- The disorder results are single realizations in the SM and could not be checked (E-01 to E-03).
- The SM reference reads "[URL will be inserted by publisher]" (cosmetic); the y axis of Fig. 1(b) mixes a "0" tick with a log scale (cosmetic).

## 5. Concerns raised at intake

Not applicable: standard review; the intake question could not be asked because the run was not interactive.

## 6. References

- [52] Luo and Zhang, [30] Imhof et al., [57] Gao et al., [16] Benalcazar et al.: opened in full (the last by search); each supports the use made of it. [52] shows that the route is established in theory.
- [61]: opened in full in Phase 7 (first read at abstract level); supports its use.
- [55] (abstract), [66] and [75] (full text) were opened in Phase 7; each supports the use made of it.
- [59] (the sole citation for the "distinct route" sentence) and [58] (the closest prior work on the same platform): reached as bibliographic records only; their use could not be checked. The novelty of the experiment relative to [58] could not be assessed (Appendix C).
- The record check matched all 24 references looked up on first author and year (the paper gives no titles or DOIs; identifiers were supplied by the reviewer).

## 7. Methods

Sound: the circuit design follows an established method [C-001]; the unloaded board is a clean control; both values of loss are far from the threshold, so the phase assignment does not depend on small errors in R; the parasitic loss of the reactive parts is small (γ̄ of order 10⁻³ by my estimate); frequency and design values are consistent throughout. Gaps: no uncertainties or replication; the mΩ-scale resistor and impedance measurement is not described; no point near the transition; the threshold metric and the measured-to-ideal contrast are not reconciled (the measured corner |Z| is about 8 times and the lossless-only ratio about 200 times below the idealised model at γ̄ = 2.3×10³; with a uniform parasitic conductance η ≈ 0.3 the model would give the measured corner height; hypothesis only); the SM and the data capsule were not available. See `05_methods.md`.

## 8. What would settle the open questions

Smallest set that would resolve the Major finding (1 and 2) and the open Minor points:

1. A resistance sweep on the same board across R_c ≈ 0.8 Ω with the corner/lossless-noncorner ratio against γ̄ and its uncertainty (I-1).
2. A negative-control termination predicted to carry no corner mode, or a perturbation of the corner node (I-1).
3. Repeat measurements or a second board, with uncertainties on |Zi| and the ratios (D-01, D-02).
4. A four-terminal measurement of the total resistance to ground at each grounded node (C-01).
5. LTspice with the measured series resistance and tolerance of each part, with peak positions and heights tabulated (C-05).
6. The Supplemental Material and the Code Ocean capsule, including the threshold script and the disorder ensembles (D-04, E-01 to E-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: experimentally realize loss-induced quadrupole topology | established in part |
| A-02: Wilson loops and spectra identify a loss-driven transition with gap closing | established (calculation; the index is in the SM) |
| A-05: patterned grounding adds loss with the couplings fixed | established |
| F-02: corner-localized responses consistent with the predicted phase | established |
| D-02: enhanced corner contrast at stronger loss | established |
| F-04: connects dissipation-driven topology to observable boundary responses | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Hermitian λc = √2 | 1 | Supported | none | Medium |
| A-02 | Spectra and Wilson loops identify a loss-driven transition (headline) | 2 | Supported | none | Medium |
| A-03 | γ̄c = 2√(λ²−2) ≃ 19.8 at λ = 10 | 2 | Supported | none | Medium |
| A-04 | Circuit mapping and γ̄ = 1/(ωcRC1) | 1 | Supported | none | High |
| A-05 | Loss added with couplings fixed (headline) | 1 | Supported | none | High |
| A-06 | fc ≃ 1.027 MHz and γ̄ ≈ 2.3×10³ | 1 | Supported | none | High |
| B-01 | Corner-dominated map, LC board | 1 | Supported | none | Medium |
| B-02 | Edge and bulk maps, LC board | 1 | Supported | none | Medium |
| B-03 | Corner response at λ = 0.1 | 1 | Supported | none | High |
| B-04 | No corner concentration at λ = 10, no loss | 1 | Supported | none | Medium |
| B-05 | Consistent with phases either side of λc | 2 | Supported | none | Medium |
| C-01 | R = 6.61 mΩ | 1 | Partially Supported | Minor | Medium |
| C-02 | Bulk, edge, corner maps (Fig. 3a–c) | 1 | Supported | none | Medium |
| C-03 | Fig. 3(c) consistent with predicted phase | 2 | Supported | none | Medium |
| C-04 | P̃ peak and map identify a corner response | 2 | Supported | none | Medium |
| C-05 | Spectra qualitatively agree | 1 | Partially Supported | Minor | Medium |
| D-01 | Ratios 2.677 and 7.671 | 1 | Supported | none | Medium |
| D-02 | Enhanced contrast at stronger loss (headline) | 2 | Supported | none | Medium |
| D-03 | Damping ∝ λ²/γ̄; consistent with Eq. (3) | 2 | Supported | none | High |
| D-04 | Threshold metric (ratio ≥ 1.1) | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Hermitian disorder, W = 20 % | 2 | Cannot Evaluate | Minor | Low |
| E-02 | Ratio 12.007 at W = 10 % | 2 | Cannot Evaluate | Minor | Low |
| E-03 | Corner enhancement survives disorder | 2 | Cannot Evaluate | Minor | Low |
| F-01 | Experimental realization of loss-induced quadrupole topology (headline) | 2 | Partially Supported | Major | Medium |
| F-02 | Corner-localized responses consistent with phase (headline) | 2 | Supported | none | Medium |
| F-03 | Loss-controlled responses; modal contributions | 2 | Supported | none | Medium |
| F-04 | Connects dissipation-driven topology to boundary responses (headline) | 2 | Partially Supported | Major | Medium |
| G-01 | Route from a gapped trivial insulator [59] | 1 | Supported | none | Medium |
| G-02 | Earlier loss-induced experiments [55–58] | 1 | Supported | none | Medium |
| G-03 | Finite-disorder regime [61] | 1 | Supported | none | Medium |
| G-04 | Dissipation as a topological control | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Imhof et al., Topolectrical-circuit realization of topological corner modes, Nat. Phys. 14, 925 (2018), doi:10.1038/s41567-018-0246-1 (read as arXiv:1708.03647) | full text | confirmed |
| C-002 | X.-W. Luo and C. Zhang, Higher-order topological corner states induced by gain and loss, Phys. Rev. Lett. 123, 073601 (2019), doi:10.1103/PhysRevLett.123.073601 (read as arXiv:1903.02448) | full text | confirmed |
| C-003 | H. Gao et al., Non-Hermitian route to higher-order topology in an acoustic crystal, Nat. Commun. 12, 1888 (2021), doi:10.1038/s41467-021-22223-y (read as arXiv:2007.01041) | full text | confirmed |
| C-004 | C. Wang et al., Berezinskii-Kosterlitz-Thouless-like localization-localization transitions in disordered two-dimensional quantized quadrupole insulators, Phys. Rev. B 109, L020202 (2024), doi:10.1103/PhysRevB.109.L020202 (read as arXiv:2306.08813; the arXiv title has no "-like") | full text | confirmed |
| C-005 | W. A. Benalcazar, B. A. Bernevig, T. L. Hughes, Electric multipole moments, topological multipole moment pumping, and chiral hinge states in crystalline insulators, Phys. Rev. B 96, 245115 (2017), doi:10.1103/PhysRevB.96.245115 (read as arXiv:1708.04230) | full text (searched) | confirmed |
| C-006 | Y. Tian et al., Analogous quadrupole topology induced by non-Hermiticity, Phys. Rev. B 107, 094107 (2023), doi:10.1103/PhysRevB.107.094107 | metadata | unverified |
| C-007 | J. Wu et al., Non-Hermitian second-order topology induced by resistances in electric circuits, Phys. Rev. B 105, 195127 (2022), doi:10.1103/PhysRevB.105.195127 | metadata | unverified |
| C-008 | C. H. Lee et al., Topolectrical circuits, Commun. Phys. 1, 39 (2018), doi:10.1038/s42005-018-0035-2 (read as arXiv:1705.01077) | full text | confirmed |
| C-009 | H. Schomerus, Nonreciprocal response theory of non-Hermitian mechanical metamaterials, Phys. Rev. Research 2, 013058 (2020), doi:10.1103/PhysRevResearch.2.013058 (read as arXiv:1908.06312) | full text | confirmed |
| C-010 | M. Wetter et al., Observation of a topological edge state stabilized by dissipation, Phys. Rev. Lett. 131, 083801 (2023), doi:10.1103/PhysRevLett.131.083801 (read as arXiv:2303.07346) | abstract | confirmed |
| C-011 | W. A. Benalcazar, B. A. Bernevig, T. L. Hughes, Quantized electric multipole insulators, Science 357, 61 (2017), doi:10.1126/science.aah6442 (read as arXiv:1611.07987) | full text | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material (Secs. S1–S7, Figs. S3–S5) was not supplied and could not be found; the arXiv listing has no ancillary files and no published version. Claims that depend only on it (E-01, E-02, E-03, D-04) are Cannot Evaluate; the Wilson-loop index (A-02, A-03) was not computed by me.
- The Code Ocean capsule with the raw data was not reachable from this environment (host blocked), so no measured value was checked against raw data; values read off the plots have the reading uncertainties given in `00_extraction.md`.
- My model of the circuit is my own reconstruction from Fig. 1(a), validated only by reproducing the paper's threshold formula; boundary-node compensation and the parasitic parameters are assumed ideal (η = 10⁻³), so comparisons with measured heights and ratios (C-03, D-02, D-04, Topic 6) are indicative only.
- [59] and [58] could be reached as records only; the novelty relative to [58] (resistance-induced second-order topology in electric circuits) could not be assessed.
- The references of the paper carry no DOIs; record checks used identifiers supplied by the reviewer and compared first author and year only.
- No author information was looked up, in line with the method.
