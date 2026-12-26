# 00 Extraction

## Bibliographic header
- **Title:** Shape and friction govern clogging through local rigidity
- **Authors as printed:** Jules Tampier, Philippe Bourrianne, Anke Lindner, David Richard
- **Server:** arXiv, cond-mat.soft. **Identifier:** arXiv:2611.36606v1. Dated November 30, 2026 on the paper; arXiv stamp 26 Nov 2026. 14 pages with Methods and Supplementary Information. Publicly available.
- **Notices:** none found on https://arxiv.org/abs/2611.36606v1 (single version; no comment, withdrawal or journal reference).

## Abstract (verbatim; the listing gives the same text)
"Granular flows in confined geometries can abruptly arrest due to the formation of a spanning arch or dome of particles. While the likelihood of such clogging events has been described empirically for over two decades, the physical mechanism governing clog formation and its dependence on shape remain elusive. Here we show that the probability of flow arrest is fundamentally controlled by the number of particles required to form rigid spanning structures during discharge, which is set by a balance between degrees of freedom and constraints that depends on shape and friction. Combining 2D microfluidic experiments and discrete numerical simulations with a combinatorial algorithm for rigid cluster decomposition, we find that the minimum number of particles required for clogging scales quadratically with the arch size when grains are free to slide or roll, and linearly when both sliding and rolling are blocked. These results identify rigidity as the organizing principle behind granular clogging, providing a mechanistic foundation for a long-standing empirical law and a general framework that links microscopic grain mobility to macroscopic flow arrest."

## Figures, tables, equations
- **Eq. (1)** (p. 1-2): ln(<s>+1) ~ (w/d)^alpha.
- **Eq. (2)** (p. 4): N0 + f(D) = Nfree - Ncons + Ns (Maxwell-Calladine).
- **Fig. 1** (p. 2): hopper (45 deg), particle shapes, ln(<s>+1) against (w/d)^2. Read from Fig. 1e at 300 dpi (y ±0.1, x ±0.3): experimental crosses (4.5, 0.83), (7.0, 1.83), (10.7, 2.42), (18, 3.48), (24, 3.55), (40.5, 5.38); experimental disks (2.4, 2.72), (3.2, 3.45), (4.25, 4.27), (5.0, 4.55) with half error bars about 0.46, 0.8, 1.4, 1.2 (±0.1); three-lobed gears (3.4, 2.4) to (7.7, 6.45); six-lobed gears (3.4, 1.05) to (30.8, 5.75); simulated crosses (5.5, 0.7) to (44.6, 5.4). Literature data are drawn as circles, stars and pentagons.
- **Fig. 2** (p. 3): (b) ln(<s>+1) for monodisperse circular particles; high-mu_r data rise from about 2 to 4 over (w/d)^2 of about 10 to 60; (c) alpha against mu_r: 2 at low mu_r, about 0.75 at mu_r >= 1. Right-margin symbols: 3-lobed about 2.1, simulated crosses 1.5, six-lobed 1.3, experimental crosses 1.1.
- **Fig. 3** (p. 4): snapshots; -ln(pn) against n for mu_r = 0 and 1 at w/d = 2.6, 3.6, 4.6.
- **Fig. 4** (p. 5): minimal clusters; ncluster against n. mu_r = 0 clogs shown for n <= 8, flow for n >= 7. Read: clogs (3, 5.1), (4, 9.8), (6, 19.7), (8, 29); flow (7, 46), (8, 55), (10, 95), (16, 230).
- **Fig. 5** (p. 6): alpha against mu_r (mu >= 0.35) and against 2 mu (mu_r = 1).
- **Fig. S1** (p. 11-12): transient avalanches; slope 2.0 ± 0.1 of ln(<s>+1) against ln(w/d) at mu = 0.35, mu_r = 10.
- **Fig. S2** (p. 12): -ln(pn) for gears; three-lobed points span n = 3 to 5.
- **Fig. S3** (p. 13): <n> against w/d; legend mu_r = 0.001 and 10; inset slope about 1 to 1.8.
- **Fig. S4** (p. 13): (a) RSD of greedy cluster removal, maximum about 0.056; (b) all clusters; open mu_r = 0 clog averages continue beyond n = 8: (9, 31), (10.5, 37), (12, 44), (13, 47); flow average at n = 6 about 55.
- **Fig. S5** (p. 14): ncluster at hopper angles 30, 60, 75 deg; guide 0.5 n^2.

## Methods as stated
- **Experiments** (p. 8-9): PDMS channel, 24 mm long, 5 mm wide, 92 um thick, 45 deg taper, w = 600 or 900 um; PEGDA particles photopolymerized in situ; 10 mbar; clog = stable > 4 s then reverse flow; camera 5 Hz; Trackpy.
- **Samples:** Methods: "circular particles with diameter 270 ≤ d ≤ 379 µm, and crosses with arm length a ∈ {100, 200} µm"; "approximately 30 clogs are recorded for each particle shape and constriction width". Video S1: disks d = 257 um, w = 900 um. Video S2: crosses a = 120 um, w = 900 um. Fig. 1e: 4 disk points and 6 cross points. Abstract and conclusion list no samples.
- **NSCD simulations** (p. 9): frictionless hard disks glued into gears (3, 6 lobes; ds = 0.35 dl) and crosses (9 disks); N = 700 and 1000; constant affine velocity.
- **MD** (p. 9-10): LAMMPS; 2D, L = 50, N = 1000, mean d = 2, monodisperse or 0.8-1.2; F = 1, drag 1; mu = 0.35 unless stated; mu_r 0 to 10; rolling pseudo-force with tau_r = Reff Fr.
- **Pebble game** (p. 10-11): (3,3) on polydisperse packings, mu = 1, mu_r = 0 or 1; greedy random removal from the upper boundary.
- **Not stated:** number of particles actually discharged and of clogs per experimental point; how the d of each plotted experimental point was chosen; friction coefficient of the PEGDA particles; fit range, weighting and intercept convention for alpha; number of configurations per bin in Fig. 4b; definition of "flow" sampling interval.

## Supplementary material
Supplementary Information (in the PDF) and ancillary videos SI_video_1 to 5 (downloaded; frames of S1 and S2 viewed). Nothing referred to is missing.

## Data and code availability
No data or code availability statement; the pebble-game code is said to be a modified version of an open repository [14 of Methods], and the modification is not supplied.

## Headline claims
1. Flow-arrest probability is controlled by the number of particles needed for rigidity (abstract; tier 3).
2. Minimal cluster scales as n^2 when rolling is free (abstract, Fig. 4b; tier 2).
3. It scales as n when sliding and rolling are blocked (abstract, Fig. 4b; tier 1).
4. The quadratic case covers grains "free to slide or roll" (abstract; tier 2).
5. Shape and friction set that minimum number through the constraint balance (conclusion; tier 2).
6. Foundation for the empirical law and explanation of its breakdown (abstract, conclusion; tier 3).

## Open questions
- Q-1: Do the listed particle sizes produce the plotted points and the videos? (p. 2, 8)
- Q-2: Are the Fig. 1e error bars consistent with about 30 clogs? (p. 2, 9)
- Q-3: Does Fig. 4b's quadratic depend on switching from clog to flow data at n = 7-8? (p. 5, 13)
- Q-4: Is alpha below 1 at high mu_r anything but the transient of Fig. S1? (p. 3, 11)
- Q-5: Does alpha depend on assuming no prefactor in ln(<s>+1)? (p. 3)
- Q-6: Is sliding-free, rolling-blocked ever analysed with the pebble game? (p. 5-6)
- Q-7: Does the source cited for "pebble game restricted to 2D" say that? (p. 6)
- Q-8: Is the Fig. S3 high value mu_r = 1 or 10? (p. 12-13)
- No text addressed to a reviewer or an AI system was found.
