# Review of "Twist-angle-dependent quantum phase diagrams in twisted bilayer MoTe2"

| | |
|---|---|
| Paper | arXiv:2603.16412v2 |
| Notices on the paper | none found (arXiv, Crossref and publisher pages, 2027-01-02). A published version exists, Nature 659, 940 (2026), doi:10.1038/s41586-026-11274-0, titled "...in moiré bilayer MoTe2"; it was not reviewed |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport on fifteen twisted bilayer MoTe2 devices between 3.79° and 5.76° and describes a passage from fractional quantum anomalous Hall states, through integer Chern and correlated insulators, to superconductivity. The main sequence is shown by the data: fractional states at the smallest angle, their loss by 4.14°, the replacement of the quantum anomalous Hall insulator at filling one by a trivial insulator, and superconductivity in three devices at 5.67–5.76°. All eleven headline claims are supported. One needs reading with its caption: the integer Chern state at half filling (4.55–4.69°) is quantized only with a magnetic field of about 0.2 T, which an Extended Data caption states and the abstract does not. There are no Critical or Major findings. The Minor ones concern a null (no hysteresis above 5°) with no data shown, an onset angle for superconductivity not bracketed by low-temperature data, loosely determined gaps, and interpretive statements about pairing and quantum geometry that are not tested.

**In plain language.** Stacking two atom-thin crystals at a small twist changes how their electrons behave. The authors built a series of such stacks and measured how electrical resistance changes with the twist. The main pattern they describe is visible in the measurements, including superconductivity at the larger twists. One of the exotic states they name only appears cleanly when a small magnet is switched on.

## 2. What the paper establishes

- A fifteen-device twist series with per-device angle calibration that recomputes correctly (A-01, A-02).
- Fractional quantum anomalous Hall states at 3.79° with zero-field quantization, hysteresis and correct field dispersion (C-01), and transport signatures of a compressible composite Fermi liquid at half filling (C-02).
- Progressive loss of the fractional states with angle while ferromagnetism persists (C-03, C-05), and a zero-field integer plateau near filling 0.62 at 4.14° (C-06).
- At filling one, an integer anomalous Hall insulator at small angle, found only at finite displacement field near 4.55–4.69°, giving way to an activated trivial insulator (D-01, D-02, D-06, D-07, D-08).
- Superconductivity next to that insulator in three devices, with critical current and field suppression (E-01, E-11), Tc near 225 mK at 5.76° (E-03), a coherence length of about 44 nm in the clean limit (E-05, E-07), and no anomalous Hall signature in the normal state (E-13). None was seen at 5.18° (E-12).
- Symmetry-breaking C = 1 states at half filling for 4.55–4.69°, quantized in a field of about 0.2 T (C-04).
- A qualitative match to the twisted bilayer WSe2 phase diagram and a contrast with the 5.0° WSe2 device (F-01, F-02), and one twist series spanning the named phases (B-01, F-09).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- C-04 (Supported; a note on scope): at ν = 1/2 integer quantization needs about 0.2 T, and at B = 0 ρxx is about 20 kΩ (ED Fig. 4c,d). The paper states this in the ED Fig. 4 caption and the claim does not say "zero field". A 4.54° study reports such a state following the Středa slope to zero field, about 97% quantized at 10 mT [C-012].
- B-05: no field sweeps are shown above 5° to support "no signatures of magnetic hysteresis ... at any fillings".
- E-02: the onset "above approximately 5.6°" has no millikelvin data between 5.18° and 5.67°; the 5.49° map is at 1.6 K.
- B-06: the order in which layer-polarized insulators vanish cannot be checked from the maps.
- C-07: translation-symmetry breaking is a fair inference at ν = 1/2 and untested for the ν ≈ 0.62 state.
- D-03: the 3–4 K Curie temperature is shown for one of the three devices named.
- D-04, D-05, E-08: gaps come from narrow windows with no convention or error; 2 meV (caption) and 2.5 meV (text) are given for one fit; the drawn line in ED Fig. 8c implies about 3 meV against 2.5 meV stated.
- E-04: Bc ≈ 100 mT is where superconductivity is gone; the inset of Fig. 4f gives about 60 mT at low temperature, with no stated criterion.
- E-06: ξ/aM ≈ 12.5 (about 13 carrier spacings) does not by itself show tightly bound pairs; with the paper's band mass Tc/TF is about 6×10⁻⁴, though reconstruction may lower TF.
- E-09: over the superconducting point, T-linear resistivity holds only above about 2 K in the cut shown.
- A-03: the stated band model omits the pseudomagnetic term of the model its parameters come from.
- F-03, F-06, F-07, F-08, C-10: attributions to effective mass, a shared pairing mechanism, quantum geometry and competing orders are possibilities, not results.
- Cosmetic: Fig. 4a caption says "device 11 (5.76°)" (device 15); p. 6 says "ρxx and ρxx" for ρxx and ρxy; device 9 is 4.82° in the table and 4.83° in a caption; the Fig. 1 caption labels the ρxx panels d–i although they are d–f and j–l.

## 5. Concerns raised at intake

None: standard review.

## 6. References

Sixteen cited works were opened, and the record and landing page of the published version. Those for the comparisons with WSe2 (refs. 21–24, 46), small-angle MoTe2 (9, 16), theory (35, 40, 53), effective masses (55), related states (74, 75) support their use; ref. 56 gives 0.45 m0 where "~0.4" is written; ref. 59 supports the six parameters but its model has one more term; ref. 18 was read only as an abstract. Most were read as arXiv preprints. The record check reported notices on refs. 19, 46 and 47; the notice texts were not opened, and no verdict rests on a statement from them beyond F-04 (ref. 46).

## 7. Methods

Sound: twist calibration, replication of the large-angle superconductivity in three devices, and the quantization, hysteresis and Středa tests for the fractional states. Gaps: zero-field quantization of the half-filling state (not claimed in those words); no sweeps above 4.63°; unstated fit ranges, criteria, symmetrization procedure and electronic temperature; few devices between 4.8° and 5.6° with low-temperature data; data only on request apart from the published source data, and no code statement.

## 8. What would settle the open questions

1. Zero-field ρxx and ρxy at ν = 1/2 down to base temperature in devices 6–8.
2. A base-temperature map of device 12 (5.49°).
3. Field sweeps in devices 11–15 at base temperature.
4. A fit table for gaps, Tc and Bc with ranges, criteria and errors.
5. Quantum-oscillation density and mass near the superconductor, for Tc/TF.

There are no Critical or Major findings. Item 1 would show whether the half-filling state is also quantized at zero field.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: systematic twist series | established |
| B-01: valley-polarized to valley-degenerate evolution | established |
| C-01: FQAH states in the Jain sequence | established |
| C-02: signatures of an anomalous composite Fermi liquid | established |
| C-03: fractional phases suppressed with angle | established |
| C-04: symmetry-breaking Chern insulators at half filling | established |
| D-01: IQAH to trivial insulator at filling one | established |
| E-01: superconductivity beside the insulator | established |
| E-13: valley-degenerate superconductivity at large angle | established |
| F-01: phase diagram resembling WSe2 | established |
| F-09: unified twist-driven evolution | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fifteen-device twist series | 1 | Supported | none | High |
| A-02 | Twist-angle calibration | 1 | Supported | none | High |
| A-03 | Model parameters are quoted without one term of the source model | 1 | Partially Supported | Minor | Medium |
| A-04 | Calculated VHS position | 1 | Supported | none | Medium |
| B-01 | Evolution from valley-polarized to valley-degenerate regimes | 2 | Supported | none | Medium |
| B-02 | Agreement with earlier small-angle maps | 1 | Supported | none | Medium |
| B-03 | Layer-polarized insulators at small angle | 1 | Supported | none | Medium |
| B-04 | Trivial Mott and Wigner-crystal reading | 1 | Supported | none | Medium |
| B-05 | Absence of hysteresis above 5° is not shown | 2 | Unsupported | Minor | High |
| B-06 | Order in which layer-polarized insulators vanish | 2 | Partially Supported | Minor | Medium |
| B-07 | Shrinking low-filling insulating region | 1 | Supported | none | Medium |
| B-08 | Weakening with bandwidth | 1 | Supported | none | Medium |
| C-01 | FQAH states at small angle | 1 | Supported | none | High |
| C-02 | Signatures of an anomalous composite Fermi liquid | 2 | Supported | none | Medium |
| C-03 | Suppression of fractional states with angle | 2 | Supported | none | High |
| C-04 | Half-filling Chern state is stabilised by a field | 2 | Supported | none | Medium |
| C-05 | Ferromagnetism without FQAH at 4.14° | 2 | Supported | none | High |
| C-06 | Integer plateau near ν = 0.62 | 2 | Supported | none | High |
| C-07 | Translation-symmetry breaking is inferred, not probed | 2 | Partially Supported | Minor | Medium |
| C-08 | Agreement with quantum anomalous Hall crystal theory | 1 | Supported | none | Medium |
| C-09 | Non-Středa state near ν = 0.52 | 2 | Supported | none | Medium |
| C-10 | Common quantum-geometry origin | 2 | Unsupported | Minor | Medium |
| D-01 | IQAH to trivial insulator at filling one | 2 | Supported | none | High |
| D-02 | IQAH only at finite D at 4.55–4.69° | 2 | Supported | none | High |
| D-03 | Curie temperature at 4.55–4.69° | 1 | Partially Supported | Minor | High |
| D-04 | IQAH gap from three points | 1 | Partially Supported | Minor | Medium |
| D-05 | Trivial-insulator gap at 4.99° | 1 | Partially Supported | Minor | High |
| D-06 | IQAH onset near calculated VHS crossing | 1 | Supported | none | Medium |
| D-07 | VHS-enhanced interaction | 2 | Supported | none | Medium |
| D-08 | Agreement with calculated phase sequence | 1 | Supported | none | Medium |
| E-01 | Superconductivity next to the filling-one insulator | 2 | Supported | none | High |
| E-02 | The onset angle near 5.6° is not bracketed by data | 2 | Partially Supported | Minor | High |
| E-03 | Tc ≈ 225 mK | 1 | Supported | none | High |
| E-04 | Critical field criterion | 1 | Partially Supported | Minor | Medium |
| E-05 | Coherence length from the GL slope | 1 | Supported | none | Medium |
| E-06 | ξ/aM ≈ 12.5 does not show tightly bound pairs | 2 | Unsupported | Minor | Medium |
| E-07 | Clean limit | 1 | Supported | none | Medium |
| E-08 | Gap at 5.76° | 1 | Partially Supported | Minor | Medium |
| E-09 | T-linear resistivity in the normal state above the superconductor | 2 | Partially Supported | Minor | Medium |
| E-10 | T² resistivity away from the superconductor | 1 | Supported | none | Medium |
| E-11 | Replication in two more devices | 2 | Supported | none | High |
| E-12 | No superconductivity at 5.18° | 1 | Supported | none | High |
| E-13 | Valley-degenerate normal state at large angle | 2 | Supported | none | Medium |
| F-01 | Resemblance to tWSe2 | 2 | Supported | none | Medium |
| F-02 | Contrast with 5.0° tWSe2 | 1 | Supported | none | High |
| F-03 | Effective mass as the reason for stronger correlation | 2 | Partially Supported | Minor | Medium |
| F-04 | tWSe2 at small angle | 1 | Supported | none | High |
| F-05 | Two distinct superconductors | 2 | Supported | none | Medium |
| F-06 | Shared pairing mechanism | 3 | Unsupported | Minor | High |
| F-07 | Quantum-geometry explanation of suppression | 2 | Unsupported | Minor | Medium |
| F-08 | Why no superconductivity at intermediate angle | 2 | Unsupported | Minor | High |
| F-09 | One twist series spanning the phases | 2 | Supported | none | Medium |
| F-10 | Novelty of the twist series | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al., arXiv:2504.06972 | full_text | confirmed |
| C-002 | Xia et al., Nature 637, 833 | full_text | confirmed |
| C-003 | Guo et al., Nature 637, 839 | full_text | confirmed |
| C-004 | Xia et al., Nature 650, 585 | full_text | confirmed |
| C-005 | Guo et al., Nature 652, 622 | full_text | confirmed |
| C-006 | Sheng et al., PRL 133, 066601 | full_text | confirmed |
| C-007 | Knüppel et al., Nat. Commun. 16, 1959 | full_text | confirmed |
| C-008 | Stern and Fu, PRL 133, 246602 | full_text | confirmed |
| C-009 | Zhang et al., arXiv:2506.20392 | full_text | confirmed |
| C-010 | Fallahazad et al., PRL 116, 086601 | full_text | confirmed |
| C-011 | Mao et al., Commun. Phys. 7, 262 | full_text | confirmed |
| C-012 | Wu et al., Natl. Sci. Rev. (2026) | full_text | confirmed |
| C-013 | Liu et al., arXiv:2512.03622 | full_text | confirmed |
| C-014 | Xu et al., PRX 13, 031037 | full_text | confirmed |
| C-015 | Qiu et al., PRX 13, 041026 | full_text | confirmed |
| C-016 | Anderson et al., Nature 635, 590 | abstract | confirmed |
| C-017 | Published version of this paper, Nature 659, 940 (record and landing page) | abstract | confirmed |

## Appendix C: Limits of this review

- The published Nature version was not reviewed. Its source data (Figs. 1–4) could not be downloaded: the host is blocked by this session's network settings. The peer review file was deliberately not opened.
- All values from figures were read by eye from the rendered PDF (about ±5–10%); no raw data were available.
- Most cited works were read as arXiv preprints, in the passages relevant to the use made; ref. 18 only as an abstract. Other references, including refs. 1, 2, 8, 15, 31–34, 37–39, 41, 44, 45, 47–52 and 54, were checked for their records only, so statements the paper takes from them are unverified. For refs. 45 and 48 the DOIs first tried have no record; a title search finds both works.
- The novelty check was two web searches.
- Correction notices reported on refs. 19, 46 and 47 were not read.
