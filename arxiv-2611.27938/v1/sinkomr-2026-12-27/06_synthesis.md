# Review of "Group-III doping of the p-type oxide SnO"

| | |
|---|---|
| Paper | arXiv:2611.27938v1; Appl. Phys. Lett. 129, 202110 (2026), doi:10.1063/5.0350201 |
| Notices on the paper | none found on the arXiv page; publisher page not reachable (HTTP 403) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows Al-, Ga- and In-doped SnO films by suboxide molecular beam epitaxy and reports Hall data. Its central observation holds: each of the three dopant fluxes raises the net hole density several-fold above the undoped level, including Al, for which theory predicts substitutional donor behaviour, and Al-doped films stay p-type when grown in oxygen. The quoted maxima do not fully match the paper's own table: an Al-doped film grown in oxygen has (4.6±1.0)×10^19 cm−3, above the stated Al maximum of 2×10^19, above Ga's 3×10^19 and above the "never exceeded 3×10^19" statement. The deep-acceptor energies of about 100 meV come from one temperature per dopant with untested assumptions and are not established. A ceiling intrinsic to SnO and independent of dopant is suggested but not shown.

**In plain language.** The study shows that adding aluminium, gallium or indium to thin films of tin monoxide gives more positive charge carriers. One film in the paper's own table performs better than the summary numbers say. The explanation of why the carriers are limited, and why aluminium behaves this way, is still open.

## 2. What the paper establishes

- Net acceptor action of Al, Ga and In flux in epitaxial SnO(001) (B-02, B-03), and net acceptor action of Al where a simple substitutional donor was predicted (D-01).
- Al-doped films remain p-type when grown with 2×10^−5 mbar O2, with an oxygen-grown undoped control (D-03, D-04).
- Maxima of about 3×10^19 (Ga) and 1×10^19 cm−3 (In) for these films, at about 9 % and 0.5 % of nominal flux (B-05).
- Narrow rocking curves and epitaxial orientation (A-08, A-09), a weak Sn reflection at the highest doping (A-06), and a detailed per-sample table with uncertainties.
- The mid-10^19 range matches the best values reported for other acceptors (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The oxygen-grown Al film is left out of the maxima and rankings (B-04, B-06, B-07)

Table II lists Al in O2 at nominal 2.2×10^20 cm−3 with (4.6±1.0)×10^19 cm−3 holes, plotted in Fig. 2a, and 1/(e·3.7 Ω/T·37 nm) reproduces it. The abstract and Table III give 2×10^19 for Al, the summary says Ga is highest in density and efficiency and that no film exceeded 3×10^19. That film is at 21 % of nominal flux against 8.5 % for Ga. For vacuum-grown films the statements hold. It is a single film with a 27 % Hall-slope error, so it may be an outlier; the paper should then say so. The authors could reply that Table III and Fig. 1 compare the vacuum series; neither the abstract nor the summary says so. Resolution: state which series Table III covers, or include the film, and repeat it.

## 4. Minor and cosmetic points

- Deep-acceptor energies are not established (C-01). Eq. (1) is inverted at one temperature assuming every nominal dopant atom is an uncompensated acceptor. At the same nominal 2.2×10^20 it gives 27 meV for the oxygen-grown Al film and 71 meV for the vacuum one (Table III's 100 meV is at 8.8×10^20). Earlier temperature-dependent data give 43–14 meV [C-001] and 52±3 meV [C-002] for Ga. Minor because p. 5 states the activation assumption and neither abstract nor summary repeats the claim.
- An intrinsic, dopant-independent ceiling is not shown (E-02). K reaches 1.5×10^19 [C-003], below the quoted range; Y and Sb stayed near 10^18 (Table I; [C-001]); growth method or environment moves the maximum for one dopant [C-001; Table II]. Minor because the abstract says only "hinting" and the summary speaks of an observed limit.
- Table II (A-02): nominal ND for Ga 530 °C (3.3e18) and In 475 °C (8.6e18) is ten times below Figs. 1 and 3; ρHall 34.6 Ω/T (O2, 900 °C) does not give Nh = 1.6e19; Nh for Al 925 °C recomputes to 1.4e19, not 1.3e19; μ for Al 750 °C to 3.6, not 4.8, and for Ga 620 °C to 4.7, not 4.2 cm2/Vs.
- Table III: 3.3 % for Al should be about 2.6–2.7 % (under B-04). The abstract's 1 % for In is 0.5 % in Table III.
- "Differences ... within the error bars" (D-05) is contradicted for resistivity at 2.2×10^20 (0.04±0.01 against 0.08±0.01 Ω cm).
- "All investigated samples" have positive Hall resistance (B-01): the 10^22 Al film has no Hall value.
- In shows no drop in hole density (B-12).
- Ga comparison (C-04): the matching suboxide value is 3.0×10^19 [C-001]; ref. 24's 4–5×10^19 is for Na [C-002].
- Perfect stoichiometry (A-03), 400 °C standing for 375 °C (A-04), single-phase wording (A-05) and the Al–Sn–O assignment (A-07) go further than the evidence.
- In efficiency per nominal flux does not by itself test the theory (B-08). UID contamination is asserted from unshown data (B-09).
- The origin of the Al effect is offered as an assumption; Al valence was not measured (D-06).
- Table I: Liang's undoped value looks ten times high (E-06).
- Ref. 36 prints 2026 for the 97th edition of the CRC Handbook; the record gives 2016 [C-014, unverified].

## 6. References

[23] supports the Ga and theory statements, with the Ga comparison value and measured activation energies differing from the paper's use. [24] gives Na, not Ga, at 4–5×10^19. [25] supports K doping up to 1.5×10^19, below the range it is grouped into. [20] supports the effective mass. [28] supports its uses. [31] supports compensating behaviour in polycrystalline ALD films. [19] and [11] could not be read beyond the abstract; [29] and [30] could not be read.

## 7. Methods

Growth with several flux levels per dopant, UID controls and an oxygen series are sound. Dopant content is mostly nominal (Topic 1). Hall data are tabulated with errors, with a few rows that do not recompute (Topic 2). The ionization analysis is the weakest step (Topic 3). XRD supports orientation and quality, not phase purity (Topic 4). Al valence and site are untested (Topic 5). No NOMAD identifier is given (Topic 6).

## 8. What would settle the open questions

1. Repeat the Al films at nominal 2.2×10^20 with and without O2, and correct Table II (settles I-1).
2. Temperature-dependent Hall with compensation fits for each dopant (C-01).
3. SIMS dopant content for all films (C-01, E-02).
4. XPS or XANES of Al, and formation energies of the proposed Al–vacancy complex.
5. Raman or TEM for secondary phases.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: all three dopants act as acceptors | established |
| D-01: Al result contradicts predicted donor character | established |
| B-04: Al maximum 2×10^19, 3 % | established in part |
| B-05: Ga and In maxima and efficiencies | established |
| E-01: limit aligns with other dopants | established |
| D-03: O2-grown Al films p-type | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Range of nominal doping | 1 | Supported | none | High |
| A-02 | Table II as the record of samples and results | 1 | Partially Supported | Minor | High |
| A-03 | Perfect stoichiometry from the suboxide source | 1 | Partially Supported | Minor | Medium |
| A-04 | Ga at 400 °C stands for 375 °C | 2 | Partially Supported | Minor | Medium |
| A-05 | Single-phase SnO (001) | 2 | Partially Supported | Minor | High |
| A-06 | Sn 200 at the highest doping | 2 | Supported | none | Medium |
| A-07 | Al–Sn–O secondary phases | 2 | Partially Supported | Minor | Medium |
| A-08 | Rocking-curve widths | 1 | Supported | none | High |
| A-09 | Crystalline quality against literature | 1 | Supported | none | Medium |
| B-01 | Positive Hall resistance in all samples | 1 | Partially Supported | Minor | High |
| B-02 | Al, Ga and In act as acceptors | 2 | Supported | none | High |
| B-03 | Hole density rises to a maximum | 2 | Supported | none | High |
| B-04 | Al maximum hole density and efficiency | 2 | Partially Supported | Major | Medium |
| B-05 | Ga and In maxima and efficiencies | 2 | Supported | none | High |
| B-06 | Ga has the highest density and efficiency | 2 | Contradicted | Major | Medium |
| B-07 | Hole density never above 3e19 | 2 | Contradicted | Major | High |
| B-08 | In efficiency against theory | 2 | Partially Supported | Minor | Medium |
| B-09 | UID holes from source contamination | 2 | Unsupported | Minor | Medium |
| B-10 | Lower UID values elsewhere | 1 | Supported | none | Medium |
| B-11 | Constant Al mobility | 1 | Supported | none | Medium |
| B-12 | Density drop, mobility drop, resistivity rise | 1 | Partially Supported | Minor | High |
| C-01 | Deep acceptors with EA near 100 meV | 2 | Unsupported | Minor | High |
| C-02 | Density falls at high doping | 1 | Supported | none | Medium |
| C-03 | What Egbo et al. attribute saturation to | 1 | Supported | none | Medium |
| C-04 | Agreement with 5e19 for Ga | 2 | Partially Supported | Minor | High |
| D-01 | Al result contradicts predicted donor behaviour | 2 | Supported | none | Medium |
| D-02 | O2 pressure oxidizes all Al | 2 | Cannot Evaluate | Minor | High |
| D-03 | O2-grown Al films remain p-type | 2 | Supported | none | High |
| D-04 | Same trend as vacuum | 1 | Supported | none | Medium |
| D-05 | Mobility and resistivity agree within errors | 1 | Contradicted | Minor | High |
| D-06 | Incomplete oxidation unlikely; complex defect assumed | 2 | Partially Supported | Minor | Medium |
| D-07 | Charge of the proposed complex | 1 | Supported | none | High |
| D-08 | Lee et al. on O2 background | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Limit aligns with other dopants (abstract) | 2 | Supported | none | Medium |
| E-02 | Intrinsic, dopant-independent limit | 3 | Partially Supported | Minor | Medium |
| E-03 | No earlier phase-pure Al study | 1 | Supported | none | Medium |
| E-04 | No earlier In data | 1 | Supported | none | Medium |
| E-05 | Conflicting Al reports | 1 | Cannot Evaluate | Minor | Medium |
| E-06 | Table I summary | 1 | Partially Supported | Minor | Medium |
| E-07 | Incorporation up to at least 1e21 | 2 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Egbo, J. Lähnemann, A. Falkenstein, J. Varley, O. Bierwagen, Acceptor and compensating donor doping of single crystalline SnO (001) films grown by molecular beam epitaxy and its perspectives for optoelectronics and gas-sensing, Appl. Phys. Lett. 122, 122101 (2023) | full_text | confirmed |
| C-002 | C. K. G. Kwok, Y. Wang, K. Egbo, K. M. Yu, Improving the p-Type Conductivity and Transparency of Pure Phase SnO by Ga and Na Doping, J. Phys. Chem. C 126, 18963 (2022) | abstract | confirmed |
| C-003 | S. Chae et al., Controlling the p-type conductivity of α-SnO thin films by potassium doping, APL Mater. 13, 101114 (2025) | abstract | confirmed |
| C-004 | M. Budde et al., Plasma-assisted molecular beam epitaxy of SnO(001) films: Metastability, hole transport properties, Seebeck coefficient, and effective hole mass, Phys. Rev. Mater. 4, 124602 (2020) | full_text | confirmed |
| C-005 | M. Graužinytė, S. Goedecker, J. A. Flores-Livas, Towards bipolar tin monoxide: Revealing unexplored dopants, Phys. Rev. Mater. 2, 104604 (2018) | abstract | confirmed |
| C-006 | B. J. Peek et al., Influence of aluminium incorporation on the semiconducting properties of p-type tin monoxide, Semicond. Sci. Technol. 41, 055016 (2026) | abstract | confirmed |
| C-007 | W. Guo et al., Microstructure, optical, and electrical properties of p-type SnO thin films, Appl. Phys. Lett. 96, 042113 (2010) | abstract | corrected |
| C-008 | L. Y. Liang et al., The structural, optical and electrical properties of Y-doped SnO thin films and their p-type TFT application, J. Phys. D 45, 085101 (2012) | abstract | confirmed |
| C-009 | S. Lee et al., Tuning the electrical properties of unintentionally doped epitaxial p-type α-SnO thin films while maintaining a shallow hole ionization energy, APL Mater. 14, 071103 (2026) | abstract | confirmed |
| C-010 | A. B. Mei et al., Adsorption-controlled growth and properties of epitaxial SnO films, Phys. Rev. Mater. 3, 105202 (2019) | abstract | confirmed |
| C-011 | A. H.-T. Nguyen et al., Electrical performance enhancement of p-type tin oxide channel thin film transistor using aluminum doping, Thin Solid Films 641, 24 (2017) | metadata | unverified |
| C-012 | Z. Pan et al., Enhancing the mobility of p-type SnOx thin-film transistors through doping and plasma treatment, Solid-State Electron. 229, 109181 (2025) | metadata | unverified |
| C-013 | K. Egbo et al., Epitaxial synthesis of unintentionally doped p-type SnO (001) via suboxide molecular beam epitaxy, J. Appl. Phys. 133, 045701 (2023) | full_text | confirmed |
| C-014 | CRC Handbook of Chemistry and Physics, 97th ed. (CRC Press, 2016) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material was not available (not on arXiv; publisher page HTTP 403). EDX concentrations, growth-calibration details, the Al1+ reasoning, XRR fits and AFM were not seen.
- Refs. 19, 24, 25, 27, 28, 11, 14 and 31 were read as abstracts only; 29, 30 and the CRC record as metadata only.
- Refs. 23, 20 and 9 were read as arXiv preprints; published versions were not opened.
- Raw data were not examined. Values from figures carry reading uncertainty of about 10–15 % on the log density axis.
- The novelty searches were short index searches and are not exhaustive.
