# Review of "Gatemon qubits based on in-situ ternary InAsSb/Al nanowire Josephson junctions"

| | |
|---|---|
| Paper | arXiv:2611.16595v1 |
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

The paper reports gatemon qubits made from InAsSb/Al nanowires with shadow-grown junctions: gate tuning, Rabi and Ramsey control, and relaxation times of 0.2 to 1.0 µs on five devices. Those results stand. One headline statement needs narrowing: the abstract presents the circuit as a probe of the dynamics of the weak link, and no such dynamics is measured. Two smaller points matter to a reader. The spontaneous-emission estimate does not show how much line coupling contributes to relaxation, since 11 of the 13 measured T1 values are longer than the estimate would allow at full strength, and junction loss is not discussed; the paper words this cautiously. The quoted anharmonicity of about −120 MHz does not match Fig. 2c, which gives about −86 MHz.

**In plain language.** The authors built working quantum bits from a new kind of nanowire and showed they can be tuned with a voltage and controlled with microwave pulses. The bits lose their energy within about a millionth of a second, and the paper does not establish why. One quoted number looks wrong when compared with the paper's own plot.

## 2. What the paper establishes

- Working gatemons on shadow-junction InAsSb/Al wires (A-01), with gate tuning over about 2.3 GHz on the device shown (B-01, B-02).
- Coherent control (C-01), with T1 ≈ 0.79 µs and T2* ≈ 0.91 µs on the traces shown (C-02); the review's refit of the plotted points agrees. A 60-shot repeat gives 0.60 µs with visible fluctuations (C-04), a useful piece of practice.
- T1 of 0.20 to 0.99 µs on five devices on three chips (D-01), falling overall with frequency, with large scatter (D-02), and of the same order as a simple line-emission estimate (D-03).
- A reduced anharmonicity, consistent with substantial channel transmission (B-06, B-07).
- The junctions work as coherent, tunable circuit elements (E-01, E-03); no shell etch touches the junction (A-04), and the growth method and its transport quality have published support (A-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: No probe of weak-link dynamics is demonstrated (E-02)

The abstract says the results "introduce cQED architecture as a microwave probe of the dynamics of the ternary weak link". The data are one transition's spectrum, one anharmonicity, Rabi, Ramsey and T1; none is assigned to a process in the weak link, and the conclusion lists probing mesoscopic properties as future work. cQED studies of hybrid weak links already exist [C-001; C-003]. The authors could answer that 'introduce ... as a probe' announces a platform, and that frequency, anharmonicity and repeated T1 are read through the junction; the first two are static properties, and the T1 fluctuations of Fig. 5 are not assigned to the junction. What survives: an InAsSb/Al weak link is now in a circuit where such probes can be made.

Resolution: one junction-specific measurement (T1 and frequency fluctuations against gate or temperature), or the narrower wording.

## 4. Minor and cosmetic points

- **The source of relaxation is not identified (D-04, D-05).** The curve in Fig. 4 is T1 = Cq/(ω²Cc²Z0) with Cq = 95 fF, Cc = 1.5 fF and Z0 = 50 Ω (0.86 µs at 5 GHz, 0.21 µs at 10 GHz; recomputed). Decay rates add, so a channel of that strength would cap T1 at the curve. Eleven of 13 points lie above it (nine by more than their error bars), by up to 2.4 times, so agreement in order of magnitude does not say what share of the decay the channel carries. No device with a different coupling, no reference transmon and no Purcell or dielectric term is used. An earlier study by an overlapping group, cited here only for suppression of line emission, found junction-intrinsic loss dominant in InAs/Al gatemons [C-003]; its numbers do not transfer, but the possibility is open here too. Rated Minor because the paper says the curve is a simplified estimate and not a strict bound (Fig. 4 caption, p. 4) and words its conclusion as 'may contribute' and 'suggests'. Resolution: vary Cc alone, or co-fabricate an SIS transmon on the same line.
- **Anharmonicity (B-05, contradicted by the paper's figure).** From Fig. 2c, fq = 7.160 GHz and f02/2 = 7.117 GHz, so α = −86 ± 4 MHz, not −120 MHz. The conclusion (reduced anharmonicity) is unaffected and becomes stronger; the implied transmission rises from about 0.55 to 0.77 in the short-junction model.

![Fig. 2c with fitted line positions](figures/fig2c_anharmonicity.png)

*The second line sits at 7.117 GHz, not at the 7.100 GHz that −120 MHz requires. From Fig. 2c of Sun et al., arXiv:2611.16595v1; CC BY 4.0; cropped to the data, enlarged, frequency axis redrawn, dashed lines and labels added by the review.*

- Conclusion says "around 1 µs"; the median of Fig. 4 is 0.63 µs and the abstract's range is the right statement (D-09).
- The expected critical current that large EJ is said to match is not given (B-03); the review estimates 67 to 114 nA from the measured frequencies.
- The Sb fraction of the wires is never stated (A-01).
- Devices and gate voltages behind Figs. 2, 3 and 5 are not named; the selection rule for Fig. 4 frequencies is not stated; fit errors understate the temporal scatter.
- T2* depends on the envelope: 0.94 µs exponential, 1.23 µs Gaussian, on the plotted points.
- "Several gigahertz" is 2.3 GHz on the device shown.
- No data or code availability statement.
- Cosmetic: InAs1−xSbx and InAsxSb1−x both used; typos such as "witought", "remocal", "intermidiate", "bianry", "simpified", "substaintially", "limitaion", "intepreted", "divices", "groud"; a doubled axis label between Fig. 3 panels.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Refs. 22, 24, 27, 31, 33, 34, 35 were read in full (all but 31 as arXiv versions) and support the use made of them; Ref. 25 was checked on its abstract. Ref. 35 also reports junction-limited relaxation, which the paper does not mention. Refs. 8–18 and the background references were checked as records only; the review does not rely on their contents. Phase 7 corrected one title in the review's own citation of Ref. 22 (C-001). The DOI the review tried for Ref. 32 was wrong, so that record was not checked.

## 7. Methods

- Material: published single-growth shadow method; composition and geometry not given.
- Spectroscopy: resonator and qubit maps consistent; anharmonicity number inconsistent with the plot, no uncertainties.
- Time domain: sound, reproducible from the figures, with a repeat series.
- Loss analysis: one simplified channel, no controls.
- Statistics: pooled trend across devices, fit-only error bars.
- Data: none deposited.

## 8. What would settle the open questions

1. A varied-Cc device or co-fabricated transmon, with T1 against frequency (settles D-04, D-05).
2. A junction-specific time-resolved or temperature-dependent measurement, or narrower wording (settles I-1).
3. Line-cut fits behind α with uncertainties.
4. Purcell term from measured g and κ; dielectric term.
5. Sb fraction and junction length; device labels on figures; data deposit.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: shadow-junction InAsSb/Al gatemons | established |
| B-01: gate tuning over several GHz | established |
| C-01: coherent control | established |
| C-02: T1 = 0.79 µs, T2* = 0.91 µs | established |
| D-01: T1 0.2–1.0 µs on five devices | established |
| D-02: T1 decreases with frequency | established |
| D-03: comparable to spontaneous-emission estimate | established |
| E-01: coherent, gate-tunable elements | established |
| E-02: cQED probe of weak-link dynamics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Shadow-junction gatemons in one growth | 2 | Supported | none | Medium |
| A-02 | Spin-orbit coupling at intermediate composition | 1 | Supported | none | Medium |
| A-03 | Shadow technique gives transparent gatable junctions | 1 | Supported | none | High |
| A-04 | Less post-growth processing on the weak link | 1 | Supported | none | High |
| B-01 | Tuning over several GHz | 1 | Supported | none | High |
| B-02 | Nonmonotonic gate dependence | 1 | Supported | none | High |
| B-03 | Large EJ consistent with expected high critical current | 1 | Partially Supported | Minor | Medium |
| B-04 | Power broadening | 1 | Supported | none | High |
| B-05 | Anharmonicity value | 1 | Contradicted | Minor | High |
| B-06 | Smaller than designed EC | 1 | Supported | none | High |
| B-07 | Reduced anharmonicity consistent with high transparency | 2 | Supported | none | Medium |
| C-01 | Coherent control | 1 | Supported | none | High |
| C-02 | Representative T1 and T2* | 1 | Supported | none | High |
| C-03 | Rabi frequency relation | 1 | Supported | none | Medium |
| C-04 | Repeated T1 | 1 | Supported | none | High |
| D-01 | T1 range across five devices | 1 | Supported | none | High |
| D-02 | T1 falls with frequency | 2 | Supported | none | Medium |
| D-03 | Comparable to spontaneous-emission estimate | 2 | Supported | none | High |
| D-04 | Environment coupling contributes to relaxation | 2 | Partially Supported | Minor | Medium |
| D-05 | Measured T1 is not the junction limit | 2 | Partially Supported | Minor | Medium |
| D-06 | Line emission is a circuit channel | 1 | Supported | none | High |
| D-07 | Suppression shown before | 1 | Supported | none | High |
| D-08 | Large coupling from gate-line proximity | 1 | Supported | none | Medium |
| D-09 | Conclusion: around 1 µs | 1 | Partially Supported | Minor | High |
| E-01 | Coherent gate-tunable elements | 2 | Supported | none | High |
| E-02 | cQED as probe of weak-link dynamics | 2 | Partially Supported | Major | Medium |
| E-03 | From DC transport to cQED | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kringhøj et al., PRB 97, 060508(R) (2018), read as arXiv | full_text | corrected |
| C-002 | Houck et al., PRL 101, 080502 (2008), read as arXiv | full_text | confirmed |
| C-003 | Sun et al., arXiv:2603.29498 (2026) | full_text | confirmed |
| C-004 | Khan et al., ACS Nano 14, 14605 (2020), read as arXiv | full_text | confirmed |
| C-005 | Feldstein-Bofill et al., PRApplied 24, 044099 (2025), read as arXiv | full_text | confirmed |
| C-006 | Sestoft et al., Nano Lett. 24, 8394 (2024) | full_text | confirmed |
| C-007 | Sestoft et al., PRMaterials 2, 044202 (2018), read as arXiv | full_text | confirmed |
| C-008 | Carrad et al., Nano Lett. 22, 6262 (2022), read as arXiv | abstract | confirmed |

## Appendix C: Limits of this review

- Raw data are not available; values were read from the paper's figures (vector points for Figs. 3 and 4, the embedded image for Fig. 2c).
- The contents of Refs. 8–18 and the background references were not opened.
- Published versions of C-001, C-002, C-004, C-005, C-007 and C-008 were not opened.
- The novelty search was one web search; it is not evidence of priority.
- Growth, fabrication and the Ansys simulation could not be checked.
