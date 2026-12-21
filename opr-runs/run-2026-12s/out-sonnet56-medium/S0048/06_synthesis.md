# Review of "Interplay of spin-lattice and electronic coupling far above Neel ordering in 2D antiferromagnetic CrPS4 and its interface manifestation"

| | |
|---|---|
| Paper | arXiv:2609.11203, v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that CrPS4 enters a coupled spin, phonon and electronic state below T* of about 120 K, far above its Neel temperature of about 38 K, attributes it to local octahedral distortion driven by short-range magnetic correlations, and reports that the effect passes into an adjacent In2Se3 layer. Departures of several phonons from a high-temperature anharmonic extrapolation above TN are shown, and short-range correlations above TN are supported by cited neutron work. A single temperature T*, a local distortion, stronger electron-phonon coupling and a proximity effect on In2Se3 are not established. The main reason is that the measurements do not separate the proposed effects from ordinary ones: no local structural probe, a photoluminescence step from fits not shown to be alike, and a heterostructure control that differs little from the sample.

**In plain language.** The authors heated and cooled a magnetic crystal and watched its vibrations, light emission and electrical behaviour. Several of these change well above the temperature where magnetic order appears. The data do not show that all the changes share one cause or happen at one temperature. They also do not show clearly that a neighbouring material feels the magnetism.

## 2. What the paper establishes

- The crystals are ordered and c-oriented (A-01, A-02, A-03), with a susceptibility peak near the known TN (A-04).
- A broad temperature series of 19 Raman modes with stacked spectra (B-01, B-02), changes at TN consistent with earlier work (B-11), and a mode near 177-187 cm-1 (A3) with a far larger low-temperature shift than the others (B-10).
- Resistance rises on cooling (C-01), with a plateau and a low-temperature saturation in the sample measured (C-02, in part).
- Vibronic sidebands become visible on cooling (D-01).
- The heterostructure thicknesses are measured (E-05), and the cited neutron result on in-chain correlations is reported correctly (F-03).

## 3. Main problems

### 3.1 Critical

#### I-1: No local distortion is measured, so the proposed mechanism is not shown (B-06, F-02)

The distortion is inferred from which phonons deviate, a b-axis anomaly reported elsewhere, and two XAS spectra. Fas et al. find the b minimum at 140 K in an average-structure measurement and attribute most Raman shifts above TN, though not that of the 184 cm-1 (A3) line, to lattice changes (C-001). Temperature-dependent Cr-S bond lengths (PDF or EXAFS) would decide it.

#### I-2: Photoluminescence does not show stronger electron-phonon coupling at T* (D-05, D-04)

The Huang-Rhys factor in Fig. 5f is 0.72-0.87 from 40 to 140 K and 0.23 at 170 K. The step is real as plotted and sits just above the 120-140 K range the paper calls T*, but it is not shown to compare one quantity: the only high-temperature fit shown (300 K) uses two broad peaks 83 meV apart, not the 29 meV replica. Earlier work finds the multi-peak band negligible above 150 K (C-004). One consistent progression fitted at all temperatures, with lifetimes, would decide it.

#### I-3: The influence on In2Se3 is not separated from the control (E-04, E-06, E-02, E-03)

The paper's evidence is that heterostructure data leave their fitted curves and isolated-flake data do not. Compared data against data (Fig. 7), two modes differ by about 0.27 cm-1 at 290 K and about 0 at 10 K, shrinking gradually with no step at TN or T*; the 90 cm-1 mode keeps an offset of about 0.2-0.6 cm-1 without a downward trend. The 104 cm-1 linewidths match the control (1.20 against 1.23 cm-1 at 40 K); the 90 cm-1 mode differs by about 0.3-0.4 cm-1 between 40 and 90 K. The isolated-flake curves bend little or not at all where Eq. 1 would flatten. Thermal-mismatch strain is not excluded. A non-magnetic underlayer device and direct difference plots would decide it.

### 3.2 Major

#### I-4: Anomalies above TN are real but their spin origin and a 120 K onset are not isolated (B-04, B-05, F-01)

Departures set in between about 120 K and TN depending on the mode. The baseline window is not stated and no lattice term is subtracted (C-001). Cited neutron work supports correlations to about 100 K without a special scale at 120 K (C-005). No measurement links the degrees of freedom to one another above TN.

#### I-5: Departures are not confined to CrS6 modes (B-07)

Modes assigned to P-S motion (A4, B5, A10) flatten below about 90-100 K by 0.2-0.35 cm-1, as much as the CrS6 modes B4 and B1 (Fig. S5, Table S1); Table 1 gives A4 a larger coupling than B4.

#### I-6: Coupling constants cannot be reproduced (B-09)

Eq. 3 vanishes at TN but the fit curves in Fig. S6 reach about 100 K, gamma is not given, and for B1, B3, A3, B4 and A11 the tabulated value is below the minimum implied by the 4 K residual (A3: 1.375 against at least 1.7).

#### I-7: Transport and photocurrent changes are not tied to one T* (C-04)

Both change across roughly 100-150 K, which covers the 120-140 K range the paper calls T*. The T* line is at about 133 K in Fig. 4a and 148 K in Fig. 4b, the photocurrent onset is not located, and one sample is shown.

#### I-8: The progression mode is not identified (D-03)

The 29 meV average agrees with the figure, but spacings spread over about 25-36 meV and B4 is chosen by energy coincidence alone; earlier work suggests another mode (C-004).

#### I-9: XAS does not show a ligand-field change at T* (D-06)

Two temperatures, differences comparable to baseline ripple, and an energy axis problem (D-07).

#### I-10: Novelty claim for the interface (F-05)

It depends on the proximity effect, which is not shown.

## 4. Minor and cosmetic points

- A-05 (Minor): plotted susceptibility gives C of about 0.11 emu K/mol against 1.875 for spin-only Cr3+ and about 4.1 reported (C-003). Check mass and units.
- C-05: the photocurrent falls below about 150 K; "sudden" and the link to distortion are not shown.
- D-02: the 2E assignment matches earlier work at low temperature; the 300 K band needs a caveat (C-004).
- E-01: a 0.3 cm-1 room-temperature shift, with CrPS4 paramagnetic, can also come from strain or substrate.
- A-06: the 120 K Curie-Weiss departure depends on an unstated fit window.
- A-07: the 2 T data (Fig. S3) still show a cusp at TN.
- A-08 (Cosmetic): methods name In2Se3 for STEM images of CrPS4.
- B-03: B1, B2, B3 harden on warming below about 100 K.
- B-08: A3 linewidth shows no anomaly at T*.
- C-02, C-03: saturation starts near 50 K; the hopping mechanism is untested.
- D-07: XAS peaks at 585.7 and 594.4 eV; CrPS4 Cr L3 is at 576.2 eV (C-002).
- D-08: the cited S enhancement could not be checked (C-006).
- F-04: earlier work had already examined lattice and Raman behaviour in this range (C-001).
- F-06: no device or ferroelectric property is measured.
- The abstract has "vibrionic"; Fig. 8's T* line (about 110 K) differs from its caption (120 K); Fig. S6 residual labels have the sign reversed.

## 6. References

Ref. 59 supports its use. Refs. 29, 31 and 60 support theirs in part: ref. 29 offers a structural explanation the paper does not discuss, and ref. 31 assigns high-temperature emission to another state. Ref. 52 supports the semiconducting behaviour. Refs. 28 and 30 were read only as abstracts. Ref. 7 has a first-author mismatch with its Crossref record (first author Fang, not Wang).

## 7. Methods

Sound: structural characterization, a wide Raman temperature series with raw stacks, four-probe transport, an in-device control region. Gaps: unstated fit windows and calibrations; an extraction of coupling constants that does not match its stated equation; a PL fit that changes with temperature; no non-magnetic heterostructure control; no magnetometry mass or Curie constant; one sample per measurement as far as stated; no data availability statement.

## 8. What would settle the open questions

Smallest set for the Critical findings: the first three.

1. Cr-S bond lengths against temperature (PDF or EXAFS), 40-200 K.
2. PL with one fit model, fine temperature steps and lifetimes.
3. Heterostructure with a non-magnetic underlayer, difference plots, several devices; field sweep through the CrPS4 spin-flop.
4. Phonon baseline with a measured lattice term, stated windows and uncertainties.
5. Repeated R(T) and dense photocurrent sampling.
6. Calibrated XAS and magnetometry.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: intercoupled state above TN | established in part |
| B-05: spin-phonon coupling up to T* | established in part |
| B-06: concomitant local lattice distortion | not established |
| D-05: electron-phonon strengthening at T* | not established |
| C-04: transport and optoelectronic changes at T* | established in part |
| F-02: mechanism | not established |
| B-10: A3 has the largest coupling | established |
| E-04: influence on In2Se3 | not established |
| E-06: modified In2Se3 dynamics, onset at T* | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | STEM order | 1 | Supported | none | Medium |
| A-02 | EDS uniformity | 1 | Supported | none | High |
| A-03 | XRD orientation | 1 | Supported | none | High |
| A-04 | Neel transition | 1 | Supported | none | High |
| A-05 | susceptibility scale | 1 | Contradicted | Minor | High |
| A-06 | Curie-Weiss departure at T* | 2 | Partially Supported | Minor | Medium |
| A-07 | cusp at 2 T | 1 | Contradicted | Minor | High |
| A-08 | material imaged by STEM | 1 | Contradicted | Cosmetic | High |
| B-01 | mode count | 1 | Supported | none | Medium |
| B-02 | no structural transition | 1 | Supported | none | Medium |
| B-03 | softening on warming | 1 | Partially Supported | Minor | High |
| B-04 | onset of anharmonic departure | 2 | Partially Supported | Major | Medium |
| B-05 | spin-phonon coupling up to T* | 2 | Partially Supported | Major | Medium |
| B-06 | local lattice distortion | 3 | Unsupported | Critical | Medium |
| B-07 | mode selectivity at T* | 2 | Contradicted | Major | Medium |
| B-08 | linewidth anomaly | 2 | Partially Supported | Minor | Medium |
| B-09 | coupling constants | 2 | Partially Supported | Major | Medium |
| B-10 | largest coupling in A3 | 2 | Supported | none | Medium |
| B-11 | anomalies at TN | 1 | Supported | none | Medium |
| C-01 | semiconducting resistance | 1 | Supported | none | High |
| C-02 | two resistance anomalies | 2 | Partially Supported | Minor | Medium |
| C-03 | transport mechanism | 2 | Unsupported | Minor | Medium |
| C-04 | changes at T* | 2 | Partially Supported | Major | Medium |
| C-05 | sudden photocurrent drop | 2 | Partially Supported | Minor | High |
| D-01 | sidebands on cooling | 1 | Supported | none | High |
| D-02 | PL assignment | 1 | Partially Supported | Minor | Medium |
| D-03 | progression mode | 2 | Unsupported | Major | Medium |
| D-04 | step in Huang-Rhys factor | 2 | Partially Supported | Major | Medium |
| D-05 | electron-phonon strengthening | 2 | Unsupported | Critical | Medium |
| D-06 | XAS lineshape change | 2 | Unsupported | Major | Medium |
| D-07 | XAS energy scale | 1 | Contradicted | Minor | High |
| D-08 | earlier S enhancement | 1 | Cannot Evaluate | Minor | Low |
| E-01 | room-temperature shift | 2 | Unsupported | Minor | Medium |
| E-02 | isolated-flake control | 1 | Partially Supported | Major | Medium |
| E-03 | linewidth departure | 2 | Partially Supported | Major | Medium |
| E-04 | proximity influence | 3 | Unsupported | Critical | Medium |
| E-05 | thicknesses | 1 | Supported | none | Medium |
| E-06 | modified In2Se3 dynamics | 3 | Unsupported | Critical | Medium |
| F-01 | intercoupled state above TN | 2 | Partially Supported | Major | Medium |
| F-02 | mechanism | 3 | Unsupported | Critical | Medium |
| F-03 | agreement with mPDF | 1 | Supported | none | High |
| F-04 | question unexplored | 2 | Partially Supported | Minor | Medium |
| F-05 | novelty of interfacial effect | 2 | Unsupported | Major | Medium |
| F-06 | device strategy | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fas et al., arXiv:2407.17912 | full_text | corrected |
| C-002 | Buccoliero et al., arXiv:2602.16083 | full_text | confirmed |
| C-003 | Pei et al., arXiv:1602.08174 | full_text | confirmed |
| C-004 | Kim et al., arXiv:2206.04194 | full_text | confirmed |
| C-005 | Baral et al., arXiv:2605.16541 | full_text | confirmed |
| C-006 | Budniak et al., Small 16, 1905924 | abstract | confirmed for abstract content only |
| C-007 | Nguyen et al., J. Mater. Chem. C 12, 12468 | abstract | confirmed |
| C-008 | Pandey et al., ACS Appl. Mater. Interfaces 18, 19797 | abstract | confirmed |

## Appendix C: Limits of this review

- Full texts of refs. 28, 30 and 40 were not reached (abstracts only); refs. 45 and 49-51 behind the fitting model were not opened.
- Values from figures were read from rendered panels (Fig. 7 and the Fig. 5 peak centres by pixel position, others by eye); differences of about 0.05 cm-1 are at the limit of that reading.
- No raw data are available.
- The benchmark for P-16 is unverified judgement.
