# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: SEM; AFM; LC-MS; absorption and steady-state PL/PLE spectroscopy; relative PL quantum yield; standard addition; streak-camera time-resolved PL; steady-state and lifetime-based FRET efficiency; analytic dipole-coupling theory (Förster-type, distributed dipoles). Ad hoc items were written for four of them: FRET efficiency from steady-state spectra and lifetimes, relative quantum yield, the distance scaling and regime of the Förster-type model, and the donor-acceptor distance. No ad hoc items for SEM, AFM, LC-MS or standard addition: none of these carries a headline on its own, and their issues are covered by core items (P-3, P-5, P-8).

Dropped as not applicable: P-7 (randomization and blinding): the work is a physical-chemistry characterisation of prepared batches with no allocation to groups or subjective scoring. P-12 is answered "not applicable" in Phase 5 because the paper has no tier-3 claim.

### Core cards

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (spectra, decays, AFM, ratios) available, with a stated location? | C-AVAILABILITY 1 | Whole paper; no availability statement |
| P-2 | Is the analysis (spectral decomposition, global fits of streak images, J integral, rate calculation) described well enough to repeat? | C-AVAILABILITY 2 | Fig. 4, SI 6, SI 3, SI 7.4 |
| P-3 | Does each reported quantity (efficiencies, QYs, ratios, thickness, lifetimes, k_ET) carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | pp. 6, 9-10, SI 2, 4-7 |
| P-4 | Are uncertainties carried into derived quantities (z, ρ_A, J, k_ET, E_theory)? | C-UNCERTAINTY 2 | SI 7.4 |
| P-5 | Is the calibration of the measurements described (extinction coefficient, QY references, detector response, standard addition, AFM height)? | C-UNCERTAINTY 3 | SI 2, 3, 4, 5; p. 15-17 |
| P-6 | Is there a control in which the claimed effect (energy transfer, covalent binding) should be absent, and is it shown absent? | C-CONTROLS 1 | pp. 5-9, 14 |
| P-7 | Randomization, blinding or a pre-fixed analysis. | C-CONTROLS 2 | Dropped (see above) |
| P-8 | For each interpretation (energy transfer; covalent attachment; heterogeneity explanation of the lifetime), is each ordinary alternative tested by measurement? | C-CONTROLS 3 | pp. 5-10 |
| P-9 | Is each processing step (spectral decomposition, direct-excitation subtraction, global fit of streak images, baseline) described well enough to repeat? | C-PROCESSING 1 | Fig. 4, S9, S10; p. 17 |
| P-10 | Are raw and processed data shown together for the key results? | C-PROCESSING 2 | Fig. 4, S9, S10 |
| P-11 | Do the headline numbers survive reasonable changes in the decomposition and integration ranges? | C-PROCESSING 3 | SI 6.1-6.2 |
| P-12 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | No tier-3 claim |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Abstract claims |
| P-14 | Does each concluding statement correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract, p. 3, p. 12 |
| P-15 | Does any value lie beyond an established limit (QY, rates, efficiencies)? | C-EVIDENCE 4 | ΦD = 0.94; k_ET; E |
| P-16 | Are the same samples and values stated the same way everywhere? | C-CONSISTENCY 1 | Abstract, text, SI, Fig. 3 and Fig. 4 axes |
| P-17 | Can the derived numbers be recomputed from the stated inputs? | C-CONSISTENCY 2 | SI 4, 5, 6, 7.4 |
| P-18 | Does each figure show what the text says, with readable axes and units? | C-CONSISTENCY 3 | Figs. 2-4, S5-S10 |
| P-19 | Do separate measurements show different data? | C-CONSISTENCY 4 | Fig. 3e vs 4a vs S9 (the same 19:1 spectrum is shown three times by design); Fig. S5 panels |
| P-20 | Is the number of independent samples and replicates stated for each result? | C-STATISTICS 1 | Efficiencies, lifetimes, AFM |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | p. 9-10, 12 |
| P-22 | Are analysis choices (which sample is shown, fit ranges, exclusions) disclosed? | C-STATISTICS 3 | 19:1 only; SI 6 |
| P-23 | Does the scatter fit the measurement (fits in S5, S7, S8; decay noise in S10)? | C-STATISTICS 4 | SI 2, 4, 5, 6.3 |

### Ad hoc items

| Id | Question | Source (benchmark) | Where it applies |
|---|---|---|---|
| P-24 | For FRET efficiency from donor quenching, sensitized acceptor emission and donor lifetime: are the direct excitation of the acceptor and the donor emission tail in the acceptor channel corrected, are the quantum yields of both species taken under the same conditions as the hybrid, and do the three estimates agree or is the difference explained by a test? | Sapsford et al., Angew. Chem. Int. Ed. 45, 4562 (2006), doi:10.1002/anie.200503873 (record checked; text not opened) | Fig. 4, S9, S10; p. 9-10 |
| P-25 | Is there a control that excludes non-FRET quenching and non-covalent association of the acceptor: donor with unreactive or unlabelled acceptor, or acceptor-free silane, treated identically? | Same as P-24 (unverified judgement as to what it says on this point) | pp. 5-9 |
| P-26 | For the relative quantum yield: are standard and sample under comparable absorbance (low enough to avoid inner filter), is scattering by the suspension separated from absorption, and are the reference value and refractive indices stated? | Brouwer, Pure Appl. Chem. 83, 2213 (2011), doi:10.1351/PAC-REP-10-09-31 (record checked; text not opened) | SI 4, 5 |
| P-27 | Is the distance law of the model applied in the regime where it holds (relative sizes of z, the coherence size and the sheet size), and is it compared with the dimensionality scalings of Förster-type transfer (point-point 1/d^6, point-line 1/d^5, point-plane 1/d^4)? | Gaudreau et al., Nano Lett. 13, 2030 (2013), arXiv:1301.4681 (full text opened) | pp. 10-12, SI 7 |
| P-28 | Is the donor-acceptor distance measured or varied independently (not only estimated), so that a distance law can be tested, and is the position of the dye's transition dipole relative to the donor dipole plane accounted for? | Stryer and Haugland, Proc. Natl Acad. Sci. USA 58, 719 (1967), doi:10.1073/pnas.58.2.719 (record checked; text not opened; unverified judgement) | p. 6, SI 7.4 |

## Part B: Reference triage

The paper has 50 main-text references and 4 SI references (a subset). Record check: references 23, 32, 33, 49 and 50 were looked up by DOI with `verify_citations.py` (DOIs found by a Crossref title search, not given in the paper): all five records match as cited (ref. 49 is dated 1998 online and 1999 in print; the paper says 1999, which is the volume year; not a mismatch). No notices were attached to any of them. The other references have no identifier in the paper and were not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 23 (Thanippuli Arachchi et al., ACS Nano 18, 20422, 2024) | Source of bare-sheet thickness (2.7 nm), D = 0.7 nm, synthesis method, QY method, preservation of excitonic properties | pp. 4, 6, 16; SI 7.4 | matches | none found | high |
| 49 (Sumi, J. Phys. Chem. B 103, 252, 1999) | Theoretical basis: distributed dipole model | p. 10-11 | matches | none found | high |
| 50 (Cao, J. Phys. Chem. Lett. 13, 10943, 2022) | Theoretical basis: generalized RET with coherent composite states; renormalized cluster dipole; detailed balance | pp. 10-11; SI 7.3 | matches | none found | high |
| 32 (Chuang, Knoester & Cao, J. Phys. Chem. B 118, 7827, 2014) | Theoretical basis: 1D wire scaling and vanishing coupling for large coherence | p. 4; SI 7.2 | matches | none found | high |
| 33 (Mathur et al., ACS Nano 15, 16452, 2021) | One of several for sheet-regime FRET | p. 3 | matches | none found | medium |
| 47, 48 (Rurack & Spieles; Magde et al.) | Source of reference QY values (Rh101 0.91, R6G 0.93) | p. 9, 16 | not checked (no identifier) | not checked | medium |
| 29, 30 (Stryer & Haugland; Lakowicz) | Basis for FRET equations used for efficiencies | p. 8, SI 6 | 29 matches (DOI looked up by me); 30 is a book, not checked | none found | medium |
| 22 (Barotov et al.) | Background for TDBC sheets | p. 2, 7 | not checked | not checked | low |
| 46 (Estévez-Varela et al.) | Centrifugation isolation procedure | p. 7 | not checked | not checked | low |

Background references, low priority: 1-21, 24-28, 31, 34-45, 49 aside. Records not checked: no identifier in the paper. None is known to mismatch.

### Incomplete or placeholder citations

- "transferr" in "point-to-point Förster transferr.31-33" (p. 2): a typographical error, not a citation problem.
- Ref. 49 is formatted differently from the others ("Journal of Physical Chemistry B"). Cosmetic.
- SI references 1-4 repeat main references (Lakowicz, Chuang et al., Cao, Thanippuli Arachchi et al.). Cosmetic.
- SI Section 7.3 states "there is no quantum coherence between different clusters" with the superscript 3 (Cao 2022); see Phase 4 on whether that source supports the claim in the form given.

### Relevant uncited work

- Kuhn, H., J. Chem. Phys. 53, 101 (1970), doi:10.1063/1.1673749 (record checked; text not opened; unverified): treats classical energy transfer between planar assemblies of molecules and is the standard citation for a z^-4 dependence between a dipole and a plane; I expect a reader to want it cited because the paper presents the 1/z^4 law as a prediction of the new model. Content unverified in this run; used only as a pointer.
- Gaudreau et al. (2013), arXiv:1301.4681 (opened): states the ladder point-point d^-6, point-line d^-5, point-2D-array d^-4, point-bulk d^-3 as "well established" Förster-like scaling. Used in the review as the verified source for the 1/z^4 point.
