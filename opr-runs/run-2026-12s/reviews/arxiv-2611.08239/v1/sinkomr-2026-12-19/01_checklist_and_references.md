# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (T1) ac magnetic susceptibility in a dc field; (T2) specific heat by thermal relaxation in a field; (T3) field-sweep specific heat (C(H)) at fixed T; (T4) the classification of a superconductor as Type I or Type II. Ad hoc items were written for all four.

### Core items (from the cards in `references/checklists/INDEX.md`)

| Id | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data behind the main results available and is the location stated? | C-AVAILABILITY 1 | whole paper; no availability statement |
| P-2 | Is the analysis described well enough to repeat (relaxation fits, χ′ normalisation, field setting)? | C-AVAILABILITY 2 | Methods p. 1; Figs. 1–3 |
| P-3 | Does each reported quantity have an uncertainty? | C-UNCERTAINTY 1 | Tc, ΔC/γTc, Hc, κ, ξ0 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | ΔC/γTc ≈ 1.2; ξ0, κ range |
| P-5 | Are calibrations described (magnet field and its zero, thermometry, addenda, mass)? | C-UNCERTAINTY 3 | Methods; Figs. 1–3 |
| P-6 | Is there a control comparison in which the effect should be absent? | C-CONTROLS 1 | Figs. 1–3 |
| P-8 | Is every ordinary alternative to the headline interpretation tested by a measurement? | C-CONTROLS 3 | whole paper (Type I against low-κ Type II) |
| P-9 | Is every processing step between raw data and plotted result described? | C-PROCESSING 1 | Figs. 1–3 (units per g and per mol, relaxation fits) |
| P-10 | Are unprocessed data shown or available? | C-PROCESSING 2 | Figs. 1–3 |
| P-11 | Do the features survive reasonable processing choices? | C-PROCESSING 3 | Fig. 2 peak heights; Fig. 3 |
| P-12 | Is the evidence strong enough for the tier-3 claim? | C-EVIDENCE 1 | H-1, H-6 |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | H-1 |
| P-14 | Is each conclusion in the abstract and conclusion traceable to a result, no stronger than it? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-15 | Does a quoted value lie beyond an established limit or far from previous values, and is it explained? | C-EVIDENCE 4 | Hc, ξ0, κ, ΔC vs. [3–5, 10] |
| P-16 | Are the same samples and values named consistently everywhere? | C-CONSISTENCY 1 | Methods; Figs. 1–3; captions |
| P-17 | Can quoted derived numbers be recomputed from the inputs? | C-CONSISTENCY 2 | Eq. (1); ΔC/γTc ≈ 1.2 |
| P-18 | Does each figure show what the text and caption say? | C-CONSISTENCY 3 | Figs. 1–3 |
| P-19 | Where panels are separate measurements, do they show separate data? | C-CONSISTENCY 4 | Fig. 2a/2b; Fig. 3a/3b |
| P-20 | Is the number of independent samples stated and sufficient? | C-STATISTICS 1 | two crystals for C; one for χac |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Hc(T), peak amplitudes, hysteresis width |
| P-22 | Are analysis choices (which curves to show, sweep protocol) disclosed? | C-STATISTICS 3 | Figs. 1–3 |
| P-23 | Does the scatter fit the measurement? | C-STATISTICS 4 | Figs. 1–3 |

**Dropped:** C-CONTROLS 2 (randomisation, blinding). It plainly does not apply to a bulk physical-property measurement on a few crystals, and the question is not what separates the claim from its alternatives here.

### Ad hoc items (technique-specific, each with its benchmark source)

Benchmarks use sources that were opened in this run: C-001 = Singh et al. PRB 76, 214510 (2007), the paper's ref. [3]; C-002 = Bekaert et al. PRB 94, 144506 (2016), ref. [10]; C-003 = Zhao et al., "Type I Superconductivity in YbSb2 Single Crystals", PRB 85, 214526 (2012), arXiv:1202.4772 (abstract only). Where no source was opened the item is marked "unverified judgement".

| Id | Technique | Question | Benchmark | Where |
|---|---|---|---|---|
| P-24 | T4 | Does the paper estimate κ, or compare its own Hc(T) with the thermodynamic Hc from C(T), and does it deal with the Type-II classification argument of [3] (Hc(0) from the BCS relation compared with the measured low-temperature critical field, and κ from λ and ξ)? | C-001 (Sec. on thermodynamic argument, Eqs. 16–19); C-003 (criteria used for YbSb2: κ, M(H), DPE, order of transition) | Sec. I, III, IV |
| P-25 | T4 | Is a magnetisation curve M(H), corrected for demagnetisation, shown (Type I: reversible, linear to Hc, a jump; Type II: Hc1 and a tail to Hc2)? Is any direct test of the intermediate state shown (imaging, μSR)? | C-001 (M(H) in its Figs. 9–10); C-002 (states that imaging of the intermediate state would be the direct experimental proof) | Sec. III |
| P-26 | T1 | For the DPE peak: does its width and amplitude agree with the intermediate state for the stated demagnetisation factor (width N·Hc/|dHc/dT|), and is the same positive χ′ excluded for a weakly pinned low-κ Type-II sample? Is χ″ shown? | Hein and Falge, Phys. Rev. 123, 407 (1961) (metadata only): unverified judgement | Fig. 1 |
| P-27 | T2 | For the "divergent first-order" peaks in C(T): is the latent heat extracted from the peak area and compared with L = −(T V/4π) Hc dHc/dT? Is the relaxation analysis for a first-order transition described? Is the peak excluded as the mean-field second-order jump at Hc2 expected for κ near 1/√2? | C-003 (abstract: "field-induced change from second to first order phase transition" is an accepted criterion); GL jump at Hc2 is a recalled textbook result, unverified judgement | Fig. 2 |
| P-28 | T3 | For the field-sweep hysteresis: is the zero of field established (remanent field of the superconducting magnet, which is sweep-direction dependent), are sweep rate and protocol given, and is a rigid shift between up and down sweeps separated from supercooling (supercooling moves only the edge where |H| decreases)? | unverified judgement (no source opened) | Fig. 3 |

## Part B: Reference triage

Record checks were made with `verify_citations.py` (Crossref, arXiv). "Matches" means first author, year and venue agree; the titles were then compared by hand against the Crossref record. Notices: none were found in the Crossref records fetched.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [3] Singh, Niazi, Vannette, Prozorov, Johnston, PRB 76, 214510 (2007) | Sole experimental basis of the earlier "low-κ Type-II" classification (κ ≈ 1–2, ΔC/γTc ≈ 0.94–1.32, Hc–T shape); source of the Type-I-like M(H), growth method and Tc | Intro p. 1; Methods p. 1; Sec. III B | matches (title: "Superconducting and normal-state properties of the layered boride OsB2") | none found | **high** |
| [10] Bekaert et al., PRB 94, 144506 (2016) | Theoretical basis for κ = 0.10–0.24 and "deep inside the Type-I regime" (vF, ξ0); Fermi velocities | Intro p. 1 | matches (title: "Anisotropic type-I superconductivity and anomalous superfluid density in OsB2") | none found | **high** |
| [11] Bekaert, Milošević, Partoens, "Microscopic values of OsB2", Univ. Antwerp report (2015) | Source of numbers (vF, ξ0, κ ranges) | Intro p. 1 | not checked (no identifier; unpublished report) | not checked | **high** (key numbers) |
| [4] Singh et al., PRB 82, 144532 (2010) | Single-crystal data, SdH oscillations, vF; part of the earlier Type-II classification | Intro p. 1; Methods p. 1 | matches (title: "Multigap superconductivity and Shubnikov–de Haas oscillations in single crystals of the layered boride OsB2") | none found | **high** |
| [12] Leng et al., PRB 100, 224501 (2019) | Analogue (PdTe2 as established Type-I) for the novelty and "joining" claims | Intro p. 1; Sec. IV | matches (title: "Type-I superconductivity in the Dirac semimetal PdTe2 probed by μSR") | none found | medium |
| [13] Gao, Wang, Chen, PRB 113, 075115 (2026) | Analogue (YbSb2) for the same claims | Intro p. 1; Sec. IV | **not found** (Crossref has no record for the DOI formed from this citation) | not checked | medium |
| [14] Hein and Falge, Phys. Rev. 123, 407 (1961) | Source for the DPE as observed in elemental Type-I superconductors | Sec. III A | matches (title: "Differential Paramagnetic Effect in Superconductors") | none found | medium |
| [5] Suh et al., PRB 76, 144511 (2007) | One of three references for the earlier classification and anomalies [3–5] | Intro p. 1 | matches (11B NMR in OsB2 and RuB2) | none found | medium |
| [6] J. Singh et al., PRB 97, 054506 (2018) | RuB2 Tc; the title is "Possible multigap type-I superconductivity in the layered boride RuB2" | Intro p. 1 | matches | none found | medium |
| [1], [2], [7], [8], [9] | Background (MgB2, RuB2 point-contact spectroscopy, topological Z2 metal and time-reversal breaking in RuB2) | Intro p. 1 | [1] [2] [7] match. [8] was first reported as not found by DOI (a DOI formed from "PRB 113, 134529 (2026)"); Phase 7 found its Crossref record (DOI 10.1103/l3bd-c4my). [9] arXiv:2610.26264: the lookup failed in this phase; confirmed at abstract level later (C-009). | none found | low |

**Incomplete citations in the text:** none with a missing entry. Refs [9] and [11] are incomplete as references: [9] gives an identifier only (no title) and [11] is an unpublished report with no identifier.

**Relevant work not cited** (each opened in this run at the level stated in `citations.json`):
- Zhao et al., "Type I Superconductivity in YbSb2 Single Crystals", PRB 85, 214526 (2012), arXiv:1202.4772 (abstract opened): the original YbSb2 report. It presents the same set of hallmarks (DPE, field-induced change of order of the transition) together with a κ estimate and M(H) isotherms. The paper cites only a 2026 reference [13] for YbSb2.
- D. Singh et al., "Coexistence of type-I and type-II superconductivity in topological superconductor PdTe2", arXiv:1910.13773 (abstract opened): μSR finds mixed type-I/type-II behaviour in PdTe2, a contrary result to the one the paper takes from [12].
- Gupta et al., "Type-II superconductivity in the Dirac semimetal PdTe2", arXiv:2604.11047 (abstract opened): reports type-II behaviour in mosaic PdTe2 crystals and that disorder can change type I to type II.
- The Bekaert et al. paper [10] is cited, but its statement that "imaging of the intermediate state of OsB2 should be performed" as the direct experimental proof is not mentioned in the paper.

## Reading list for Phase 4

[3], [10], [4] (record only; full text not reachable), [11] (not reachable), [12] and [13] (record only), and the uncited Zhao 2012 (abstract). See the Phase 2 registry for the final list.
