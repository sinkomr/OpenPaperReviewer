# Review of "Reactive Accelerated Aging for In Vitro Hydrogel Degradation Studies"

| | |
|---|---|
| Paper | arXiv:2612.12940, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper ages polyacrylamide hydrogel discs in PBS at 67 °C with 20 mM H2O2, at 67 °C without it, and with it at room temperature, for up to 96 h. The measurements of water uptake hold: it rises about 72 % with both factors, 19 % with temperature alone, and not detectably with H2O2 at room temperature. What does not follow is that this measures chain or crosslink breakdown. The aged "uncharged" gels acquire a strong response to salt concentration, which points to added network charge (hydrolysis of amide to carboxylate) that would raise swelling with no bond in the network broken. The paper does not separate the two.

**In plain language.** Warm salt water makes these gels take up more water, and much more if hydrogen peroxide is added. This shows the gels have changed permanently. It does not yet show how: their chains may be breaking, or they may be gaining electric charge that draws in water, or both.

## 2. What the paper establishes

- At 67 °C the water uptake grows roughly linearly from 24 to 96 h, far faster with H2O2 (B-02, B-03, B-04, B-05, B-07).
- The combined effect greatly exceeds the sum of the single-factor effects as measured (B-06).
- No change is detected with H2O2 at room temperature in 96 h (B-01, D-03, C-02).
- The salt-cycling response of aged gels is graded with aging time and repeats over three 0.25x steps (D-01, D-02, D-04); unaged gels respond little (D-05, A-03).
- Images show the large full-protocol growth (C-01).
- RAA is a reasonable, promising route to accelerated changes in these gels (F-01) and to lasting network modification (F-02); control of crosslink density is not shown, as the paper itself says.

Done well: a buffer-only arm at the same temperature, two independent runs, a stated weighing-uncertainty band, a cycling test that probes behaviour beyond a single weight, and a plain statement that acceleration factor and in vivo comparison are still missing.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Weight gain is not shown to measure chain or crosslink breakdown (E-01, E-04, E-06, E-07)

The paper reads a positive weight change as fewer crosslinks. Fig. 4 shows that aged gels respond strongly to ionic strength although the recipe gives a neutral network. Fixed charge from amide hydrolysis would do this. An ideal Donnan estimate (assumed monomer concentration 0.8 mol/L) gives an extra osmotic pressure in 1x PBS of 0.25, 6 and 90 kPa for hydrolysed fractions of 0.01, 0.05 and 0.20 (four times, four times and about three times more in 0.25x), enough to matter against soft-gel stiffness. Ionization changes gel volume strongly [C-006], and hydrolysis turns neutral PAM gels into polyelectrolyte gels (shown for alkaline conditions) [C-007] [C-008]. So the statements on chain breakdown and a stable break-down state should be narrowed to water uptake and salt response; the suggested tailoring of crosslink density also awaits this. Dry mass, modulus and a carboxylate assay on aged discs would resolve it. If charge is negligible and modulus falls in step with the weight gain, this objection fails.

#### I-2: The cited support for the mechanism does not fit (E-02, E-03)

Ref. [23] is cited for increased water content after high temperature. It reports the reverse: syneresis, with water leaving the gel and the gel shrinking, under persulfate, deionized water and mostly 150 °C [C-001]. Ref. [25] concerns peroxide degradation of dissolved chains, with H2O2 the weakest peroxide tried, not faster hydrolysis or crosslinks [C-002]. Ref. [24] could not be read [C-003]. The explanation remains plausible but needs other support and a measurement. The misdescription of [23] is Major (E-02); the H2O2 part (E-03) is Minor, because the paper words it as a possibility.

#### I-3: The room-temperature arm cannot show that H2O2 alone does not degrade (E-05)

Under an assumed Arrhenius activation energy of 40–120 kJ/mol, 96 h at 296 K equals about 12 to 0.17 h at 340 K. A null or marginal result could occur even if H2O2 acted on its own at 67 °C. The result holds for room temperature and 96 h.

#### I-4: The novelty statement is broader than the paper's own introduction allows (A-01)

The abstract says RAA on synthetic polymers is largely unexplored; the introduction lists RAA work on polyethylene, PDMS-based polyurethanes, parylene-C and polyimide. The open area the paper can point to is synthetic hydrogels.

## 4. Minor and cosmetic points

- A-02: similarity to in vivo damage is material-specific; in one cited study the chemistry differed [C-004] [C-005].
- E-03: acceleration of hydrolysis by H2O2 is offered as a possibility and is not shown.
- A-04: no pH, temperature or H2O2 readings are reported; reactor volume and outflow are missing.
- A-05: the 7-day weights are not shown, and it is not said which weights are plotted.
- A-06: how an SD over six discs follows from a ratio of group means is not defined.
- C-03: a temperature-only diameter change cannot be seen beyond disc-to-disc spread.
- C-04: the light-microscope images are not shown.
- D-04 (note): the Fig. 4 caption says 24 h immersion; Sec. 2.5 gives 72 h for the last step.

## 6. References

[12] and [6] support RAA use in part; [18] and [19] support their use. [23] contradicts its use. [25] supports in part. [24] could not be read. The other references had their records matched by DOI and were not read.

## 7. Methods

Gravimetry and cycling are sound as measures of water uptake, not of bond breakage. The controls isolate H2O2 at 67 °C well; the room-temperature arm lacks sensitivity. Replication is reasonable but the error bars are undefined. Solution monitoring is good in design and unreported. Imaging supports only the large effect. Data are available on request.

## 8. What would settle the open questions

1. Carboxylate content (FTIR, titration or NMR) against aging time, with and without H2O2. (Smallest set with item 2.)
2. Dry mass and compression or shear modulus on the same discs.
3. Swelling in high salt (for example 1 M NaCl), which should remove most of a charge contribution.
4. Room-temperature or intermediate-temperature H2O2 runs long enough to have stated sensitivity.
5. Per-run weights, 7-day comparison and solution logs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: synthetic polymers largely unexplored | established in part |
| B-01: no change with H2O2 alone (static) | established |
| B-02: near-linear weight increase at 67 °C | established |
| B-06: synergy | established |
| B-07: largest effects when combined | established |
| E-04: temperature alone degrades | established in part |
| E-05: H2O2 alone does not degrade | established in part |
| E-06: linear chain breakdown | established in part |
| E-07: break-down state stable | established in part |
| F-01: promising for durability evaluation | established |
| F-02: network modification | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Synthetic polymers unexplored | 2 | Partially Supported | Major | Medium |
| A-02 | RAA similar to in vivo | 1 | Partially Supported | Minor | Medium |
| A-03 | Recipe uncharged | 1 | Supported | — | High |
| A-04 | Conditions kept consistent | 1 | Unsupported | Minor | High |
| A-05 | 7-day reweighing | 1 | Cannot Evaluate | Minor | High |
| A-06 | SD over six samples | 1 | Partially Supported | Minor | High |
| B-01 | H2O2 alone: no weight increase | 1 | Supported | — | High |
| B-02 | Near-linear increase at 67 °C | 2 | Supported | — | High |
| B-03 | Up to 20 % (temperature) | 1 | Supported | — | High |
| B-04 | Up to 75 % (combined) | 1 | Supported | — | High |
| B-05 | 48 h surpasses 96 h | 1 | Supported | — | Medium |
| B-06 | Synergy | 2 | Supported | — | Medium |
| B-07 | Largest effects when combined | 1 | Supported | — | High |
| C-01 | 5 to almost 7 mm | 1 | Supported | — | Medium |
| C-02 | H2O2: no visible change | 1 | Supported | — | Medium |
| C-03 | Temperature: visible change | 1 | Unsupported | Minor | Medium |
| C-04 | No micro-morphology change | 1 | Cannot Evaluate | Minor | High |
| D-01 | Full protocol strongest, linear | 1 | Supported | — | High |
| D-02 | Temperature only weaker | 1 | Supported | — | High |
| D-03 | H2O2: no cycling increase | 1 | Supported | — | High |
| D-04 | Reversible, repeatable | 1 | Supported | — | High |
| D-05 | Unaged small response | 1 | Supported | — | Medium |
| E-01 | Weight gain marks defects | 1 | Partially Supported | Major | Medium |
| E-02 | [23]: more water after heat | 1 | Contradicted | Major | High |
| E-03 | H2O2 speeds hydrolysis | 2 | Partially Supported | Minor | Medium |
| E-04 | Temperature alone degrades | 2 | Partially Supported | Major | Medium |
| E-05 | H2O2 alone does not | 2 | Partially Supported | Major | Medium |
| E-06 | Linear chain breakdown | 2 | Partially Supported | Major | Medium |
| E-07 | Stable break-down state | 2 | Partially Supported | Major | Medium |
| F-01 | RAA promising | 2 | Supported | — | Medium |
| F-02 | Network modification | 2 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xiong et al. 2018 | full_text | confirmed |
| C-002 | Gao et al. 1999 | abstract | confirmed |
| C-003 | Ma et al. 2015 | metadata | unverified |
| C-004 | Caldwell et al. 2020 | abstract | corrected |
| C-005 | Takmakov et al. 2015 | abstract | confirmed |
| C-006 | Tanaka et al. 1980 | abstract | corrected |
| C-007 | Zhou and Jin 2020 | abstract | corrected |
| C-008 | Bhadani and Mitra 2016 | abstract | confirmed |
| C-009 | Pěnkavová et al. 2022 | abstract | confirmed |

## Appendix C: Limits of this review

Ref. [24] was not reached (publisher and repository copy refused; no abstract). All sources except [23] were read only as abstracts or in part; abstracts came from an index that reconstructs the text. The Donnan and Arrhenius figures rest on assumed values. Figure values were read from the images. No per-disc data were available.
