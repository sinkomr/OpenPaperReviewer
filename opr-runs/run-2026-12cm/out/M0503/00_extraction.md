# Phase 0: Extraction

## 1. Bibliographic header
- Title: Model-free stiffness measurement of microscale soft contacts by far-field traction force microscopy
- Authors: Keumkyung Kuk, Shivaprakash N. Ramakrishna, Nancy A. Burnham, Robert W. Style, Lucio Isa
- Server: arXiv:2611.20918v1 [cond-mat.soft], 16 Nov 2026 (paper dated November 17, 2026). Public: yes. 11 pages.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2611.20918v1), opened in this run, shows one version and no withdrawal or correction notice. No ancillary files are listed.

## 2. Abstract (verbatim)
"The microscale stiffness of soft materials governs their contact mechanics, adhesion and friction, yet it is surprisingly difficult to measure. Micro or nanoindentation is typically used, but extracting stiffness from these measurements requires using contact mechanics models (e.g. JKR), whose assumptions often break down for soft adhesive contacts. Here, we introduce far-field traction force microscopy (FF-TFM) to extract stiffness without using any contact model. We drag a colloidal probe mounted on an atomic-force microscope across a soft surface, measuring the friction force while imaging the displacements of fluorescent tracers on the substrate. Far from the contact, in the elastic limit, these lateral displacements depend solely on the friction force and the substrate stiffness, and fitting them with the point-force solution thus gives the substrate's Young's modulus directly. We successfully match bulk rheology moduli with FF-TFM for six different silicone elastomers, where JKR fits to indentation data underestimate moduli by as much as 40% of their bulk values. Our approach also enables tracking how the probe slips across the surface. We find that soft contacts can 'pre-slip' with no detectable signature in the force signal, unlike stiffer contacts. FF-TFM thus offers a contact-model-free route to measuring microscale stiffness and slip behavior in soft materials."

## 3. Figures, tables, equations
- Fig. 1 (p. 2): indentation curves and JKR fits (A, B); E from JKR, rheology, FF-TFM (C, D) for S35:1. Read from panels: AP: JKR 41, rheology 71, FF-TFM 73 kPa; SE: JKR 58, rheology 96, FF-TFM 80 ± 10 kPa (±1 kPa reading). Fit W = 6.7 mJ/m² (AP), 10.2 mJ/m² (SE). Peak normal force about 0.4 µN (A) and 0.7 µN (B).
- Eqs. 1-2 (p. 2-3): JKR.
- Fig. 2 (p. 4): schematic, long-exposure image, tracks; SE S35:1, Fn = 350 nN, 0.5 µm/s.
- Eqs. 3-4 (p. 4): Cerruti surface displacement, ν = 1/2.
- Fig. 3 (p. 5): measured and fitted u, ux, uy; panel about 240 µm wide, probe circle about 80 µm, contact circle about 16 µm diameter.
- Fig. 4 (p. 6): Flat (A, B), F̂ = Flat/E from the fit with scaled Flat (C, D), ΔX0 (E, F) against x_tip, S35:1.
  - A: rises to 7.6 µN at x ≈ 9 µm, plateau 6.7 µN. Points read: (1.5 µm, 2 µN), (3.3, 4), (5.6, 6), (7.1, 7), ±0.3 µm.
  - C: plateau F̂ ≈ 92 µm². D: at post-slip minima the scaled-force curve reaches about 18-23 µm² (four minima) and 42 µm² (one), the fitted points only about 34-39 and 51 µm² (±3).
  - E inset: ΔX0 about 0.8 µm at x = 3 µm, 2.3 µm at x = 9 µm (±0.5).
  - F: ΔX0 falls during several stick phases, e.g. about 10.5 to 7.5 µm (x 16-20), 17.5 to 15.5 (23-27), 25.5 to 23 (31-35) (±0.7); inset about 1.5 to 0 µm (x 5-10).
- Fig. 5 (p. 6): rheology and FF-TFM, read from the panel (±1-2 kPa): S30:1 AP 184/194, SE 216/218; S40:1 AP 37.3/46.3 ± 1.7, SE 55.6/56.5 kPa.
- Eq. 5 (p. 10): least-squares objective with X0, Y0, F̂, dx, dy.

## 4. Methods
- Samples: Sylgard 184, base:crosslinker 30:1, 35:1, 40:1, cured 80 °C overnight, 2-3 mm; 12 squares, 6 as-prepared (AP), 6 toluene-extracted (SE, 1-2 mm); tracers on 3 AP and 3 SE (p. 7-8). Sol fractions 17.37, 28.24, 33.35 wt% (p. 8).
- Sample lists: abstract "six different silicone elastomers"; results S35:1 AP and SE (p. 2), then S30:1 and S40:1 AP and SE (p. 5-6); methods the same three ratios. Figs 1-4 show S35:1; Fig 5 shows S30:1 and S40:1. JKR data for S30:1 and S40:1 are only in the SI.
- AFM: JPK NanoWizard 3, OMCL-AC160TS, kn = 38.6 N/m, kφ = 250 nN m (Sader); soda-lime bead sintered, "effective diameter of 80 µm"; torsional arm "bead diameter plus half the cantilever thickness, measured to be 75 µm"; lateral sensitivity by thermal noise (p. 8-9).
- Indentation: 5×5 grid, at least 25 curves, "target normal force of 1V (394 nN for as-prepared and 703 nN for solvent-extracted)", 0.5 µm/s (p. 9).
- Friction: normal force "from 0.1 to 1 µN" (p. 9) versus "200-1200 nN" (p. 5); 70 µm each way, 0.5 µm/s, 1 h run-in (p. 9).
- Rheology: MCR 302, 10 mm plate, 25 °C, G′ at 0.05 rad/s, E = 3G′: 186, 71, 38 (AP) and 220, 96, 57 kPa (SE) for S30, S35, S40 (p. 9-10).
- TFM: spinning disk, 300 ms, track_RAFT, reference frame after normal loading; tracers within Rex excluded (16 µm ≈ 2a quoted on p. 4); E is the mean of Flat,i/F̂i over the whole loop (p. 10).
- Unstated: number of independent films, loops and replicates per modulus; which normal force the Fig 1/4/5 moduli use; treatment of frames with F̂ near zero; lateral calibration uncertainty; field of view; rheology repeats; basis of ±5%.

## 5. Supplementary material
Referred to and not supplied (not in arXiv ancillary files; no published version found): SI sections S1-S5, Figs S1, S7-S12, rheology data, Movies S1-S2, Datasets S1-S8.

## 6. Data and code availability
"All data will be made publicly available." Tracking code cited (doi:10.5281/zenodo.4884065); fitting code not mentioned.

## 7. Headline claims
1. FF-TFM extracts stiffness without any contact model (title, abstract). Tier 2.
2. Far-field displacements depend only on friction force and stiffness in the elastic limit (abstract). Tier 1.
3. FF-TFM matches bulk rheology for six elastomers (abstract, Figs 1, 5). Tier 2.
4. JKR underestimates moduli by as much as 40% (abstract, Fig 1). Tier 2.
5. FF-TFM does better than JKR (p. 6). Tier 2.
6. FF-TFM tracks probe slip precisely (abstract, p. 2). Tier 2.
7. Soft contacts pre-slip (abstract, Fig 4E). Tier 2.
8. The pre-slip has no detectable force signature (abstract, p. 6). Tier 2.
9. FF-TFM offers a route to microscale stiffness and slip (abstract). Tier 2.

## 8. Open questions
- Q-1 (p. 6): do the FF-TFM and rheology values agree within uncertainty for all six samples (S40:1 AP, S35:1 SE)?
- Q-2 (p. 9-10): what uncertainty does the lateral-force calibration add to E?
- Q-3 (p. 9): is a 75 µm torsional arm consistent with an 80 µm bead?
- Q-4 (p. 9): why does 1 V correspond to 394 nN and 703 nN?
- Q-5 (p. 5, 9): which normal-force range was used?
- Q-6 (p. 10): how are frames with F̂ ≈ 0 treated in the mean of Flat/F̂?
- Q-7 (p. 6): why do fitted points miss the force minima in Fig 4D?
- Q-8 (p. 6): why does ΔX0 decrease during stick phases?
- Q-9 (p. 6): is the force curve of Fig 4A free of any signature before the peak?
- Q-10 (p. 8): what depth does the far-field fit sample?
- Q-11 (p. 6): which stiffer contacts were compared?
- Q-12 (p. 1-11): no text addressed to a reviewer or AI system was found.
