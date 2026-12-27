# Phase 1: Checklist and reference triage

Technique cards: no technique cards installed (ablation). Techniques used in the paper, all without a card: dc magnetometry (SQUID, ZFC/FC M(T) and M(H) loops), ac susceptibility of a granular superconductor, four-terminal transport (R(T,H), I-V and critical-current extraction), Hall-sensor field calibration, melt-processing and SEM microstructure of Cu-Nb alloys, and the analysis of Josephson-array interference with a 1970s coherence model [23].

User concerns: none (standard review, intake stated in the request).

## Part A: Checklist

Core cards (all seven applied; none dropped, though P-9 and P-10 apply only partly as noted).

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data behind the main results available, with a repository or a stated reason? | C-AVAILABILITY 1 | Figs 1-18; the missing Ic(H) figure |
| P-2 | Is the analysis described well enough to repeat (Eq. 45 fit, Eq. 55 variant, parameter choices)? | C-AVAILABILITY 2 | Sec III, Eqs 45-62 |
| P-3 | Does each reported quantity (Tc, TcJ, Hc fields, Ic, Jc, ξ, λ, κ, E_J, ΔH) carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | Abstract; Secs II.II-III |
| P-4 | Are uncertainties carried into derived quantities (ξ from Hc, κ, ⟨a⟩ and ⟨d⟩ from ΔH, E_J)? | C-UNCERTAINTY 2 | Eqs 8-18, 31-37, 57-62 |
| P-5 | Is the calibration of each instrument described (Hall sensor, magnet remanence, thermometry, ac susceptibility units)? | C-UNCERTAINTY 3 | Sec II.III Hall sensor; Figs 3-6 |
| P-6 | Is there a control comparison in which the claimed effect should be absent (e.g. a sample or temperature without the oscillations; a Cu-only or Nb-only reference)? | C-CONTROLS 1 | Ic(H) oscillations; double transition |
| P-7 | Were expectation-protecting steps taken (field-sweep order and protocol fixed in advance, blind extraction of Ic)? | C-CONTROLS 2 | Ic(H) extraction, 1e-7 V criterion |
| P-8 | For each headline interpretation, is each ordinary alternative tested by a measurement (percolating Nb network, inhomogeneous Tc, Nb shell/"cocoon", thermometry, geometric averaging)? | C-CONTROLS 3 | Claims on double transition, interference, phase randomisation |
| P-9 | Is each processing step between raw data and plotted/quoted value described (Ic criterion, normalisation of χ', field correction, fitting)? | C-PROCESSING 1 | Figs 3-6, 14-18; Eqs 45-55 |
| P-10 | Is the unprocessed data shown alongside the processed for the headline result (raw I-V for the Ic(H) curve)? | C-PROCESSING 2 | Figs 16-18 versus the absent Ic(H) figure |
| P-11 | Do the features a claim rests on survive reasonable changes to processing (voltage criterion, fit exponent)? | C-PROCESSING 3 | Ic oscillations; Eq 45 versus Eq 55 |
| P-12 | Is the strength of evidence for each tier-3 claim in proportion (interference, phase randomisation, quantum fluctuations)? | C-EVIDENCE 1 | Headline claims 2, 6-9 |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | Double transition (M, χ, R); Ic(H) oscillations |
| P-14 | Does each abstract and conclusion statement match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec IV; Sec V |
| P-15 | Does any value lie beyond established limits or best values of others (Hc2 = 15 kOe for Tc 7.5-8.2 K Nb; κ = 2.86; Tc 8.2 K vs 9.25 K; Hc1J)? | C-EVIDENCE 4 | Figs 9-13; Eqs 8-18 |
| P-16 | Does each quantity keep one value and unit wherever it appears (sample labels, Dm, Tc, TcJ, H1, Hc1J, d)? | C-CONSISTENCY 1 | Throughout |
| P-17 | Can the derived numbers be recomputed from the inputs (Eqs 5, 8-10, 12-14, 17-18, 20, 26, 32-37, 48, 59-62, Jc)? | C-CONSISTENCY 2 | Secs II-III |
| P-18 | Does each figure show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs 7, 9, 12, 16-18 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs 14 vs 15, 17 vs 18, 18 left vs right |
| P-20 | Number of independent samples behind each result, with the unit of replication named? | C-STATISTICS 1 | Two samples out of "more than 50"; one Ic(H) data set |
| P-21 | Effect sizes with uncertainties, not only thresholds? | C-STATISTICS 2 | All fits and "agreement" statements |
| P-22 | Are exclusions, representative-example choice, stopping rule and all comparisons disclosed? | C-STATISTICS 3 | Choice of which I-V curves, fields, and samples are shown |
| P-23 | Is scatter consistent with the stated measurement (noise at 1e-7 V; fit to Ic(H))? | C-STATISTICS 4 | Figs 11, 16-18 |
| P-24 | (ad hoc) Is the critical-current criterion stated as an electric-field criterion with voltage-tap spacing and current protocol, and is Ic reproducible between runs at the same T? Benchmark: standard four-probe practice of expressing Ic at a stated electric-field criterion (unverified judgement; no source opened). | ad hoc | Sec II.III; Figs 16-18 |
| P-25 | (ad hoc) Are bulk Nb benchmarks (Tc = 9.25 K, κ ≈ 1, Hc2) used correctly when comparing Cu-Nb results? Benchmark: Finnemore et al., Phys. Rev. 149, 231 (1966) (C-001). | ad hoc | Secs II.I-II.II |
| P-26 | (ad hoc) Is a direct percolating Nb network excluded as the cause of the low-temperature coupling, rather than Josephson coupling through Cu? Benchmark: Roberge and Fihey, J. Appl. Phys. 48, 1327 (1977) (C-002). | ad hoc | Sec II.II; Sec III; claims on 3D JJ array |
| P-27 | (ad hoc) Is the ΔH of an interference pattern tied to a physical flux-capturing area consistent with the junction geometry and the model used, and is the pattern shown in the data? Benchmarks: Rosenblatt, Rev. Phys. Appl. 9, 217 (1974) (C-003); Raboutou, Peyral, Rosenblatt, AIP Conf. Proc. 58, 272 (1980) (C-004). | ad hoc | Eqs 45-62 |
| P-28 | (ad hoc) For ac susceptibility of granular superconductors: is χ' normalised to the full-screening value with a demagnetisation correction, and does χ'' show the intergranular loss peak? Benchmark: standard granular ac-susceptibility practice as in Itzler et al. (C-006) for networks; applicability to bulk granular samples unverified judgement. | ad hoc | Figs 3-6 |

Items dropped: none. P-9, P-10 apply partly because no raw-to-plotted processing is described for the Ic(H) curve at all.

## Part B: Reference triage

Record check was done with the Crossref and arXiv records by `verify_citations.py` on 24 references that could be given an identifier (identifiers I located through Crossref searches, so the check confirms the existence and the author/year/title agreement of the cited work, not the identifier the paper gave): 24 matches. Where the paper gave no DOI, the match is on first author, year and venue as printed.

| Ref | Role in the paper | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [23] Rosenblatt et al. (1970-1988 series, including AIP Conf. Proc. 58, 33 and 273 (1980)) | Theoretical basis of the Ic(H) model (Eqs 38-46) and of the order parameter ψ = ⟨e^{iφ}⟩; cited for "effective-medium theory" | Abstract, Intro, Sec III, Sec V | Subentries (c) Rev. Phys. Appl. 9, 217 (1974), (e) AIP Conf. Proc. 58, 272 (1980; the paper says 273), (f) Physica B 152, 95 (1988), (b) Solid State Commun. 11, 427 (1972) match. "AIP Conf. Proc. 58, 33" not found as a separate record | none found | high |
| [24] Roberge and Fihey, J. Appl. Phys. 48, 1327 (1977) | Cu-Nb preparation and solubility, and cited with [25, 26] | Sec II.I, II.II | matches | none found | high (also the main alternative explanation, P-26) |
| [16] de Almeida, Aguiar, Passos, J. Electr. Electron. Eng. 3(2), 1 (2024) | Source of the synthesis route and of all SEM microstructure numbers (dm, Dm, ρ) | Intro, Sec II.I, III | Authors/title/year match an SSRN record (doi:10.2139/ssrn.4797006) and arXiv:2309.06385; the DOI printed in the paper ("10.33140/JEEE") is truncated and resolves only to the journal | none found | high (sole evidence for microstructure) |
| [1] Kamerlingh Onnes (1911, 1922) | Source for "Tc(Nb-bulk) = (9.25 ± 2.02) K" | Sec II.I, Sec III | Onnes' Leiden communications not found as records (no DOI); the Nb value is not an Onnes result | none found | medium (source of a key number; see C-001) |
| [47] Bean and Livingston, PRL 12, 14 (1964) | Cited for the Bean critical-state model | Sec III | matches (title: Surface Barrier in Type-II Superconductors) | none found | medium (cited for a different topic from its title; see Phase 4) |
| [18] Kulkarni et al., Int. J. Hydrogen Energy 37, 19092 (2012) | Cited for intrinsic Josephson effect in layered perovskites and as the "Ref. [18]" of the SEM photographs | Sec I; captions of Figs on pp4-6 | matches, but the record is a fuel-cell anode paper | none found | high for its use-record mismatch (the SEM figures are attributed to it) |
| [34] Wen et al., PRL 82, 410 (1999); [35] de Lima et al., EPL 51, 174 (2000) | One of several supports for reading the double transition as Josephson coupling between regions | Sec II.II | match (cuprate crystals) | none found | medium |
| [36] Deutscher and de Gennes, in Superconductivity (Parks, ed.), 1969 | Proximity-effect and BCS length relations; used for ξ ∝ 1/Tc, VF, κ comparison | Secs II.II, III | book chapter; not checkable here | not checked | medium (unverified) |
| [38] Lynton (1969, text 1962); [39] Blatter et al., RMP 66, 1125 (1994) | Table 2 λ0 values; E_J | Table 2, Sec III | [39] matches; [38] a book (year differs between caption 1962 and list 1969) | none found for [39] | medium |
| [40] Schmidt (Springer 1997) | Source for ρ ≈ 1e-24 Ohm cm in the superconducting state | Sec II.III | book; not checked | not checked | medium |
| [41] Maxwell, Treatise on Electricity and Magnetism (1873) | Basis of the alloy-resistivity formula (Eq 21) | Sec II.III | book | not checked | medium |
| [43] Kittel | "Debye" T^3 resistivity claim | Sec II.III | book | not checked | low |
| [44] Lawrence and Doniach (1971) | Hamiltonian (Eq 27) | Sec III | conference paper; no record found | not checked | low |
| [45], [46] Chen and Goldfarb, JAP 66, 2489 (1989); Araujo-Moreira et al., JAP 80, 3390 (1996) | Critical-state models for ac susceptibility | Sec III | match | none found | low |
| [21] Itzler et al., PRB 49, 6815 (1994) | Motivation (ac susceptibility of wire networks) | Intro | matches | none found | low (but opened, see Phase 4) |

Background, low priority. Record matches confirmed by the script: [3] Flokstra et al. PRL 120, 247001 (2018), [4] Chen et al. PRB 96, 020506 (2017), [5] arXiv:cond-mat/0306639, [6] Physica C 525-526, 61 (2016), [7] Drees et al. Nat. Commun. 5, 5731 (2014), [11] Miyata et al. Nat. Mater. 14, 775 (2015), [14] Fihey et al., J. Mater. Sci. 11, 2307 (1976), [17] Bednorz and Müller (1986), [19] Buisson et al. EPL 12, 727 (1990), [20] Abilio et al. PRL 83, 5102 (1999), [25] Li et al., Acta Mater. 46, 3849 (1998), [26] Tsuei et al., J. Mater. Sci. 8, 1307 (1973), [30] Josephson (1962), [32] Bardeen, Cooper, Schrieffer (1957). Not checked (no identifier or a book/news item/web page, so marked not checked): [1], [2], [8], [9], [10], [12], [13], [15], [22], [27]-[29], [31], [33], [37], [38], [40]-[44]. Background items whose subject differs from the sentence they are attached to: [9], [10], [12] (a conference talk and two news items used for "great potential for technological applications"), [7] (cobalt-oxide neutron scattering cited for nanoscale superconductivity), [18] (a fuel-cell anode paper cited for the intrinsic Josephson effect, see the table above). None carries a notice on the records that were found.

Incomplete or placeholder citations in the text:
- "Ref. [XX]" appears at least six times (Sec II.II p13 and Sec III pp28-32), standing for figures that are not in the PDF.
- "Shown in Ref. [18]" in six captions where [16] was evidently meant.
- Equations 44, 47 and 49 are blank or missing in the text; "graph 25", "figure 19" and "figure 26" are cited but do not exist in the numbering (Figs 1-18 only).
- The reference [22] is never cited in the text; [23] is cited as "(a)-(f)" bundles.
- Ref [1] gives Leiden communications, not a source for Nb.

Relevant work the paper does not cite, only where a specific source can be named:
- Finnemore, Stromberg and Swenson, Phys. Rev. 149, 231 (1966): the standard benchmark for the superconducting properties of pure Nb (Tc = 9.25 ± 0.01 K, κ ≈ 1); the paper uses the same Tc value with an uncertainty of ± 2.02 K and cites Onnes. Opened (abstract): C-001.

Reading list for Phase 4 is fixed in Phase 2.
