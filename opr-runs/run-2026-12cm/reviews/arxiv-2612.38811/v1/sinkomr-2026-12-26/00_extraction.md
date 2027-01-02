# Phase 0: Extraction

## 1. Header

- Title: Confinement reverses chirality-induced edge transport in swimming Escherichia coli bacteria
- Authors (as printed): Peixin Zhang, Selma Maria Köhler, Francisco Goio Castro, Eric Clément, Anke Lindner, Andreas Zöttl
- Server: arXiv:2612.38811v1 [cond-mat.soft], 23 Dec 2026; publicly available; 20 pages
- Notices: none found on the arXiv abstract page. No ancillary files listed.
- Scope check: the paper reports new measurements, so it is in scope for this batch.

## 2. Abstract (verbatim, arXiv listing; same text as the PDF)

"Near flat surfaces, non-tumbling swimming bacteria typically follow clockwise circular trajectories, limiting their spreading. In the presence of lateral confining walls, bacteria transition from circular swimming to straight motion along the edges, enhancing long-range transport. We show that the clockwise handedness of the surface trajectories biases the orientation with which bacteria reach the edges, resulting in a preferred swimming direction and asymmetric edge transport. Remarkably, channel confinement tunes this chirality-induced orientation bias, allowing the preferred transport direction along the edge to be reversed. Combining two-dimensional experiments, theoretical analysis, and numerical simulations, we show that the reversal originates from a geometric filtering of bacterial trajectories reaching the edges. In the experiments, geometric filtering acts on a more complex distribution of bacterial trajectories than the uniform initial distributions considered in the theory and simulations, influenced by the prolonged residence of bacteria near the edges. Additional three-dimensional Lagrangian tracking experiments reveal the interplay between the two intersecting surfaces at the edge, suggesting a route to enhance transport anisotropy in experiments. Our findings establish geometric confinement as a simple strategy for controlling bacterial transport in confined microfluidic environments, with potential applications in lab-on-a-chip technologies and biomedicine."

## 3. Figures, tables, equations

- Fig. 1 (p.4): setup; 3D tracks; radius histogram (Rt = 45 µm line; lognormal fit peaks near 30 µm, read ±5 µm); raw tracks at L = 206, 106, 56, 25 µm.
- Fig. 2 (p.6): (a) P(left)/P(right); (b) p(θin), 10° bins; (c) P(right|θin) with tanh fits, θc = −6.8, −14.2, −26.9, −21.8°; Δθ = 9.8, 14.6, 18.1, 21.6°. Fig. 2 is vector graphics. Bar heights give integer event counts: N = 458, 1166, 1374, 706 (C = 0.4, 0.8, 1.6, 3.6); right-going 246, 676, 719, 309 (P_R = 0.537, 0.580, 0.523, 0.438). Method: each bin height is an integer multiple of one quantum (0.655, 0.258, 0.218, 0.422 pt) with every blue fraction an integer ratio to <5e-5; an unweighted least-squares tanh fit to these fractions returns all eight caption values.
- Fig. 3 (p.7): geometry for C<1, 1<C<2, C>2.
- Eqs. 1-3 (p.8): P_L = 1/π (C<1); P_R = 1 − C/π (1<C<2); C_crit = π/2.
- Fig. 4 (p.9): (a) geometric model; (b) simulation (P_R ≈ 0.81 at C = 0.4, crossover ≈1.4); (c) experiment, same values as Fig. 2a.
- Fig. 5 (p.10): P_R maps in (d0, θ0), simulation and experiment.
- Eq. 4 (p.11): p(θin) for C<1. Fig. 6 (p.12): p(θin), simulation and experiment.
- Fig. 7 (p.12): three 3D trajectories, L = 56, H = 55 µm.
- Eqs. 5-6 (p.15) initial angle; Fig. 8 (p.16): example track, V = 28.5 ± 2.0 µm/s, τp = 47.8 s, Ω = 0.76 s⁻¹; Eqs. 7-9 (p.16); Fig. 9 and Eqs. 10-15 (pp.17-18).

## 4. Methods

- Strain AD63 (AB1157 background), smooth swimmer, GFP (p.13). PDMS channels, PDMS-coated glass, H = 55 ± 5 µm, L = 25 ± 1, 56 ± 1, 106 ± 1, 206 ± 2 µm; BSA pretreatment (pp.13-14).
- OD600 0.01-0.025, "≈ 8 × 10^6 bact./mL"; Percoll 1:1; flow stopped about 2 min before imaging (pp.13-14).
- Eulerian: ×40, 50 s videos of 500 frames (10 frames/s); 0-2 µm from bottom (p.14).
- Lagrangian: 63×, 80 frames/s (p.14); about 53 tracks in a 210 µm pool, OD 0.005 (p.15).
- TrackMate LoG detection, LAP linking, maximum link distance ~50 µm (pp.14-15).
- Edge zone 5 µm; event: enters the zone and swims along the edge ≥1 s; θin from velocity over 0.2 s from first entry (Figs. 1b, pp.3, 15).
- Simulation: v0 = 25 µm/s, Dr = 0.02 s⁻¹, ε = 5 µm, dt = 0.01 s, N = 10^5, T = 10^2 s (Figs. 4b, 6a) or 10^3 s (Fig. 5a).
- Sample lists: the abstract names no samples; all figures use the four widths and one strain.
- Not stated: number of videos, channels or independent experiments per width; number of events or bacteria per width; uncertainties on any probability; rule for bacteria that produce several events; detector thresholds; tracking validation.

## 5. Supplementary material

Not supplied and not in arXiv ancillary files; no published version found. Referenced: Supplementary Note 1 (Fig. S1: V, DR distributions), Note 2 (event and initial-condition procedure), Figs. S2, S3.

## 6. Data and code

"Data will be available on request"; code "available upon reasonable request" (pp.18, 20).

## 7. Headline claims

1. Rightward preference in less confined channels (p.5), tier 2.
2. Reversal to leftward in the narrowest channel (abstract; p.5), tier 2.
3. Reversal originates from geometric filtering (abstract), tier 2.
4. Experimental distributions are more complex, influenced by residence near edges (abstract), tier 2.
5. Experiments show the same behaviour as the models (p.8), tier 2.
6. 3D geometry suggests a route to enhance anisotropy (abstract), tier 2.
7. Confinement is a simple strategy to control transport (abstract), tier 2.

## 8. Open questions

- Q-1: How many events, bacteria and independent experiments lie behind each probability? (p.6)
- Q-2: What are the uncertainties on P_R, given repeat events from one bacterium? (p.6)
- Q-3: Does the reversal depend on near-grazing events (|θin| large)? (Fig. 2b)
- Q-4: Does θin measured over 0.2 s (≈5.6 µm of travel) after entering a 5 µm zone reflect the approach angle? (p.4)
- Q-5: Is linking with a ~50 µm maximum jump at 10 frames/s validated? (pp.14-15)
- Q-6: Does "positive peak nearly disappears" match Fig. 2b? (p.5)
- Q-7: "θc between −5° and −25°" versus −26.9° in Fig. 2? (p.5)
- Q-8: v0 = 25 µm/s "from the experiments" versus 28 ± 1 µm/s? (pp.3, 5)
- Q-9: References 11/23 and 22/38 appear twice. (pp.18-20)
- No text addressed to a reviewer or AI system was found.
