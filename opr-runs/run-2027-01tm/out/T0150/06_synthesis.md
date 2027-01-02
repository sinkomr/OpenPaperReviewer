# Review of "Quantized Conductance through Surface States in High Quality Three-Dimensional Dirac Semimetal Cd3As2 Nanowire/Nanoribbon p-n Junctions"

| | |
|---|---|
| Paper | arXiv:2606.02297v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports gate-defined p–n junctions in suspended Cd3As2 nanowires and nanoribbons, plateaus near multiples of 2e2/h (wide ribbon) and e2/h (narrower devices) in a perpendicular field, an effective g ≈ 43 from bias spectroscopy, and a surface-state origin. The gating works and some plateau-like features are visible, the clearest being 0.94 e2/h in the two-terminal ribbon and a flat step at 2e2/h in the nanowire. The g-factor and the 20 meV splitting are not established, because the diamond in Fig. 4(c) is drawn rather than traced by the data. The surface-state origin in the title is not tested, and magnetic (quantum Hall) confinement, the obvious alternative at 8-9 T, is not discussed. The single most important reason: the quantitative and interpretive headline claims go beyond what the figures show.

**In plain language.** The authors made very small wires of a special material and saw electrical conductance level off at some field strengths. Some of these levels are faint. One key number is read from lines drawn on a colour map where the data do not clearly show them. The explanation offered for where the current flows has not been tested.

## 2. What the paper establishes

- Suspended dual-gated Cd3As2 devices with nearly independent local gating in Device A (A-05), with crystalline wires (A-01) and a measured 2-5 kΩ contact resistance for Device A (A-04).
- Plateau-like features develop with field in Device C (C-04); a flat 0.94 e2/h plateau at 8 T and a flat 2e2/h step in Device B at 9 T are visible (C-01, C-02).
- Large positive magnetoresistance in perpendicular field (F-01, in part) and negative magnetoresistance at low-to-intermediate parallel field (F-02, in part).
- Good practice: uncorrected conductance values are plotted, two- and four-terminal maps are shown, and model parameters are listed.

## 3. Main problems

### 3.1 Critical

#### I-1: The 20 meV splitting and g ≈ 43 are not shown by Fig. 4(c) (D-01, D-02, D-03)

The dashed guides meet at the ±20 mV limits of the map. Mapping the panel's colours to conductance (reviewer analysis, about ±0.3 V), the 0.85-1.25 e2/h region is 3.0 V wide at zero bias and still 2.2-2.4 V wide at ±15 mV, where the guides imply about 0.8 V. The lower edge does broaden with bias; the upper edge does not follow the guides and no apex is visible. The zero-bias region also sits about 2 V above the plateau of Fig. 4(a). The arithmetic 20 meV / (μB × 8 T) = 43 is correct; its input is not established. A splitting of 20 meV also exceeds the paper's own 5-8 meV surface subband spacing for this ribbon (a zero-field estimate, so a question rather than a disproof). What would resolve it: a transconductance map over a wider bias range, and ΔE at several fields.

![Fig. 4(c) of the paper](figures/fig4c.png)

*Compare the dashed guides with the colour boundaries, which are close to vertical. From Fig. 4(c) of An et al., arXiv:2606.02297v1; cropped from the page, otherwise unchanged.*

#### I-2: Surface-state origin and confinement subbands are not tested (E-01, B-04)

No measurement is surface-sensitive, and the text says surface and bulk are not separated (p. 4), yet the title asserts the origin. The model is a band structure of a 30 × 30 nm wire with no conductance calculation. At 9 T the magnetic length (about 8.6 nm) is far smaller than the cross-sections, so Landau-level or quantum-Hall edge transport is the natural alternative; ref [38], from an overlapping group, discussed its plateaus that way (C-001). The paper mentions added magnetic confinement (p. 9) but does not test it. It would be resolved by a fan diagram, field-angle dependence and a surface-specific test such as Aharonov-Bohm periodicity.

### 3.2 Major

#### I-3: Fault-tolerant platform (G-01)

No measurement concerns coherence, superconductivity or error protection, and no source is cited for it. A narrower outlook, gate-tunable Cd3As2 junctions of interest for mesoscopic devices, follows from Figs. 2(a), 3 and 4; the fault-tolerance part should be removed or labelled as speculation.

#### I-4: Plateaus and ballisticity are weaker than described (B-02, A-08, C-01, C-05)

Device A at 9 T shows a sloping shoulder at 2.0-2.2 e2/h and a faint inflection near 3.9; nothing at 6 or above (Fig. 2(c)). In Device B the 1e2/h feature is a sloping shoulder near 1.05-1.15 (Fig. 3(d)); the 2e2/h step is flat. The 0.94 plateau in Device C reaches 1 only with about 1.65 kΩ series resistance, which is not measured. Ballistic transport rests on a mobility-based mean free path of order the length (no density given) and on the plateaus. A step near e2/h suggests one non-degenerate channel but does not identify confinement-induced spin splitting. Transconductance maps, repeated sweeps and measured series resistance would settle this.

#### I-5: Earlier results and reused data (B-01, C-03)

Ref [38] already reported conductance plateaus in Cd3As2 nanowire and nanoribbon junctions (C-001), so the statement that quantized conductance had remained elusive does not hold as written; a thin-film quantum point contact with quantum Hall plateaus also exists (C-007). Fig. 4(a,b) show the same traces and SEM image as Fig. 4(a,b) of the ref [38] preprint (overlay correlation 0.99998). There the ribbon is 60 × 300 nm at 3.5 K with contacts etched by Ar plasma; here it is 50 × 200 nm at about 2 K with in-situ milling. The SEM databar supports a width near 200 nm. Resolution: state the reuse and correct whichever values are wrong. The published version of ref [38] was not opened.

#### I-6: Simulation support is limited (E-05)

The simulations shown are a band structure only; no width comparison or conductance is given, and the paper's own scales (10-22 meV Zeeman against about 5 meV spacing) do not favour "unresolved" spin splitting. Simulated G(E) at the device widths and field would test it.

## 4. Minor and cosmetic points

- A-02: fabrication and temperature statements conflict with the earlier account of the Device C data.
- A-03: four-probe values in a ballistic channel depend on probe invasiveness.
- A-06: Device A neutrality point is −3.5 V in Fig. 1(e) and 0 V in Fig. 2.
- A-07: Fig. 1(f) swaps NW/NR labels for B and C; mobility method not given.
- B-03, B-05, B-06: "pronounced" overstates the 9 T curve; the reason for unresolved spin splitting is not established; no g or spacing measured in Device A.
- C-02: correction to e2/h not shown.
- D-04: 43 is near the bulk values 40 (Feng) and 37 ± 2 (Jeon), but "close agreement" cannot be tested without an uncertainty on 43.
- E-02: surface character of the simulated modes is labelled, not shown.
- E-03: Device B has a smaller perimeter than C, so a larger spacing (about 13 against 8 meV).
- E-04: v_F = 1e6 m/s against 4.2e5 m/s in the model.
- F-01: pp magnetoresistance levels off from 7 to 9 T. F-02: all parallel-field curves are positive at 9 T.
- F-03 (cosmetic): heavier holes need a smaller band gradient, not a larger one.
- Ref [26] is printed with article number 23536; the record gives 235436.

## 6. References

Refs [38], [27], [24], [28] and [39] were read as preprints. Each supports its use only in part: [27] gives the model parameters and g* = 37 ± 2; [24] measures g* ≈ 40 in bulk crystals; [28] is a Weyl model with axial flux; [39] concerns III-V quantum dots; [38] conflicts with the priority statement. Records of 19 references matched, with no correction or retraction reported for them. Outside the reference list, the FAIR-principles article (C-011) carries an addendum notice; it does not affect its use here.

## 7. Methods

Fabrication and gating are sound and clearly shown. Gaps: plateau identification relies on colour maps and single cuts; bias spectroscopy has no resolved edges; four-probe configuration is not justified for ballistic channels; no simulated conductance; no uncertainties, device counts per feature or data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) transconductance dG/dV_g against V_SD at several fields for Device C; (2) dG/dV_g against B and field angle for Devices A and B. Then: measured series resistance of C; a surface-sensitive test; simulated conductance; a device table identifying earlier-published data; data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-08: ballistic transport | established in part |
| B-02: plateaus at multiples of 2e2/h | established in part |
| B-04: confinement subbands | not established |
| C-01: 1e2/h plateaus in Device B | established in part |
| C-05: spin-resolved subbands from confinement | established in part |
| D-01: diamond in bias map | not established |
| D-02: 20 meV splitting | not established |
| D-03: g ≈ 43 | not established |
| E-01: conduction through surface states | not established |
| E-05: simulations support the interpretation | established in part |
| G-01: fault-tolerant platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Nanowire crystal quality | 1 | Supported | none | Medium |
| A-02 | Same in-situ milling for all devices | 1 | Contradicted | Minor | Medium |
| A-03 | Four-terminal measurement removes contact effects | 2 | Partially Supported | Minor | Medium |
| A-04 | Contact resistance of Device A | 1 | Supported | none | High |
| A-05 | Independent gate control | 1 | Supported | none | High |
| A-06 | Dirac point of Device A | 1 | Partially Supported | Minor | High |
| A-07 | Electron mobility | 2 | Partially Supported | Minor | Medium |
| A-08 | Ballistic transport | 2 | Partially Supported | Major | Medium |
| B-01 | No earlier demonstration | 2 | Contradicted | Major | Medium |
| B-02 | 2e2/h plateaus in Device A | 2 | Partially Supported | Major | High |
| B-03 | Plateaus absent at zero field | 2 | Partially Supported | Minor | High |
| B-04 | Confinement subbands as cause | 2 | Unsupported | Critical | Medium |
| B-05 | Why spin splitting is unresolved | 2 | Unsupported | Minor | High |
| B-06 | Width renormalizes g and spacing | 2 | Unsupported | Minor | Medium |
| C-01 | 1e2/h plateaus in Device B | 2 | Partially Supported | Major | High |
| C-02 | Device C plateau corrects to 1e2/h | 2 | Partially Supported | Minor | High |
| C-03 | Device C dimensions and role | 2 | Partially Supported | Major | High |
| C-04 | Plateau develops with field in Device C | 1 | Supported | none | High |
| C-05 | Spin-resolved subbands | 2 | Partially Supported | Major | Medium |
| D-01 | Diamond in bias spectroscopy | 2 | Unsupported | Critical | Medium |
| D-02 | Subband splitting of 20 meV | 3 | Unsupported | Critical | Medium |
| D-03 | g-factor of about 43 | 3 | Unsupported | Critical | Medium |
| D-04 | Agreement with earlier g values | 2 | Partially Supported | Minor | Medium |
| E-01 | Conduction through surface states (title) | 3 | Unsupported | Critical | High |
| E-02 | Simulation: only surface subbands in the bulk gap | 2 | Cannot Evaluate | Minor | Medium |
| E-03 | Spacing scaling across devices | 1 | Contradicted | Minor | High |
| E-04 | Energy estimates for 300 x 80 nm | 1 | Partially Supported | Minor | High |
| E-05 | Simulations support unresolved spin splitting and surface origin | 2 | Partially Supported | Major | Medium |
| F-01 | Perpendicular magnetoresistance | 1 | Partially Supported | Minor | High |
| F-02 | Negative parallel magnetoresistance | 2 | Partially Supported | Minor | High |
| F-03 | Hole-side conductance explained by band gradient | 1 | Contradicted | Cosmetic | High |
| G-01 | Platform for fault-tolerant electronics | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bayogan et al. 2020 (preprint) | full text | confirmed |
| C-002 | Aita et al., arXiv:1102.1371 | full text | confirmed |
| C-003 | Jeon et al. 2014 (preprint) | full text | confirmed |
| C-004 | Feng et al. 2015 (preprint) | full text | corrected |
| C-005 | Kaladzhyan and Bardarson 2019 (preprint) | full text | confirmed |
| C-006 | Pryor and Flatté 2006 (preprint) | full text | confirmed |
| C-007 | Munyan et al. 2023 | full text | confirmed |
| C-008 | Li et al. 2016 (preprint) | abstract | confirmed |
| C-009 | Lin et al. 2017 (preprint) | abstract | confirmed |
| C-010 | Li et al. 2015 (preprint) | abstract | confirmed |
| C-011 | Wilkinson et al. 2016 | full text | confirmed |
| C-012 | van Weperen et al. 2013 | metadata | unverified |

## Appendix C: Limits of this review

The published versions of the sources read as preprints were not opened; the findings on reused data (I-5) rest on the ref [38] preprint. Refs [4], [6] and [7] were not read. One checklist benchmark, van Weperen et al. (C-012), was not opened: no arXiv copy was found and the network settings refused an author-page copy. Only checklist item P-7 refers to it, and no verdict rests on it. Plot readings carry about ±0.15 e2/h; the Fig. 4(c) colour mapping about ±0.3 V. No raw data are available. The earlier literature was searched briefly, not systematically.
