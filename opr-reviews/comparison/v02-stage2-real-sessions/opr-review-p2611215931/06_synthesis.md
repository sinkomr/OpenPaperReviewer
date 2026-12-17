# Review of "Electrostatic and magnetic control of the anomalous Josephson phase in ferromagnetic hybrid junctions"

| | |
|---|---|
| Paper | arXiv:2611.21593, v1 (submitted 16 Nov 2026) |
| Notices on the paper | none found on the arXiv record; no published version found |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089) |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports an InAs/EuS/Al nanowire Josephson junction in a two-junction interferometer whose pattern phase changes continuously and hysteretically with an axial magnetic field, leaves a remanent branch separation of about 0.4π (Fig. 5b) to 0.8π (Fig. 2c) at zero field, and has a field-swing excursion that a back gate tunes from about 2π to below π/2; a zero-field diode effect of −21% is reported on the same junction, and a scaled electrostatic simulation shows the effective Rashba coupling changing in the same direction as the phase excursion. The experimental core holds: the continuous, hysteretic, gate-dependent phase shift is directly shown, tracks the EuS coercive scale, repeats in a second device (hysteresis) and cannot come from gate-independent flux artefacts. What does not hold as written is the interpretation: the attribution of the gate dependence to the transverse electronic structure and to a "central role" of the Rashba coupling rests on two sign agreements on one device, while the calculated exchange field trends the other way, the second device's plunger-gate response has the opposite sign, the model needs a transverse exchange component that neither cited source evidences, and the model's phase is two to three orders of magnitude smaller than the measured one. The size of the phase excursion also depends on an undocumented cross-talk correction that is about three times the signal, and the paper's own figures differ by 0.3–0.5π in δφ0 at the same gate settings (Fig. 2c against Fig. 3a).

**In plain language.** The authors built a tiny superconducting loop in which one arm contains a magnetic layer, and they show that the magnetic history of that arm and the voltages on nearby gates shift a quantum phase measured by the loop; this part is convincing. They then argue that a particular electron property, spin–orbit coupling, is what the gates control, and that argument is a suggestion supported by a rough computer model, not something the experiment tests. The numbers also depend on a correction for a small tilt of the chip in the magnet, and the paper does not show how it was determined.

## 2. What the paper establishes

- **The device and its basic transport** (A-01, A-03, A-04): a hybrid wire junction with a superconducting window of about ±110 mT and an induced gap of about 110 μeV from two techniques that agree to about 10% (the order assignment of the multiple-Andreev-reflection peaks is an assumption).
- **A continuous, hysteretic phase shift under axial field** (B-02, B-03, B-04, B-05): a smooth, saturating curve at 5 mT resolution, branches separated by about 0.8π at zero field in two devices (0.4π in the Fig. 5b excursion protocol), with a field scale that matches the abrupt subgap features and the EuS coercive field of about 30 mT reported for such wires [C-008]. The flat plateaus of Fig. 2c bound the cross-talk angle error near 0.07°, which bounds the absolute error of δφ0 near ±0.4π. The contrast with the abrupt, narrow-window 0–π switching of [41] is accurately described [C-003] (B-06, F-01).
- **Magnetic history** (B-07, B-08): the zero-field phase depends on the excursion field and saturates near 0.4π beyond about 30 mT.
- **Gate dependence on device 1** (C-01, C-02): the excursion falls from about 2.15π to 0.5π as V_BG goes from 10 V to −7 V and rises by about 0.2π as V_PG goes from 5 V to −5 V. A constant calibration error cannot produce a change of this size and shape.
- **A zero-field diode effect** (D-01, D-04): histograms of 5.0–5.5 nA and 7.5–8.0 nA, η ≈ −21%, larger than the circuit artefacts documented in [44] (−7% for a 1 MΩ series resistor) [C-005].
- **The simulation as a calculation** (E-01, E-02, E-05, E-06, E-08, E-09, E-10): opposite α trends for the two gate geometries in a scaled cross-section; |φ0| increasing with α and width in a two-mode model; a strong dependence of φ0 on lead/junction mismatch. The mechanism sentence attributed to [14] is accurately stated [C-001]. The paper states its own limits (scaled geometry, qualitative voltage scales).

Methods done well: the nonmagnetic reference arm in the same loop (a relative measurement), a magnetic-field protocol with defined saturation, repeated diode sweeps with histograms, full parameter tables and a cited code for the simulations, a candid SM statement of the exchange-field and device-2 mismatches.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form; each Major finding below leaves a narrower statement standing.

### 3.2 Major

**M-1. The attribution to the Rashba coupling is not established (E-03, E-04, E-07, C-06).** The "correspondence" between the simulated α and δφ0 consists of two sign agreements on device 1 (two matches would occur by chance one time in four, if independent). Against it: the paper's own calculated exchange field falls as V_BG rises, "opposite to the measured trend" (SM p. 4); the V_PG response of device 2 has the opposite sign to the model and no simulation of device 2 is shown, the sign being explained afterwards in terms of shell orientation (SM p. 2), neither of which the main text or abstract mentions; the simulated and measured gate ranges do not overlap and the geometry is scaled (E-01). For an axial field, [14] gives a φ0 only for a field component along the transverse spin–orbit axis, and only 0 and π states for a single channel with an axial field [C-001]; the End Matter model requires By ≠ 0, the electrostatic model has the exchange along x only (SM Eq. S1), and the transverse component is attributed to "local noncollinearity of the EuS magnetization" with [43, 44] as support, where [44] proposes it as a hypothesis and [43] reports no such noncollinearity at axial field [C-004, C-005]. The size is also off: the model gives |φ0| of about 0.12π at α = 25 meV nm and about 10⁻³–10⁻² π at the 7–10 meV nm of Fig. 4 (read from a log axis, ±factor 2), against a measured excursion of about π per saturated state; a ballistic single-channel estimate with the paper's h_ex ≈ 0.1 meV, μN = 2 meV and L = 100 nm gives about 0.05π (calculation with stated assumptions). [14] itself conjectures, without a calculation, that a spin–orbit axis that is not fixed along a real wire would give φ0 for any field direction [C-001]; that is the authors' best reply on symmetry, and it leaves the size gap untouched. What stands: α is one gate-dependent quantity whose simulated trend has the same sign as the measured one for both sweeps on device 1. What would resolve it: the Fig. 4 calculation on device 2's orientation with h_ex, Δ and α plotted beside Fig. S2; a computed φ0 on the gated cross-section with a measured exchange direction; a measurement of the transverse exchange component.

**M-2. "Sensitivity to the transverse electronic structure" is not separated from simpler explanations (C-04).** The contrast between the two gates has an equally simple, longitudinal reading that the paper's own text and End Matter supply: the back gate tunes the junction and the leads, the plunger gates the leads, and the lead/junction mismatch alone changes φ0 from −0.12π to −0.02π in the model (p. 8). Gate-voltage paths also include an unreported target-gate compensation (C-03) that changes the junction. What stands: strong, device-dependent gate control of the phase excursion. What would resolve it: gate pairs at fixed density and transparency, or devices with deliberately different shell orientations, plus the V_TG values.

**M-3. The "platform" conclusion outruns the evidence (F-02, B-09).** The remanent phase bias is measured at one gate setting only (Fig. 5), and the gate dependence is measured for the difference between ±40 mT states, not the bias at zero field; retention, repeatability and delivery of the phase to a circuit are untested; device 2 reproduces the hysteresis but its gate dependence is two points per scan with no uncertainty and is weaker. What stands: magnetic programming of a zero-field pattern phase on one device and gate tuning of the saturated excursion. What would resolve it: the zero-field remanent phase at several gate settings, repeated write–read cycles and hold times, and full gate scans with error bars on a second device.

## 4. Minor and cosmetic points

- The H⊥ cross-talk correction for "approximately 1°" misalignment is described in two sentences (SM p. 1); at 1° it is about 19 rad (6.1π) over ±40 mT, three times the reported 2π, and no angle, uncertainty or uncorrected data are shown (B-01, B-10). The absolute δφ0 carries about ±0.4π from this; the gate dependence does not (C-01). No nonmagnetic-target control over the same field range is shown; a published interferometer design includes such controls [C-002].
- The fit is a sinusoid, while the paper's own diode asymmetry implies higher harmonics (D-04); the polarity and threshold of I_SW are unstated, so the pattern phase may differ from the junction's φ0 (B-01).
- Fig. 3 gives neither the ratio I_SW^R/I_SW^T nor V_TG along the gate scans; Fig. 3b's y-axis is truncated to 2π–2.4π (C-02, C-03); Fig. S2b,c have two points with guide lines and no error bars (C-05).
- Fig. 2c has no error bars and no repeat sweeps are shown (B-03).
- Survival of the 2 nm EuS in the etched junction is asserted from the process, not imaged (A-02); the gap reduction is attributed to magnetic proximity without a nonmagnetic comparison of the same Al thickness (A-05).
- The remanent branch separation of 0.2 periods in Fig. 5b to 0.4 periods in Fig. 2c (about 90–180 μT of equivalent H⊥) is not compared with magnet remanence or flux trapped in the Al leads after the ±200 mT cycle (B-04, speculation; unquantified). EuS stray flux is small by [C-008] (a few ×10⁻² Φ0; the ceiling of 0.06–0.08 Φ0 per pole is not far below the Fig. 5b separation of 0.2 Φ0); "stray magnetic fields may also contribute" (B-11) is supported by neither cited source as written [C-008, C-010].
- The paper's numbers do not agree with each other in two places: δφ0 at V_BG = 10 V, V_PG = 5 V is about 2.4–2.6π from the markers of Fig. 2c, about 2.15π in Fig. 3a and "≈ 2π" in the text (C-01); the zero-field branch separation is about 0.8π in Fig. 2c and Fig. S2a but about 0.4π in Fig. 5b, whose protocol differs (B-04, B-09, F-02). The differences are of the size of the ±0.4π calibration uncertainty and change no verdict, but the absolute phase values should be quoted with that uncertainty.
- Diode: the offset values used and the reference junction's switching current at the diode settings are not given; "cannot arise from interference" holds only in the limit of a fully off reference arm [C-007] (D-02, D-03); the quoted ±2% on η is not derived; [44]'s field-free diode needs a prescribed demagnetisation history that is not stated [C-005].
- [43] is cited among sources of "0–π switching" but reports none and contains no junctions [C-004]; [44] has been retitled since the cited version (record title "Voltage-tunable Josephson diode at zero applied field").
- The simulated gate maps show banding and stripes (Fig. S5) that the text does not discuss (E-01); the power of α in Fig. 7c (about 3.6) is my fit to a log axis.
- No data or code availability statement; only the simulation package has a Zenodo identifier.
- Letter-level: V_PG = −5 V in Fig. 1 and 5 V in Fig. 2 (as captioned); Fig. S2c caption quotes V_BG = 5 V against 10 V elsewhere.

## 5. Concerns raised at intake

Not applicable: this was a standard review, with no concerns from the user.

## 6. References

Ten references were read in full (arXiv versions) and one more, [30], in the method passages only. Supports: [14] (E-09), [37] (method precedent), [41] (B-06, accurately described). Supports in part: [21] is stated correctly but is a 2DEG with a different phase-extraction method and controls the paper lacks; [46] supports the diode–anomalous-term link and points to [47] for the harmonic rule; [47] supports the conditions for an interferometric diode and not the strong "cannot arise"; [44] supports the field-free diode and the offset-correction kind, and proposes noncollinearity only as a hypothesis; [35] supports the p. 1 statement and reports stray fields as negligible for the wire; [48] gives an orbital route for applied fields, nothing on stray fields; [43] supports domain-dependent superconductivity, reports no 0–π switching and does not support noncollinear magnetisation at axial field (Medium confidence; its SM was unavailable). Record checks: 47 of 47 references matched on first author, year and title; [48] and [17] carry correction/erratum notices not read. The published versions of several references were not opened; arXiv versions were read (stated per source in Appendix B). In Phase 7 a fresh checker re-opened the sources behind the Major findings ([14], [21], [35], [41], [43], [44], [47]) and confirmed the statements attached to them; it also opened the benchmark sources named only in Phase 1 ([2] and Octavio et al. at abstract level, [19], [20], [27]), repeated the record checks of all 47 references (47 matches), and found that [20] already reports a continuous field tuning of φ0 in an InAs nanowire (see F-01) and that [19] reports Δφ0 above π/2, which is not a small value.

## 7. Methods

The interferometer design is sound for a relative phase but lacks a nonmagnetic control, a documented cross-talk calibration, error bars on Fig. 2c, and the I_SW polarity and threshold (Topic 1, 2). The gate protocol omits the compensating gate values (Topic 3). Replication is partial (Topic 4). The diode measurement is well designed with a disclosure gap (Topic 5). The simulation is a transparent, qualitative calculation that does not by itself test the attribution (Topic 6). Sample characterisation and availability are minor gaps (Topics 7, 8).

## 8. What would settle the open questions

1. The same interferometer protocol with the reference junction as the probed junction (target depleted), together with the cross-talk angle and its uncertainty, uncorrected maps and the I_SW polarity and threshold. This is the smallest set that would settle the absolute size of δφ0 and the junction origin. There is no Critical finding, so no smaller set is marked as sufficient.
2. The Fig. 4 simulation for device 2's orientation, with h_ex, Δ and α against V_BG and V_PG, and a φ0 calculated on the gated cross-section with an exchange direction taken from a measurement (M-1).
3. A measurement of the transverse exchange component of these EuS shells at axial field, or the phase measurement repeated with a transverse field (M-1).
4. V_TG and I_SW^R/I_SW^T along the gate scans; fixed-V_TG scans; devices of different known orientation (M-2).
5. The zero-field remanent phase bias at several gate settings, with hold times and write–read cycles (M-3).
6. The reference-junction supercurrent and the offset values at the diode settings (D-02).
7. Cross-section TEM or EDS of an etched junction and a nonmagnetic 20 nm Al junction (A-02, A-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: phase offset evolves continuously between saturated values | established |
| B-04: hysteresis and a remanent phase bias at zero field | established |
| B-05: a continuous, hysteretic anomalous phase shift | established |
| C-01: δφ0 from about 2π to ≲ π/2 with V_BG | established |
| C-04: gating reveals sensitivity to the transverse electronic structure | established in part |
| E-03: simulated α follows the measured gate dependence | established in part |
| E-04: Rashba coupling plays a central role | established in part |
| F-01: beyond discrete 0–π switching | established |
| F-02: a platform for programmable and tunable phase biases | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The target wire consists of a hexagonal InAs core, with epitaxial… | 1 | Supported | none | Medium |
| A-02 | Josephson junctions were defined by selectively removing approximately 100 nm of… | 1 | Partially Supported | Minor | Medium |
| A-03 | exhibits a superconducting window extending approximately between µ0 H∥ = ±110… | 1 | Supported | none | High |
| A-04 | The corresponding voltage positions are consistent with multiple Andreev reflections, yielding… | 1 | Supported | none | Medium |
| A-05 | The reduced superconducting gap and hysteretic subgap structure highlight the influence… | 2 | Partially Supported | Minor | Medium |
| B-01 | We extract the relative phase offset by fitting the oscillations to… | 1 | Partially Supported | Minor | Medium |
| B-02 | Repeating these measurements at different axial magnetic fields reveals shifts of… | 1 | Supported | none | Medium |
| B-03 | the phase offset evolves continuously between opposite saturated values | 2 | Supported | none | Medium |
| B-04 | The evolution is hysteretic, with distinct phase branches persisting at zero… | 2 | Supported | none | Medium |
| B-05 | Using a superconducting interferometer, we observe a continuous, hysteretic anomalous phase… | 2 | Supported | none | Medium |
| B-06 | in contrast to the abrupt 0–π transitions previously associated with discrete… | 2 | Supported | none | Medium |
| B-07 | The phase difference evolves continuously with the magnitude of the field… | 1 | Supported | none | Medium |
| B-08 | consistent with a gradual reconfiguration of the EuS magnetization and the… | 2 | Supported | none | Low |
| B-09 | The magnetic-field excursion thus acts as a write operation, setting a… | 2 | Partially Supported | Minor | Medium |
| B-10 | Taking the difference removes the arbitrary common phase offset, allowing us… | 1 | Supported | none | Medium |
| B-11 | Orbital effects arising from stray magnetic fields may also contribute to… | 1 | Partially Supported | Minor | Medium |
| C-01 | The phase excursion is strongly suppressed, from δφ0 ≈ 2π at… | 2 | Supported | none | Medium |
| C-02 | If we instead fix VBG to 10 V and decrease VPG… | 2 | Supported | none | Medium |
| C-03 | compensating with the target junction gate to maintain an approximately constant… | 1 | Partially Supported | Minor | Medium |
| C-04 | Electrostatic gating strongly modifies the magnitude of the phase response, revealing… | 2 | Partially Supported | Major | Medium |
| C-05 | Thus, both devices exhibit electrostatic control of the anomalous phase, although… | 1 | Partially Supported | Minor | Medium |
| C-06 | The contrasting plunger-gate responses can be understood in terms of the… | 2 | Unsupported | Major | Medium |
| D-01 | we observe nonreciprocal switching currents, yielding a superconducting diode efficiency of… | 2 | Supported | none | Medium |
| D-02 | it cannot arise from interference between two individually reciprocal junctions [47] | 2 | Partially Supported | Minor | Medium |
| D-03 | The independent observation of a field-free Josephson diode effect provides additional… | 2 | Partially Supported | Minor | Medium |
| D-04 | In spin–orbit-coupled Josephson junctions, such nonreciprocity is closely linked to anomalous… | 1 | Supported | none | Medium |
| E-01 | The calculated α exhibits contrasting responses to the two gate geometries:… | 2 | Supported | none | Medium |
| E-02 | Increasing the back-gate voltage shifts the states away from the Al… | 2 | Supported | none | Medium |
| E-03 | Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows… | 2 | Partially Supported | Major | Medium |
| E-04 | the calculated gate dependences of α and their correspondence with the… | 2 | Partially Supported | Major | Medium |
| E-05 | the anomalous phase shift increases in magnitude with both spin–orbit coupling… | 1 | Supported | none | Medium |
| E-06 | In this model, a finite exchange-field component along y, parallel to… | 1 | Supported | none | Medium |
| E-07 | Such a component could arise from local noncollinearity of the EuS… | 2 | Partially Supported | Major | Medium |
| E-08 | The anomalous phase is therefore sensitive to the electronic structure of… | 2 | Supported | none | Medium |
| E-09 | An exchange-field component along the spin–orbit axis then produces an electron–hole… | 1 | Supported | none | High |
| E-10 | The simulated geometry is scaled down for numerical efficiency, and the… | 1 | Supported | none | High |
| F-01 | Here, we go beyond discrete 0–π switching by demonstrating a continuously… | 2 | Supported | none | Medium |
| F-02 | Together, these results establish ferromagnetic hybrid nanowires as a platform for… | 2 | Partially Supported | Major | Medium |
## Appendix B: Sources

Access is the level reached in Phase 7; every source was read as an arXiv preprint or a publisher abstract page, not as the published full text. The record-level entries (Crossref and arXiv records of the same works, the erratum notices C-192 and C-194) are in `citations.json` with the access they reached.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yokoyama, Eto, Nazarov, Anomalous Josephson effect induced by spin-orbit interaction and Zeeman effect in semiconductor nanowires, Phys. Rev. B 89, 195407 (2014) [paper ref 14] | full text | confirmed |
| C-002 | Reinhardt et al., Link between supercurrent diode and anomalous Josephson effect revealed by gate-controlled interferometry, Nat. Commun. 15, 4413 (2024) [ref 21] | full text | confirmed |
| C-003 | Razmadze et al., Supercurrent reversal in ferromagnetic hybrid nanowire Josephson junctions, Phys. Rev. B 107, L081301 (2023) [ref 41] | full text | confirmed |
| C-004 | Nandi et al., Magnetic texture modulated superconductivity in superconductor/ferromagnet shells of semiconductor nanowires, arXiv:2601.22051 (2026) [ref 43]; main text and End Matter, no Supplemental Material available | full text | confirmed |
| C-005 | Telkamp, Zhao, Vaitiekėnas, Voltage-tunable field-free Josephson diode, arXiv:2508.12056 (v1; v2 is retitled) [ref 44]; both versions read | full text | confirmed |
| C-006 | Maiani et al., Nonsinusoidal current-phase relations in semiconductor–superconductor–ferromagnetic insulator devices, Phys. Rev. B 107, 245415 (2023) [ref 46] | full text | confirmed |
| C-007 | Seoane Souto, Leijnse, Schrade, Josephson diode effect in supercurrent interferometers, Phys. Rev. Lett. 129, 267702 (2022) [ref 47] | full text | confirmed |
| C-008 | Liu et al., Semiconductor–ferromagnetic insulator–superconductor nanowires: Stray field and exchange field, Nano Lett. 20, 456 (2020) [ref 35] | full text | confirmed |
| C-009 | Escribano, Prada, Oreg, Levy Yeyati, Tunable proximity effects and topological superconductivity in ferromagnetic hybrid nanowires, Phys. Rev. B 104, L041404 (2021) [ref 37] | full text | confirmed |
| C-010 | Davydova, Prembabu, Fu, Universal Josephson diode effect, Sci. Adv. 8, eabo0309 (2022) [ref 48]; the erratum was not opened (C-192) | full text | confirmed |
| C-011 | Golubov, Kupriyanov, Il'ichev, The current-phase relation in Josephson junctions, Rev. Mod. Phys. 76, 411 (2004) [ref 2; benchmark for P-25] | abstract | confirmed |
| C-012 | Mayer et al., Gate controlled anomalous phase shift in Al/InAs Josephson junctions, Nat. Commun. 11, 212 (2020) [ref 19; benchmark for P-23, P-26] | full text (relevant passages) | confirmed |
| C-013 | Antipov et al., Effects of gate-induced electric fields on semiconductor Majorana nanowires, Phys. Rev. X 8, 031041 (2018) [ref 27; benchmark for P-31] | abstract | confirmed |
| C-014 | Octavio, Tinkham, Blonder, Klapwijk, Subharmonic energy-gap structure in superconducting constrictions, Phys. Rev. B 27, 6739 (1983) [not in the paper's list; benchmark for P-34] | abstract | confirmed |
| C-015 | Strambini et al., A Josephson phase battery, Nat. Nanotechnol. 15, 656 (2020) [ref 20] | abstract | confirmed |
| C-131 | Escribano, Levy Yeyati, Oreg, Prada, Effects of the electrostatic environment on superlattice Majorana nanowires, Phys. Rev. B 100, 045301 (2019) [ref 30] | abstract | confirmed |

## Appendix C: Limits of this review

- No source was read as a published version in every case: arXiv versions were read for [14], [21], [35], [37], [41], [43], [44], [46], [47], [48]; the correction notice on [48] (doi:10.1126/sciadv.adk3281; the publisher page returned HTTP 403), the erratum record of [17] (doi:10.1038/nphys3898) and the Supplemental Material of [43] were not opened. The two APS benchmark sources (Golubov et al., Octavio et al.) were read at abstract level only. This is why the citation verification is partial.
- The EuS magnetisation, the cross-talk angle and the raw interference maps of the paper's devices were not available; every statement about them is from the paper's text and figures, read at the stated plot-reading uncertainty (about ±0.1π on phase axes; a number of readings were re-measured from the page images in Phase 7 and corrected, see 07_verification.md).
- Novelty was checked against the paper's references only; no independent literature search for earlier continuous-φ0 results was made.
- Order-of-magnitude estimates (the cross-talk, the ballistic Zeeman phase, the stray flux, the sign-agreement probability and the α exponent read from Fig. 7c) use stated assumptions and a few quantities from recollection (bulk Al gap about 0.18 meV), and are marked where used; they are not tests.
- The simulations were not rerun.
