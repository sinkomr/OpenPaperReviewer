# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: backward and forward Raman scattering (RS) on cleaved (110) faces; inelastic neutron scattering (INS) on a large twinned crystal; powder XRD; ICP-OES for composition; SIESTA ab initio supercell phonons; a linear-dielectric-function Raman cross-section (RCS) model of phonon-polaritons (PP). Ad hoc items below cover RS, INS, the PP model and the ab initio calculation, because the headline claims rest on them. XRD and ICP-OES are covered by the core cards.

Core cards (all seven in `references/checklists/INDEX.md` apply). Items dropped: none. P-12 to P-14 (C-PROCESSING) apply because spectra are fitted, normalised and baseline-corrected. No user concerns (standard review).

### Core items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement, p. 13; all figures |
| P-2 | Is the analysis code available, or described well enough to be rewritten (RCS code, INS fits, ab initio set-up)? | C-AVAILABILITY 2 | Methods pp. 10-12 |
| P-3 | Does each reported quantity (frequencies, intensity ratios, fractions, x, a, gap sizes) carry an uncertainty with a stated origin? | C-UNCERTAINTY 1 | Figs. 1-4, S1, S5; text pp. 4-8 |
| P-4 | Are uncertainties carried through to derived quantities (θ, q_min, τ, anomalies in cm-1)? | C-UNCERTAINTY 2 | pp. 6-8, 12 |
| P-5 | Is the calibration of each instrument (spectrometer, IN22 energy axis and resolution, XRD, ICP-OES) described? | C-UNCERTAINTY 3 | Methods pp. 10-11 |
| P-6 | Is there a comparison in which the claimed effect should be absent (e.g. a one-component or MREI-only reference compound and fit; a spectrum in a geometry that forbids the feature)? | C-CONTROLS 1 | Figs. 2c, 4 |
| P-7 | Were steps taken against expectation (blind or pre-fixed fitting, fixed number of components)? | C-CONTROLS 2 | Fig. 2e fits; Figs. 3-4 fine-structure model |
| P-8 | Is each ordinary alternative to the percolation duo tested by a measurement, not only argued against? | C-CONTROLS 3 | pp. 4-7 |
| P-9 | Is the number of independent samples stated for each result, with the unit of replication named? | C-STATISTICS 1 | Samples p. 10 |
| P-10 | Are conclusions based on effect sizes with uncertainties, not only on visual appearance? | C-STATISTICS 2 | Duo splittings, intensity ratios |
| P-11 | Were analysis choices (number of Gaussians, baselines, spectra shown, θ values) fixed in advance or disclosed? | C-STATISTICS 3 | Fig. 2e; Figs. 4, S3 |
| P-12 | Is the scatter in the data what the stated measurement should give (INS points against error bars)? | C-STATISTICS 4 | Fig. 2e |
| P-13 | Is every processing step between raw and plotted data described (baseline, fits, normalisation, offsets between spectra)? | C-PROCESSING 1 | Figs. 2c,e, 4a, S2-S4 |
| P-14 | Is unprocessed data shown or available beside the processed form for the key results? | C-PROCESSING 2 | Fig. 2e (baselines), Figs. 4a, S3a |
| P-15 | Do the features claims rest on survive reasonable changes to the processing/fit choices? | C-PROCESSING 3 | Duo shoulder in Fig. 2c; third Gaussian in Fig. 2e |
| P-16 | For each tier-3 claim is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Headline claims 1-3, 7 |
| P-17 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | Duo claim: RS, INS, PP |
| P-18 | Does each conclusion in the abstract and the conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Conclusion p. 8 |
| P-19 | Does any quoted value lie beyond an established limit or best-known value without comment? | C-EVIDENCE 4 | Mismatch, bond lengths, mixing τ |
| P-20 | Are the same samples and values named with the same compositions and numbers everywhere? | C-CONSISTENCY 1 | x = 0.33/0.37; Fig. S2h; Fig. S3 |
| P-21 | Can quoted derived numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | Fractions; intensity ratios; Δa/a; τ |
| P-22 | Does each figure show what the text says, with axes and units allowing checks? | C-CONSISTENCY 3 | Figs. 2e vs 2c; 4; S3 |
| P-23 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2d / S2h, S3 / 4 |

### Ad hoc items

| Id | Question | Source | Applies to | Benchmark |
|---|---|---|---|---|
| P-24 | Raman selection rules: is the polarisation dependence shown for each component claimed to be TO, and is LO leakage into the band quantified? | ad hoc (Raman) | Figs. 2d, S2, 4a | Yu & Cardona, Fundamentals of Semiconductors (paper's Ref. 49): unverified judgement |
| P-25 | Lineshape: were one-asymmetric-peak and two-peak fits compared with a stated criterion, with widths and positions and their errors? | ad hoc (Raman) | Fig. 2c (x = 0.51, 0.67) | JCGM 100:2008 (error evaluation): unverified judgement for the model-selection part |
| P-26 | INS: are components closer than the instrumental resolution identified through a resolution-convolved fit with a goodness of fit, and are spurious grain/twin contributions excluded? | ad hoc (INS) | Fig. 2e | Shirane, Shapiro & Tranquada, Neutron Scattering with a Triple-Axis Spectrometer (CUP 2002): unverified judgement |
| P-27 | Forward RS: are θ, q_min, n(ω) and the angular spread measured independently of the model, and is cone averaging included, with an uncertainty budget? | ad hoc (PP regime) | Pp. 6, 11-12; Figs. 3, 4 | Claus, Merten & Brandmüller, Light scattering by phonon-polaritons (paper's Ref. 11): unverified judgement |
| P-28 | Was the competing two-oscillator (MREI) model fitted to the same spectra with equivalent freedom, and compared with the three-oscillator model? | ad hoc (model comparison) | Figs. 3, 4b | Paper's own Refs. 6 and 14 (opened in Phase 4) |
| P-29 | Ab initio: are functional, basis, Mn 3d treatment and convergence stated, and does the calculation reproduce known bond lengths and the Mn impurity mode? | ad hoc (ab initio) | Fig. 2a,b; p. 10 | EXAFS bond lengths (paper's Ref. 22; unverified) |

## Part B: Reference triage

Record checks come from `verify_citations.py` (Crossref and arXiv records) run on the references that have a findable DOI or arXiv identifier. All 51 reference entries exist in the list; none is a placeholder.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 27 Peterson et al., PRB 33, 1160 (1986) | Historical MREI picture of the Zn-Te/Mn-Te modes; only earlier pure-mTO spectrum (x = 0.19) used as comparison; source of crystal-growth claim | pp. 3-4; Fig. 1 | matches (doi:10.1103/PhysRevB.33.1160) | none found | high |
| 29 Alhaddad et al., J. Appl. Phys. 133, 065701 (2023) | Theoretical basis: RCS Eq. 1, oscillator fractions, τ, Faust-Henry coefficient of ZnTe; comparison values for τmax | pp. 4, 8, 11-12; SI p. 25 | matches (doi:10.1063/5.0134454) | erratum on the record, doi:10.1063/5.0150353 (7 Apr 2023); content (Phase 7, via OpenAlex): an affiliation and the x value at the bottom of Fig. 2(a); not relevant to the uses here | high |
| 6 Alhaddad et al., Sci. Rep. 15, 1212 (2025) | Definition of the percolation model and its "universality" | pp. 2, 3 | matches (doi:10.1038/s41598-024-83070-7) | none found | high |
| 14 Elmahjoubi et al., Sci. Rep. 15, 34523 (2025) | Percolation benchmark; INS duo at the zone boundary; MREI as limit case | pp. 2, 4 | matches (doi:10.1038/s41598-025-17723-6) | none found | high |
| 22 Happ[o], J. Phys.: Condens. Matter 8, 4315 (1996) | Basis of "bond lengths preserved" and hence the "naive" 1-bond→1-mode expectation | p. 3 | mismatch: first author printed "Happ", record "Happo" (doi:10.1088/0953-8984/8/23/021) | none found | high |
| 24 Oles & von Schnering, J. Phys. C 18, 6289 (1985) | Source of ε∞, ω_TO, ω_LO of ZnTe and MnTe used in the model; IR points in Fig. 1 | pp. 3, 11-12; Fig. 1 | matches (doi:10.1088/0022-3719/18/33/019) | none found | high |
| 15 Liu et al., J. Appl. Phys. 91, 2859 (2002) | Refractive index n(ω) used for q_min; lattice mismatch 2.75%; a(x) line in Fig. S1b | pp. 3, 12; Fig. S1b | matches (doi:10.1063/1.1448402) | none found | high |
| 30 Rao et al., PRB 89, 155201 (2014) | INS precedent for a duo near the zone boundary (ZnBeSe) | pp. 4, 5 | matches (doi:10.1103/physrevb.89.155201) | none found | medium |
| 41 Mina et al., Appl. Phys. Lett. 128, 092101 (2026) | Δθ ≈ ±0.5° setup uncertainty (measured on GaN) | p. 7 | matches (doi:10.1063/5.0307163) | none found | medium |
| 50 Hon & Faust, Appl. Phys. 1, 241 (1973) | Dielectric formalism | p. 11 | matches (doi:10.1007/bf00889771) | none found | medium |
| 8, 9 Pagès et al. PRB 80, 035204 (2009); Elmahjoubi et al. APL 125, 086101 (2024) | Reason for discarding the cluster model (1-bond→4-mode), an alternative explanation | p. 2 | not checked (no identifier given; own-group works) | none checked | medium |
| 32, 33 Vagelatos et al. (1974); Rajput & Browne (1996) | ZnTe mTO "hardly disperse", LO "much dispersive"; used to argue INS contamination is not critical and spatial-correlation does not apply | pp. 4, 6, 10 | not checked (no identifier) | not checked | medium |
| 5, 7, 11, 35, 37, 38, 49 | Background models and textbooks (MREI review, cluster model, PP monograph, Anderson criterion, spatial correlation, Raman line asymmetry, textbook) | various | not checked (no identifier) | not checked | low |
| 36 Hellman & Kronik, arXiv:2505.03915 | Background ("ab initio PP dispersion underway") | p. 5 | record exists (arXiv, 2025); the reference text gives no year, so the script reports a year mismatch that is only an omission | none found | low |
| 1, 2, 3, 4, 10, 12, 13, 16-21, 23, 25, 26, 28, 31, 34, 39, 40, 42-48, 51 | Background and numbers of no weight in a verdict | various | not checked (no identifier given) except 31 (SIESTA, J. Chem. Phys. 152, 204108), not looked up | not checked | low |

Observations from the triage: Ref 48 (Wang et al., GaAsN lattice parameter) is cited for Vegard-type linearity in a cation-substituted II-VI alloy, and Ref 47 (a review of ICP-OES applications) for the composition measurement; neither supports a statement about these crystals beyond naming a technique or a general rule. Ref 51 duplicates Ref 28 and Ref 45 duplicates Ref 4 (same authors, journal and pages).

### Incomplete or placeholder citations

- "Supplementary information ... available at https://..." (p. 13): placeholder link.
- Fig. S3 caption and text mention "Mg-Te" where Mn-Te is meant (SI p. 24).
- Ref. 28 and Ref. 51 are one paper cited twice; Ref. 4 and Ref. 45 (Turner et al., Nat. Commun. 13, 7509) are also one paper cited twice.

### Relevant work not cited

I can name no specific source whose absence I can verify in this run; none listed.
