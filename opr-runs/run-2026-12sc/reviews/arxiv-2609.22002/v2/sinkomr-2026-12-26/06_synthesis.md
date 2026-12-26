# Review of "Microwave dielectric properties of LiNbO3 and AlN at millikelvin temperatures and single-photon power"

| | |
|---|---|
| Paper | arXiv:2609.22002v2 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the internal quality factor of two 6 mm crystal cubes, AlN and LiNbO3, in superconducting cavities, against power and temperature, with surface analysis of sister pieces. The measurements show a saturable, TLS-like loss in both crystals and single-photon quality factors between about 5e4 and 1.1e5. The two strongest statements of the abstract are not established: that the TLS loss is predominantly on the surface, and that piezoelectric loss is excluded. No measurement varies the surface or tests for piezoelectric conversion, and, from the paper's own fit tables, 77-90 % of the single-photon loss is a power-independent term whose origin and location are unknown.

**In plain language.** The experiment measures how much microwave energy two optical crystals absorb near absolute zero. Some of the absorption behaves like that of tiny two-state defects, but most of it does not, and the paper does not show where in the crystal it happens. The paper also says a particular mechanism, piezoelectricity (vibration driven by the electric field), is ruled out, but no test for it is described.

## 2. What the paper establishes

- Each of the four mode/crystal combinations shows a low-power plateau and a rise of Q0 with power (B-01), and together with the temperature dependence this shows a TLS-like loss channel in both crystals (B-02).
- QTLS,0 and Qother agree between power sweeps and temperature sweeps to within about 9 % (C-03), and the AlN temperature dependence is followed by a TLS plus wall-quasiparticle model (C-01). The niobium cavity shows no wall quasiparticle term below 1.5 K (C-05).
- The two polarizations of each crystal can be addressed with TM010 and TE011 (A-01), with 93-94 % crystal participation in TE011.
- Single-photon quality factors of 4.7e4 to 1.1e5 for these mounted cubes; central loss tangents recompute from Q0 and p (A-04). These are well above the value reported for a thin-film LiNbO3 transducer resonator (F-02).
- XPS resolves reduced niobium on the LiNbO3 surface (D-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The loss is not shown to be on the surface (E-01, E-03, E-04)

The argument is that TLS saturate at a low photon number and that the crystals are too pure for bulk TLS. Saturation photon number depends on mode volume, field and defect lifetimes, not on location; three-dimensional cavity values far above planar ones are reported for that reason [C-003]. Purity is assumed. XPS (5-10 nm) and SIMS on other pieces show dirty surfaces, which would look the same if the loss were in the bulk. A rough estimate (E-01) says a 3-10 nm film would need a loss tangent of about 0.01-0.9, above the 1.5e-3 measured for a cleaned sapphire surface [C-003]; a micrometre-scale damaged layer or bulk defects remain open. Bulk TLS loss has been reported for LiNbO3 acoustic resonators [C-006]. Resolution: the same crystals before and after surface treatment, or different surface-to-volume ratios.

#### I-2: Piezoelectric loss is not excluded (E-02)

No test is described. Linear electromechanical loss does not saturate, so it would sit in Qother, which carries 77-90 % of the single-photon loss. The paper's own p. 7 allows a piezoelectric contribution at high power, the LiNbO3 frequency shift is unexplained, and the earlier paper on this design says a piezoelectric loss may exist [C-002]. Piezoelectric radiation loss is observed in planar resonators [C-007]. The data bound any piezoelectric tan δ only by the total, about 2e-5. Resolution: a piezo-acoustic simulation, a change of clamping, or a non-piezoelectric reference cube.

### 3.2 Major

#### I-3: The TLS model covers only a small part of the loss, so the conclusions about "the loss" outrun it (B-03, F-06, E-07; E-08 minor)

TLS shares of the single-photon loss from Tables 1-2: AlN TM010 23 %, LiNbO3 TM010 13 %, AlN TE011 10 %, LiNbO3 TE011 13 %. The paper therefore has not clarified which channels limit these crystals, nor tied the detected impurities to the loss, nor shown that surface treatment would help much: removing all TLS loss would raise Q0 by 11-30 %. Resolution: a loss budget.

#### I-4: "Relatively low" saturation photon number has no comparator (B-09)

Critical photon numbers read from the tables and Fig. 2 axes (leaving out the faulty AlN TE011 axis, A-06) are about 4e4 to 1e7: above planar-resonator values and below the 3e8-2e9 for sapphire in a 3D cavity [C-003]. This premise carries no information about location.

#### I-5: The high-power logarithmic regime and the anisotropy contrast are weaker than stated (B-06, B-07; E-05 minor)

The rise above the saturation fit rests on 3 points (AlN) and 5 points (LiNbO3), at powers where the amplifier compresses and a fitted correction is applied that is not validated. For AlN, the TE011 data never reach the power where the TM010 effect starts and are still rising, so "TE saturates, TM grows logarithmically" is shown for LiNbO3 only. The excess takes Q0 above the fitted Qother, which the cited interacting-TLS theory [C-005] does not produce. Resolution: more points with the amplifier linear, for both modes.

#### I-6: Loss-tangent uncertainties and reproducibility (A-04)

Table 3 uncertainties do not follow from the stated inputs (AlN TE011 is ±0.6e-5 where the inputs give ±0.09e-5). The LiNbO3 ∥ value, 2.01(1)e-5, differs from the earlier 1.28(21)e-5 obtained with a cube in the same design [C-002], with no comment. Resolution: an uncertainty budget and the second cool-down.

#### I-7: "Compatible with high-efficiency transduction" holds only loosely (F-01)

The cited study is a simulation of a LiNbO3 device that assumes tan δ = 1e-5 (Q = 1.1e5) [C-001]. The measured LiNbO3 loss tangent is about twice that, which in that design would give Q near 5e4. AlN is not treated by the study. Resolution: compute the efficiency with the measured values.

## 4. Minor and cosmetic points

- Eq. (3b) as printed gives Q0 = 0 at the onset power; the fitted form is evidently additive (B-05).
- Eq. (10) has h for ħ: photon numbers high by 2π (A-05). The AlN TE011 photon axis (n = 1 at -160 dBm) is impossible; the maximum there is about 0.007 (A-06).
- "One part in a million" should be about one part in a thousand (A-03).
- Bare-cavity Q is cited, not measured (A-02). The second cool-down is not shown (A-08).
- Temperatures above 1 K apply to LiNbO3 only; temperature data start near 40 mK (A-09).
- The decompression method is not validated on Q (A-07).
- Table 1 and Suppl. Table 2 disagree (B-04).
- Cited work does show saturation to a power-independent floor (B-08) [C-004, C-003].
- Fitted Tc for TM010 is higher than the quoted 1.3(2) K (C-02). Statements that fitted QTLS,0 is constant below -60 dBm and reaches 1e6 above it do not match Suppl. Fig. 9a (C-04, C-06). The log term's temperature independence is shown only for LiNbO3 (C-07).
- Frequency shifts: tenfold mismatch for AlN, incompatible for LiNbO3, though the main text says they corroborate TLS (C-08, C-09).
- The Al-metal assignment and Al/N ratio are not secure (D-01); Li/Nb = 1.38(10) is read from a noise-level peak (D-02); SIMS does not quantify "negligible" (D-04); no "3D" XPS is shown (D-05).
- The strongly-interacting-TLS reading (E-05) is not fitted and needs the caveat of p. 7; the surface-treatment suggestion (E-08) is untested.
- One cited review could not be opened (F-05).
- The other cited statements checked stand (F-03, F-04).

## 6. References

Read in preprint form: [8] supports F-01 only in part; [32] supports the model and contradicts the contrast drawn in B-08; [36] supports only part of the use made of it; [49], [27], [28], [29], [30], [46], [14] support their uses; [51] does not show the Eq. (10) formula in the text read. [26], [42] and [47] could not be opened. An uncited study of bulk versus surface TLS in LiNbO3 [C-006] is relevant.

## 7. Methods

Sound: a two-polarization 3D-cavity measurement in superconducting enclosures with single-photon sensitivity; the usual TLS decomposition, consistent between power and temperature sweeps; depth profiling that shows surface enrichment of contaminants. Gaps: no background or reference measurement in the loaded geometry; photon-number calibration errors; an unvalidated compression correction; no treatment or participation series; frequency-shift disagreement not carried into the main text; data on request only.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1 and 2.

1. Same crystals measured before and after polishing or etching, or pieces with different surface-to-volume ratios (I-1).
2. Piezo-acoustic loss simulation plus a clamping change or a non-piezoelectric reference cube (I-2).
3. A loss budget with a background measurement (I-3).
4. High-power points with a linear amplifier, including AlN TE011 (I-5).
5. Uncertainty budget, both cool-downs, raw traces (I-6).
6. Transduction estimate with the measured values (I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: both materials show TLS behaviour | established |
| E-02: piezoelectric losses excluded | not established |
| E-01: TLS dissipation predominantly on the surface | not established |
| E-03: surface analyses corroborate it | not established |
| F-01: transduction-compatible quality factors | established in part |
| A-04: loss tangents (Table 3) | established in part |
| B-03: low-power loss well described by the TLS model | established in part |
| B-06: logarithmic regime in TM modes | established in part |
| F-06: limiting channels clarified | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Mode orientation | 1 | Supported | none | Medium |
| A-02 | Cavity losses | 1 | Partially Supported | Minor | Medium |
| A-03 | One part in a million | 1 | Contradicted | Minor | High |
| A-04 | Loss tangents | 2 | Partially Supported | Major | High |
| A-05 | Photon-number formula | 1 | Contradicted | Minor | High |
| A-06 | Single-photon range | 1 | Partially Supported | Minor | High |
| A-07 | Compression correction | 1 | Unsupported | Minor | Medium |
| A-08 | Two cool-downs | 1 | Cannot Evaluate | Minor | High |
| A-09 | Measurement range | 1 | Partially Supported | Minor | High |
| B-01 | Plateau and rise | 1 | Supported | none | High |
| B-02 | TLS behaviour | 2 | Supported | none | High |
| B-03 | TLS model adequacy | 2 | Partially Supported | Major | High |
| B-04 | Fit values | 2 | Partially Supported | Minor | High |
| B-05 | Logarithmic formula | 1 | Contradicted | Minor | High |
| B-06 | Logarithmic regime | 2 | Partially Supported | Major | Medium |
| B-07 | TE saturation | 2 | Partially Supported | Major | High |
| B-08 | Contrast with literature | 1 | Contradicted | Minor | High |
| B-09 | Low saturation photon number | 2 | Unsupported | Major | Medium |
| C-01 | AlN temperature fits | 2 | Supported | none | Medium |
| C-02 | Aluminium Tc | 1 | Partially Supported | Minor | Medium |
| C-03 | Cross-check of fits | 1 | Supported | none | High |
| C-04 | High-power QTLS,0 | 1 | Contradicted | Minor | High |
| C-05 | No quasiparticles in Nb | 1 | Supported | none | High |
| C-06 | QTLS,0 constancy | 1 | Contradicted | Minor | High |
| C-07 | Log term and temperature | 2 | Partially Supported | Minor | Medium |
| C-08 | AlN frequency shift | 2 | Partially Supported | Minor | Medium |
| C-09 | LiNbO3 frequency shift | 2 | Contradicted | Minor | High |
| D-01 | AlN nitrogen deficiency | 1 | Partially Supported | Minor | Medium |
| D-02 | Li/Nb ratio | 2 | Unsupported | Minor | Medium |
| D-03 | Nb4+ | 1 | Supported | none | Medium |
| D-04 | Impurity depth | 1 | Partially Supported | Minor | Medium |
| D-05 | 3D XPS | 1 | Unsupported | Minor | Medium |
| E-01 | Surface, not bulk | 3 | Unsupported | Critical | High |
| E-02 | Piezoelectric loss excluded | 3 | Unsupported | Critical | High |
| E-03 | Surface analyses corroborate | 2 | Unsupported | Critical | High |
| E-04 | TLS sit on outer surfaces | 3 | Unsupported | Major | High |
| E-05 | Strongly interacting TLS | 3 | Unsupported | Minor | Medium |
| E-06 | Phononic trap | 3 | Unsupported | Minor | High |
| E-07 | Microscopic origin | 3 | Unsupported | Major | High |
| E-08 | Surface treatment path | 2 | Unsupported | Minor | Medium |
| F-01 | Transduction-grade Q | 2 | Partially Supported | Major | High |
| F-02 | Lower than lithographic | 2 | Supported | none | Medium |
| F-03 | Prior piezo loss | 1 | Supported | none | Medium |
| F-04 | Nb2O5 vacancies | 1 | Supported | none | Medium |
| F-05 | Prior report of power-dependent fit | 1 | Cannot Evaluate | Minor | Low |
| F-06 | Limiting channels clarified | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Wang et al., High-efficiency microwave-optical quantum transduction based on a cavity electro-optic superconducting system with long coherence time, npj Quantum Information 8, 149 (2022) | full_text | confirmed |
| C-002 | S. Zorzetti et al., Millikelvin measurements of permittivity and loss tangent of lithium niobate, Physical Review B 107, L220302 (2023) | full_text | confirmed |
| C-003 | A. P. Read et al., Precision measurement of the microwave dielectric loss of sapphire in the quantum regime with parts-per-billion sensitivity, Physical Review Applied 19, 034064 (2023) | full_text | confirmed |
| C-004 | K. D. Crowley et al., Disentangling losses in tantalum superconducting circuits, Physical Review X 13, 041005 (2023) | full_text | confirmed |
| C-005 | L. Faoro and L. B. Ioffe, Internal loss of superconducting resonators induced by interacting two-level systems, Physical Review Letters 109, 157005 (2012) | full_text | confirmed |
| C-006 | R. G. Gruenke-Freudenstein et al., Surface and bulk two-level system losses in lithium niobate acoustic resonators, arXiv (2025) | full_text | confirmed |
| C-007 | M. Scigliuzzo et al., Phononic loss in superconducting resonators on piezoelectric substrates, New Journal of Physics 22, 053027 (2020) | full_text | confirmed |
| C-008 | E. A. Wollack et al., Loss channels affecting lithium niobate phononic crystal resonators at cryogenic temperature, Applied Physics Letters 118, 123501 (2021) | full_text | confirmed |
| C-009 | Y. Xu et al., Bidirectional interconversion of microwave and light with thin-film lithium niobate, Nature Communications 12, 4453 (2021) | full_text | confirmed |
| C-010 | D. Bafia, A. Murthy, A. Grassellino, A. Romanenko, Oxygen vacancies in niobium pentoxide as a source of two-level system losses in superconducting niobium, Physical Review Applied 22, 024035 (2024) | full_text | confirmed |
| C-011 | M. Goryachev, N. Kostylev, M. E. Tobar, Single-photon level study of microwave properties of lithium niobate at millikelvin temperatures, Physical Review B 92, 060406 (2015) | full_text | confirmed |
| C-012 | A. Bruno et al., Reducing intrinsic loss in superconducting resonators by surface treatment and deep etching of silicon substrates, Applied Physics Letters 106, 182601 (2015) | full_text | confirmed |
| C-013 | L. Yang et al., Piezoelectric loss of superconducting microwave resonators integrated with thin-film lithium niobate, Physical Review Applied 20, 054026 (2023) | none | unverified |
| C-014 | N. P. de Leon et al., Materials challenges and opportunities for quantum computing hardware, Science 372, eabb2823 (2021) | none | unverified |
| C-015 | E. Skryleva et al., XPS study of Li/Nb ratio in LiNbO3 crystals, Applied Surface Science 389, 387 (2016) | none | unverified |

## Appendix C: Limits of this review

- Published versions were not opened; all sources read are arXiv copies.
- [26], [42], [47] were not reached; references marked background were not checked, and [31], [35], [37] were not read.
- Raw S11 data and code are not available.
- The surface-layer estimate assumes a 6 mm cube, uniform field and no published loss tangent for these contaminated surfaces.
- Plot readings are to about the symbol size; no human has checked this review.
