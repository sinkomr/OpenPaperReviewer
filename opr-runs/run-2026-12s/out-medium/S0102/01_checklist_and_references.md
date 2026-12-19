# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (standard review). All seven core cards apply; no core item is dropped. Techniques the paper uses: ZF and LF µSR with multi-component fits; Redfield analysis of λ(H); machine-learned muon-site prediction with dipolar-field sums. Ad hoc items were written for all three. Benchmark sources for the ad hoc items: C-001 (MEOWN preprint, opened), C-002 (the neutron paper the µSR paper builds on, opened), C-003 (µSR primer, record checked only: unverified judgement), C-004 (muon spectroscopy textbook, not opened: unverified judgement).

### Core cards

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability; refs [47], [48] |
| P-2 | Is analysis code available or the analysis described well enough to repeat? | C-AVAILABILITY 2 | Eqs. 2–4; WiMDA fits; MEOWN |
| P-3 | Does each reported quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Table I; Redfield fits; A1/A2 ratios |
| P-4 | Are uncertainties carried through to derived quantities? | C-UNCERTAINTY 2 | Table I (τc, ν), dipolar fields |
| P-5 | Is calibration of each instrument described? | C-UNCERTAINTY 3 | α values, Sec. II |
| P-6 | Is there a control comparison in which the effect should be absent? | C-CONTROLS 1 | Ho vs Gd; paramagnetic reference |
| P-7 | Protection against expectation (blinding, pre-fixed analysis)? | C-CONTROLS 2 | Fit-model choices, Eq. 2/3 |
| P-8 | Are ordinary alternatives tested by measurement, not argued? | C-CONTROLS 3 | Interpretation of two components; incomplete decoupling |
| P-9 | Is every processing step from raw data to plot described? | C-PROCESSING 1 | Fits, background, binning |
| P-10 | Are unprocessed data shown alongside processed ones? | C-PROCESSING 2 | Figs. 2, 5, 8 |
| P-11 | Do the features survive reasonable changes of processing choices? | C-PROCESSING 3 | A1/A2 swaps, fixed Abg, Redfield |
| P-12 | Evidence strength against claim size for tier-3 claims | C-EVIDENCE 1 | H1, H4, H6 |
| P-13 | More than one independent line of evidence per headline claim? | C-EVIDENCE 2 | All headline claims |
| P-14 | Are conclusions stated no more strongly than their results? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-15 | Values beyond established limits? | C-EVIDENCE 4 | Hloc, τc vs observed λ |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | TN1, moments, sample list |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | Table I, A1 + A2 sums, "2/3 drop" |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3, 4, 6, 7; figure numbering |
| P-19 | Are separate measurements separate data? | C-CONSISTENCY 4 | Fig. 3a vs Fig. 8b, Fig. 6 vs Fig. 8 |
| P-20 | Sample size and unit of replication stated? | C-STATISTICS 1 | One sample per compound |
| P-21 | Effect sizes with uncertainties, not only thresholds? | C-STATISTICS 2 | Table I; A1/A2 |
| P-22 | Analysis choices disclosed? | C-STATISTICS 3 | Fixed Abg, model choice, field range |
| P-23 | Scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 3a, 6, 8b point-to-point jumps |

### Ad hoc items (µSR; muon-site calculation)

| Id | Question | Source | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | Is the fit function identifiable: are the two components separable, and does the paper establish whether a component is static or dynamic from the data? | ad hoc | C-003, C-004 (unverified judgement) | Eqs. 2, 3; Figs. 3, 4 |
| P-25 | Does the field scale implied by the fitted relaxation (rate / γµ, with γµ = 2π × 135.5 MHz/T) agree with the internal fields quoted from Redfield or from dipole sums? | ad hoc | C-003, C-004 (unverified judgement) | Table I; Fig. 3d; p. 10 |
| P-26 | Is the LF decoupling argument tied to the field range reached (decoupling needs H well above the static internal field)? | ad hoc | C-004 (unverified judgement) | Figs. 5, 6, 8 |
| P-27 | Is the time window or missing fraction of a pulsed-source measurement discussed when a signal lacks oscillations and loses most of its initial asymmetry? | ad hoc | C-003 (unverified judgement) | Figs. 2, 3a, 3c |
| P-28 | Is the muon-site method validated on cases independent of the data it is used to explain, and are site energies and bond geometries reported? | ad hoc | C-001 | Figs. 9; pp. 9–10 |
| P-29 | Are the moment sizes and magnetic structures used in the dipole sums those of the cited neutron work (and is a structure for Gd given)? | ad hoc | C-002 | p. 10 |

## Part B: Reference triage

Records checked with `verify_citations.py` (Crossref, arXiv) for the references with identifiers that the argument leans on: [18], [20], [28], [35], [41] match; [22] matches except year (arXiv 2025 vs the journal year 2026 cited: preprint versus journal date, not an error). All others: not checked (no identifier given in the paper, or background). No notices found on the records checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [18] Basu et al., PRB 102, 020409 (2020) | Source of TN1 (~50 K), K1/K2 phase coexistence, moments used in dipole sums, "predicted in previous neutron studies" | p. 1 intro, pp. 3, 5, 9, 10 | matches | none found | high |
| [35] Pandey et al., MEOWN, arXiv:2609.17063 (2026) | Basis of the muon-site method (headline claim H4) | p. 3, pp. 9–10 | matches | none found | high |
| [36] Slichter, Principles of Magnetic Resonance | Theoretical basis of Eq. 4 (Redfield) | p. 7 | not checked (book) | not checked | medium (judgement on use: textbook form of Eq. 4 is standard) |
| [21] Doi & Hinatsu, J. Mater. Chem. 12, 1792 (2002) | Gd sample preparation, TN = 14.5 K, earlier asymmetry result | pp. 3, 5 | not checked | not checked | medium |
| [37], [38] Jeevan et al.; Gill et al. | "Similar effects have been discussed" for A1/A2 covariance | p. 8 | not checked | not checked | medium |
| [41] Zorko et al., Nat. Commun. 5, 3222 (2014) | Comparison: frustration-induced nanoscale inhomogeneity | p. 11 | matches | none found | low |
| [28], [29], [30] µSR primer and textbooks | Background on µSR | pp. 1–3 | [28] matches; [29], [30] not checked | none found | low |
| [20], [22] Kushwaha et al.; Kumar et al. | Ho ferroelectricity, magnetocaloric comparison | pp. 1, 10 | [20] matches; [22] year differs only because of preprint date | none found | low |

Background, low priority, all others: [1]–[17], [19], [23]–[27], [31]–[34], [39], [40], [42]–[46] (records not checked or checked above; none with a notice or mismatch found). [47], [48] are beamtime-proposal citations without identifier or link: not checked.

Reading list for Phase 4: [18] and [35] (high priority); both were opened in this run (arXiv full texts).

### Incomplete or placeholder citations

- [47], [48] give only a title and year for the ISIS beamtime allocations, with no DOI or link; the text's "Proposal no. RB2510553 / XB2590019" is the only handle.
- [35] gives, besides the arXiv entry, a "copyright agreement" number for the code, with no repository or release.
- No "[ref]" placeholders or citations without list entries were found.

### Relevant work not cited

None that I can name with a specific source I have opened.
