# Review of "Secondary electron imaging of materials reactions at elevated pressure by transmission electron microscopy using a semi-open gas cell"

| | |
|---|---|
| Paper | arXiv:2612.41179v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code (Claude Agent SDK, cloud session) 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a closed gas cell with a 90 µm opening in the top chip so that secondary electrons can reach the detector of an environmental STEM, and uses it on iron oxide reduction and oxidation. The imaging works, and the simulations give a plausible sample pressure of about 2 kPa per sccm, nearly 1e5 times the column pressure. The experiments offered to validate that pressure do not do so: they compare supply-side pressures, and the reported factor-of-five disagreement (9-11 kPa against 2 kPa) is the paper's own inlet pressure set against its sample pressure. The statements that the observed behaviour does not occur at lower pressure are not established, and for reduction to metallic iron they conflict with low-pressure ETEM work the paper itself cites.

**In plain language.** The authors made a small leaky gas chamber that lets an electron microscope photograph surfaces while gas presses on them harder than usual. The pictures work, and computer modelling says the pressure is much higher than in the standard setup. The pressure measurements do not check the pressure where the sample sits. Some of the reactions described as needing the higher pressure have been seen before at much lower pressure.

## 2. What the paper establishes

- SE and STEM imaging through the orifice with gas flowing, including near the orifice edge (A-01, A-03); the added hardware is a single custom top chip (A-05).
- Column pressure is linear in flow and nearly identical for nozzle and semi-open delivery (C-01). Flow of 1 sccm corresponds to a supply pressure of roughly 10-13 kPa by two methods (C-02); the heater response is pressure-sensitive up to a few kPa and then saturates (C-09).
- A coherent simulation of the pressure field: roughly linear in flow (B-01, B-02, B-03), nearly five orders above column pressure (B-04), with a 50-70% drop under the orifice (B-05) and design guidance on imaging position (B-09). A choked-orifice estimate by the reviewer, a lower bound, gives the same order.
- Terraces on hematite at 550 °C in the semi-open cell, against 900 °C in the open-cell run at equal flow (E-03), with the open cell still smooth at 550 °C in Fig. 1d; growth of small particles on an oxidised plate at 500 °C (E-10); persistent debris in the open-cell oxidation run to about 650 °C (E-08).
- The 400 Pa apertured-lid precedent is correctly reported (A-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The experiments do not measure or validate the sample pressure (C-03, C-04, C-05, C-06, C-08, C-10)

Both experimental routes (chamber pressure, Fig. 3a; heater response, Fig. 3b) find which supply pressure is equivalent to a given flow. The sample pressure is then taken as 10% below supply. In the SI that 10% is the delivery-line loss to the **entrance** of the cell. The paper's simulations show a much larger drop between entrance and sample: at 1 sccm, about 9 kPa at the inlet and 2 kPa under the orifice (Fig. 2b; Fig. S12 gives the same for a 25 µm channel). So the 9-11 kPa given for the sample and "~5 times higher than the values predicated by the simulations" compare different places. At the entrance, experiment and simulation agree. The paper states the factor-of-five mismatch and suggests channel height as a cause; no such cause is needed to explain numbers taken at different places.

Reviewer's calculation: choked flow of 1 sccm N2 through a 90 µm square opening needs about 1.1-1.8 kPa upstream (discharge coefficient 1 to 0.6), the same order as the simulated 2 kPa. It ignores channel resistance, so it is a lower bound and does not by itself exclude a higher sample pressure.

Consequences: the "five orders of magnitude" rests on simulation alone, with an assumed 25 µm channel whose value the paper calls uncertain. Fig. S12 implies roughly a factor of four in sample pressure between 15 and 25 µm near this orifice size. The fix is favourable to the simulation: quote simulated inlet and sample values beside the supply pressure, drop the 9-11 kPa sample values, and measure the channel height.

#### I-2: "Do not occur at lower pressures" is not established (E-06, E-07, E-14, E-15, F-03)

The low-pressure reference is one open-cell run per reaction at 1 sccm, stated as about 2 Pa, which in forming gas is about 0.1 Pa of H2. The paper's ref. 43 reduced α-Fe2O3 in an ETEM at about 0.5 Pa H2 and 500 °C, with pits and through-holes on the way and finally metallic Fe that broke into nanoparticles. Ref. 40 followed terrace growth on Fe3O4 in the same microscope model at about 3 Pa H2. So reduction to metallic Fe with restructuring is not a process "not seen under low pressure open-cell ETEM conditions" (E-15, Contradicted). What stands is that the semi-open run behaved differently from the paper's own open-cell run. For magnetite the two runs use different particle groups with no pressure series. A threshold reaction, or a pressure series with matched controls, would test the claim.

#### I-3: The comparisons do not isolate pressure, and the iron product is not identified (E-04, E-05, E-09, E-13)

- Fig. 1d does show terraces in the semi-open cell and none in the open cell at 550 °C. It is one field each, and no onset temperature is measured: no temperature series, ramp or hold times, or counts. Heater chips and holders differ between configurations; there is no beam-off control.
- The introduction says the open-cell comparison was "at the maximum pressure"; the Results and Fig. 1d say the same 1 sccm flow, and Methods give an open-cell range to 6 sccm.
- No oxidation rate is reported, so acceleration of the oxidation is not shown.
- "Metallic Fe" at 600 °C (Fig. 4b) has no diffraction, FFT or spectroscopy.
- Removal of ligands in the semi-open cell has no initial image of that particle.

Matched runs (one chip type, one temperature programme, initial images, beam-off areas, replicates) and particle-level phase analysis would resolve these.

#### I-4: "Pressures approaching atmospheric" is not reached (A-02)

The highest simulated sample pressure shown is about 20 kPa at 10 sccm (0.2 atm); the reactions ran near 2 kPa (0.02 atm). The paper's experimental estimate, scaled to higher flows, would reach tens of kPa, but it is an inlet value (I-1). "Kilopascal-range" is what is shown.

## 4. Minor and cosmetic points

- B-06: the quoted ~9 nm SiN equivalent is not consistent with Figs. 2c-d. Integrating the plotted profile gives about 1.5-2 nm, and even the sample density over the full 300 µm gives under 8 nm. The conclusion that scattering is small only gets stronger.
- B-07, B-08: the temperature map suggests roughly 5-15 K cooling in an unheated, adiabatic model; it does not show that the heater controls temperature under flow.
- D-01, D-02: "inlet pressure drop" is undefined, and under the natural reading (inlet minus substrate) the stated trends do not match Fig. S12.
- D-03, D-04: channel height is set at assembly and never measured; geometry is a lever within supply, pumping and interlock limits.
- E-01: the 900 °C open-cell onset rests on one temperature. E-02, E-11: FFT assignments are partial.
- C-07: "at least five orders" should read "nearly five orders", as on p. 10; the simulation gives 0.7-0.9 × 10^5.
- E-12: the Fig. 4d labels and caption say hematite; the text calls it tentative and it rests on one FFT spacing not tied to any island.
- F-02 (supported): the factor of about 1000 is at equal flow against the nozzle; ref. 40 gives the open-cell ratio of about 110. Against the 400 Pa lid design the gain is about five at 2 kPa.
- F-04: an opening in a closed-cell top window for SE imaging was described in a 2025 conference abstract (doi:10.1093/mam/ozaf048.728) that the paper does not cite.
- Methods topic 3: "dP/dT (W/K)" should evidently be mW/K.
- Ref. 42 (read in part) reports an ex situ reduction, not an open-cell or closed-cell experiment as the citing sentence implies. Ref. 9 carries a published correction; no claim leans on it.
- Wording: "exists through" (p. 9), "shaper decline" (p. 10), "predicated" (p. 12), "pressure drop (ΔP) exits" (p. 19).

## 6. References

Refs. 25 and 38 support the 400 Pa statement. Ref. 43 supports the background sentence but contradicts the claim of pressure-specific behaviour. Ref. 40 supports the open-cell pressure ratio (about 110) and terrace growth at about 3 Pa H2. Ref. 41 was read as an abstract, ref. 42 in part. Ref. 39, a technical report on the cell, could not be opened. All other references with a DOI were checked for record only, except ref. 29, whose lookup was rate-limited.

## 7. Methods

The simulation is coherent and passes an independent order-of-magnitude check, but has no convergence study or uncertainty. The experimental pressure work is careful as a matching of flow and pressure control, and does not reach the sample. Temperature calibration under flow is asserted without accuracy. The reaction comparisons lack matched chips, temperature programmes, replicates and beam controls. Phase identification is partial. No data or code statement is given.

## 8. What would settle the open questions

1. Tabulate simulated inlet and sample pressures against measured supply pressure, with the channel height measured and its uncertainty propagated (I-1; needs no new microscope time beyond the height measurement).
2. Open-cell runs at several Pa of H2 and O2 with the same chip type and programme as the semi-open runs (I-2, I-3).
3. Diffraction or EELS on the 600 °C particle and the 500 °C islands.
4. A pressure series in the semi-open cell, or a reaction with a known pressure threshold.
5. Temperature verification under flow, beam-off areas, replicate counts.

There are no Critical findings. Items 1-3 cover the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: semi-open cell gives SE and STEM imaging | established |
| A-02: at pressures approaching atmospheric | established in part |
| C-05: five orders of magnitude enhancement | established in part |
| E-06: hematite phenomena absent at lower pressure | established in part |
| E-07: magnetite phenomena absent at lower pressure | established in part |
| E-13: both reactions accelerated, lower onset | established in part |
| E-14: kinetics and surface evolution not accessible at low pressure | established in part |
| F-03: reaches inaccessible transformations (suggested) | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Semi-open cell gives SE and STEM imaging | 2 | Supported | none | High |
| A-02 | "Approaching atmospheric" is not reached | 2 | Partially Supported | Major | High |
| A-03 | Images next to the orifice edge show particle topography | 1 | Supported | none | High |
| A-04 | Both cited sources state the 400 Pa lid figure | 1 | Supported | none | High |
| A-05 | The only custom part described is the top chip, used in a co | 1 | Supported | none | Medium |
| B-01 | Fig. S7 is close to linear from 1 to 10 sccm | 1 | Supported | none | High |
| B-02 | Simulated sample pressure | 2 | Supported | none | Medium |
| B-03 | P/P∞ stays at 0.76-0.87 × 10^5 from 3 to 10 sccm | 1 | Supported | none | High |
| B-04 | About 2 kPa over 0.022 Pa at 1 sccm is 9e4, nearly five orde | 2 | Supported | none | Medium |
| B-05 | Fig. 2b shows a gradual fall followed by a 50-70% dip under  | 1 | Supported | none | High |
| B-06 | Gas-equivalent membrane thickness | 2 | Contradicted | Minor | Medium |
| B-07 | Colour values suggest roughly 5-15 K under the orifice in an | 1 | Partially Supported | Minor | Low |
| B-08 | Temperature control under flow | 2 | Unsupported | Minor | Medium |
| B-09 | Simulated pressure is higher and projected density lower nea | 1 | Supported | none | Medium |
| C-01 | Both data sets fall on nearly the same line | 1 | Supported | none | High |
| C-02 | Flow to supply-pressure equivalence from the chamber gauge | 2 | Supported | none | Medium |
| C-03 | 9 kPa is the cell inlet, not the sample | 2 | Contradicted | Major | High |
| C-04 | Heater method gives a supply pressure, not a sample pressure | 2 | Contradicted | Major | High |
| C-05 | Five orders of magnitude rests on simulation only | 2 | Partially Supported | Major | High |
| C-06 | The factor-of-five discrepancy is inlet versus sample | 2 | Contradicted | Major | High |
| C-07 | "Nearly", not "at least", five orders in simulation | 2 | Partially Supported | Minor | High |
| C-08 | Consistency holds for the inlet pressure; no measurement tes | 2 | Partially Supported | Major | Medium |
| C-09 | The static data level off near 0.075 above a few kPa | 1 | Supported | none | High |
| C-10 | The distribution is simulated; the measurements constrain bo | 2 | Partially Supported | Major | High |
| D-01 | The substrate trend holds; inlet pressure changes little onl | 1 | Partially Supported | Minor | Medium |
| D-02 | Inlet pressure falls with height, but the inlet-to-substrate | 1 | Partially Supported | Minor | Medium |
| D-03 | Flow adjustment is shown; no controlled or measured change o | 1 | Partially Supported | Minor | Medium |
| D-04 | Geometry raises the pressure in simulation, but column inter | 2 | Partially Supported | Minor | Medium |
| E-01 | Terraces at 900 °C are shown; no temperature series shows th | 2 | Partially Supported | Minor | Medium |
| E-02 | Two spacings and their angle fit FeO; extra spots are unexpl | 2 | Partially Supported | Minor | Medium |
| E-03 | Terraces at 550 °C in the semi-open cell | 2 | Supported | none | Medium |
| E-04 | Onset shift and its cause | 2 | Partially Supported | Major | Medium |
| E-05 | Metallic iron at 600 °C is not identified | 2 | Unsupported | Major | Medium |
| E-06 | Hematite phenomena said not to occur at lower pressure | 2 | Partially Supported | Major | Medium |
| E-07 | Magnetite phenomena and lower pressure | 2 | Partially Supported | Major | Medium |
| E-08 | Debris is visible at 500 and 650 °C and largely gone at 800  | 1 | Supported | none | Medium |
| E-09 | Ligand removal attributed to pressure | 2 | Unsupported | Major | Medium |
| E-10 | Two 500 °C frames show particles that grow | 1 | Supported | none | High |
| E-11 | A few weak spots are consistent with tetragonal maghemite an | 2 | Partially Supported | Minor | Medium |
| E-12 | Particles labelled hematite | 2 | Unsupported | Minor | Medium |
| E-13 | Acceleration of both reactions, against open cell at maximum pressure | 2 | Partially Supported | Major | High |
| E-14 | Surface evolution differed from the paper’s open-cell runs;  | 2 | Partially Supported | Major | Medium |
| E-15 | Reduction to Fe is seen at low pressure | 2 | Contradicted | Major | Medium |
| F-01 | Open-cell ratio of about 100 matches ref. 40 | 2 | Supported | none | High |
| F-02 | Three orders over the nozzle open cell at equal flow | 2 | Supported | none | Medium |
| F-03 | Inaccessible transformations | 2 | Partially Supported | Major | Medium |
| F-04 | An opening in a closed-cell top window for SE imaging in ETE | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhu et al., ACS Nano 2017 (ref. 43) | full_text | confirmed |
| C-002 | Guo et al., Adv. Sci. 2026 (ref. 40) | full_text | corrected |
| C-003 | Liu et al., JACS 2024 (ref. 41) | abstract | confirmed |
| C-004 | Zhu et al., J. Phys. Chem. C 2016 (ref. 42) | full_text (read in part) | confirmed |
| C-005 | Tornberg et al., Microsc. Microanal. 2022 (ref. 25) | full_text (read in part) | confirmed |
| C-006 | Hetherington et al., Semicond. Sci. Technol. 2020 (ref. 38) | full_text (read in part) | confirmed |
| C-007 | Wu, Miller, Ross, Microsc. Microanal. 2025 (not cited) | abstract | confirmed |
| C-008 | Zeng et al., SI News 2026 (ref. 39) | none | unverified |

## Appendix C: Limits of this review

- Ref. 39 could not be opened (host blocked); no verdict rests on it.
- Refs. 25, 38 and 42 were read only in part, through a fetch tool; refs. 40 and 43 as full article pages. Refs. 42 and 43 were read as accepted manuscripts.
- Figure values were read from the PDF; colour-map readings (Figs. 2d, S8) are coarse.
- No raw data, image series or simulation files were available, and the simulation was not re-run.
- The reviewer's gas-dynamics and column-density figures are estimates, not a re-simulation.
