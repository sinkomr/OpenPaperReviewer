# Review of "Thermalization-Controlled Superconducting Diode-Like Transport in Disordered Molybdenum and NbN Thin Films"

| | |
|---|---|
| Paper | arXiv:2610.39523v1 |
| Notices on the paper | none found on the arXiv abstract page (no withdrawal, comment or ancillary file) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a "diode-like" asymmetry in the current-voltage (I-V) curves of a 128 nm sputtered Mo film and a 100 nm NbN film measured in a closed-cycle refrigerator (CCR), which shrinks or vanishes in a 14 T cryostat, and attributes this to better sample thermalization. The films superconduct and their CCR curves are strongly hysteretic. The curves do not show a diode effect. The current at which the film leaves zero voltage has the same size for both current directions (Mo, CCR: about 12.3 and 12.2 mA). The paper's efficiency η (0.71 for Mo, 0.84 for NbN) compares that switching current with the much smaller current at which the film returns to zero voltage, which measures the width of the hysteresis loop. This single point, visible in the paper's own Figs. 1b and 4a–c, removes the basis for the diode-like description. The second main claim, that the 14 T system thermalizes the sample better, is supported by no thermal measurement, and the data show a threefold lower switching current and a 2.7 times lower resistance there, which better cooling does not explain. The paper's warning that hysteresis can be mistaken for a diode effect does stand.

**In plain language.** A superconducting diode would carry current without resistance more easily in one direction than in the other. These films do not: both directions behave the same. What differs is whether the current is on its way up or on its way down, which is ordinary hysteresis, probably from heating. Why the two refrigerators give different curves is not established.

## 2. What the paper establishes

- The Mo film becomes superconducting with an onset near 5.8 K (zero resistance near 5.4 K), far above bulk Mo (A-01). The thickness is about 128 nm (A-07).
- Below the transition the I-V curves are hysteretic (B-01), and the switching current falls as the field rises from 0 to 0.5 T (B-04).
- Figs. 4a–c plot both sweep directions. That is good practice, and it is what allows the polarity symmetry to be checked.
- Electrothermal feedback is a known cause of hysteresis in superconducting films and weak links (D-06).
- The response cannot be put down to an intrinsic superconducting-diode mechanism alone (D-07); in fact these data show no such mechanism at all.
- The caution that heating and hysteresis must be separated from true nonreciprocity is sound (F-01). The same holds for a narrower form of the closing message: a hysteretic film can give a single-sweep curve that looks diode-like (F-02, partially supported).
- Within its own room-temperature model, adding convection speeds equilibration (E-02). The paper states several of the model's limits.
- The 2020 report of a diode effect in a [Nb/V/Ta]n superlattice is correctly described (F-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The reported diode effect is hysteresis; the two current directions behave the same (B-02, C-05, F-02, B-03, C-04, C-06, D-05)

**What is wrong.** §3.2.4 takes I_C+ as the superconducting-to-normal current and I_C− as the normal-to-superconducting current of one negative-to-positive sweep, and puts both into η = (I_C+ − |I_C−|)/(I_C+ + |I_C−|) (Eq. 1, C-05). A diode efficiency compares the two superconducting-to-normal currents of opposite direction; retrapping currents are a separate pair, commonly set by heating [C-001]. Eq. 1 is therefore non-zero for any hysteretic curve, however symmetric.

**What the data show.** Values read by this review from the bitmaps in the PDF (current step 1 mA):

| Curve | Switching + / −, mA | Return to zero, mA (up / down sweep) | η from the two switching currents | Paper's η |
|---|---|---|---|---|
| Mo, CCR, 4.5 K | 12.3 / 12.2 | −2.0 / +2.0 | 0.00 ± 0.04 | 0.71 |
| Mo, 14 T, 4.5 K | 4.0 / 4.1 | −3.0 / +3.0 | −0.01 ± 0.13 | 0.16 |
| NbN, CCR, 10 K | 11.6 / 12.2 | −1.0 / +1.2 | −0.02 ± 0.04 | 0.84 |

The ± is one current step in one switching current. In all three, the down-sweep is the up-sweep reflected through the origin within that resolution. The paper calls both transitions "switching currents", and within one up-sweep they do differ; the difference follows sweep direction, not current polarity. The paper's η is reproduced by comparing switching with return, for example (12 − 2)/(12 + 2) = 0.71.

**Consequences.** The statement that the switching currents differ between polarities is contradicted by Figs. 1b and 4a (B-02). In Fig. 1c the zero-voltage edges are symmetric at every field that can be resolved (the 0.2 T edges are hidden under other traces), about ±17 mA at 0 T to ±12 mA at 0.5 T, so no field-evolving asymmetry appears (B-03). The η values for Mo are hysteresis ratios (C-04). NbN in the CCR is hysteretic but not shown to be nonreciprocal (C-06). The conclusion that the data are not evidence of intrinsic nonreciprocity stands; "diode-like" transport does not (D-05). The closing claim that electrothermal effects generate "apparent" diode-like transport holds only as a warning that hysteresis can be misread, with its heating origin untested (F-02, Major).

**What would resolve it.** Report the switching and return currents of both polarities, with repeats, from sweeps that start at zero current, and compute η from the two switching currents with both field signs. The existing raw files already allow most of this. An observation that would overturn this finding: |I_s+| and |I_s−| differing reproducibly by more than their scatter in sweeps of the same history.

#### I-2: Better thermalization in the 14 T system is not shown, so the electrothermal attribution of the difference is unsupported (C-02, D-01, C-01, C-03)

**What is wrong.** The paper reports no thermometer at the sample, no thermal conductance and no heating test; Fig. 5 is a drawing (C-02). The difference between the two runs is attributed to Joule heating and thermal relaxation (D-01) without any measurement that varies either.

**What the data show.**

- The switching current at a nominal 4.5 K is 12.2 mA in the CCR and 4.0 mA in the 14 T run. Better heat sinking should not lower the current at which a zero-voltage film first turns resistive.
- The return current is higher in the 14 T run (about 3.0 against 2.0 mA), as better cooling would give, but the resistance is lower there too. The power I²R at return is 29 µW in the CCR and 24 µW in the 14 T run (about 16–46 and 17–33 µW for ±0.5 mA). Because the sample temperatures may differ, this neither shows nor excludes better cooling.
- The resistive slope is 7.3 Ω in the CCR and 2.7 Ω in the 14 T run for what is described as the same film with the same four-probe configuration (C-03). Whether the same contacts and segment were measured cannot be told.

The hysteresis loop is indeed much narrower in the 14 T run, but polarity symmetry is the same in both (C-01).

The paper's reason for expecting better cooling, helium vapour around the sample in the 14 T insert, is reasonable as a design expectation. It is not a demonstration for this mount, hence confidence Medium for C-02 and D-01.

**Possible explanations (hypotheses, not established).** A warmer sample in the 14 T insert than its thermometer reports; different contacts or voltage taps; a different piece; damage between runs. R(T) in both systems and an on-chip thermometer would separate them.

**What would resolve it.** One mounted sample with on-chip thermometry, measured with and without exchange gas at identical settings, with R(T) reported from both systems.

### 3.2 Major

#### I-3: The NbN comparison does not work as a control (C-10, C-07, C-08, C-09)

The methods say identical electrical conditions, but the CCR curve is at 10 K, ±20 mA, with two sweeps, and the 14 T curve is at 12 K, ±4 mA, with one (C-10). That one trace is point-symmetric, so it shows no asymmetry or hysteresis up to ±4 mA (C-07), and η = 0 follows for it (C-08). It never reaches switching: its peak power is about 0.24 mW against about 10 mW at switching in the CCR. It therefore does not show that the CCR loop disappears under the CCR's conditions. The NbN film is not characterized, and the assertion that it cannot have oxide weak links is untested: NbN forms a native oxide in air, and in some sputtered and grainy films oxygen reaches grain boundaries [C-012][C-011] (C-09). NbN is also used for its chemical stability against oxidation [C-012], so this limits the assertion without showing weak links in this film. Matched data at 10 K to ±20 mA in both systems and a depth profile of the film would settle it.

#### I-4: The thermal mechanism of the hysteresis is plausible but not tested (D-03, D-04)

Self-heating is the established explanation for a return current far below the switching current [C-002][C-003], and the paper is right that I²R does not depend on current sign. The paper does not measure a temperature, a relaxation time or any sweep-rate dependence (D-03). Sweep history alone accounts for the difference between the up and down traces; a role for thermal boundary conditions is not shown (D-04). Return current against temperature compared with a heat balance, and sweeps at several rates, would test it.

#### I-5: The thermal simulation cannot support the experiment (E-04, E-03)

The model uses room-temperature material values, temperatures of 0–50 °C, an imposed gradient, no Joule source and minute timescales, while the measurement is at 4–12 K under milliwatt dissipation (E-04). No thermalization time was measured, so there is no "faster thermalization observed experimentally" for it to agree with (E-03). A heat balance at 4.5 K with the measured power would be needed, or the simulation should not be offered as support.

## 4. Minor and cosmetic points

- The evidence for crystalline Mo is weak: a shoulder and one very weak peak, with no X-ray wavelength or reference pattern (A-04). The paper uses the phase mixture only as a "possible" basis for weak links.
- The text attributes the prominent XRD peaks to Mo; Fig. 3a marks them MoO₂ (A-03).
- One broad Raman bump at 821 cm⁻¹ matches one α-MoO₃ mode [C-008]; the mode near 996 cm⁻¹ is not seen, and the cited reference concerns MoO₂ (A-05).
- The published plan-view SEM image resolves no grains (A-06).
- MoO₂ is metallic [C-007], so it would not form an insulating matrix; the oxide-separated picture has no spatial data (A-08).
- The T_c enhancement is shown, but strain and disorder as its causes are not tested (A-02).
- Fig. 2 shows no Josephson signature supporting intrinsic weak links (A-09). Its panel b has one trace although the caption announces two (B-05).
- Figs. 1c and 4d do not follow the sweep range or step given in the methods (B-06).
- Heating once resistance appears is expected, but its effect on the first switching point is not shown (D-02).
- The RDK-101D is quoted at 1–1.5 W at 4.2 K; a measured load map places it near 0.1 W there [C-010] (E-01).
- The 2007 proposal is reference [27] of the paper, not [15] (F-03).
- The Py/Nb sentence is supported in part: the abstract of [16] reports asymmetric transport in Py/Nb strips and attributes it to stray fields; the 2009 date was not checked, and [17] concerns Nb/EuS (F-04).
- References [2] and [7] lack a year. The current density symbol appears where a current is meant, and "switching current" in the abstract's sentence on the resistive-to-superconducting transition means the return current.

## 5. Concerns raised at intake

None: this is a standard review.

## 6. References

Records of the paper's 37 references were checked against Crossref: 35 match as cited, and [2] and [7] differ only by the missing year. [23] and [25] carry published corrections (to a figure axis label [C-021] and a reference surname [C-022]); neither affects a number or headline result here.

- [31] (only support for the MoO₃ assignment): could not access beyond the abstract, which concerns MoO₂ and mentions no MoO₃ mode [C-006].
- [32] (electrothermal feedback): its abstract supports the use made of it [C-004]. [33]: its abstract supports abrupt self-heating transitions in YBCO microbridges but does not mention hysteresis [C-005]. The point is also established independently [C-002][C-003].
- [15] and [27]: [27] is the 2007 proposal the introduction describes [C-016]; [15] is a different, 2025 study [C-015].
- [16]: its abstract reports asymmetric transport in Py/Nb strips [C-017].
- [5], cited for the p-n junction diode, and [8], cited for magneto-chiral anisotropy, are studies of Josephson-junction diodes according to their abstracts [C-019][C-020]; check that they are the intended citations.
- Relevant work not cited: the self-heating hotspot analysis of film microbridges [C-003]; direct thermometry showing thermal hysteresis in a weak link [C-002]; the separation of critical and return currents in superconducting-diode measurements on plain films [C-001]; T_c enhancement in nanocrystalline sputtered Mo [C-009].

## 7. Methods

- **Definition of η:** the decisive gap (Topic 1; I-1).
- **Comparison between cryostats:** several things change at once, and the resistance and switching current differ without explanation (Topic 2; I-2, I-3).
- **Self-heating:** the right general mechanism, argued qualitatively only (Topic 3).
- **Protocol and reporting:** no dwell time, start state, repeats, number of films, uncertainties or data statement (Topic 4).
- **Structure:** Mo oxides are plausibly present and the thickness is measured; phase assignments are hard to check and NbN is uncharacterized (Topic 5).
- **Simulation:** not at the experimental conditions (Topic 6).

## 8. What would settle the open questions

The first two are the smallest set that resolves the Critical findings.

1. From the existing raw data, tabulate switching and return currents for both polarities and recompute η from the switching currents (I-1).
2. Repeat both cryostat runs on one mounted film with an on-chip thermometer, identical protocol, and R(T) from both (I-2).
3. Sweeps from zero current in each polarity, both field signs, several sweep rates, pulsed I-V (I-1, I-4).
4. Matched NbN data at 10 K to ±20 mA in both systems, with a depth profile of the film (I-3).
5. A cryogenic heat balance with measured dissipation (I-4, I-5).
6. Indexed XRD with wavelength, XPS depth profiles, cross-sectional TEM (A-04, A-08).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: T_c about 5.8 K | established |
| B-01: pronounced hysteresis below T_c | established |
| B-02: switching currents differ between polarities | contradicted |
| C-01: more symmetric response in the 14 T system | established in part |
| C-02: better sample thermalization in the 14 T system | not established |
| C-04: η falls from 0.71 to 0.16 | established in part |
| C-06: NbN is hysteretic and nonreciprocal in the CCR | established in part |
| D-01: difference due to electrothermal effects | not established |
| D-03: residual heating reduces the return current | established in part |
| D-04: asymmetry from relaxation, history and boundaries | established in part |
| D-05: thermalization-controlled diode-like transport, not intrinsic | established in part |
| F-01: thermal switching must be distinguished from nonreciprocity | established |
| F-02: electrothermal effects generate diode-like transport | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The thin film exhibit a superconducting transition temperature TC … | 2 | Supported | none | High |
| A-02 | This pronounced enhancement of TC demonstrates that the superconducting … | 2 | Partially Supported | Minor | Medium |
| A-03 | The prominent diffraction peaks are attributed to crystalline Mo, … | 1 | Contradicted | Minor | High |
| A-04 | The diffraction pattern reveals the coexistence of crystalline Mo … | 2 | Partially Supported | Minor | Medium |
| A-05 | A broad hump centered on 821 cm-1 is observed, … | 1 | Partially Supported | Minor | Medium |
| A-06 | The SEM image reveals a granular morphology with clearly … | 1 | Unsupported | Minor | Medium |
| A-07 | The cross-sectional SEM image shown in the inset gives … | 1 | Supported | none | Medium |
| A-08 | The coexistence of metallic Mo and oxide phases provides … | 2 | Partially Supported | Minor | Medium |
| A-09 | The schematic microstructure and corresponding asymmetric transport highlight the … | 2 | Unsupported | Minor | High |
| B-01 | Below Tc, the I-V characteristics show pronounced hysteresis | 1 | Supported | none | High |
| B-02 | In particular, the switching currents differ between the two … | 2 | Contradicted | Critical | High |
| B-03 | The I+ and I- branches remain distinct over the … | 2 | Contradicted | Major | High |
| B-04 | With increasing magnetic field, the critical current JC decreases … | 1 | Supported | none | High |
| B-05 | Representative I-V characteristic measured at T = 4.5 K, … | 2 | Contradicted | Minor | High |
| B-06 | The I-V characteristics were measured by sweeping the current … | 1 | Partially Supported | Minor | High |
| C-01 | the same thin film exhibits a substantially more symmetric … | 2 | Partially Supported | Major | High |
| C-02 | a 14T cryogenic system with improved sample thermalization | 2 | Unsupported | Critical | Medium |
| C-03 | The same four-probe configuration, current source, and nano-voltmeter were … | 1 | Cannot Evaluate | Major | High |
| C-04 | For the 128 nm thick Mo film η decreases … | 2 | Partially Supported | Major | High |
| C-05 | For quantitative analysis the diode-like shift in the I-V … | 1 | Contradicted | Critical | High |
| C-06 | At T = 10 K, the NbN film exhibits … | 2 | Partially Supported | Major | High |
| C-07 | the response becomes nearly symmetric for positive and negative … | 2 | Partially Supported | Major | Medium |
| C-08 | The deduced η for NbN thin film decreases from … | 2 | Partially Supported | Major | Medium |
| C-09 | NbN is highly stable against oxidation under the present … | 2 | Unsupported | Major | Medium |
| C-10 | NbN thin-film samples were also measured in both systems … | 1 | Contradicted | Major | High |
| D-01 | We attribute this strong dependence on the measurement environment … | 2 | Unsupported | Critical | Medium |
| D-02 | the emergence of a resistive component leads to a … | 1 | Partially Supported | Minor | Medium |
| D-03 | during the resistive-to-superconducting transition, residual heating and finite thermal … | 2 | Partially Supported | Major | Medium |
| D-04 | the observed asymmetry is not associated with polarity-dependent Joule … | 2 | Partially Supported | Major | High |
| D-05 | the observed current-direction asymmetry is more appropriately described as … | 2 | Partially Supported | Major | High |
| D-06 | Such electrothermal feedback is known to produce abrupt current-driven … | 1 | Supported | none | Medium |
| D-07 | the observed diode-like response cannot be attributed solely to … | 2 | Supported | none | High |
| E-01 | the CCR (Oxford Instruments RDK-101D) provides a nominal cooling … | 1 | Contradicted | Minor | High |
| E-02 | The simulations show faster thermal equilibration when convection is … | 1 | Supported | none | Medium |
| E-03 | This provides a qualitative representation of enhanced heat removal … | 2 | Unsupported | Major | High |
| E-04 | The thermal simulations further reproduce the distinct equilibration dynamics … | 2 | Unsupported | Major | High |
| F-01 | These results highlight the need to distinguish thermal switching … | 1 | Supported | none | Medium |
| F-02 | These results demonstrate that measurement induced electrothermal effects can … | 2 | Partially Supported | Major | Medium |
| F-03 | In 2007, Hu et al. theoretically proposed an asymmetric … | 1 | Partially Supported | Cosmetic | Medium |
| F-04 | Experimentally, a distinct form of directional superconducting switching was … | 1 | Partially Supported | Cosmetic | Medium |
| F-05 | A decisive realization of the intrinsic SDE was reported … | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Hou et al., Ubiquitous superconducting diode effect in superconductor thin films, Phys. Rev. Lett. 131, 027001 (2023) | full_text | confirmed |
| C-002 | H. Courtois, M. Meschke, J. T. Peltonen, J. P. Pekola, Origin of hysteresis in a proximity Josephson junction, Phys. Rev. Lett. 101, 067002 (2008) | full_text | confirmed |
| C-003 | W. J. Skocpol, M. R. Beasley, M. Tinkham, Self-heating hotspots in superconducting thin-film microbridges, J. Appl. Phys. 45, 4054 (1974) | abstract | confirmed |
| C-004 | A. V. Gurevich, R. G. Mints, Self-heating in normal metals and superconductors, Rev. Mod. Phys. 59, 941 (1987) | abstract | confirmed |
| C-005 | J. Viña et al., Self-heating effects on the transition to a highly dissipative state at high current density in superconducting YBa2Cu3O7-δ thin films, Phys. Rev. B 68, 224506 (2003) (reference [33] of the paper) | abstract | confirmed |
| C-006 | H. Wu et al., Ultrathin molybdenum dioxide nanosheets as uniform and reusable surface-enhanced Raman spectroscopy substrates with high sensitivity, Small 14, 1802276 (2018) | abstract | confirmed |
| C-007 | O. de Melo et al., Optical and electrical properties of MoO2 and MoO3 thin films prepared from the chemically driven isothermal close space vapor transport technique, J. Phys.: Condens. Matter 31, 295703 (2019) | full_text | confirmed |
| C-008 | A. Ratnaparkhe, S. K. Radha, W. R. L. Lambrecht, Calculated phonon modes, infrared and Raman spectra in orthorhombic α-MoO3 and monolayer MoO3, arXiv:2103.00043 (2021) | full_text | confirmed |
| C-009 | S. Sharma et al., Enhanced superconductivity and superconductor to insulator transition in nano-crystalline molybdenum thin films, arXiv:1506.06089 (2015) | full_text | confirmed |
| C-010 | J. Höhne, Development of a dry linear compressor for GM and pulse tube cryocoolers, arXiv:1506.08856 (2015) | full_text | confirmed |
| C-011 | G. Koren, Proximity effects at the interface of a superconductor and a topological insulator in NbN-Bi2Se3 thin film bilayers, arXiv:1409.2975 (2014) | full_text | confirmed |
| C-012 | N. Yerra et al., Effect of oxygen plasma treatment on the structural and superconducting properties of atomic-layer-deposited NbN thin films, arXiv:2610.32529 (2026) | full_text | confirmed |
| C-013 | M. Nadeem, M. S. Fuhrer, X. Wang, The superconducting diode effect, Nat. Rev. Phys. 5, 558 (2023) | full_text | confirmed |
| C-014 | A. Gutfreund et al., Direct observation of a superconducting vortex diode, Nat. Commun. 14, 1630 (2023) | abstract | confirmed |
| C-015 | G. Hu et al., Tunable zero-field superconducting diode effect in two-dimensional ferromagnetic/superconducting Fe3GeTe2/NbSe2 heterostructure, Nano Research 18, 94907068 (2025) (reference [15] of the paper) | abstract | confirmed |
| C-016 | J. Hu, C. Wu, X. Dai, Proposed design of a Josephson diode, Phys. Rev. Lett. 99, 067004 (2007) | full_text | confirmed |
| C-017 | G. Carapella, P. Sabatino, G. Costabile, Asymmetry, bistability, and vortex dynamics in a finite-geometry ferromagnet-superconductor bilayer structure, Phys. Rev. B 81, 054503 (2010) | abstract | confirmed |
| C-018 | C. Xie, Interactive heat transfer simulations for everyone, Phys. Teach. 50, 237 (2012) | abstract | confirmed |
| C-019 | J.-K. Kim et al., Intrinsic supercurrent non-reciprocity coupled to the crystal structure of a van der Waals Josephson barrier, Nat. Commun. 15, 1120 (2024) | abstract | confirmed |
| C-020 | M. Trahms et al., Diode effect in Josephson junctions with a single magnetic atom, Nature 615, 628 (2023) | abstract | confirmed |
| C-021 | K.-R. Jeon et al., Author Correction: Zero-field polarity-reversible Josephson supercurrent diodes enabled by a proximity-magnetized Pt barrier, Nature Materials (2022) (correction to reference [23] of the paper) | full_text | confirmed |
| C-022 | M. S. Anwar et al., Author Correction: Spontaneous superconducting diode effect in non-magnetic Nb/Ru/Sr2RuO4 topological junctions, Communications Physics (2023) (correction to reference [25] of the paper) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data or supplementary material exists with the preprint. Currents, voltages and slopes were read from bitmaps embedded in the PDF and carry about ±0.3 mA of reading error on top of the 1 mA step.
- References [5], [8], [15], [16], [31], [32] and [33] were read as abstracts only, as were Skocpol et al. [C-003], Gutfreund et al. [C-014] and Xie [C-018]; the abstracts of [15], [16], [32] and [33] through OpenAlex.
- Most of the paper's other references were checked as bibliographic records only.
- Manufacturer pages for the cryocooler were not reached; E-01 rests on a third-party load map [C-010] taken with a different compressor.
- The cryogenic specific-heat comparison in E-04 comes from recollection and is not verified; the E-04 verdict does not rest on it.
- Only [31]–[33] had reference deep-dives; other sources a claim rests on were read at the access level listed in Appendix B.
- The review did not assess the XRD or Raman raw spectra beyond what Fig. 3 shows.
