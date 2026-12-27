# Review of "Non-monotonic Superconducting Transition in YBCO Thin Films under Laser Irradiation"

| | |
|---|---|
| Paper | arXiv:2612.06949v1 (4 Dec 2026); related DOI 10.1063/5.0326529 (Applied Physics Letters) |
| Notices on the paper | none found (arXiv page and Crossref record checked; publisher page not reachable) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the resistive Tc of PLD-grown YBCO films on MgO (15 and 300 nm) varies non-monotonically with incident 532 nm laser power, with a ~1 K rise at low power, a dip of ~6–12 K near 156 mW cm-2, a partial recovery and a further decline, which it calls a "double dome" and attributes to oxygen stoichiometry, nonequilibrium carriers and lattice dynamics rather than heating. The films and their dark transport are adequately characterised, and the single-sweep Tc(P) curves do show the described non-monotonic shape. What is not established is what the shape means: every Tc is read against the system thermometer while ≈171 mW of light falls on the sample, the only thermal control (sweep rate) cannot detect a steady offset, and in the 15 nm film the changes in normal-state resistance and Tc at every power from 138.9 mW cm-2 up, dip and recovery included, are exactly related by the normal-state slope, as a temperature offset would make them. The single most important reason the conclusions do not stand is that heating is excluded by argument, not by measurement, and the paper itself states that it "cannot be quantitatively excluded".

**In plain language.** The authors shone laser light on thin films of a high-temperature superconductor and found that the temperature at which the film becomes superconducting goes down, then partly back up, then down again as the light gets stronger. They say this shows new non-thermal physics. But the light also warms the film, and they did not measure the film's own temperature; for the thinner film, the data look just like what a warmer-than-measured sample would give. The pattern is real in their plots, but its cause, and whether it repeats, is not shown.

## 2. What the paper establishes

- The films are epitaxial, predominantly c-axis YBCO with a minor a-axis fraction and some Y2O3, of measured thickness (A-02, A-03), superconducting near 82–87 K (B-03), with the usual linear normal-state resistance and a pseudogap deviation near 130 K (B-02). "High quality" is supported only in this narrower sense (A-01).
- Under illumination, the plotted Tc values of a 300 nm film fall by 0.1–0.4 K, most at 400–500 nm, with Rn moving oppositely (C-03; C-02 in its narrower form).
- In one power sweep per film, the apparent Tc varies non-monotonically with 532 nm power, with a dip near 150–160 mW cm-2 and a partial recovery above it; Rn(90 K) is also non-monotonic (D-01, E-01, E-02; F-01 narrower form). The thinner film's dip is smaller (E-02).
- At 9 T under illumination the 300 nm film's transition broadens with a two-feature dR/dT and the 15 nm film's with one (E-04; E-05 narrower form).
- The paper defines its three Tc criteria clearly (Topic 3) and states, correctly, on p. 11, that heating is not excluded and that the origin of the recovery is unclear.

## 3. Main problems

### 3.1 Critical

**Heating is not excluded (F-06; also C-01, E-03, F-07, G-02).** The claim that the double dome "reflects genuine nonequilibrium dynamics rather than thermal artifacts" (p. 10) rests on a verbal argument: fast electronic relaxation converts absorbed energy into heat but does not remove it, and steady-state heating depends on absorbed power and the film-to-thermometer conductance, neither given. The cited ramp-rate control (Fig. S5, not available) addresses sweep lag, not a steady offset (C-01). At 155.9 mW cm-2 the incident power is ≈171 mW over a 5.9 mm-radius spot (p. 3). For the 15 nm film the ratio ΔRn/ΔTc is ≈0.25–0.35 Ω/K at every power from 138.9 to 833 mW cm-2, close to the film's normal-state slope (≈0.25–0.3 Ω/K, Fig. 3b): a single temperature offset per power reproduces both quantities, dip and recovery included (Figs. 3c,d). The paper's own p. 11 statement that heating "cannot be quantitatively excluded" contradicts "ensuring" on p. 10. *Resolves it:* Tc(P) with a thermometer on the substrate face, or a dark heater-equivalent calibration, and chopped/pulsed illumination.

**"Intrinsic rather than substrate" does not follow from two thicknesses (E-03).** Both films are on MgO, so the comparison does not vary the substrate. Using the paper's own 70–80 nm penetration depth, the 15 nm film absorbs roughly a fifth of what the 300 nm film absorbs, so its smaller suppression is what heating predicts. *Resolves it:* a film on another substrate and analysis against absorbed power.

**Mechanism and significance (F-07, G-02).** The attribution to oxygen stoichiometry, carriers and lattice has no discriminating measurement for any component (F-04, F-05, F-06), and the "key insights into the competing interactions" are not specified. These fall with F-06.

### 3.2 Major

- **Double dome as a reproducible property (F-01, D-02, D-04, G-01).** Each curve is a single sweep without uncertainties or stated step order. The ≈1 K "Dome I" rise equals the ≈1 K spread in the dark Tc onset among the 300 nm data sets (86.57 K, Fig. 1g; ≈87.05 K, Fig. 2d; 86.1 K, Fig. 2g). Fig. 2(e) contains a curve with Tc ≈48–50 K that is not in Fig. 2(g); the 833 mW cm-2 point is in Fig. 2(f) but not in Fig. 2(g) or Fig. 5. Fig. 5 is a drawn curve without data; "dome" and "phase diagram" describe local maxima of Tc(P), not phase regions.
- **Thermal control (C-01).** Sweep-rate independence cannot reveal a steady offset.
- **Wavelength "maximum at 800 nm" (C-02).** The effect spans 0.25–0.35 K; the maximum exceeds neighbours by 0.05–0.15 K with no uncertainty and an unstated power.
- **Dome I and Dome II mechanisms (F-04, F-05).** No oxygen content or persistence test supports light-induced oxygen optimisation, which the paper elsewhere sits against ("optimally doped" films, "low concentration of oxygen defects"). Field data at one power and one field, without a dark reference, do not support a vortex or carrier–lattice origin of Dome II.
- **Two-hump interpretation (E-07).** No dark 9 T curve; field orientation not stated; a-axis grains in the film are an untested alternative; the cited vortex–antivortex mechanism [C-004] concerns two-dimensional films at zero field.

## 4. Minor and cosmetic points

- D-03 (Contradicted): the text gives the onset minimum as 71.2 K; Fig. 2(g) shows ≈74 K for the onset (71.3 K is Tc zero).
- B-01: "optimally doped" rests on linear R(T); Tc is below the 92 K the paper gives for optimal doping; no oxygen content measured.
- A-06: smaller c attributed to tensile strain without in-plane parameters; oxygen content is an alternative.
- C-04, C-05: wavelength dependence attributed to photon energy at constant incident power (fewer photons at short λ); 900 nm "anomaly" is one point ≈0.15 K low, and the text mixes "phonon-resonant" (1.38 eV is far above phonon energies) with an oxygen-vacancy "energy level" taken from formation energies [C-001].
- D-05, D-06, D-07: I–V hysteresis origin not separated from self-heating; no photovoltaic data shown; ref. [20] attributes the photovoltaic effect to the electrode interface, not to oxygen defects [C-007].
- E-05: "relative to the dark condition" compares two illuminated curves.
- F-03: Dome II "peak positions" are set by the power grid (no 15 nm point at ~181 mW cm-2).
- A-04, A-05, E-06, F-02: cannot be evaluated (Supplementary Note 1, Fig. S4, ref. [21] value, ref. [9] text).
- Cosmetic: XRD peak near 7.5° labelled "(100)" (expected (001)); "PDF card PDF card"; "100 YBCO/SrTiO3 film" lacks a unit; ref. [7] lists one of seven authors and no article number, ref. [14] one of five; 9 T data cited to Fig. S6, described elsewhere as I–V classification; Fig. S7 not cited; "singal", "Wavelenghth".

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

All 23 references match their bibliographic records; none carries a notice. Deep-dives: ref. [7] (vacancy energetics) — Could not access for the numbers; its abstract shows DFT/STEM formation energetics, not optical levels [C-001]. Ref. [9] (cited to confirm Dome I) — Could not access [C-002]. Ref. [14] — Supports in part: electron-irradiation displacement, not visible-light vacancy formation [C-006]. Ref. [20] — Does not support the inference of low oxygen-defect concentration [C-007]. Ref. [21] (532 nm penetration depth) — Could not access for the value; its abstract reports laser changes of oxygen content at ~10^5 W cm-2 [C-003]. Ref. [22] — Supports in part (two-dimensional films, zero field) [C-004]. Ref. [23] — Could not access (result not in abstract) [C-005]. Not cited by the paper but relevant: the bolometer literature for heating of films in their transition [C-008] and early reports of persistent photo-enhanced Tc in YBCO films [C-009] (records only, unverified).

## 7. Methods

Tc criteria are well defined and thickness is measured on the films (sound). Gaps: sample temperature under illumination (Topic 1, the gap that affects every headline claim); identity and replication of films, with different Rn and dark Tc for data sets labelled with the same thickness, and no history or reversibility checks (Topic 2); no uncertainties, and Fig. 5 drawn rather than plotted (Topic 3); oxygen content and strain not measured (Topic 4); field orientation and dark in-field reference missing (Topic 5); several text–figure inconsistencies (Topic 6); supplementary material and data not available (Topic 7).

## 8. What would settle the open questions

1. **(Smallest set for the Critical findings.)** Repeat the 532 nm power series with a calibrated thermometer on the substrate face, or calibrate the film as a bolometer with a dark heater-equivalent run, and plot Tc against sample temperature and absorbed power.
2. **(Also needed for the Critical findings.)** Chopped or pulsed illumination with lock-in detection, to separate a fast nonthermal response from slow heating.
3. Repeat the power series up and down, on a second film of each thickness, with dark R–T before and after, and uncertainties on Tc.
4. A film on a different substrate, and a third thickness, analysed against absorbed power.
5. Dark and illuminated R–T at 0 and 9 T, both field orientations, at powers across the dip.
6. Oxygen content (and its change after illumination) on the measured films; persistence of any low-power Tc rise after the light is switched off.
7. Release Supplementary Material (Figs. S1, S2, S5 especially) and the R–T data; correct the text–figure inconsistencies.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: Tc shows two dome-shaped regions with dual maxima vs laser power | established in part |
| F-07: behaviour due to oxygen stoichiometry, nonequilibrium carriers and lattice dynamics | not established |
| F-06: double dome reflects genuine nonequilibrium dynamics, not thermal artifacts | not established |
| E-03: consistency across thicknesses confirms intrinsic, not substrate, origin | not established |
| C-02: Tc maximum at 800 nm vs wavelength | established in part |
| G-01: thickness-tunable double dome revealing nonequilibrium dynamics | established in part |
| G-02: key insights into competing interactions in YBCO | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | High-quality PLD films | 1 | Partially Supported | Minor | Medium |
| A-02 | Thickness from TEM | 1 | Supported | none | High |
| A-03 | c-axis epitaxy, a-axis grains, Y2O3 | 1 | Supported | none | High |
| A-04 | c-axis fraction 99.95 % | 1 | Cannot Evaluate | Minor | Low |
| A-05 | c = 11.714 / 11.697 Å | 1 | Cannot Evaluate | Minor | Low |
| A-06 | Smaller c → tensile strain | 1 | Unsupported | Minor | Medium |
| B-01 | Optimally doped from linear R(T) | 1 | Unsupported | Minor | Medium |
| B-02 | T* = 130 K | 1 | Supported | none | Medium |
| B-03 | Dark Tc values | 1 | Supported | none | High |
| C-01 | Ramp-rate control eliminates thermometry error | 2 | Unsupported | Major | Medium |
| C-02 | Tc maximum at 800 nm | 2 | Partially Supported | Major | Medium |
| C-03 | Tc trend opposite to Rn | 1 | Supported | none | High |
| C-04 | Shorter λ breaks pairs more effectively | 2 | Unsupported | Minor | Medium |
| C-05 | 900 nm anomaly from vacancy level | 2 | Unsupported | Minor | Medium |
| D-01 | Rn(90 K) non-monotonic | 1 | Supported | none | High |
| D-02 | Onset 86.1 → 87.1 K at low power | 2 | Partially Supported | Major | Medium |
| D-03 | Onset minimum 71.2 K | 1 | Contradicted | Minor | High |
| D-04 | Recovery at 181.4, second suppression | 2 | Partially Supported | Major | Medium |
| D-05 | I–V hysteresis from weak links | 1 | Partially Supported | Minor | Medium |
| D-06 | Photovoltaic effect negligible | 1 | Unsupported | Minor | Medium |
| D-07 | Low oxygen-defect concentration | 2 | Unsupported | Minor | Medium |
| E-01 | 15 nm film Tc values | 2 | Supported | none | Medium |
| E-02 | 15 nm similar, smaller suppression | 1 | Supported | none | High |
| E-03 | Intrinsic, not substrate | 2 | Unsupported | Critical | High |
| E-04 | 9 T: broadening, two bumps (300 nm) | 1 | Supported | none | Medium |
| E-05 | 9 T: 15 nm Rn unchanged, one bump | 1 | Partially Supported | Minor | High |
| E-06 | Penetration depth 70–80 nm | 1 | Cannot Evaluate | Minor | Low |
| E-07 | Two humps from irradiated layer + vortices | 2 | Unsupported | Major | Medium |
| F-01 | Double dome in Tc(P) | 2 | Partially Supported | Major | Medium |
| F-02 | Dome I confirmed by ref. [9] | 1 | Cannot Evaluate | Minor | Low |
| F-03 | Dome II varies with thickness (dimensionality) | 2 | Unsupported | Minor | Medium |
| F-04 | Dome I from oxygen optimisation | 2 | Unsupported | Major | Medium |
| F-05 | Dome II from carriers vs lattice, vortices | 2 | Unsupported | Major | High |
| F-06 | Not thermal artifacts | 2 | Unsupported | Critical | High |
| F-07 | Synergy of oxygen, carriers, lattice | 2 | Unsupported | Critical | High |
| G-01 | Thickness-tunable double dome | 2 | Partially Supported | Major | Medium |
| G-02 | Key insights into competing interactions | 2 | Unsupported | Critical | High |

Counts: 9 Supported, 8 Partially Supported, 15 Unsupported, 1 Contradicted, 4 Cannot Evaluate (37 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hartman et al., Phys. Rev. Mater. 3, 114806 (2019) [ref. 7] | abstract | confirmed |
| C-002 | Markowitsch et al., Physica C 405, 173 (2004) [ref. 9] | metadata | unverified |
| C-003 | Li et al., J. Appl. Phys. 80, 2929 (1996) [ref. 21] | abstract | confirmed |
| C-004 | Kadin, Leung and Smith, Phys. Rev. Lett. 65, 3193 (1990) [ref. 22] | abstract | confirmed |
| C-005 | Walko, Rao and Van Harlingen, Supercond. Sci. Technol. 7, 246 (1994) [ref. 23] | abstract | confirmed |
| C-006 | Tolpygo et al., Phys. Rev. B 53, 12462 (1996) [ref. 14] | abstract | confirmed |
| C-007 | Yang, Han and Chang, Sci. Rep. 5, 11504 (2015) [ref. 20] | abstract | confirmed |
| C-008 | Richards, J. Appl. Phys. 76, 1 (1994) | metadata | unverified |
| C-009 | Nieva et al., Appl. Phys. Lett. 60, 2159 (1992) | metadata | unverified |

Statements resting on unverified sources: C-008 and C-009 are cited only as pointers to standard practice (P-28 to P-31, Topics 1–2) and are not the basis of any verdict; C-002 leads to Cannot Evaluate for F-02.

## Appendix C: Limits of this review

- Supplementary Material (Note 1, Figs. S1–S7) was not available: no arXiv ancillary files, publisher page not reachable. A-04, A-05 are Cannot Evaluate; C-01 and D-05 were judged without Figs. S5 and S6.
- No reference was read in full text: refs. [7], [14], [20], [21], [22], [23] at abstract level, ref. [9] at record level only. E-06 and F-02 are Cannot Evaluate for that reason.
- Values were read from the PDF figures at 100–400 dpi; read-off values (Tc to ≈0.1–0.5 K, Rn to ≈0.005–0.2 Ω) carry that precision, which is sufficient for the ratios used but not for fine detail.
- No raw data were available.
- The whole review was run in one agent: no sub-agent tool was available in this session, so Phase 7 was not done in a fresh context.
