# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: single-crystal XRD θ-2θ; HAADF-STEM/EDS; polarised and temperature-dependent Raman (bulk CrPS4 and a CrPS4/In2Se3 stack); SQUID magnetometry with a Curie-Weiss analysis; four-probe resistance; two-probe photoconductivity; photoluminescence with a Huang-Rhys analysis; Cr L-edge XAS at two temperatures; AFM and a van der Waals heterostructure. Ad hoc items were written for the five that carry a headline: Raman spin-phonon analysis, PL vibronic analysis, transport and photoconductivity, Curie-Weiss analysis, and the heterostructure proximity test. XRD, STEM, EDS and XAS got no ad hoc items (they carry no headline on their own; XAS is covered by P-18 and P-34).

All seven core cards apply. No core item was dropped. Items marked * are the ones I expect to matter most.

### Core cards

C-AVAILABILITY (applies: whole paper)
- P-1. Are the data behind Figs 2-8 available, and does the paper say where? (no statement found, p. 1-16)
- P-2. Is the analysis described well enough to repeat: fit ranges and parameters of Eqs 1-3, definition of T*, Gaussian decomposition of the PL spectra? *

C-UNCERTAINTY (Figs 2-8, Table 1)
- P-3. Does each reported quantity (mode frequencies, widths, λ in Table 1, S, T*) carry an uncertainty with a stated origin? *
- P-4. Are uncertainties carried into derived quantities (Δω, λ, S, ΔQ, "T*")?
- P-5. Is the sample temperature calibrated (laser heating at 3-4 mW, cryostat sensor offset, the "~100 K" cold finger of the XAS)? *

C-CONTROLS
- P-6. For each headline effect, is there a comparison where the effect should be absent (a non-magnetic analogue for the Raman anomalies; a non-magnetic underlayer for the In2Se3 result; a second flake or crystal)? *
- P-7. Was the temperature T* fixed in advance or chosen after seeing the deviation? Was the choice of which modes to show made blind? *
- P-8. For each headline interpretation, is every ordinary alternative excluded by a measurement (thermal expansion, laser heating, contacts, Fano/magnon PL structure, strain transfer)? *

C-PROCESSING (Raman fits, Gaussian PL fits, Curie-Weiss fit, XAS)
- P-9. Is each step between spectra and plotted values described (baseline, fit window, constraints, Eq. 1-2 fit range)? *
- P-10. Are unprocessed data shown beside processed ones for the key results (PL decomposition at 120 K; heterostructure spectra at 40-120 K)?
- P-11. Do the features survive reasonable changes in the fit range or the decomposition? *

C-EVIDENCE
- P-12. Is the evidence for the tier-3 claims (H-7, H-9) stronger than for routine results? *
- P-13. Does more than one independent measurement support each headline claim, with the same T*? *
- P-14. Does each conclusion in the abstract and the conclusion correspond to a specific result, stated no more strongly? *
- P-15. Does any value lie beyond established limits or far outside comparable systems (S ≈ 0.8 for a spin-flip d-d transition; a 0.3 cm⁻¹ interface shift; 0.1-0.2 cm⁻¹ anomalies)?

C-CONSISTENCY
- P-16. Same samples and same values everywhere: TN (38 vs 40 K), T* (120, 130, 110, 133, 148, 140-170 K), B4 wavenumber (231 vs 234 cm⁻¹), samples listed for each figure. *
- P-17. Can the quoted numbers be recomputed (meV ↔ cm⁻¹ ↔ nm; S = I1/I0 and the printed Franck-Condon formula; 0.1 µA × 13.6 MΩ)?
- P-18. Does each figure show what the text says (text says only CrS6 modes deviate at T*; "sudden" rise and drop; "matched the optical image")? *
- P-19. Are panels presented as separate measurements different data (Fig. 3 vs Fig. 8; Fig. 2 vs Fig. S5)?

C-STATISTICS
- P-20. How many independent samples stand behind each result (crystals, heterostructures, thermal cycles)? *
- P-21. Are conclusions based on effect size with uncertainty (Δω of 0.05-0.2 cm⁻¹ against ± 0.03-0.15)? *
- P-22. Were analysis choices disclosed (which modes shown, fit windows, T* by eye)?
- P-23. Does the scatter fit the measurement (Raman peak positions at ± 0.02-0.03 cm⁻¹ against ≈ 1 cm⁻¹ resolution; PL S error bars of ± 0.01)?

### Ad hoc items

Raman spin-phonon analysis. Benchmark for the formalism: Granado et al., Phys. Rev. B 60, 11879 (1999), doi:10.1103/physrevb.60.11879; Lockwood and Cottam, J. Appl. Phys. 64, 5876 (1988), doi:10.1063/1.342186 (both opened in Phase 4 or marked unverified).
- P-24 (ad hoc). Does the reference curve contain only the three-phonon (Balkanski) term, so that any thermal-expansion (quasi-harmonic) frequency shift is attributed to spin-phonon coupling? Is the b-axis anomaly of ref. [29] that the paper cites propagated to the expected frequency shift? *
- P-25 (ad hoc). Is "deviation from the anharmonic curve" defined by a criterion (a multiple of the fit residual above T*) and a fit window, with T* given with an uncertainty? *
- P-26 (ad hoc). Is the spin-phonon model (Eq. 3, φ = (1 - T/TN)^γ) applied inside its range (T < TN), and are γ, the onset temperature and the uncertainty of λ given? *
- P-27 (ad hoc). Were all 19 modes treated alike, and does the claim about which modes deviate at T* hold for each mode in Table S1 (Fig. S5)? *
- P-28 (ad hoc). Was the laser power varied to exclude local heating (632.8 nm is absorbed by CrPS4)? Unverified judgement (no single benchmark source).

PL vibronic analysis. Benchmark: Y. Zhang, J. Semicond. 40, 091102 (2019), doi:10.1088/1674-4926/40/9/091102 (ref. [57] of the paper).
- P-29 (ad hoc). Is S obtained from a progression whose components are resolved, equally spaced and assigned to one mode, at every temperature plotted (including 300 K)? *
- P-30 (ad hoc). Does the mode assigned to the progression have the symmetry (totally symmetric) and the displacement the formula for ΔQ requires, and is a Huang-Rhys factor near 1 plausible for a transition within the t2g³ configuration? Unverified judgement for the second part.
- P-31 (ad hoc). Are other origins of the structure at 905-940 nm excluded (Fano interference, magnon or phonon sidebands, ref. [27] and [55])? *

Transport and photoconductivity. No single benchmark: unverified judgement from standard practice in two- versus four-probe measurements.
- P-32 (ad hoc). Are sample geometry, contact type and I-V linearity stated, and is the flat low-temperature resistance excluded as an instrument or contact limit? *
- P-33 (ad hoc). Is the temperature sampling dense enough around T* to locate a change there, and is a two-probe photocurrent at one bias separated from contact barriers and absorption changes? *

Curie-Weiss analysis. Benchmark: S. Mugiraneza and A. M. Hallas, Commun. Phys. 5, 95 (2022), doi:10.1038/s42005-022-00853-y.
- P-34 (ad hoc). Are the Curie-Weiss constants, the fit window and the sensitivity of "T*" to the window given? *
- P-35 (ad hoc). Is the departure from a Curie-Weiss line at 120 K tied to short-range ferromagnetic order rather than to the temperature range chosen for the fit?

Heterostructure proximity test. Unverified judgement (no single benchmark).
- P-36 (ad hoc). Is there a control stack (In2Se3 on a non-magnetic or on a non-anomalous layer, same thickness), and are the "isolated" and "overlap" spectra from regions with the same substrate and strain? *
- P-37 (ad hoc). With a ≈ 96 nm In2Se3 flake, what fraction of the probed volume is within interaction range of the interface? *
- P-38 (ad hoc). Is a strain mechanism (differential thermal expansion, magnetostriction of CrPS4 at TN, the b-lattice anomaly) excluded as the carrier of the "proximity" effect? *
- P-39 (ad hoc). Does the CrPS4 flake in the stack itself show the same T* and TN in its Raman modes?

## Part B: Reference triage

Record check: all 62 references (a DOI found by a Crossref title search of the printed reference; arXiv identifiers for [59] and [60], as printed in the paper) were looked up with `verify_citations.py`; 61 match author, year and title. Ref. [7] is a mismatch in the first author (paper: X. Wang; record: Fang et al.), background only. Ref. [44] is printed without a title ("Pankaj K. Pandey ... APPLIED PHYSICS LETTERS 102, 142401 (2013)"); the record is "Signature of spin-phonon coupling in Sr2CoO4 thin film: A Raman spectroscopic study". Ref. [24]: the title-search DOI was wrong, the correct DOI (10.1002/adma.202001200) is the one checked. Refs [29] (record year 2024 online, paper says 2025) and [60] (record title "Ligand Mediated Magnetic Coupling Across Metamagnetic Transitions in CrPS4", paper "Ligand-mediated magnetoelectronic coupling across metamagnetic transitions in CrPS4") differ slightly. No correction, expression of concern or retraction was reported on any record. Not looked up: none.

References that lean on the argument:

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [28] Pandey et al., ACS AMI 18, 19797 (2026) | basis of the method (mode assignments in Table S1; TN anomalies "similar to earlier reports") | pp. 5, 19-20 | matches | none | high |
| [29] Fąs et al., Adv. Opt. Mater. 13 (2025) | sole support for the b-lattice anomaly at ≈ 130 K, i.e. for the existence of T* | pp. 2, 4, 14 | matches (year differs) | none | high |
| [30] Budniak et al., Small 16, 1905924 (2020) | source of a number (slope change of absorption edge at 120-140 K); comparison of S | pp. 2, 15 | matches | none | high |
| [31] Kim et al., ACS Nano 16, 16385 (2022) | theoretical basis of the PL assignment (2E→4A2, fluorescence above 130 K) | pp. 2, 10 | matches | none | high |
| [40] Nguyen et al., J. Mater. Chem. C 12, 12468 (2024) | comparison: prior temperature-dependent Raman study of CrPS4 | p. 4 | matches | none | high |
| [59] Baral et al., arXiv:2605.16541 (2026) | sole independent support for short-range ferromagnetic correlations above TN | p. 15 | matches (arXiv) | none | high |
| [27] Gu et al., ACS Nano 14, 1003 (2020) | background for the PL; source of an alternative (quantum interference) | p. 2 | matches | none | medium |
| [55] Riesner et al., J. Chem. Phys. 156 (2022) | basis of the PL assignment; alternative (Fano resonances) | p. 10 | matches | none | medium |
| [60] Buccoliero et al., arXiv:2602.16083 | supports the XAS interpretation | p. 15 | matches (title differs) | none | medium |
| [24] Peng et al., Adv. Mater. 32, 2001200 (2020); [25] Calder et al., PRB 102 (2020) | source of TN and magnetic structure | pp. 2, 5 | matches | none | medium |
| [26] Multian et al., Adv. Sci. 12 (2025) | support for strong spin-lattice coupling in CrPS4 (optical) | p. 2 | matches | none | medium |
| [45] Balkanski 1983, [46] Klemens 1966 | basis of the anharmonic model | pp. 5 | matches | none | medium |
| [48] Granado 1999, [49] Lockwood 1988, [50] Hung 2010, [51] Araújo 2020, [47] Ghosh 2021 | basis of the spin-phonon formalism (Eq. 3 and λ) | p. 6 | matches | none | medium |
| [57] Zhang 2019, [62] Huang-Rhys 1950, [56] O'Donnell 1991 | basis of the Franck-Condon / S analysis | pp. 10, 15 | matches | none | medium |
| [58] Jangra 2025 | source of the In2Se3 Raman assignments | p. 11 | matches | none | medium |
| [52] Pei 2016 | comparison: CrPS4 semiconducting transport | p. 9 | matches | none | low |

Background, low priority, record matches: [1]-[6], [8]-[23], [32]-[39], [41]-[44], [53], [54], [61]. Mismatch or oddity in record: [7] (first author), [44] (no title printed).

Incomplete or placeholder citations in the text: p. 5, "respectively. [45,46] and the remaining Raman mode frequencies ..." (a clause is missing before the references); p. 15, the Huang-Rhys definition ends with "[ ], where K is" and the number "62" is placed after the formula on a separate line; the reference list is printed after the supplement (cosmetic). No citation without an entry in the list.

Relevant work not cited that a reader would expect: none that I can name and open with confidence from within this review's scope; I did not search beyond the reading list.
