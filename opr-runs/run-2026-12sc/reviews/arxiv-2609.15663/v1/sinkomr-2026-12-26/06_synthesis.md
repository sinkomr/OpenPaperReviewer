# Review of "Thermal Hall effect in elemental niobium, a two-gap superconductor"

| | |
|---|---|
| Paper | arXiv:2609.15663v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures thermal and thermal Hall conductivity of a cold-rolled niobium sheet and argues that a sign change of the Hall response shows two superconducting condensates, with a small gap of 0.22 kBTc on an electron band. The measurements show a negative κxy at 0.7 K between about 0.5 and 3 kOe, and the zero-field fit reproduces. The interpretation does not follow. No sign reversal occurs at the 2.87 K crossover said to coincide with its onset; only a downturn lies nearby; the two-condensate reading is not separated from alternatives; and the carrier type of the small gap is put into the fit, not measured.

**In plain language.** The authors measured how heat is deflected sideways by a magnetic field in superconducting niobium. The deflection changes direction when the sample is very cold, within a range of fields. They read this as proof of two kinds of superconducting electrons, but their data allow other explanations, and some statements do not match their own plots.

## 2. What the paper establishes

- Sample basics and the Wiedemann–Franz check (A-01, A-02).
- Longitudinal conductivity versus field and its agreement between cooling protocols (B-01, B-03); the steep low-field rise of κxy at 4.2 K (B-04).
- A main gap near 2 kBTc, consistent with earlier work (D-01, F-05), niobium's standing as a long-standing multiband candidate (F-06), and the model arithmetic of the zero-field crossover (D-06).
- A sign reversal in the single crystal below 1.5 K (E-03), and near-Hc2 behaviour of the dirty-limit form (E-07).
- The literature is divided on one versus two gaps (F-01).

The negative κxy window (B-05, narrowed) is an interesting observation that deserves follow-up.

## 3. Main problems

### 3.1 Critical

#### I-1: A sign change does not show two condensates or assign the small gap (C-02, E-02)

No κxy model is fitted. A single anisotropic gap on a multiply connected Fermi surface, or vortex-state Hall effects, are not excluded. DFT–Eliashberg theory gives gaps of 1.09–2.20 meV on two sheets of pure Nb [C-007], not 0.17 meV. The electron assignment is written into Eq. 2; the sheets reported in [C-005, C-006] are hole sheets, and the 1970 thermal study assigned its small gap to a hole sheet [C-001]. The low-temperature fit constrains the weight of the small-gap term, not its carrier sign. A κxy calculation on the real Fermi surface, or a measurement that separates the alternatives, would resolve this.

#### I-2: The controversy is not resolved (F-02)

This rests on I-1 and on the model-conditional gap value (I-4).

### 3.2 Major

#### I-3: No sign reversal lies at the κxx crossover, only a downturn (E-01)

The abstract says the temperature where electrons dominate κxx (2.87 K) coincides with the onset of the sign reversal. In Fig. 3a,b the 0.3 kOe coefficient never changes sign down to 0.7 K, and the other fields change sign near 0.8–1.4 K. What occurs near 3 K is the start of the steep fall of a still-positive 0.3 kOe coefficient, which is how p.5 words it; only that narrower statement holds, in part (D-07).

#### I-4: The 0.22 kBTc gap is conditional on the assumed phonon law and model (D-02)

The fit reproduces from the plotted points (rms 1.0 %), and phonon laws that respect the sample size fit worse (13 %, or 3 % with a residual linear term). It still assumes boundary-limited T³ phonons, a two-band weighting and a single-band BCS gap form, with no error bars. Strong deformation changes the phonon law in Nb [C-008], and a millikelvin study saw no second gap [C-003].

#### I-5: What the κxy data show is narrower than stated (B-05, C-01, D-08)

κxy at 0.7 K is positive below about 0.5 kOe (κxy/(µ0Hκxx) = +0.08 T⁻¹ at 0.1 kOe) and negative from there to about 3 kOe. A switch of the dominant low-field carrier is therefore not shown, and the nearness of two temperatures does not establish a common origin.

#### I-6: The two-band balance cannot produce the κxy rise, and the mean free path is not bounded (C-03, C-04)

With Table I mobilities the coefficient cannot exceed +0.022 T⁻¹; 0.244 T⁻¹ is measured at 4.2 K. A much longer quasiparticle mean free path is the natural reading; the paper's argument that κxx falling rules this out does not hold, since fewer quasiparticles can carry less heat with longer paths.

#### I-7: Non-monotonicity and the method's resolving power (C-05, F-04)

A non-monotonic coefficient need not count gaps: a lifetime rising as the quasiparticle density falls can produce a peak (compare [C-010]), and no known case is used to show that the method counts gaps.

#### I-8: The phonon control is not conclusive (E-04)

The crystal's κxy/κxx does change sign, and its size (about 0.02 T⁻¹) is far above reported phonon Hall angles [C-013], which argues against phonons. The paper's comparison itself does not exclude them: |κxy| is larger in the phonon-rich sample, and its data stop near 0.35 kOe, where Sample 1 has not yet turned negative.

#### I-9: Claim of general prevalence (F-03)

One element cannot show that multigap superconductivity is far more common than assumed.

## 4. Minor and cosmetic points

- p.2 says phonons dominate at 0.7 K; Fig. 4a gives about 18 % (B-02).
- The SM sentence that Sample 2 shows no response opposite to holes holds at 1.5 K only; Fig. S4d shows one at 1.04 and 0.81 K (E-05).
- Flux does enter a thin plate well below Hc1 [C-009] (D-04).
- The Anderson refit gives 0.076, not 0.22 (E-06).
- Small gap as explanation of earlier null results holds for field sweeps only (D-03).
- Two-band parameters and the 19 % carrier-number difference need uncertainties (A-03, A-04).
- The 10 µm saturation is built into the T³ fit (D-05).
- The downturn at 0.3 kOe has no stated onset criterion (D-07).
- Fig. 3b,c legend "0.12kOe" should evidently read 1.2 kOe; Fig. S7 caption line style (methods Topic 5).

## 5. Concerns raised at intake

None (standard review).

## 6. References

Hafstrom [C-002] and Fawcett [C-005] support their use. Carlson [C-001] and Mattheiss [C-006] support it in part: the former puts the small gap on a hole sheet. Anderson [C-003] reports the absence of a second gap. These were read as abstracts only.

## 7. Methods

Field cooling, the sweep comparison and the normal-state checks are sound. Gaps: no error bars or repeats; an assumed phonon law; two-band terms not tied to Fermi sheets; a phonon control shown only as a ratio; text–figure mismatches; data on request only.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1–3 below):

1. κxy(H) below 2 K with error bars and repeats, extrapolated to H → 0.
2. A κxy calculation on the Nb Fermi surface comparing anisotropic single-gap and two-gap cases.
3. κ below 0.3 K, and an annealed piece of the same sheet, to fix the phonon law.
4. Absolute κxy for both samples at matched T and H.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: opposite κxy sign at 0.7 K up to 3 kOe | established in part |
| C-01: dominant carrier switches on cooling | established in part |
| C-02: hallmark of two condensates | not established |
| D-02: second gap 0.22 kBTc | established in part |
| E-01: coincidence with onset of sign reversal | established in part |
| E-02: gaps assigned to carrier types | not established |
| F-02: controversy resolved | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | RRR and Tc | 1 | Supported | none | High |
| A-02 | Wiedemann–Franz agreement | 1 | Supported | none | High |
| A-03 | Two-band carrier densities | 2 | Partially Supported | Minor | Medium |
| A-04 | Net carrier density against one hole per atom | 1 | Partially Supported | Minor | High |
| B-01 | Field-cooled and swept κxx agree | 1 | Supported | none | High |
| B-02 | Dominant heat carrier at 0.7 K | 1 | Contradicted | Minor | High |
| B-03 | κxx minimum and saturation | 1 | Supported | none | High |
| B-04 | Initial κxy slope at 4.2 K | 2 | Supported | none | High |
| B-05 | Sign of κxy at 0.7 K | 2 | Partially Supported | Major | High |
| C-01 | Switch of the dominant carrier | 2 | Partially Supported | Major | Medium |
| C-02 | Hallmark of two condensates | 2 | Unsupported | Critical | Medium |
| C-03 | Two-band balance as cause of the κxy rise | 2 | Contradicted | Major | High |
| C-04 | No increase of mean free path | 2 | Unsupported | Major | High |
| C-05 | Nonmonotonicity confirms two bands | 2 | Unsupported | Major | Medium |
| D-01 | Large gap | 1 | Supported | none | Medium |
| D-02 | Second gap of 0.22 kBTc | 3 | Partially Supported | Major | Medium |
| D-03 | Small gap explains earlier difficulty | 2 | Partially Supported | Minor | Medium |
| D-04 | Field cannot penetrate below Hc1 | 1 | Contradicted | Minor | High |
| D-05 | Phonon mean free path saturates at 10 µm | 2 | Partially Supported | Minor | High |
| D-06 | Zero-field crossover temperature | 2 | Supported | none | High |
| D-07 | Agreement with the downturn at 0.3 kOe | 2 | Partially Supported | Minor | High |
| D-08 | Both probes share one physical origin | 2 | Unsupported | Major | High |
| E-01 | Coincidence with onset of sign reversal | 2 | Partially Supported | Major | Medium |
| E-02 | Assignment of gaps to carrier type | 3 | Unsupported | Critical | Medium |
| E-03 | Sign reversal in Sample 2 | 2 | Supported | none | Medium |
| E-04 | Phonons conclusively excluded | 2 | Partially Supported | Major | Medium |
| E-05 | SM: no response opposite to holes | 1 | Partially Supported | Minor | Medium |
| E-06 | Second gap traced in Anderson data | 2 | Unsupported | Minor | Medium |
| E-07 | Dirty-limit behaviour near Hc2 | 1 | Supported | none | Medium |
| F-01 | No consensus on one or two gaps | 1 | Supported | none | Medium |
| F-02 | Controversy resolved | 3 | Unsupported | Critical | Medium |
| F-03 | Multigap superconductivity far more common | 3 | Unsupported | Major | High |
| F-04 | Powerful probe for gap multiplicity | 2 | Unsupported | Major | Medium |
| F-05 | Main gap agrees with literature | 1 | Supported | none | Medium |
| F-06 | Highest Tc element; long-standing candidate | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Carlson and Satterthwaite | abstract | confirmed |
| C-002 | Hafstrom and MacVicar | abstract | confirmed |
| C-003 | Anderson | abstract | confirmed |
| C-004 | Almond | abstract | confirmed |
| C-005 | Fawcett | abstract | confirmed |
| C-006 | Mattheiss | abstract | confirmed |
| C-007 | Zarea | full_text | confirmed |
| C-008 | Wasserbäch | abstract | confirmed |
| C-009 | Brandt | full_text | confirmed |
| C-010 | Checkelsky et al. | full_text | corrected |
| C-011 | Wasim and Zebouni | abstract | confirmed |
| C-012 | Connolly and Mendelssohn | abstract | confirmed |
| C-013 | Li et al. | abstract | confirmed |

## Appendix C: Limits of this review

- Most outside sources were read as abstracts only; no open copy of the paywalled full texts was found. Shen et al. [31] (specific heat) was not read: its repository host is blocked here.
- No raw data. Numbers were read from figures or their vector coordinates.
- The phonon-path estimates in D-02 use an assumed lattice specific heat and sound speed.
- The fit comparisons use ten points without uncertainties.
- A journal version, if one exists, was not opened.
