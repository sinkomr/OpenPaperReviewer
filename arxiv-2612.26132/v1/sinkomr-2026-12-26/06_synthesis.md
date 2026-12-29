# Review of "Ultrafast melting of charge-density-wave order and a transient metastable state in 4Hb-TaS2"

| | |
|---|---|
| Paper | arXiv:2612.26132v1 |
| Notices on the paper | none found (arXiv listing and Crossref record of the published version) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Verification | Phase 7 by a separate agent; log in 07_verification.md |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses time-resolved photoemission on the correlated-layer surface of 4Hb-TaS2 to follow a near-Fermi-level feature after a laser pulse. It establishes a narrow feature just above the Fermi level, and shows that pulses rapidly change that spectrum, launch the charge-density-wave amplitude mode, and above roughly 1.2–1.4 mJ/cm² leave excess occupied weight for tens of picoseconds. Two readings go further than the data. The fitted gap does not shrink to zero: the lower of two peaks stops being resolved while the upper one stays where it was. And the long-delay signal is not separated from heating or from a change that is already present before the pump arrives, so a distinct metastable state, and a role for layer stacking in its lifetime, are not shown. The single most important reason is that the reference spectrum at −5 ps itself changes with fluence and no control tests heating under the measurement's own repetition rate.

**In plain language.** A short laser flash disturbs the ordered pattern of electrons and atoms in this layered crystal, and the measurements show that clearly. They also show some change lasting tens of trillionths of a second. They do not show that this is a new state of matter rather than, for example, the crystal still being warm. They also do not show why it fades faster than in a related material.

## 2. What the paper establishes

- A narrow feature lies slightly above the Fermi level on the T termination in pumped spectra (A-01), with a rising upper branch about 0.2 eV above it after pumping, consistent with a CDW-related band structure (A-02); the probe photon energy sees the T termination (A-03).
- Fitted peak values at early delays match the text (B-03, B-04).
- At 1.2 mJ/cm² the two features become one broad structure, and this holds for two momentum windows (B-05); both filling and narrowing are visible (B-06).
- Coherent phonons at 1.8, 2.4 and 3.3 THz match 4Hb Raman data (C-04). The 2.4 THz mode softens, broadens and weakens with fluence (C-05), and the frequency trend survives different analysis methods (C-07). The overall dynamics are consistent with a displacive response as worded (C-01).
- Excess occupied weight from the Fermi level to −0.2 eV, relative to −5 ps, is present at 25 ps, after most carriers above the Fermi level have decayed (D-01, D-03).
- Methods done well: the pump fluence definition and its uncertainty (supplement III), the momentum-window test (S6, S7), and the phonon analysis cross-check are shown explicitly; the paper states several limits of its own interpretation.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The gap closing is a loss of the lower peak, not a gap going to zero (B-01)

The two fitted peaks are 0.21 eV apart at about 1.04 mJ/cm² and 0.175 eV apart at 1.41, with errors near 0.005 eV. At 1.48 the value is zero, with no uncertainty, and the one remaining peak sits at the upper peak's energy, about 0.245 eV (Fig. 3(a,b)). Two peaks are also no longer fitted at 0.8 mJ/cm² from 0.2 ps (Fig. 2(b)), where the paper attributes this to decay of the upper feature's population. The data show that the lower feature can no longer be resolved at 0.1 ps above about 1.45 mJ/cm². A stated fit model with a detection limit for the second peak would settle it.

#### I-2: The long-delay signal is not shown to be a metastable state (D-02)

Excess weight at 25 ps is real relative to −5 ps (D-01). The paper itself says no single observable identifies a hidden-state analogue and uses "metastable" operationally (pp. 3–4), yet the abstract and summary say a metastable state is identified. The −5 ps spectra themselves change shape with fluence: intensity at −0.2 eV relative to that at −0.03 eV goes from about 1.0 to 2.0 (read from the figure), and the sharp step seen at low fluence is gone. This is 8 µs after the previous pulse and is not discussed. Lattice heating, which by a rough estimate with assumed absorption and depth could reach order 100 K, is not tested. A slow decay alone does not make a metastable state. Pump-blocked references, a repetition-rate series and comparison with warm equilibrium spectra would settle it.

![EDCs at −5 and 5 ps for rising fluence](figures/fig3c.png)

*Compare the black (−5 ps) curves at the bottom and the top: the flat spectrum with a sharp step becomes a sloping one. From Fig. 3(c) of Gu et al., arXiv:2612.26132v1; cropped from the authors' figure, otherwise unchanged.*

#### I-3: Interrupted stacking is not isolated as the cause of the shorter lifetime (E-01, E-02)

The comparison is between two materials that differ in more than stacking: the T layers of 4Hb-TaS2 give a large part of their flat-band electron to the neighbouring layers, unlike bulk 1T-TaS2. The paper names H-layer relaxation channels but not this difference in ground state. No sample varies the interlayer environment alone, so the statement about its influence rests on this contrast. A comparison of T-layer systems that differ only in stacking would be needed.

#### I-4: The bulk 1T-TaS2 benchmark does not test heating (E-03)

The bulk crystal was written for 1 s and then measured with the pump blocked (Fig. S10). Heating under continuous 125 kHz pumping, the effect at issue, is absent during that measurement. The initial spectrum also peaks near −0.06 eV (with only a shoulder near −0.2 eV), while published work places the low-temperature flat band near −0.2 eV behind a gap. So the test does not disfavor heating as the cause of the short lifetime in 4Hb-TaS2.

## 4. Minor and cosmetic points

- A-04: the 7 eV peak is far wider than 0.26 meV, so "resolution-limited" is not shown.
- A-05: the 0.07 eV peak in the divided 200 K spectrum sits at the noise onset and is absent from Fig. S8(c).
- A-01: the position above the Fermi level has no uncertainty, and pumping may shift it.
- A-06: nearly complete charge transfer agrees with the cited ARPES; the band-edge position at elevated temperature is only suggested.
- C-02: a gap loss at the 113 fs resolution gives only an upper limit, so the timescale does not select a displacive mechanism; the amplitude mode remains compatible with it (C-01).
- D-01: the −5 ps reference changes with fluence, which the paper does not discuss.
- B-02: Fc lines differ between panels (about 1.27 to 1.44 mJ/cm²).
- C-03: reference [36] concerns Rb-intercalated 1T-TaS2 as far as its abstract shows.
- C-06, D-04: the suppression and the enhancement are gradual and start well below Fc.
- C-08: damping and amplitude differ between analysis windows.
- D-05: the fast decay is not shown to be CDW-order recovery.
- D-06: τslow of about 50 ps comes from 20 ps of data; a two-component fit appears at 1.27 mJ/cm², below Fc, against the caption.
- E-04: a single 25 ps energy offset limits what can be said about charge-transfer shifts.
- E-05: the resemblance to the bulk hidden state is not specified.
- E-06: [19] attributes hidden-state stability to topological protection, not stacking.
- E-07: the domain picture has no real-space data.
- E-08 (cosmetic): a "less than 10%" figure is referred to but not quoted before, and no scan data are shown.
- The text points to the top panel of Fig. 4(c) for amplitude; it is the bottom panel.

## 6. References

All 45 records match; correction notices exist for [1], [13], [18] and [22]. [22], [25], [29], [31], [32] and [43] support their use or do so in the main. [22] describes the charge transfer as almost complete. [36] supports its sentence only in part, and [19] supports the long lifetime but not the stacking attribution. [30] gave no frequencies in its abstract. Other references were checked for record only; [16], [24], [35], [38] and [42] were not read.

## 7. Methods

- Energy reference under pumping: openly described, but negative-delay spectra vary with fluence.
- EDC fitting: window test sound; fit model and component rule not given.
- Phonons: frequencies robust; damping and amplitude window dependent.
- Lifetimes: delay range too short for the fitted slow time.
- Heating control: the bulk benchmark does not probe pumping conditions.
- Fluence calibration: sound.
- Replication and data availability: not stated.

## 8. What would settle the open questions

1. Pump-blocked and −5 ps spectra interleaved across fluence, and a repetition-rate series (smallest set with item 2 for the metastability question).
2. Equilibrium spectra at raised temperatures compared with the 5–25 ps spectra.
3. Unoccupied intensity and fitted gap against delay; longer delays.
4. A stated two-peak fit with detection limit above Fc.
5. A T-layer comparison that varies stacking without changing band filling.
6. Stroboscopic test of bulk 1T-TaS2 under the 4Hb pumping conditions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: narrow feature slightly above EF | established |
| A-02: band edge of a CDW-gapped dispersion | established |
| B-01: fitted gap indistinguishable from zero | established in part |
| C-01: ultrafast suppression, consistent with displacive response | established |
| D-01: enhanced weight persists after hot carriers decay | established |
| D-02: transient metastable state | established in part |
| E-01: lifetime contrast and stacking | established in part |
| E-02: interlayer influence; platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Narrow feature slightly above EF | 2 | Supported | none | Medium |
| A-02 | Feature is band edge of CDW-gapped dispersion | 2 | Supported | none | Medium |
| A-03 | 6 eV selectively probes T termination | 1 | Supported | none | High |
| A-04 | 4.5 K peak is resolution limited | 1 | Unsupported | Minor | Medium |
| A-05 | 200 K FD division reveals 0.07 eV peak | 1 | Unsupported | Minor | Medium |
| A-06 | Band edge above EF; nearly complete charge transfer | 2 | Partially Supported | Minor | Medium |
| B-01 | Fitted gap becomes indistinguishable from zero | 2 | Partially Supported | Major | High |
| B-02 | Fc about 1.4 mJ/cm² | 1 | Partially Supported | Minor | High |
| B-03 | Band edge and gap values | 1 | Supported | none | Medium |
| B-04 | Feature shifts and gap narrows at 0.15 ps | 1 | Supported | none | Medium |
| B-05 | Suppression and near-closing at 1.2 mJ/cm² | 2 | Supported | none | Medium |
| B-06 | Gap filling and shrinkage both involved | 2 | Supported | none | Medium |
| C-01 | Ultrafast suppression with displacive dynamics | 2 | Supported | none | Medium |
| C-02 | Rapid loss is characteristic of displacive excitation | 2 | Partially Supported | Minor | Medium |
| C-03 | e-ph-driven CDW as in bulk 1T-TaS2 | 2 | Partially Supported | Minor | Medium |
| C-04 | Three phonon modes matching Raman | 1 | Supported | none | High |
| C-05 | Mode softens continuously, broadens, is suppressed | 1 | Supported | none | Medium |
| C-06 | Oscillations suppressed as F exceeds Fc | 1 | Partially Supported | Minor | High |
| C-07 | Downward frequency trend not a windowing artifact | 1 | Supported | none | High |
| C-08 | Analyses quantitatively consistent | 1 | Partially Supported | Minor | High |
| D-01 | Enhanced weight persists after hot carriers decay | 2 | Supported | none | Medium |
| D-02 | A transient metastable state is identified | 2 | Partially Supported | Major | Medium |
| D-03 | Occupied weight from EF to −0.2 eV persists 25 ps | 1 | Supported | none | Medium |
| D-04 | Enhancement emerges for F above Fc | 1 | Partially Supported | Minor | High |
| D-05 | Fast recovery is CDW order recovery | 2 | Partially Supported | Minor | Medium |
| D-06 | Slow lifetime about 50 ps | 2 | Partially Supported | Minor | Medium |
| E-01 | Shorter lifetime consistent with interrupted stacking | 2 | Partially Supported | Major | Medium |
| E-02 | Influence of environment; platform for control | 2 | Partially Supported | Major | Medium |
| E-03 | Benchmark disfavors heating as sole cause | 2 | Unsupported | Major | High |
| E-04 | SPV-corrected shifts disfavor charge transfer | 2 | Unsupported | Minor | Medium |
| E-05 | Occupied-state reconstruction resembles bulk hidden state | 2 | Unsupported | Minor | Medium |
| E-06 | Bulk hidden state relies on stacking order | 1 | Partially Supported | Minor | Medium |
| E-07 | Fast and slow components: domain picture | 2 | Cannot Evaluate | Minor | Low |
| E-08 | Fluence reproducibility under 10% | 1 | Cannot Evaluate | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hellmann et al., Time-domain classification of charge-density-wave insulators, Nat. Commun. 3, 1069 (2012) | abstract | confirmed |
| C-002 | Date et al., Charge transfer empties the flat band in 4Hb-TaS2, except at the surface, Commun. Phys. 9, 61 (2026) | full_text (preprint) | confirmed |
| C-003 | Almoalem et al., Charge transfer and spin-valley locking in 4Hb-TaS2, npj Quantum Mater. 9, 36 (2024) | full_text (preprint) | confirmed |
| C-004 | Bang et al., Charge-ordered phases in the hole-doped triangular Mott insulator 4Hb-TaS2, Phys. Rev. B 109, 195170 (2024) | full_text (preprint) | confirmed |
| C-005 | Nakashizu et al., Raman study of charge-density-wave excitations in 4Hb-TaS2, Phys. Rev. B 29, 3090 (1984) | abstract | confirmed |
| C-006 | Maklar et al., Coherent light control of a metastable hidden state, Sci. Adv. 9, eadi4661 (2023) | full_text (preprint) | confirmed |
| C-007 | Zeiger et al., Theory for displacive excitation of coherent phonons, Phys. Rev. B 45, 768 (1992) | abstract | confirmed |
| C-008 | Stojchevska et al., Ultrafast switching to a stable hidden quantum state in an electronic crystal, Science 344, 177 (2014) | full_text (preprint) | confirmed |
| C-009 | Vaskivskyi et al., Controlling the metal-to-insulator relaxation of the metastable hidden quantum state in 1T-TaS2, Sci. Adv. 1, e1500168 (2015) | full_text | confirmed |
| C-010 | Stahl et al., Collapse of layer dimerization in the photo-induced hidden state of 1T-TaS2, Nat. Commun. 11, 1247 (2020) | full_text | confirmed |
| C-011 | Wang et al., Band insulator to Mott insulator transition in 1T-TaS2, Nat. Commun. 11, 4215 (2020) | full_text (preprint arXiv:2008.11001) | confirmed |
| C-012 | Ma et al., A metallic mosaic phase and the origin of Mott-insulating state in 1T-TaS2, Nat. Commun. 7, 10956 (2016) | full_text | confirmed |
| C-013 | Kumar Nayak et al., First-order quantum phase transition in the hybrid metal-Mott insulator transition metal dichalcogenide 4Hb-TaS2, PNAS 120, e2304274120 (2023) | full_text | confirmed |
| C-014 | Rossnagel, J. Phys.: Condens. Matter 23, 213001 (2011) [16] | metadata | unverified |
| C-015 | Crippa et al., Nat. Commun. 15, 1357 (2024) [24] | metadata | unverified |
| C-016 | Liu, Phys. Rev. B 79, 220515 (2009) [35] | metadata | unverified |
| C-017 | Vogelgesang et al., Nat. Phys. 14, 184 (2017) [38] | metadata | unverified |
| C-018 | Cheng et al., Nat. Phys. 20, 54 (2024) [42] | metadata | unverified |

## Appendix C: Limits of this review

- The supplement is that of the published version (Chin. Phys. Lett. 43, 090707), dated August 2026; the published main text was not compared with arXiv v1.
- No raw data; values were read from figures, partly from vector graphics.
- Several references were read as preprints or abstracts; publisher pages for some journals were unavailable.
- The heating estimate uses assumed absorption, depth and heat capacity and is not a measurement.
- Items marked unverified judgement in the checklist have no outside benchmark.
- Novelty was not exhaustively searched; a web search found no other time-resolved photoemission study of 4Hb-TaS2, which is not proof that none exists.
