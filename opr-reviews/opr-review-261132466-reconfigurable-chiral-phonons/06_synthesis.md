# Review of "Reconfigurable Chiral Phonons and Their Selection in Asymmetrically Stacked Graphene Moiré Superlattices"

| | |
|---|---|
| Paper | arXiv:2611.32466, v1 (24 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports helicity-resolved Raman spectroscopy of twisted graphene stacks made of two Bernal blocks with twist angles of 8–13°. Its core observation holds well. In stacks with unequal blocks (for example 2 layers on 1), the interlayer shear (C) mode, and weakly the G mode, scatter with different strengths in the two cross-circular configurations. Equal-block stacks show no such difference. The sign of this degree of circular polarization (DoCP) flips between mirror-related and upside-down stacks, and excitation energy and twist angle tune it over about −1 to +0.9. The Raman-tensor explanation (a tensor element allowed by the missing C2 symmetry, plus resonance-induced phases) is algebraically correct and agrees with the energy and angle dependence. Three things hold only in a narrower form: the gate result (one device, one sweep, "reversible" not shown, compared with a calculation at a different twist angle and photon energy); the claim that opposite twist senses give opposite DoCP at every energy; and the framing as "generating and controlling chiral phonons". The single biggest limit of this review is that all Methods and Supplementary Materials, including the twist-angle and twist-sense determination and the set-up calibration, were not available.

**In plain language.** When circularly polarized light scatters off certain twisted graphene stacks, it creates lattice vibrations of one rotation sense more readily than the other. The authors show that this happens only when the two twisted pieces have different thicknesses, that mirror-image stacks give the opposite preference, and that the preference can be dialled from almost all one sense to almost all the other by choosing the laser colour and twist angle. A gate voltage also changes it in one device, though whether this is reversible and exactly why is less firmly shown.

## 2. What the paper establishes

- **The chirality-dependent Raman response and its symmetry origin.** t(2+2)LG shows equal σ+σ− and σ−σ+ intensities, t(2+1)LG does not (B-02), with DoCP 0.70 for C2,1 and −0.17 for G at 2.33 eV (B-03). The symmetric stack is a built-in control measured with the same optics. The Raman-tensor algebra (Eqs. 2–3) was recomputed independently and is correct (C-01, C-02): DoCP = 2 Im(ce*)/(|c|²+|e|²), zero for D3.
- **Sign set by stacking geometry.** Three 12.5° samples give −0.69 (CCW), 0.70 (CW) and −0.71 (t(1+2)LG-CW) (B-04). The σv(x-z) symmetry argument is sound (B-06), and the abstract's statement that twist sense or stacking order inverts the DoCP is supported (B-08).
- **Mechanism.** C2 breaking is necessary, and resonance-dependent relative phases set the size and sign of the DoCP (C-04). This is consistent with the strong excitation-energy dependence (D-02, D-05). It is also consistent with a systematic blueshift of the DoCP profile with twist angle: maxima at ≈2.18, 2.28 and 2.41 eV and minima at ≈2.47, 2.60 and 2.71 eV for 11.0°, 12.0° and 13.2° (D-07). A tight-binding calculation reproduces the main extremum positions at 13.2° (D-08, in part).
- **Range of tuning.** C2,1 in one sample (11.0°) spans −0.90 to +0.88 with excitation energy alone; across modes and samples the DoCP spans about −1.0 to +0.9 (D-06, D-09).
- **Gate dependence.** In one device the DoCP changes smoothly from −0.9 to +0.5 over ±40 V (E-03), and the general mechanism of gate-induced layer asymmetry in twisted graphene is supported by the cited literature (E-01).
- **Sound practice.** Raw spectra are shown beside the DoCP spectra, so the noise floor (about ±0.05) is visible. Stokes and anti-Stokes agree. Error bars from several sites are shown for the energy and angle series. The paper also includes a calculation that could have disagreed with the data (Fig. 5b2).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**Gate modulation: reversibility and mechanism (E-06, E-05).** The abstract's "substantial and reversible in situ modulation" by "gate-induced interlayer potential redistribution" rests on one device and one trace (Fig. 5e, 5f1). No backward sweep or cycling is shown, so "reversible" is asserted. The mechanism rests on a calculation for 13.2° and 2.32 eV, while the device is 8.0° measured at 1.58 eV. The two are matched only by similar zero-field DoCP (Fig. S9, not supplied). The paper's own Fig. 5b1 shows that one DoCP value occurs at several excitation energies with different slopes, so this match does not establish an equivalent resonance regime. The gate also dopes the stack, which the paper itself invokes for the frequency shift (E-04, [C-009]); the calculation includes only the Stark term, so doping is not separated from potential redistribution [C-008]. Narrower statement that stands: back-gating substantially changes the C2,1 DoCP in situ, consistent with gate-induced layer asymmetry. Would resolve: forward and backward sweeps; the calculation for the measured structure (8.0°, 1.58 eV).

**Framing as generating and controlling chiral phonons (F-01).** The data establish that asymmetric stacks make the Raman process favour one phonon chirality over the other, and that this selectivity can be tuned. Helicity-selective creation of ±1 phonons happens in any threefold-symmetric graphene stack (the selection rule). What is specific here is the unequal efficiency, which the title's "selection" describes. Phonon angular momentum or net chirality is not measured. Narrower statement that stands: a platform for designing and tuning the chirality selectivity of Raman scattering. Would resolve: rewording, or a measurement of net phonon angular momentum.

**Twist-angle and twist-sense determination not available (A-06).** The sign-reversal and angle-tuning arguments depend on the CW/CCW, t(2+1)/t(1+2) labels and on the angles to 0.1°, all of which are determined in Methods that were not supplied. The internal consistency of the labels is good (B-04, D-07), so this is a gap in what could be checked rather than a sign of error. Would resolve: the Methods with angle uncertainties.

## 4. Minor and cosmetic points

- B-01: only cross-circular spectra are shown; co-circular spectra, the actual selection-rule test, are not.
- B-05, D-04: CW/CCW DoCP are not nearly opposite at several energies beyond the error bars (C4,1 at 2.33 eV ≈0.0 vs ≈−0.35; C3,2 at 2.28 eV ≈−0.35 vs ≈+0.05; C4,2 at 2.41 eV ≈−0.35 vs ≈+0.1). A twist-angle mismatch within pairs is a plausible cause the paper does not discuss.
- B-07: "t(m+n)LG-CW and t(n+m)LG-CCW ... exhibit identical DoCP" is a deduction, not a measurement.
- C-03: ref. [43] is on twisted bilayer graphene and does not address C2,1 in t(2+1)LG [C-002]; the paper's own Fig. 4 and ref. [24] are better support.
- C-06: the small G-mode DoCP is attributed to |e| ≪ |c| without a computed G tensor; a small relative phase would do the same.
- C-05, D-01: rest on supplementary figures not supplied.
- D-03: the text says C4,3 DoCP goes "to nearly unity"; Fig. 4d6 shows ≈ −0.95 for the CW sample (cosmetic).
- D-08: the tight-binding curve matches the extremum positions but not the magnitudes or the edges of the energy range; method and parameters not given.
- E-02: the mapping from Vg to the calculated layer potentials is not given.
- E-04: the frequency-shift interpretation relies on a MoS2 ionic-gating study [C-009].
- F-02: "implications for optoelectronic and quantum technologies" is too vague to test.
- A-02: ref. [38] concerns MoS2, not graphene (cosmetic) [C-006].
- No uncertainties on values quoted in the text; laser power, spot size and spectral resolution not stated in the main text.
- Ref. [36] has a malformed DOI string and no volume or pages.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Nine references were examined; four in full text ([24], [37], [48], [49]) and five at abstract level ([31], [38], [39], [43], [50]). Two further sources ([40], [41]) were read at abstract level for complex Raman tensors. Supports: [24] (C-mode assignment, linear chain model, resonance of C modes), [31] (PAM selection rule), [37] (D3/C3), [39] (Raman tensor tabulation; entries not compared), [48] and [49] (gate-induced layer asymmetry), [40] and [41] (complex tensor elements). Supports in part: [43] (twisted bilayer, not t(2+1)LG), [38] (MoS2), [50] (MoS2 ionic gating). None contradicts its use. All 49 references with identifiers have matching records, with no notices.

## 7. Methods

- HRRS design is sound, with strong internal controls (null stack, mirror samples, Stokes/anti-Stokes). Calibration at each wavelength and co-circular spectra are not shown (Topic 1).
- Sample characterization (angles, senses, homogeneity) is entirely in missing Methods (Topic 2).
- DoCP processing is transparent through DoCP spectra and raw data, but the intensity definition is not stated (Topic 3).
- Replication: one sample per configuration; within-sample error bars underestimate between-sample scatter (Topic 4).
- Calculations: a genuine test for the DoCP–Eex profile, but a mismatched case for the gate (Topic 5).
- Gate protocol: single sweep (Topic 6).
- Availability: no data or code statement; supplement not posted (Topic 7).

## 8. What would settle the open questions

1. Forward and backward (and repeated) gate sweeps of the C2,1 DoCP in the t(1+2)LG-CCW device (E-06). *Smallest set for the Major findings, with item 2.*
2. The gate calculation for the measured structure (8.0°, 1.58 eV), or at several energies for 13.2° (E-05).
3. The Supplementary Materials: twist-angle and twist-sense determination with uncertainties (A-06), Fig. S1 at each laser line (A-01), Figs. S3–S9.
4. Co-circular spectra for representative twisted samples (B-01).
5. Independent twist-angle measurement of each CW/CCW pair to explain the deviations in Fig. 4d (D-04, B-05).
6. A t(1+2)LG-CCW sample at 12.5° to test B-07.
7. Computed G-mode tensor elements (C-06).
8. Rewording of "generating and controlling chiral phonons" to the selection that is measured, or a direct measurement of phonon angular momentum (F-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: asymmetric stacks show unequal cross-circular intensities, symmetric do not | established |
| B-03: DoCP 0.70 (C2,1), −0.17 (G) at 2.33 eV | established |
| B-04: sign reversal CW vs CCW and t(2+1) vs t(1+2) | established |
| B-08: reversing twist sense or stacking order inverts DoCP via spatial transformations | established |
| C-04: response due to C2 breaking plus vHS resonance | established |
| D-09: nearly full-range DoCP control, −1 to 1, by Eex and θ | established |
| E-06: gate gives substantial and reversible modulation via interlayer potential redistribution | established in part |
| F-01: platform for generating and controlling chiral phonons | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 1LG check validates set-up | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | consistent with prior report [38] | 1 | Partially Supported | Cosmetic | Medium |
| A-03 | peaks are C2,1 and G | 1 | Supported | none | High |
| A-04 | D3 vs C3 symmetry | 1 | Supported | none | High |
| A-05 | C2,1 localized in 2LG | 1 | Supported | none | High |
| A-06 | twist angles and senses of samples | 2 | Cannot Evaluate | Major | Medium |
| B-01 | modes seen in cross-circular configurations | 1 | Partially Supported | Minor | High |
| B-02 | equal in t(2+2)LG, unequal in t(2+1)LG | 2 | Supported | none | High |
| B-03 | DoCP 0.70 and −0.17 | 2 | Supported | none | High |
| B-04 | CW/CCW and t(1+2) sign reversal | 2 | Supported | none | High |
| B-05 | inversion for n = 3, 4 | 2 | Partially Supported | Minor | Medium |
| B-06 | σv relation implies reversal | 1 | Supported | none | High |
| B-07 | t(m+n)CW = t(n+m)CCW | 2 | Partially Supported | Minor | Medium |
| B-08 | twist sense / stacking order inverts DoCP | 2 | Supported | none | Medium |
| C-01 | Eq. 3 intensities and DoCP | 1 | Supported | none | High |
| C-02 | C2 breaking adds tensor elements | 1 | Supported | none | High |
| C-03 | [43] shows C2,1 resonance at 2.33 eV | 2 | Partially Supported | Minor | Medium |
| C-04 | C2 breaking plus vHS resonance | 2 | Supported | none | Medium |
| C-05 | G modes keep intralayer pattern | 2 | Cannot Evaluate | Minor | Medium |
| C-06 | |e| ≪ |c| explains small G DoCP | 2 | Partially Supported | Minor | Medium |
| D-01 | 30× intensity change | 1 | Cannot Evaluate | Minor | Medium |
| D-02 | DoCP ~0 at 2.18 eV, 0.70 at 2.33 eV | 1 | Supported | none | High |
| D-03 | t(4+1)LG mode behaviour | 1 | Partially Supported | Cosmetic | High |
| D-04 | CW/CCW nearly opposite at each energy | 2 | Partially Supported | Minor | Medium |
| D-05 | Eex reshapes tensor magnitudes and phases | 2 | Supported | none | Medium |
| D-06 | −0.90 to 0.54 from 11.0° to 13.2° | 2 | Supported | none | High |
| D-07 | blueshift tracks vHS | 2 | Supported | none | Medium |
| D-08 | tight-binding agrees well | 2 | Partially Supported | Minor | Medium |
| D-09 | nearly full-range control −1 to 1 | 2 | Supported | none | High |
| E-01 | incomplete screening, layer potentials | 1 | Supported | none | High |
| E-02 | calculated band shift splits vHS | 2 | Partially Supported | Minor | Medium |
| E-03 | DoCP −0.9 to 0.5 with gate | 2 | Supported | none | Medium |
| E-04 | frequency shift from doping | 1 | Partially Supported | Minor | Medium |
| E-05 | calculation agrees in analogous regime | 2 | Partially Supported | Major | Medium |
| E-06 | substantial and reversible gate modulation | 2 | Partially Supported | Major | Medium |
| F-01 | platform for generating and controlling chiral phonons | 2 | Partially Supported | Major | Medium |
| F-02 | implications for technologies | 1 | Unsupported | Minor | High |

Counts: 18 Supported, 14 Partially Supported, 1 Unsupported, 0 Contradicted, 4 Cannot Evaluate (37 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wu et al., Nat. Commun. 5, 5309 (2014) [24] | full_text | confirmed |
| C-002 | Carozo et al., PRB 88, 085401 (2013) [43] | abstract | confirmed |
| C-003 | Loudon, Adv. Phys. 13, 423 (1964) [39] | abstract | confirmed |
| C-004 | Tatsumi et al., PRB 97, 195444 (2018) [31] | abstract | confirmed |
| C-005 | Wu et al., ACS Nano 9, 7440 (2015) [37] | full_text | confirmed |
| C-006 | Drapcho et al., PRB 95, 165417 (2017) [38] | abstract | confirmed |
| C-007 | Moon et al., PRB 90, 155427 (2014) [48] | full_text | confirmed |
| C-008 | Zhang et al., Nat. Commun. 15, 3737 (2024) [49] | full_text | confirmed |
| C-009 | Zhang et al., ACS AMI 12, 46900 (2020) [50] | abstract | confirmed |
| C-010 | Pimenta et al., PCCP 23, 27103 (2021) [40] | abstract | confirmed |
| C-011 | Han et al., JPCL 13, 1241 (2022) [41] | abstract | confirmed |

## Appendix C: Limits of this review

- The Supplementary Materials (all Methods, Notes 1–4, Section I.3, Figs. S1–S9) were not in the PDF and the arXiv page has no ancillary files; four claims are Cannot Evaluate for this reason and several others were judged without their supplementary support.
- Seven of the eleven sources were read only at abstract level (APS pages returned a browser check; the Taylor & Francis and ACS full texts were not reached). For [39] the individual tensor entries were not compared with its table; Eq. 2 was instead checked by recomputing Eq. 3. Every source the review relies on was opened and confirmed (citation verification: all), but the seven abstract-level confirmations rest on less than the full text; the verdicts that lean on them (A-02, C-03, E-04) say so and carry Medium confidence.
- Values described as "read from the figure" were estimated from rendered pages at 100–220 dpi and carry an uncertainty of a few hundredths.
- No sub-agents were used; the review ran in a single agent, so the Phase 7 check was not done in a fresh context.
- The run was interrupted once by a usage limit during Phase 1 and resumed from saved files.
