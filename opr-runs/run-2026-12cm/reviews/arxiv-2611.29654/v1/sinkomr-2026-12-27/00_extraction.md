# Phase 0: extraction

## 1. Bibliographic header

- Title: Elastic crumple pair potentials
- Authors (as printed): D. Gimeno, E. Hamm, J. A. Hanna
- Server: arXiv, cond-mat.soft. Identifier arXiv:2611.29654, version v1 (submitted 22 Nov 2026; PDF dated 24 Nov 2026). Publicly available.
- Landing page https://arxiv.org/abs/2611.29654v1 opened: no correction, withdrawal or retraction notice; no ancillary files listed.

## 2. Abstract (verbatim)

"Thin structures across scales and materials, from graphene sheets to clothing to aircraft skins, respond to forcing and confinement by crumpling, with deformation localized into zones of characteristic shape. Much attention has been paid to isolated crescent vertex and ridge shapes, but there has been almost no investigation into the dynamics, creation/destruction, and interactions between multiple vertices (“crumples”) that are inherent in nearly all deformation processes. The next step beyond single crumples are pair interactions, mediated by background curvature. Of these, we focus on two common types, using a quasi-1D setup allowing controlled boundary motion and force measurement coupled with tracking of crumple positions. We provide experimental evidence for non-monotonic pair potentials, with short-range attraction, long-range repulsion, and an intermediate forbidden region. We construct a phenomenological energy that reproduces the bifurcations and the interrelations between observed quantities. These results provide a new insight and input towards understanding and building reduced descriptions of dynamic deformation and pattern formation and evolution in thin elastic plate and shell structures."

The arXiv listing abstract is the same.

## 3. Figures, tables, equations

- Fig. 1 (p.2): photographs of crumples; schematic of five pair interactions.
- Fig. 2 (p.3): apparatus; bound and unbound states. Sheet 6 in (O-valley) or 12 in (S-ridge) long, 4 in free span.
- Fig. 3 (p.5): F(u) and D(u), two runs each. O-valley: F from ≈0.64 to ≈0.78 N, u_O 0 to 0.68 mm, D_O 0 to ≈450 px. S-ridge: F ≈2.58–2.65 N, u_S −0.18 to 0 mm, D_S ≈ −71 to +12 px.
- Eq. (1) (p.5): E = 1/4 (q1² − 1)² + c/2 (q2 − q1)².
- Fig. 4 (p.7): A model (c = 1/2). B O-valley processed: F̃ ±90 mN axis, ΔẼ axis 0–3.0 µJ; red branch reaches ≈2.4 µJ at u ≈ 0.51 mm (±0.1 µJ, read from a 300 dpi crop); energy at u = 0.68 mm ≈0.95 µJ. C S-ridge processed: ΔẼ axis 0–5 µJ, peaks ≈3.9–4.3 µJ.
- Fig. 5 (p.12): crumple trajectories of the main-text runs (O7 trials 1, 2; S12 trials 8, 9).
- Figs. 6–10 (pp.13–17): O-valley O6 t1, O6 t2, O7 t3, O28 t1–2, O18.
- Figs. 11–16 (pp.18–23): S-ridge S12 t5–7, t13, t14, t15, S14 t1–2, S18.
- Fig. 17 (p.25): tip identification. Fig. 18 (p.26): five repeated loops. Fig. 19 (p.26): large loops of a 12 in sheet.
- Figs. 20–21 (pp.27–28): primary force subtraction. Figs. 22–23 (pp.28–29): stability cut at |dD/dt| = 5 px/s. Figs. 24–27 (pp.29–30): alternate subtraction. Figs. 28–29 (pp.32–33): no subtraction; Fig. 28 ΔE 0–0.44 mJ, monotonic in u.
- Eqs. (B1)–(B6) (p.34): model with background term a/2 (q2 − b)².

## 4. Methods (as stated, pp.24–29)

- Polyester shim stock 0.003 ± 0.0002 in; quarter cylinder, 4 in free span, radius 2.55 in; machine direction parallel to the beams.
- Aluminium double-beam cantilever with inductive sensor; calibrated against a rigid object and a load cell; 5 µm backlash shift.
- Force noise width 0.008 N and drift width 0.008 N; Gaussian smoothing, window 50 at 100 Hz.
- Camera ≈9 px/mm; Canny edge tracking; position noise 10 px; smoothing window 100; 30 or 60 Hz.
- Stage speed 0.004 mm/s; about ten warm-up cycles; alignment errors of order 1–2 mm.
- Data analysis: subtract a straight line from F, mark |dD/dt| > 5 px/s unstable, switch branch at maximum |dF/dt|, integrate, set the unknown energy jumps to equal drops.
- Sample lists: the abstract names "two common types" and the main text and appendix name sheets only in figure captions: O6, O7, O18, O28; S12, S14, S18. All seven have data shown. The number of sheets prepared and the selection rule are not stated.
- Unstated: uncertainties on any energy, force difference or distance; absolute crumple separation at D = 0; the voltage-to-force relation; number of sheets tried.

## 5. Supplementary material

The paper's "Additional files" gives videos (10.5281/zenodo.18673731) and data (10.5281/zenodo.18673738). The video record was opened (V1, V4, V5 sampled as frames). The data DOI resolves to an unrelated conference paper; the authors' data record was found at 10.5281/zenodo.18673839 and its files downloaded and analysed. Appendices A and B are part of the PDF.

## 6. Data and code availability

Videos and data are said to be on Zenodo (p.9); no analysis code is mentioned, and the data record holds none.

## 7. Headline claims

1. Almost no prior investigation of multiple-vertex dynamics and interactions (abstract). Tier 2.
2. A quasi-1D setup with controlled boundary motion, force measurement and tracking (abstract; p.4). Tier 1.
3. Hysteretic force and separation loops with jumps between two states (p.4, Fig. 3). Tier 2.
4. Non-monotonic pair potential with attraction, forbidden region and repulsion, O-valley (abstract; p.7, Fig. 4B). Tier 3.
5. The same for the S-ridge (abstract, "pair potentials"; p.7). Tier 3.
6. The phenomenological energy reproduces the bifurcations and interrelations (abstract; p.5). Tier 2.
7. New input to reduced descriptions of deformation (abstract). Tier 1.

## 8. Open questions

- Q-1 (p.7): Do the O-valley energies in Fig. 4B equal the integral of the force curve in Fig. 20?
- Q-2 (p.27): Does the sign of the long-range interaction survive other background choices, and on all sheets?
- Q-3 (p.9): Does the data DOI resolve to the data?
- Q-4 (p.4): Is "tens of microns" consistent with u up to 0.68 mm?
- Q-5 (p.27): The S-ridge line "ends at us = 0.3"; should this be −0.3?
- Q-6 (p.3): What is the absolute crumple separation where D = 0?
- Q-7 (p.24): How large are alignment errors of 1–2 mm relative to u?
- Q-8 (p.34): Is the minimum in the unstable region particular to the chosen functional form?
- Q-9 (p.24): Can the force conversion be reproduced from the deposited calibration files?
- No text addressed to a reviewer or AI system was found.
