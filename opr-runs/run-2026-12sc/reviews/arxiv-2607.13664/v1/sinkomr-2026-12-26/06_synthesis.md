# Review of "Direct observation of photon-induced vortices in superconducting films"

| | |
|---|---|
| Paper | arXiv:2607.13664v1 |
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

The paper reports voltage pulses from a current-biased 8 µm Ti/Au film after 1526 nm laser pulses, with heights on an evenly spaced comb and a first step whose time integral is one flux quantum, and presents this as direct observation of vortex–antivortex pairs and as photon-number resolution. The comb and the Φ0 area are well shown, and photon numbers grouped from the steps follow Poisson statistics. What carried each flux quantum is not identified, because any transient that lets the film recover gives the same area. In addition, the step counts of Fig. 8(a) are not Poissonian as the caption states, part of the range has large non-quantized area, and the largest pulses exceed what the bias current allows.

**In plain language.** The detector gives electrical pulses that come in equal-sized steps after it is hit by light. That part is convincing. The paper does not show that the steps are caused by the particular whirlpool-like objects it names. One statistical statement disagrees with the paper's own plot, although the photon numbers extracted after grouping the steps do look as expected.

## 2. What the paper establishes

- Pulse heights form a comb with about 0.45 nV spacing in all four histograms (B-01).
- The first step integrates to Φ0 within about 5 % over 1–6 µA, 52–98 mK and two shunts (B-02).
- The decay time follows L/Rs (A-04, D-01), and the coherence-length estimate reproduces (A-01).
- The quoted Nb-C vortex velocity matches its source (D-02).
- At 3 µA and about 98 mK the step distribution has humps near multiples of about 3; grouped into photon numbers it matches Poisson(0.77), with g(2) = 0.97 (E-06, E-07). The zero-step fraction equals exp(−0.77).

## 3. Main problems

No finding is Critical: each headline claim survives in a narrower form.

### 3.1 Major

#### I-1: Vortex pairs, and priority, are inferred and not identified (B-03, C-01, C-02, F-03)

For the circuit of Fig. 2(a), the time integral of the film voltage from before a pulse to after it is Φ0 times the number of 2π windings, whatever produced them: an edge vortex, an interior pair, a phase-slip line or a brief resistive spot that recovers. Pulses much shorter than L/Rs also give quantized heights (05_methods.md, Topic 2). The independence of the step from Ib and Tb excludes a fixed resistance change, not a transient one. Transit times of order 800 ps (the paper's estimate) are far below the 0.46–4.6 µs readout. The established statement is that photons produce quantized phase-slip pulses, consistent with vortex motion. A field, width or edge dependence, or GHz-bandwidth timing, would discriminate. "First" is not supported by a comparison with earlier work.

#### I-2: The step counts are not Poissonian (E-03)

The caption of Fig. 8 says both distributions follow Poisson statistics. The step counts of Fig. 8(a), read from the plot to about 10 %, have minima at 1 and 5 steps and maxima at 0, 3, 7 and 10, with g(2) = <k(k−1)>/<k>² = 1.93. There are about 330 records with one step against 24000 with three. For m steps per detected photon and Poisson photons of mean λ, g(2) = 1 + (<m²> − <m>)/(λ<m>²), at least 1.90 for <m> = 3.22 and λ = 0.77 (05_methods.md, Topic 3). The paper gives no definition of g(2)VAP: its "≈ 1" appears to refer to Fig. 7 at µin = 10, and dropping zero-step records would also give about 1, but neither makes this histogram Poissonian. The photon-level result (g(2) = 0.97) is unaffected.

#### I-3: Large non-quantized area at some operating points (C-03)

In Fig. 6(a) the raw integrals follow nΦ0 only to about index 17 at 6 µA (about 145 fWb at 34, against 70) and are about three times nΦ0 at 3 µA, 98 mK, the region of the Fig. 8 point. Agreement is recovered by keeping only the fast exponential. The paper's reply, that resistance follows the vortex crossing, supports a phase-slip trigger; "rather than conventional resistive transitions" holds only for that fast part or part of the range.

#### I-4: Stabilization and photon-number resolution are not quantified (E-02, E-04, E-05)

g(2) near 1 at µin = 10 is compatible with a fixed number of steps per photon (1.09 expected for 3.2), but steps per photon and their spread are not shown against bias or temperature. The data that show resolution are at µin = 1, where this statistic is not near 1 (I-2). The humps for 0, 1 and 2 photons are well separated, but photon numbers come from an ensemble multi-Gaussian fit, with sizeable counts between higher humps, no per-event error rate, and a current limit near 14 steps where the plot ends. Hump width over mean at several bias points and µin, with assignment probabilities, would resolve this.

#### I-5: The largest pulses exceed the current budget (C-05)

With the paper's 0.2 µA per 0.45 nV step, 8 nV in Fig. 4(d) is about 3.7 µA diverted at 3 µA bias; Fig. 4(b) reaches about 7.0 µA at 6 µA; Fig. 4(c) about 3.5 µA at 3 µA (a single entry). Fig. 4(d) also has 20 marked peaks (0–19) where about 14 steps fit. The text instead gives Ib = 3 µA as the reason for the 8 nV cutoff. Either a calibration value differs from what is stated or the pulse-height estimate overshoots. The first step (Fig. 5) and the Fig. 8 range are within the limit, but Rs per panel and raw traces of the largest events are needed to show that peak index counts flux steps at large index.

## 4. Minor and cosmetic points

- C-04: the envelope modulations of Fig. 4(b), (d) look like photon-number peaks (with 3.8 detected photons and several steps each), so reading them as instability is not supported.
- F-02: photon energy was not varied; the link shown is to photon number.
- A-02: nothing shows that w/ξ = 128 limits the number of pairs; histograms reach about 30 steps.
- A-03: the statement that pair number depends on w/ξ was not found in the preprint of [8].
- B-04: proportionality shown in Fig. 6(a) is applied to the different data of Fig. 3(b).
- B-05: the fast-component areas do not identify vortices; fit windows are missing.
- B-06: τslow at 98 mK is compared with a time constant measured at 117 mK.
- C-06: Fig. 3(b)'s smallest step is larger than Fig. 4's, not ten times smaller.
- D-03: sub-nanosecond response rests on a velocity from a different material and regime.
- E-01: Fig. 7(a) says Tb = 97 mK, where Ic is about 5.1 µA, but plots up to 6 µA.
- F-01: Eγ/EΦ0 = 2.88 needs Lk of about 47 pH, not stated; 9.8 nH gives about 600.
- F-04: efficiency, dark counts and timing in this mode are not measured.
- Fig. 8's temperature is 97 mK in the caption and 98 mK in the text.

## 6. References

[17] supports the velocity quoted. [8] supports pair nucleation, and also single edge vortices; its w/ξ dependence of pair number was not found. [10] and [15] were read as preprints and support their background use, [15] in part. [12] and [13] could not be read. A theory of vortex-assisted photon counts (Bulaevskii, Graf and Kogan, 2012) [C-006] bears on the mechanism and is not cited. An earlier experimental test of detection-mechanism theories [C-007] is confirmed as a record only; its content was not read.

## 7. Methods

Sound: decay time against L/Rs; Φ0 area at two shunts; consistent zero-step fraction at the resolution point. Gaps: readout calibration and current budget; no vortex-specific control; no definition of g(2); decomposition windows and event counts; no light-off data; no data or code statement. One device.

## 8. What would settle the open questions

1. Raw step counts and the g(2) formula behind Figs. 7 and 8 (the smallest set).
2. Rs, pulse-height calibration and raw large-pulse traces for Fig. 4.
3. Steps per photon, mean and width, against Ib and Tb at two or more µin, with assignment fidelity.
4. A vortex-specific control: perpendicular field of both signs, or strips of other widths.
5. GHz-bandwidth pulses.
6. Several wavelengths.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: quantized pulse heights | established |
| B-02: first step area Φ0 | established |
| B-03: first step is one VAP phase slip | established in part |
| C-01: direct observation of VAP dynamics | established in part |
| C-02: distinct from resistance variation | established in part |
| C-03: phase dynamics, not resistive transitions | established in part |
| E-02: steps per photon stabilized | established in part |
| E-04: resolution emerges with suppressed fluctuation | established in part |
| E-05: photon-number resolution | established in part |
| F-03: first evidence of VAP-mediated detection | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | coherence length | 1 | Supported | none | High |
| A-02 | large w/ξ limits the number of pairs | 2 | Unsupported | Minor | Medium |
| A-03 | number of events depends on w/ξ (cited) | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | readout inductance and time constant | 1 | Supported | none | High |
| B-01 | equally spaced pulse heights | 2 | Supported | none | High |
| B-02 | first-step integral equals Φ0 | 2 | Supported | none | Medium |
| B-03 | minimum pulse is one phase slip | 2 | Partially Supported | Major | High |
| B-04 | proportionality up to index 17 | 1 | Partially Supported | Minor | High |
| B-05 | fast component is the flux traversal | 2 | Partially Supported | Minor | High |
| B-06 | slow component is resistive | 2 | Partially Supported | Minor | Medium |
| C-01 | direct observation of VAP dynamics | 3 | Partially Supported | Major | High |
| C-02 | distinct from resistance variation | 2 | Partially Supported | Major | High |
| C-03 | phase dynamics, not resistive transitions | 3 | Partially Supported | Major | High |
| C-04 | envelope modulations mean unstable generation | 2 | Unsupported | Minor | Medium |
| C-05 | cutoff set by the bias current | 1 | Contradicted | Major | Medium |
| C-06 | Fig. 3(b) step ten times smaller | 1 | Contradicted | Minor | High |
| D-01 | ten times faster than ETF-TES mode | 1 | Supported | none | High |
| D-02 | vortex velocity from NbC | 1 | Supported | none | High |
| D-03 | sub-nanosecond intrinsic response achievable | 2 | Partially Supported | Minor | Medium |
| E-01 | g(2) approaches unity | 2 | Partially Supported | Minor | High |
| E-02 | steps per photon become stabilized | 2 | Partially Supported | Major | Medium |
| E-03 | step counts at the Fig. 8 point are Poissonian | 2 | Contradicted | Major | High |
| E-04 | resolution emerges when fluctuation is suppressed | 3 | Partially Supported | Major | Medium |
| E-05 | photon-number resolution by counting | 2 | Partially Supported | Major | High |
| E-06 | 3.22 steps per photon | 2 | Supported | none | Medium |
| E-07 | inferred photon distribution is Poissonian | 1 | Supported | none | Medium |
| F-01 | energy ratio 2.88 | 2 | Cannot Evaluate | Minor | High |
| F-02 | statistical link to photon energy | 2 | Partially Supported | Minor | High |
| F-03 | first experimental evidence | 3 | Partially Supported | Major | Medium |
| F-04 | route to fast photon-number resolution | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zotova and Vodolazov 2012 | full_text | confirmed |
| C-002 | Dobrovolskiy et al. 2020 | full_text | confirmed |
| C-003 | Renema et al. 2013 | full_text | confirmed |
| C-004 | Hattori et al. 2022 | full_text | confirmed |
| C-005 | Engel et al. 2015 | metadata | unverified |
| C-006 | Bulaevskii et al. 2012 | abstract | confirmed |
| C-007 | Renema et al. 2014 | metadata | unverified |
| C-008 | Mattioli et al. 2015 | metadata | unverified |
| C-009 | Semenov et al. 2008 | none | unverified |

## Appendix C: Limits of this review

- Plot values were read from rendered figures; no raw data were available. The g(2) of Fig. 8(a) depends on those readings (1.65–2.3 under random 20 % errors in every bar).
- Several hosts were blocked by network settings (repositories at Zurich, Leiden and Eindhoven, PubMed), so [12], [13] and Renema 2014 were not read. No verdict rests on them.
- [8], [10], [15] and [17] were read as arXiv preprints.
- References [1]–[7] and [16] carry no identifiers and were not checked.
