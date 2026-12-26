# Extraction

## 1. Bibliographic header

- Title: Mixed-Topology Bubbles Mediate Dipole Skyrmion Formation in Fe/Gd Multilayers
- Authors as printed: Jacques A. Reddinger, William S. Parker, Sergio A. Montoya, Eric E. Fullerton, Benjamin J. McMorran
- Venue: arXiv preprint (cond-mat.mtrl-sci); listing comment "12 pages, 7 figures. To be published in Physical Review B"
- Identifier and version: arXiv:2611.38289v1, submitted 27 Nov 2026; publicly available
- Notices: none found on the arXiv abstract page (no withdrawal, no v2). No published version located.

## 2. Abstract (verbatim, p. 1)

"Centrosymmetric multilayers provide a route to form dipole-stabilized skyrmions whose topology arises from competition among exchange, anisotropy, and long-range dipolar fields rather than from the competition between exchange and Dzyaloshinskii-Moriya interactions. In Fe/Gd multilayers, skyrmion lattices are commonly formed by collapsing stripe spin textures, but this process produces a mixture of dipole skyrmions and topologically trivial bubbles, indicating that topology selection during collapse is not yet deterministic. While these spin textures exhibit depth-dependent domain walls which smoothly twist from Bloch-like centers to Néel-like surfaces, their integer topological charge does not vary. Here we combine room-temperature Lorentz transmission electron microscopy (LTEM), single-image transport-of-intensity-equation (SITIE) magnetic induction reconstruction, micromagnetic simulations, and domain tracking to identify the topological transition pathways that connect field-driven stripe collapse to final bubble topology. Experimentally, we observe bubble domains whose projected induction patterns are inconsistent with skyrmions or trivial bubbles and are instead consistent with mixed-topology bubbles. Simulations show that stripe collapse initially nucleates trivial bubbles, which subsequently relax either by Bloch-line rotation or through a mixed-topology intermediate containing a topologically trivial Bloch-like interior and skyrmion Néel-like surface layers. Depth-resolved energetic analysis shows that demagnetizing fields favor Néel-cap expansion, while coupling between Bloch lines and the tilted Zeeman field can stabilize the trivial core or reverse the transition. These results support a mechanism in which mixed-topology bubbles mediate dipole skyrmion formation in Fe/Gd multilayers and suggest routes for controlling topology selection in centrosymmetric magnetic multilayers."

The listing abstract is the same apart from markup.

## 3. Figures and tables

- Fig. 1 (p. 3): renderings of simulated Type-I, II, III domain walls.
- Fig. 2 (p. 5): (a) SITIE phase, (b) projected induction at -120 mT, red box on one Type-III bubble; (c)-(f) same region at -102, -108 (stripe), -114, -120 mT (Type III).
- Fig. 3 (p. 6): experiment vs simulation for Type I (-114 / -240.8 mT), II (-114 / -241.5), III (-120 / -242.5). Panel (e) appears to be the bubble of Fig. 2(f).
- Fig. 4 (p. 7): histograms. Experiment Type II n=14, III n=11; simulation 16 and 7. (a) area; (b) eccentricity; (c) radial distance (ridge points); (d) |B_ind|, experimental tail to about 0.70 ± 0.02 T; (e) helicity vs contour angle. Text medians (p. 4-5): area 7.92e3 vs 1.40e4 nm^2; radial distance 45.5 vs 63.7 nm; eccentricity 0.736 vs 0.678; |B| 0.43 vs 0.34 T; q = 0.003, 3.62e-4, 0.163, 0.003; energy distance E=2.36, p=1.0e-4.
- Fig. 5 (p. 8): (a)-(j) two simulated trajectories; (k) populations vs field, from one run: at about 240 mT Type I 34, II 18, III 6 (each ±0.5); (l) stacked transition events per 2 mT bin. Read from a 600 dpi crop (±1 per segment): Stripe→II 55, I→III 6, II→III 47, III→I 32 + 8 (>90° rot.), III→II 13, 180° rotation 3; total 164.
- Fig. 6 (p. 9): (a)-(d) one tracked bubble at 0.5, 1.0, 2.5, 6.0 ns after nucleation; (e) Bloch-line angular separation vs time: all II→III→I traces reach 0 between 1 and 3.0 ns; (f) Bloch-line extent; transition markers at 0.75-2.75 ns; maximum extent about 77 nm.
- Fig. 7 (p. 10): layer-resolved Zeeman, exchange, demagnetizing domain-wall energy 4 ns after nucleation. Approximate mid-plane values (10^-19 J, ±0.05): Type I pathways 0.28, 1.45, -0.18; persistent II 0.07, 0.6, -0.05. Surface (z=0): I 0.08, 0.22, -0.45; II 0.0, 0.25, -0.1.

## 4. Methods

- Sample: Ta(5 nm)/[Fe(0.34 nm)/Gd(0.41 nm)]120/Ta(5 nm) on 50 nm SiN membrane, sputtered at 3 mTorr Ar (p. 2). One sample listed; all experimental data are from it.
- LTEM: FEI ThemIS; saturation at +20% objective (about 6 kOe); Fresnel defocus 500 µm; sweep +5% to -5% in 0.1% steps; collapse about 3.5% (1.05 ± 0.05 kOe); holder tilt 4° (73 ± 4 Oe in plane).
- Processing: bandpass filter; SITIE [21,22]; multi-scale ridge detection [23,24]; gaps closed by projection.
- Selection and classification: only Type-II/III traceable to a stripe; manual, single criterion (core induction stream).
- Statistics: two-sided Mann-Whitney U, Benjamini-Hochberg over 4 properties, energy-distance permutation test (10,000).
- Simulation: MuMax3; parameters "from Montoya et al. [5]" (values not stated); 2.048 µm × 2.048 µm × 80 nm, 3.2 nm cells, periodic in plane, random start; field 330 to -200 mT by minimization in 5 mT steps, 20 ns LLG, then -200 to -300 mT over 100 ns; tilt 4°; α=1; output every 0.25 ns; runs at 0 K and 273 K, 0 K analyzed.
- Left unstated: accelerating voltage; magnification/pixel size; bandpass cut-offs; thickness used to convert phase to tesla; number of fields of view, sweeps and specimens behind 14+11 bubbles; who classified and how many times; Ms, Ku, A; how projected induction and Type II/III properties were computed from simulation; how the 16+7 simulated bubbles were chosen; the reference of the "differences" in Fig. 7.

## 5. Supplementary material

None supplied; no ancillary files on arXiv. The main text refers to "supplementary materials" once (p. 4), for the 273 K simulations.

## 6. Data and code availability

Domain Tracker package and analysis scripts "publicly available on GitHub" [32] (not opened in this review); no statement on experimental images or simulation outputs.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Induction patterns inconsistent with skyrmions or trivial bubbles | abstract | 2 |
| H2 | ... and consistent with mixed-topology bubbles | abstract | 2 |
| H3 | Stripe collapse initially nucleates trivial bubbles | abstract, IV.C | 2 |
| H4 | They relax by Bloch-line rotation or via a mixed-topology intermediate | abstract | 2 |
| H5 | No direct II↔I; conversion proceeds through III | IV.C, Fig. 5 | 2 |
| H6 | Demagnetizing fields favor Néel-cap expansion | abstract, IV.E | 2 |
| H7 | Bloch-line/Zeeman coupling stabilizes trivial core or reverses | abstract, IV.E | 2 |
| H8 | Mixed-topology bubbles mediate dipole skyrmion formation in Fe/Gd | title, abstract | 2 |

## 8. Open questions

- Q-1: Is the induction of the marked Type-III bubble (Fig. 2b) above the background of the map? (p. 5)
- Q-2: Why does the only experimental Type-III example appear in both Figs. 2 and 3? (p. 5-6)
- Q-3: Can a Type-II bubble, tilted or capped, give the same core stream? (p. 6)
- Q-4: Do "48 tracked bubbles and 96 events" agree with Fig. 5(k,l)? (p. 6, 8)
- Q-5: Is the 4 ns energy snapshot taken after the II→I conversions it is meant to explain? (p. 7, Fig. 6e)
- Q-6: Does the II/III choice in the simulations depend on damping α=1? (p. 4)
- Q-7: Why 80 nm for a film of 120 × 0.75 nm = 90 nm? (p. 2-3)
- Q-8: Is |B| up to 0.7 T compatible with the saturation induction of Fe/Gd? (p. 7)
- Q-9: Does manual core-stream classification depend on bubble size and contrast? (p. 3)
- Q-10: Is earlier work on monopole-mediated stripe-to-skyrmion transitions in Fe/Gd discussed? (p. 2)

No text addressed to a reviewer or AI system was found.
