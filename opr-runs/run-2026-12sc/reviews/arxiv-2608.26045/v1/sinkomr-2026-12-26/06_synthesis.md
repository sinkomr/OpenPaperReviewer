# Review of "Electrical manipulation of oxygen stoichiometry in multiterminal YBa2Cu3O7−δ junctions"

| | |
|---|---|
| Paper | arXiv:2608.26045, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper drives current pulses through one arm of a micrometre-scale YBCO Y-junction and images the resulting oxygen redistribution. The central observation holds: a front appears in the chosen arm, its direction follows the current sign, and arms not yet modified change little. The broader statements need narrowing. In the paper's own resistance data, arms modified earlier lose 52–62 % of their change while other arms are driven, and much of a freshly written change relaxes within hours at room temperature. The activation energy of 0.52 eV is compared with two studies that report about 0.97 eV. The oxygen-content numbers from laser microscopy rest on a linear conversion that only approximates the cited work. The simulation has no thermomigration term, so it cannot show that heating is not the main directional force.

**In plain language.** Electric current can push oxygen around inside one chosen branch of a small superconducting circuit, and the paper shows this convincingly in images. The change does not all stay: much of it creeps back over time. Some of the numbers attached to the effect, such as exactly how much oxygen moved, are less secure than the pictures.

## 2. What the paper establishes

- Fronts of changed reflectivity appear in the driven arm and advance run by run (D-01).
- Reversing the current sign changes where the depletion goes, outward or toward the node (D-03, D-06).
- Unmodified arms change by about a tenth of the driven arm's change in the first series of runs (part of B-01).
- A lower-Tc part appears after stress, seen in transport and located by laser microscopy (F-01).
- Resistance relaxes on a scale of minutes, faster when warmer, and hardly at all at 225 K (C-02 to C-04 in their narrowed form).
- XRD shows a c-axis modulation of the expected form, and the model reproduces the pattern qualitatively (G-03, G-06).
- Well done: a low-power probe between pulses (A-02), a per-arm resistance decomposition, a simulation on the measured geometry with the experimental pulse train, and a history check of the relaxation time (A-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Modified arms do not keep their state, so selectivity and tuning are narrower than stated (B-01, B-02, H-02)

In Fig. 2a, R1 rises from 500.1 to 517.1 Ω and then falls to 506.6 Ω while R2 and R3 are driven. R2 loses about half of its step in the same way (Fig. 2b). Single-run losses of 4.5 Ω exceed most later target steps. Fig. 2e shows that after a 5 % run at 300 K the resistance falls 4.5 % in 2 h from its value just after the run, and Fig. S1d shows most of each peak gone within an hour, with a smaller part that stays. The loss may be ordinary relaxation and not cross-talk, as the paper says in part (Sec. 3.1); no run separates the two. Either way, "confined to a single terminal without significantly affecting other regions" holds for the first write into an untouched device, not for a sequence, and the tuning route needs retention data or a low-temperature protocol.

#### I-2: The activation energy does not match the cited diffusion studies (C-05)

Ref. [43] reports 0.97 ± 0.03 eV for ab-plane oxygen diffusion and Ref. [44] about 0.96 eV for ordering, against 0.52 eV here. Other work does report about 0.5 eV for in-diffusion in underdoped ceramic (Tu et al., Phys. Rev. B 39, 304), so the value is not impossible, but the paper does not show agreement with what it cites.

#### I-3: The driver of relaxation is not isolated (C-06)

Relaxation is measured. That the concentration gradient drives it follows from a model that contains only gradient diffusion, and from the comparison in I-2. Local chain-oxygen ordering also proceeds at room temperature at constant composition, over days in the cited study [C-007]. Imaging or XRD of the profile during relaxation would decide.

#### I-4: The model cannot test the role of heating as a directional force (G-02)

Eq. (1) has no thermal-gradient flux, although the simulated temperatures differ by hundreds of kelvin over micrometres. The statement that heating is not the main directional force is an input of the model, not a result. The experimental polarity reversal is what supports field-driven motion.

#### I-5: The oxygen content from laser microscopy is not established (F-03, F-04)

Ref. [47] fits doping against the c-axis length and says doping is not a unique function of oxygen content; the colour bar is a linear scale that differs from its chain-ordered values by up to about 0.02 in p (close at 6.75). The Tc criterion for pixels differs from that for Tc,max, pristine areas far from the damage read p ≈ 0.14–0.15 instead of 0.16, and XRD on another device after three runs implies a content change near 0.08 (not a refutation). The map locates the suppressed region; the numbers 6.50 and 6.85 should be read as indicative.

## 4. Minor and cosmetic points

- The model pairs D0 = 1.4·10⁻⁸ m²/s, quoted in the literature with 0.97 eV, with 0.5 eV, which makes the diffusivity at 300 K about 8·10⁷ times larger (7·10⁻²⁵ against 5.6·10⁻¹⁷ m²/s); Z* is not stated. The paper claims only qualitative agreement (A-05).
- Number of devices behind "similar EM behavior" not given (A-01).
- Neighbour-arm replenishment is not isolated (B-03).
- Fig. 2 values cannot be those at the stop: steps are far below 5 % (B-04).
- Shrinking steps have other possible causes (C-01); fits not shown (C-02); amplitude falls with temperature (C-03); uncertainty on Ea is statistical only (C-04).
- Directionality needs both polarities (D-02); lobe spacing against resistance step is not plotted (D-04); edge loss not separated from artefacts (D-05).
- KPFM spread, polarity proof and dose explanation are not isolated (E-02, E-03, E-04).
- Enlargement in the laser map is plausible but unquantified (F-05).
- Only the third simulated configuration shows an initial resistance drop (G-04).
- Cosmetic: the Fig. 5 caption gives circles for "before" and squares for "after", the legend the reverse. The S1 caption says "exponential" fits where the text says stretched exponential.
- Checked and standing: probe heating, optical contrast, history independence, threshold shape, simulated relaxation in kind, XRD agreement, novelty claims within a limited search (A-02, A-03, A-04, E-01, F-02, G-01, G-05, H-01, H-03).

## 6. References

Refs. [43] and [44] report energies about twice the paper's value. Ref. [47] gives doping for a few chain-ordered compositions, not the linear doping–content scale of Fig. 5b. Ref. [17]'s abstract states no prefactor. Ref. [18] supports the work-function comparison. Ref. [46] was confirmed as a record only.

## 7. Methods

Transport readout and optical imaging are sound in design. The gaps are the unstated read delay, unshown relaxation fits, the laser-microscopy conversion chain, the model parameters and missing thermomigration term, comparisons across different devices, and device counts and data identifier.

## 8. What would settle the open questions

1. Time-stamped Ri(t) through a three-arm sequence, with an equal wait without current (I-1).
2. Retention over days at room temperature and after cooling (I-1).
3. XRD and laser microscopy on one device in one state, one Tc criterion, stated uncertainties (I-5).
4. A model with a Soret term, stated Z*, and (D0, Ea) fitted as a pair, with a sensitivity scan (I-4, A-05).
5. Imaging of the front during relaxation, and fits with residuals on a second device (I-2, I-3).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: control on a chosen arm, largely preserving the others | established in part |
| B-02: modifications confined to one terminal | established in part |
| C-06: minute-scale relaxation driven by the gradient | established in part |
| D-01: fronts imaged and linked to the electrical response | established |
| D-03: polarity gives converging or diverging fronts | established |
| F-04: quantitative oxygen mapping 6.50–6.85 | established in part |
| G-06: model and XRD qualitatively reproduce the redistribution | established |
| H-02: route to tune multiterminal superconducting devices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | All devices behave alike | 1 | Partially Supported | Minor | Medium |
| A-02 | Probe causes negligible heating | 1 | Supported |  | High |
| A-03 | Deoxygenated regions reflect more | 1 | Supported |  | Medium |
| A-04 | Relaxation is history-independent | 2 | Supported |  | Medium |
| A-05 | Model D0 and Ea | 2 | Unsupported | Minor | High |
| B-01 | Chosen arm, others largely preserved | 2 | Partially Supported | Major | Medium |
| B-02 | Confined to one terminal | 2 | Partially Supported | Major | Medium |
| B-03 | Neighbour drop is replenishment | 2 | Unsupported | Minor | Medium |
| B-04 | Fig. 2 shows values at the stop | 1 | Contradicted | Minor | Medium |
| C-01 | Steps shrink from relaxation | 2 | Unsupported | Minor | Medium |
| C-02 | Stretched-exponential decay | 1 | Partially Supported | Minor | Medium |
| C-03 | τ and β values | 2 | Partially Supported | Minor | Medium |
| C-04 | Ea = 0.52 ± 0.01 eV | 2 | Partially Supported | Minor | High |
| C-05 | Ea matches reported diffusion | 2 | Partially Supported | Major | Medium |
| C-06 | Gradient drives relaxation | 2 | Partially Supported | Major | Medium |
| D-01 | Fronts imaged | 1 | Supported |  | High |
| D-02 | Directional, little thermomigration | 2 | Partially Supported | Minor | Medium |
| D-03 | Polarity sets front direction | 2 | Supported |  | Medium |
| D-04 | Lobe spacing tracks ΔR | 2 | Unsupported | Minor | Medium |
| D-05 | Edges lose more oxygen | 1 | Unsupported | Minor | Low |
| D-06 | Z* < 0 | 1 | Supported |  | High |
| E-01 | 0.30 eV contrast fits prior work | 2 | Supported |  | Medium |
| E-02 | Broad KPFM signal from relaxation | 2 | Unsupported | Minor | Medium |
| E-03 | KPFM shows reversal | 2 | Partially Supported | Minor | Medium |
| E-04 | Smaller contrast from dose | 1 | Unsupported | Minor | Medium |
| F-01 | Lower-Tc region in driven arm | 1 | Supported |  | High |
| F-02 | First SLM use on such samples | 2 | Supported |  | Low |
| F-03 | Content from Liang relation | 2 | Partially Supported | Major | Medium |
| F-04 | Quantitative oxygen map | 2 | Partially Supported | Major | Medium |
| F-05 | Enlargement from heat spreading | 1 | Partially Supported | Minor | Medium |
| G-01 | Simulated threshold | 1 | Supported |  | High |
| G-02 | Model supports EM over heating | 2 | Unsupported | Major | High |
| G-03 | Consistent with XRD | 2 | Supported |  | Medium |
| G-04 | Initial drop from reoxygenation | 2 | Partially Supported | Minor | High |
| G-05 | Simulated relaxation agrees in kind | 2 | Supported |  | Medium |
| G-06 | Model and XRD reproduce pattern | 2 | Supported |  | Medium |
| H-01 | Unexplored in HTS junctions | 2 | Supported |  | Low |
| H-02 | Route to device tuning | 2 | Partially Supported | Major | Medium |
| H-03 | No major structural change | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. J. Rothman, J. L. Routbort, J. E. Baker, Tracer diffusion of oxygen in YBa2Cu3O7−δ, Phys. Rev. B 40, 8852 (1989) | abstract | confirmed |
| C-002 | S. J. Rothman, J. L. Routbort, U. Welp, J. E. Baker, Anisotropy of oxygen tracer diffusion in single-crystal YBa2Cu3O7−δ, Phys. Rev. B 44, 2326 (1991) | abstract | confirmed |
| C-003 | K. N. Tu, N. C. Yeh, S. I. Park, C. C. Tsuei, Diffusion of oxygen in superconducting YBa2Cu3O7−δ ceramic oxides, Phys. Rev. B 39, 304 (1989) | abstract | confirmed |
| C-004 | E. Trabaldo et al., Mapping the phase diagram of a YBa2Cu3O7−δ nanowire through electromigration, Phys. Rev. Applied 17, 024021 (2022) | full_text | confirmed |
| C-005 | S. Marinković et al., Direct Visualization of Current-Stimulated Oxygen Migration in YBa2Cu3O7−δ Thin Films, ACS Nano 14, 11765 (2020) | full_text | confirmed |
| C-006 | C. C. Quaglio-Gomes et al., Probing Electromigration of Oxygen Vacancies in YBa2Cu3O7−δ Devices by Multimodal X-ray Techniques (2026) | full_text | confirmed |
| C-007 | B. W. Veal et al., Observation of temperature-dependent site disorder in YBa2Cu3O7−δ below 150 °C, Phys. Rev. B 42, 6305 (1990) | abstract | corrected |
| C-008 | F. Egyenes et al., Effect of pulse duration on current-induced selective oxygen migration in high-Tc superconductors (2026) | full_text | confirmed |
| C-009 | R. Liang, D. A. Bonn, W. N. Hardy, Evaluation of CuO2 plane hole doping in YBa2Cu3O6+x single crystals, Phys. Rev. B 73, 180505 (2006) | full_text | corrected |
| C-010 | M. Presland et al., General trends in oxygen stoichiometry effects on Tc in Bi and Tl superconductors, Physica C 176, 95 (1991) | metadata | unverified |
| C-011 | S. Marinković et al., Oxygen ordering in untwinned YBa2Cu3O7−δ films driven by electrothermal stress, Phys. Rev. B 107, 014208 (2023) | abstract | confirmed |
| C-012 | S. Collienne et al., Targeted modifications of monolithic multiterminal superconducting weak-links, Nanoscale 14, 5425 (2022) | abstract | corrected |
| C-014 | J. Kircher et al., Anisotropy and oxygen-stoichiometry dependence of the dielectric tensor of YBa2Cu3O7−δ, Phys. Rev. B 44, 217 (1991) | abstract | confirmed |
| C-015 | J. R. Lloyd, R. H. Koch, Study of electromigration-induced resistance and resistance decay in Al thin-film conductors, Appl. Phys. Lett. 52, 194 (1988) | abstract | confirmed |
| C-018 | N. Lejeune, S. Van der Heyde, A. V. Silhanek, Time-resolved thermal susceptibility mapping via low-temperature scanning laser microscopy (2026) | full_text | confirmed |
| C-020 | N. Lejeune et al., Spatially resolved photodoping of oxygen-deficient YBa2Cu3O7−δ resonators, Adv. Mater. Technol. (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Videos 1–3 were not available.
- Publisher full texts were not opened. Refs. [17], [43], [44] and Tu et al. were read as abstracts; Refs. [18], [47], [48], [50], [52] as arXiv versions; Ref. [32] as an accepted manuscript. Refs. [21], [29], [30], [45] and [51] were read as abstracts. Ref. [46] was not read.
- Institutional repositories holding copies of Refs. [20], [21], [29] and [40] were blocked by the network policy; those were read as abstracts or not used.
- Plot values were read by eye from 300 dpi renderings; raw data were not available.
- The novelty searches were limited.
