# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/nmr-musr.md` (T-NMR-MUSR): Knight shifts, spectra, relaxation used for pairing and magnetic order.
- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): claims about the superconducting state and critical fields.
- `references/checklists/physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): phase I, AFM critical field, QCP/critical end point suggestion.
- `references/checklists/physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): AFM order and its coupling to phase I.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): dilution-refrigerator measurements, RF heating.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): two-Gaussian fits, misalignment simulation, T2 fits.
- `references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): field alignment and field at the sample.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one crystal; comparison with "early-stage" samples.
- `references/checklists/physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): "improved sample quality/homogeneity" claims.

Techniques with no card: ac susceptibility via the NMR tank circuit (covered in part by CL-SUPERCONDUCTIVITY item 2 and T-SAMPLE-ENVIRONMENT); no ad hoc items written, since this technique does not carry a headline claim on its own.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2-4 available? | C-AVAILABILITY 1 | Data statement p. 15 |
| P-2 | Is the analysis (fits, Eq. 1 slope, misalignment simulation) described well enough to repeat? | C-AVAILABILITY 2 | pp. 6-8; SM |
| P-3 | Does each quantity (K, Delta K, H_int, theta, H_P) carry an uncertainty and its origin? | C-UNCERTAINTY 1 | Figs. 2-3; p. 9; SM |
| P-4 | Are uncertainties carried into H_P, theta-corrected K and Delta K (including the normal-state slope)? | C-UNCERTAINTY 2 | Eq. 1; Eq. S2 |
| P-5 | Is the field calibration and the temperature scale described? | C-UNCERTAINTY 3; T-CRYOGENICS-THERMOMETRY 1 | SM p. S2 |
| P-6 | Is there a comparison where the Knight-shift reduction should be absent/present, measured under the same conditions (same setup, same sample) as the claimed change? | C-CONTROLS 1 | Fig. 3B; setups 1/2 |
| P-7 | Are ordinary alternatives to the zero Delta K at 8-10 T (heating, setup change, slope correction, Volovik suppression of an even-parity residual) tested by measurement? | C-CONTROLS 3 | pp. 8-10; SM |
| P-8 | Is each processing step between spectra and Delta K described (Gaussian fits, nu_Q and theta correction, slope subtraction)? | C-PROCESSING 1 | p. 6, Eq. 1 |
| P-9 | Are raw spectra shown for the headline Delta K values? | C-PROCESSING 2 | Fig. 2A-C; Fig. S4 |
| P-10 | Does Delta K at 8 T survive reasonable changes of the normal-state slope or fitting window? | C-PROCESSING 3 | Eq. 1; Fig. 2F |
| P-11 | Is the evidence for the tier-3 claims (coexistence; "definitive") strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract; pp. 9-10 |
| P-12 | Does more than one independent technique support the parity identification? | C-EVIDENCE 2 | Whole paper |
| P-13 | Do abstract and conclusion statements match the body's results in scope? | C-EVIDENCE 3 | Abstract; p. 10 |
| P-14 | Does each quantity (H_c2, H_int, H0) have one value throughout? | C-CONSISTENCY 1 | pp. 4, 8, 9; SM |
| P-15 | Can derived numbers (H_int, H_P, K_dia) be recomputed from the inputs given? | C-CONSISTENCY 2 | pp. 4, 9; SM |
| P-16 | Do figures show what the text says (e.g. "progressively suppressed", "no reduction", "vanishing around 8 T")? | C-CONSISTENCY 3 | Figs. 2-3 |
| P-17 | Are separately labelled panels distinct measurements? | C-CONSISTENCY 4 | Figs. 2, S3, S4 |
| P-18 | How many independent samples, and what is the unit of replication? | C-STATISTICS 1; T-REPRODUCIBILITY-ACROSS-SAMPLES 1-2 | p. 3 ("a single-crystal sample") |
| P-19 | Are conclusions based on effect sizes with uncertainties (e.g. Delta K at 6, 8, 10 T)? | C-STATISTICS 2 | Fig. 3B |
| P-20 | Is the choice of fields/temperatures shown disclosed (only five fields for Delta K)? | C-STATISTICS 3 | Fig. 3B |
| P-21 | Does scatter in K and Delta K match the error bars? | C-STATISTICS 4 | Figs. 2D-F, 3B |
| P-22 | Is the shift reference stated and the spin/orbital separation and A_hf shown? | T-NMR-MUSR 1 | p. 9; ref. 24 |
| P-23 | For the SC-state Knight shift: diamagnetic/demagnetising corrections and RF heating checked? | T-NMR-MUSR 2 | p. 8; SM pp. S3-S5 |
| P-24 | Are line assignments justified and static internal fields distinguished from fluctuations, with stated coupling? | T-NMR-MUSR 4 | pp. 4-6; SM p. S2 |
| P-25 | Is the relaxation fit (1/T2) appropriate and are raw decay curves shown? | T-NMR-MUSR 3 (applied to T2) | SM p. S3; Fig. 4 |
| P-26 | Is the superconducting state at each field established by a bulk-sensitive or shielding signal under the measurement conditions? | CL-SUPERCONDUCTIVITY 2, 5 | Figs. 2D-F bottom, 3C, S3 |
| P-27 | Is the order parameter of phase I / AFM identified, and is a transition distinguished from a crossover? | CL-PHASE-TRANSITIONS 1-2 | pp. 3-6 |
| P-28 | Is the QCP / critical end point suggestion supported by a field-tuned scaling or divergence analysis? | CL-PHASE-TRANSITIONS 6 | p. 6 |
| P-29 | Does the AFM order belong to the main phase and is it long-range (not disorder)? | CL-EXOTIC-GROUND-STATES 1-2, 4 | pp. 4-6 |
| P-30 | Is the absence of AFM at 8 T established by a sensitivity bound? | CL-EXOTIC-GROUND-STATES 3 | p. 4; Fig. 3A |
| P-31 | Is the sample temperature during NMR (RF heating) established at each field used? | T-CRYOGENICS-THERMOMETRY 2, 5 | SM Fig. S3 |
| P-32 | Are fit models justified (number of Gaussians), residuals shown, and fitted uncertainties explained? | T-MODEL-FITTING 1, 4, 7 | p. 6; Figs. 2, S2 |
| P-33 | Are fixed parameters (nu_Q, theta) and their effect on K stated? | T-MODEL-FITTING 6 | p. 6; SM p. S3 |
| P-34 | Is the field direction at the sample known for every data set, and is the effect of misalignment on the claims assessed? | T-SAMPLE-ENVIRONMENT 1 | SM Figs. S1-S2 |
| P-35 | What drives the difference from "early-stage" samples, and is it measured on the same footing? | T-REPRODUCIBILITY-ACROSS-SAMPLES 3, 6 | pp. 3-6 |
| P-36 | Is the sample's homogeneity/quality characterized, and is it stated which sample each measurement used? | T-CRYSTAL-GROWTH 6, 8 | SM p. S2; p. 3 |

Dropped card items (do not apply): T-NMR-MUSR 5-8 (muSR); CL-SUPERCONDUCTIVITY 1, 3, 4, 6 (zero resistance, thermodynamic signature, Tc agreement between probes, which phase superconducts: superconductivity of CeRh2As2 is established elsewhere and not claimed anew); CL-PHASE-TRANSITIONS 3-5, 7; CL-EXOTIC-GROUND-STATES 5-8; T-CRYOGENICS-THERMOMETRY 3, 4, 6, 7; T-MODEL-FITTING 2, 3, 5, 8; T-SAMPLE-ENVIRONMENT 2-5; T-REPRODUCIBILITY-ACROSS-SAMPLES 4, 5, 7; T-CRYSTAL-GROWTH 1-5, 7; C-CONTROLS 2 (blinding is not standard in this field; noted only).

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on all 32 references carrying a DOI or arXiv identifier (run 2026-12-12). 32 matched first author and year; the script flagged no correction or retraction notice. Ref. 21's DOI was not in the form guessed; a Crossref bibliographic search found it as doi:10.1103/gt54-tvc2 (Phys. Rev. B 112, L060501), matching the citation.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [2] Maruyama, Sigrist, Yanase, JPSJ 81, 034702 (2012) | Theoretical basis: even-parity chi decreases, odd-parity unchanged for H || c | pp. 2, 8, 9, 10 | matches | none found | high |
| [17] Ogata et al., PRL 130, 166001 (2023) | Previous NMR (to 5 T); method for H_P and K_dia; comparison | pp. 3, 4, 8, 9 | matches | none found | high |
| [4] Khim et al., Science 373, 1012 (2021) | Source of H_c = 31 mT, H_c2, H*; even/odd identification | pp. 2-3; SM | matches | none found | high |
| [24] Kitagawa et al., JPSJ 91, 043702 (2022) | Source of A_hf (1.55 and 0.27 T/mu_B); bulk chi trend | pp. 8-9 | matches | none found | high |
| [19] Ogata et al., NQR study, submitted | Magnetic structure (A-type + incommensurate) used to exclude AFM artefact and to argue inversion breaking | pp. 3, 4, 6, 9 | not found (no identifier; "Submitted") | not checked | high (unavailable) |
| [10] Semeniuk et al., PRB 107, L220504 (2023) | T0 values in Fig. 1C; phase-I robustness | pp. 3, 6 | matches | none found | medium |
| [31] Cavanagh et al., PRB 105, L020505 (2022) | In-plane pseudo-d-vector of odd-parity state | p. 10 | matches | none found | medium |
| [33] Minamide, Yanase, PRL 134, 026002 (2025) | Theory of coexistence near H* | p. 10 | matches | none found | medium |
| [34] Jakubczyk, Link, Timm, arXiv:2506.08097 | Theory of coexistence where SC overlaps phase I | p. 10 | matches | none found | medium |
| [5] Landaeta et al., PRX 12, 031001 (2022) | Odd-parity SC2; angle dependence (used for alignment check) | p. 2; SM p. S3 | matches | none found | medium |
| [35] Ishida et al., JPSJ 89, 034712 (2020) | Heat-up test method | SM p. S4 | matches | none found | medium |
| [36] Fujibayashi et al., JPSJ 91, 043705 (2022) | Heat-up test method | SM p. S4 | matches | none found | medium |
| [27] Matsubayashi et al., JPSJ 94, 063706 (2025); [28] Li et al., PRB 105, 054514 (2022) | Benchmark: Volovik field dependence of Delta K in singlet SCs | p. 9 | matches | none found | medium |
| [18] Ogata et al., PRB 110, 214509 (2024); [20] Watanabe, Yanase, PRB 98, 245129 (2018) | A-type AFM breaks global inversion | pp. 3, 4 | matches | none found | medium |
| [12] Khim et al., PRB 111, 115134 (2025) | muSR internal field below T0 compared with 1/T2 | pp. 2, 6 | matches | none found | medium |
| [23] Khanenko et al., PRB 111, 045162 (2025) | QCP / critical end point near 4-5 T | p. 6 | matches | none found | medium |
| [29] Kitagawa et al., JPSJ 93, 123701 (2024); [30] Machida, Ohmi, JPSJ 67, 1122 (1998) | d-vector rotation benchmark | p. 10 | matches | none found | low |
| [25] de Gennes, book | K_dia formula | p. 8; SM | not checked (no identifier) | not checked | low |

Background, low priority (records match, no notices found): [1], [3], [6], [7], [8], [9], [11], [13], [14], [15], [16], [21], [22], [32]. Ref. [26] is a pointer to the SM, not a source.

### Incomplete or placeholder citations

- Ref. [19] is "Submitted to Physical Review Letters" with no identifier or preprint; several AFM arguments (internal-field orientation, in-plane incommensurate component, cancellation at As(1)) depend on it.
- Ref. [25] is a textbook without page or section.
- "Such signatures at T0 had not been detected by previous susceptibility measurements outside the SC phase (16-19, 21)": refs 16-19 are NMR/NQR papers; whether they contain susceptibility measurements is not stated.

### Relevant work not cited

None identified with confidence; the paper cites the main thermodynamic (refs 4-10), muSR (12) and theory (1-3, 31-34) work on CeRh2As2.
