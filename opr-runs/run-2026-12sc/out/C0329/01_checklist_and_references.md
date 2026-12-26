# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: time-division multiplexed (TDM) noise aliasing, TES loop gain and stability, TES noise. Ad hoc items were written for all three. All seven core cards apply.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code or analysis detail available? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 2-4 |
| P-3 | Is there a comparison in which the effect should be absent (e.g. detectors of the earlier process)? Are alternatives tested by measurement? | C-CONTROLS | §3-4 |
| P-4 | Is the processing from timestream to plotted spectrum and predicted aliased spectrum described? | C-PROCESSING | Figs. 2-3 |
| P-5 | Does each conclusion correspond to a shown result, at the same strength? Is there more than one line of evidence? | C-EVIDENCE | abstract, §6 |
| P-6 | Are values and sample lists consistent across abstract, text, captions and figures? Do numbers recompute? | C-CONSISTENCY | whole paper |
| P-7 | How many detectors, modules and data sets stand behind each result, and how were examples chosen? | C-STATISTICS | Figs. 2-4 |
| P-8 | Does the aliasing prediction match the multiplexed data over the signal band (about 0.1-1 Hz for this scan strategy) and account for all the low-frequency noise? Benchmark: Kernasovskiy et al. 2012 (C-005); Ade et al., BICEP2 three-year data (C-008) | ad hoc | Fig. 2b |
| P-9 | Is the faster-multiplexing option bounded by SQUID settling time, and is its effect on noise measured? Benchmark: Fatigoni et al. 2024 (C-001) | ad hoc | §5 |
| P-10 | Are α, G, Tc, Pe (hence L) and the internal coupling γ measured, so that L can be compared with the stability limit γ+1? Benchmark: Sonka et al. (C-002); George et al. (C-003) | ad hoc | §2, §4 |
| P-11 | Is excess noise separated into candidate sources (excess Johnson noise, internal thermal fluctuation noise, electrothermal peaking)? Benchmark: George et al. (C-003); Kernasovskiy et al. (C-005) | ad hoc | §2-3 |
| P-12 | Are NET comparisons between bath temperatures made under matched optical conditions, with repeatability stated? Unverified judgement (no benchmark opened). | ad hoc | Fig. 4 |

No user concerns (standard review).

## Part B: Reference triage

Record checks by `verify_citations.py`. No notices were reported for any record found.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [3] Irwin & Hilton 2005 | theoretical basis (TES model, ideal noise terms) | §1, §2 | matches | medium (standard textbook chapter) |
| [4] Fatigoni et al. 2024 | background (TDM readout); holds data bearing on the multiplexing claims | §1 | matches; volume and DOI omitted in the list | high |
| [5] Weber et al. 2024 | sole support for the inverted process, its purpose and (with no data here) its sharper transitions | §1, §4 | not found (no DOI given; OpenAlex not searchable, web and Crossref title searches gave nothing) | high |
| [6] Sonka et al. 2018 | basis of the stability criterion; excess noise in TESs | §2 | matches preprint arXiv:1712.05496 (preprint year 2017) | high |
| [7] George et al. 2014 | sole support for excess noise tracking transition sharpness | §2 | matches | high |
| [8] Patel et al. 2026 (poster) | the only pointer attached to the α result | §4 | poster not retrievable; companion preprint with the same title and first author found, arXiv:2608.26202 | high |

Background, low priority: [1] (record matches; the list gives "BICEP/Keck Collaboration" where the record's first author is Ade), [2] (matches).

**Incomplete citations.** [4] and [5] lack volume, pages and DOI. [8] is a poster, which a reader cannot consult.

**Relevant work not cited.** Kernasovskiy et al., "Optimization and Sensitivity of the Keck Array", arXiv:1208.0857 (C-005): multiplexing-off 400 kHz TES noise spectra through the transition, excess noise at low bias that differs between detectors, and its aliasing penalty, on an earlier BICEP/Keck instrument.
