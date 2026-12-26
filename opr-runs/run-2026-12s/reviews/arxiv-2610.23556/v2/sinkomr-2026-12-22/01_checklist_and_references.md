# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: pulsed-laser deposition, STEM, XRD, SQUID magnetometry, single-crystal neutron diffraction, representation analysis. Ad hoc items: SQUID, neutron diffraction, strained manganites. No core card dropped.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis inputs available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and derived quantities carry uncertainties, carried through? | C-UNCERTAINTY | moments, distances, intensities |
| P-3 | Are calibration and normalisation described (moment per Mn, intensity scale)? | C-UNCERTAINTY | Figs. 4-7 |
| P-4 | Is there a control where the effect should be absent (bare substrate, positive control for magnetic peaks)? | C-CONTROLS | Secs. IV, V |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | headline claims |
| P-6 | Are subtraction and fitting steps described, raw data shown, results robust? | C-PROCESSING | Sec. V, Fig. 4 |
| P-7 | Is the strength of evidence in proportion (600 K; FM through BTO)? | C-EVIDENCE | abstract, Sec. VI |
| P-8 | Are samples and values the same everywhere and do numbers recompute? | C-CONSISTENCY | whole paper |
| P-9 | Do figures show what the text says, and separate measurements show separate data? | C-CONSISTENCY | Figs. 1, 4-7 |
| P-10 | Number of independent samples and agreement between them? | C-STATISTICS | E1, E2 |
| P-11 | Is the scatter what the measurement should give? | C-STATISTICS | Fig. 4 |
| P-12 | SQUID: are substrate, handling and contamination signals bounded on bare or reference substrates? Benchmark: Sawicki et al. 2011 [C-007]; Garcia et al. 2009 [C-008] | ad hoc | Sec. V |
| P-13 | SQUID: is the demagnetising anisotropy consistent with the field orientations compared? Unverified judgement (textbook magnetostatics) | ad hoc | Fig. 7 |
| P-14 | Neutrons: are the assumed moment, form factor and detection limit stated for each null? Unverified judgement | ad hoc | Table I, Fig. 4 |
| P-15 | Neutrons: do tabulated intensities follow from the drawn structures' structure factors? Unverified judgement (kinematic diffraction) | ad hoc | Table I, Fig. 3 |
| P-16 | Ultrathin strained LSMO: is the thickness and strain suppression of magnetism addressed? Benchmark: Huijben et al. 2008 [C-003] | ad hoc | Secs. I, VI |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [2] Sadoc et al., PRL 104, 046804 (2010) | source of the ~600 K value and of the orbital-order rationale; sole support | abstract context, Sec. I | mismatch: the record's authors are Sadoc, Mercey, Simon, Grebille, Prellier, Lepetit; the paper lists Sadoc, Mercey, Simon, Bibes, Barthélémy, Contour, Hervieu | none found | high |
| [6] Himanshu et al., Thin Solid Films 800, 140411 (2024) | reference sample; method followed | Secs. III, V | matches | none found | high |
| [3] Hibble et al., J. Phys. Condens. Matter 11, 9221 (1999) | half-metallicity; bulk LSMO structure | Secs. I, III | mismatch: the record's authors are Hibble, Cooper, Hannon, Fawcett, Greenblatt; the paper lists Hibble, Greedan, Stager | none found | medium |
| [7] Bibes et al., Nat. Mater. 10, 466 (2011), cited in text as "[Bibes2011]" | ferroelectric control of magnetism | Sec. I | not found (no record located at that volume and page) | not checked | medium |
| [8] Chatterji et al., PRB 77, 212403 (2008), in text "[Chatterji2008]" | basis of the neutron method | Sec. IV | matches | none found | medium |
| [5] Himanshu, thesis (2023) | growth details | Sec. II | not checked (host not reachable) | not checked | medium |

Background, low priority: [1], [4], [9]; records for [1] and [4] match ([1] is a study of La1-xSrxMnO3 magnetotransport, cited for advantages of spintronics over conventional electronics); [9] matches.

Incomplete citations: "[Bibes2011]", "[Chatterji2008]" and "[RodriguezCarvajal1993]" are unresolved citation keys in the text; [7]-[9] are never cited by number.

Relevant work not cited: Huijben et al., PRB 78, 094413 (2008), on the thickness dependence of magnetism in ultrathin LSMO on STO [C-003]; a reader would expect it because each LSMO block here is three unit cells and reference [2] itself cites it.
