# Review of "Suppression of laser damage in Th:CaF2 for solid-state nuclear clocks"

| | |
|---|---|
| Paper | arXiv:2612.38708v1 |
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

The paper reports that CaF2 crystals lose VUV transmission after irradiation at room temperature and lose much less when irradiated cold. That contrast is visible in the data, most clearly for the undoped crystals under the deuterium lamp, where the cooled ones received more energy than the warm one. The stronger wording does not follow yet. The spectra were taken after the crystals were moved to another instrument, one crystal per condition, with residual differences of about 0.1 in transmission. The non-removable loss is not shown to be in the bulk. No thorium-doped crystal was exposed to a laser. The most important reason for narrowing the claims is that the measurements cannot separate "no bulk damage while cold" from "little non-removable loss left after warm-up".

**In plain language.** A future kind of clock would shine ultraviolet light into a crystal for a long time, and the crystal can darken. The paper finds that keeping the crystal cold reduces the darkening. That is shown for light from a lamp, but not for laser light on the thorium-containing crystal the clock would use. Why cold helps is not tested.

## 2. What the paper establishes

- After lamp exposure at 300 K the doped crystal (B-02) and DC1 (C-01) lose much transmission.
- The same doped crystal lost much less after its earlier cold exposures (B-03), and showed no change beyond the error bars after them (B-01).
- On the cooled undoped crystals most of the loss came off with a solvent wipe, and it grew with time in vacuum more than with dose (C-02, C-03, C-04). The wipe is a useful control that changed the reading of the raw spectra.
- About 1 J from this lamp on this spot gave a large loss (C-08).
- UC crystals showed lower transmission after long 297 nm exposures, with the 87 kJ curve matching the 9.5 kJ one (D-04). The 110 K run stayed within uncertainty of the reference (D-03).
- The arithmetic on photon energies and on accumulation times is right (E-02, F-01), and cooling can suppress isomer quenching as cited (F-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Loss that survives a solvent wipe is read as lattice damage (A-01, C-05)

The isopropanol wipe separates removable from non-removable loss on the DC crystals. It was not reported for DT or the laser crystals, and it lowered DC4, which had shown no loss, by about 0.08 at 180 nm (Fig. 3). Beam-induced carbon layers are a known cause of optical loss on synchrotron optics and are removed with oxygen plasma or ozone (Yao-Leclerc et al., C-019, abstract only; the paper's [32]). Such a film on DC1 would look the same as bulk damage here. The paper's own argument, that DC1 lost most with the least absorbed energy, counts against condensation and not against a film made under illumination. UV/ozone cleaning, repolishing, surface analysis or annealing of DC1 would settle it.

#### I-2: The cold result is narrower than stated (C-06, C-07)

The contrast with 300 K is clear, and the doped-crystal spectra after 90 K and 183 K stay within the error bars of the reference (B-01). Three limits apply to the general wording. First, the resolution is about 0.1: at 183 K the doped crystal is 0.06 below the reference at 130 nm (0.14 against 0.20) and 0.12 above it at 160 nm (Fig. 2). Second, the cleaned cooled crystals lie 0.08–0.15 below the reference DC0, a different crystal; the paper suggests drift or residue and does not test it. DC4 before cleaning limits any loss to about 0.06 at 130 nm. Third, "183 K or below ... both doped and undoped" goes beyond Table I: undoped crystals were cold only at 80, 110 and 130 K, and nothing was measured below 80 K.

All spectra were also taken after transfer to another spectrometer. Defects that exist at low temperature and disappear on warming would not be seen, and a clock would operate with them present. The in situ transmission records that the paper says it took for the DC runs would help and are not shown. What the data support: much less post-irradiation loss after cold than after warm exposure.

#### I-3: The 297 nm loss is not shown to be damage in the laser spot (D-01, D-02)

The loss is real in the spectra: UC1 and UC2 each lose transmission between their own measurements (Fig. 4). The laser spot is about 100 µm and the spectrometer aperture 500 µm (Sec. II). With a probe filling the aperture, an opaque 100 µm spot could remove at most 4 % of the signal (about 16 % for a 100 µm by 500 µm slit image). Fig. 4 shows 25 % at 150 nm (0.56 against 0.75, each about ±0.05). This points to a probe no wider than about 200 µm, or to a loss that extends beyond the spot, such as a surface deposit. The paper says the probe size was not determined and that the average may underestimate local loss; it reports no cleaning of UC crystals.

"Comparable degradation" (abstract) compares losses of similar size at about 1 J of lamp light and about 10 kJ of laser light; Table I gives both. The 110 K laser run is within uncertainty of the reference (D-03), though a loss of about a third of the 300 K one would not be resolved. A transmission map with a probe smaller than the spot, before and after cleaning, would settle this.

#### I-4: The title covers a case that was not measured (F-05)

The only laser exposures (297 nm) were on undoped UC1 and UC2; the thorium-doped crystal saw only the deuterium lamp (Table I). Nothing was irradiated with 148.4 nm laser light. The narrower statement that stands: cooling reduced lamp-induced loss in one 232Th:CaF2 crystal and undoped CaF2, and 297 nm loss was smaller in undoped CaF2 at 110 K.

#### I-5: The H-center mechanism is not tested (E-04)

No F or H center, absorption band, luminescence or temperature onset is measured. With the paper's own 0.27 eV barrier and an assumed attempt rate of 10^13 /s, an H center at 183 K jumps of order 10^5 times a second. It may stay inside the spot, but that is confinement and not immobilization. For the 1 mm lamp spot the same estimate gives about 1.2 mm in 20 h even at 300 K, so it predicts only a weak contrast there; for the 100 µm laser spot it does predict one. The cited transport calculation is in a thesis that could not be opened (E-03). A temperature series with in situ color-center spectroscopy would test the idea.

## 4. Minor and cosmetic points

- A-03: the 0.04 % "upper bound" uses another material's typical value at 248 nm; the cited OptiGrade sheet was not found.
- A-02: deposited energies rest on unshown in situ data and count reflection loss as absorption.
- E-01: similar-looking loss under lamp and laser does not identify a common mechanism.
- E-03: cited transport calculation could not be checked.
- F-02: 1 J in weeks needs about 0.55 µW; at 1 nW it takes about 30 years. Lamp dose need not transfer to 148.4 nm laser dose.
- F-03: 196 K was not measured. A preprint the paper cites reports a minimum of the isomer yield near -80 °C (C-006), which is close to the proposed operating temperature and is not mentioned.
- The comb power is 200 µW in Sec. I and 100 µW in Sec. IV.
- UC1's "9.5 kJ" curve follows about 10.7 kJ in total (1.2 kJ, then 9.5 kJ).
- A 232Th crystal lacks the radioactive self-irradiation of a 229Th one; cold-crystal results may not carry over unchanged (reviewer's judgement).
- An earlier paper with overlapping authors, cited here for condensation, already states that cooling can mitigate VUV radiation damage (C-015).
- No data or code availability statement.

## 6. References

[13] (200 µW), [15], [18], [29], [37], [38] support their use; [13] does not match the 100 µW of Sec. IV. [17], [26], [35], [39] support in part. [23] and [27], which carry the barriers and the transport calculation, could not be read. Preprint versions were read for the journal articles. A correction is registered for [38] and was not read.

## 7. Methods

Sound: a cleaning control for the cooled DC crystals, a PMT calibrated against a power meter, more dose on the cold undoped crystals than on the warm one, and an explicit systematic uncertainty. Gaps: ex situ measurement after warm-up, one crystal per condition, a reference on a different crystal, unknown probe size for the laser data, no test for non-volatile films, in situ traces not shown, no defect spectroscopy.

## 8. What would settle the open questions

1. In situ transmission at temperature during and after irradiation, then after warm-up (I-2). The existing PMT traces are a start.
2. Transmission map of UC1 with a small probe, before and after UV/ozone cleaning (I-3, I-1).
3. Laser exposure of Th-doped crystals at several temperatures, ideally at 148.4 nm (I-4).
4. Color-center spectra and a temperature series between 183 and 300 K, including 196 K (I-5).
5. Repeats on several crystals with same-crystal reference spectra.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: what the cleaning test separates | established in part |
| B-01: no change at 90 K and 183 K in the doped crystal | established |
| B-03: cooling reduces degradation of 232Th:CaF2 | established |
| C-04: cooled-crystal loss was mostly surface contamination | established |
| C-05: non-removable loss at 300 K is lattice damage | established in part |
| C-06: cooling suppresses measurable bulk damage, 80–183 K | established in part |
| C-07: both materials protected at 183 K or below | established in part |
| C-08: about 1 J causes significant loss at 300 K | established |
| D-01: degradation under 297 nm light | established in part |
| D-02: laser damage comparable to lamp damage | established in part |
| D-03: 110 K laser exposure stays near the reference | established |
| F-05: title: laser damage suppressed in Th:CaF2 | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | what the cleaning test separates | 2 | Partially Supported | Major | Medium |
| A-02 | deposited energies | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | 0.04 % bound at 297 nm | 1 | Partially Supported | Minor | Medium |
| B-01 | no change at 90 K and 183 K in the doped crystal | 2 | Supported | none | Medium |
| B-02 | 300 K loss in the doped crystal | 1 | Supported | none | High |
| B-03 | cooling reduces degradation of 232Th:CaF2 | 2 | Supported | none | Medium |
| C-01 | DC1 loss at 300 K | 1 | Supported | none | High |
| C-02 | exposure duration, not dose | 1 | Supported | none | Medium |
| C-03 | recovery on cleaning | 1 | Supported | none | High |
| C-04 | cooled-crystal loss was mostly surface contamination | 2 | Supported | none | High |
| C-05 | non-removable loss at 300 K is lattice damage | 2 | Partially Supported | Major | Medium |
| C-06 | cooling suppresses measurable bulk damage, 80–183 K | 2 | Partially Supported | Major | Medium |
| C-07 | both materials protected at 183 K or below | 2 | Partially Supported | Major | High |
| C-08 | about 1 J causes significant loss at 300 K | 2 | Supported | none | Medium |
| D-01 | degradation under 297 nm light | 2 | Partially Supported | Major | Medium |
| D-02 | laser damage comparable to lamp damage | 2 | Partially Supported | Major | Medium |
| D-03 | 110 K laser exposure stays near the reference | 2 | Supported | none | Medium |
| D-04 | 87 kJ re-irradiation at 300 K | 1 | Supported | none | High |
| E-01 | one sub-bandgap mechanism for both sources | 2 | Unsupported | Minor | Medium |
| E-02 | multiphoton excitation negligible | 1 | Supported | none | High |
| E-03 | H-center migration from transport calculations | 2 | Cannot Evaluate | Minor | Low |
| E-04 | protection by immobilized H centers | 2 | Unsupported | Major | Medium |
| F-01 | time to 1 J | 1 | Supported | none | High |
| F-02 | long-run accumulation for weak probes | 2 | Partially Supported | Minor | High |
| F-03 | route to transparency near 196 K | 2 | Partially Supported | Minor | Medium |
| F-04 | cooling suppresses isomer quenching | 1 | Supported | none | High |
| F-05 | title: laser damage suppressed in Th:CaF2 | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al. (2024) | full_text | confirmed |
| C-002 | Ooi et al. (2026) | full_text | confirmed |
| C-003 | Toscani De Col et al. (2026) | full_text | confirmed |
| C-004 | Huang et al. (2026) | full_text | confirmed |
| C-005 | Morawetz et al. (2026) | full_text | confirmed |
| C-006 | Guan et al. (2026) | full_text | confirmed |
| C-007 | Higgins et al. (2025) | full_text | confirmed |
| C-008 | Schaden et al. (2025) | full_text | confirmed |
| C-009 | Guan et al. (2026) | full_text | confirmed |
| C-012 | Rix (2011) | none | unverified |
| C-013 | Schaden (2026) | metadata | unverified |
| C-014 | Letz and Parthier (arXiv:cond-mat/0607725) | full_text | corrected |
| C-015 | Guan et al. (2025) | full_text | confirmed |
| C-016 | Stellmer et al. (2015) | full_text | confirmed |
| C-019 | Yao-Leclerc et al. (2011) | abstract | corrected |
| C-020 | Corning (n.d.) | none | unverified |
| C-021 | Guesmi et al. (2025) | metadata | unverified |
| C-022 | Görling (2005) | metadata | unverified |
| C-023 | Joint Committee for Guides in Metrology (n.d.) | none | unverified |

## Appendix C: Limits of this review

- Not read: the two theses [23], [27] (hosts refused by the session's network policy), [25], the Corning sheet as cited, [21], [36] and several background references.
- Journal articles were read as arXiv preprints where a copy existed.
- The correction registered for [38] was not opened.
- The DOI of thesis [27] could not be confirmed in a registry.
- Plot values were read from 300 dpi crops to about ±0.01. No raw data are available.
- Jump-rate and geometry estimates rest on assumed values (attempt rate 10^13 /s, jump 0.27 nm, uniform probe).
