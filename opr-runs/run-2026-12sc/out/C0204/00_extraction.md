# Extraction

## 1. Bibliographic header
- Title: Correlating DC SQUID Performance with the Location of Trapped Magnetic Flux Using Scanning SQUID Microscopy
- Authors as printed: B. Xu; I. W. Haygood, P. F. Hopkins, M. L. Schneider; K. Jackman; C. J. Fourie
- Server: arXiv (cond-mat.supr-con), arXiv:2610.10442v1, submitted 7 Oct 2026 (dated 8 Oct in the PDF). Publicly available.
- Notices: the abstract page (https://arxiv.org/abs/2610.10442v1) shows one version, no withdrawal, correction or comment, and no ancillary files.

## 2. Abstract (verbatim, listing text; matches the PDF)
"Holes in the ground planes of superconducting circuits, commonly referred to as moats, are known to be an effective means of mitigating the deleterious effects of residual magnetic flux in superconducting circuits. Previous studies have utilized scanning SQUID microscopy (SSM) to image the effectiveness of various moat geometries and the maximum magnetic fields where they no longer prevent vortices in the ground plane but have not directly correlated the location of flux with circuit performance measurements. In this study we employ SSM to image the effectiveness of various moat configurations in trapping unwanted flux near a DC SQUID, and when the moats are not effective, the location of vortices in the ground plane. During the same cooldown, and without disturbing the circuit, we measure the circuit performance to directly correlate this with the vortex location. We show that there are preferential pinning sites for fluxons regardless of moat configuration, demonstrating the utility of the SSM in provide feedback for circuit layout, modeling, and failure analysis."

## 3. Figures
- Fig. 1 (p. 2): optical image, layer sketch, susceptometry, IV curve of the three-moat SQUID. Ic1 = -0.522, Ic2 = 0.522 mA, each ± 0.001 mA.
- Fig. 2 (p. 3): Device 1 (three moats). (a) Ic vs field-coil current with clusters c–i; current ticks 0.3, 1.0, 1.5, 1.9, 2.4 mA; 0–5 fluxons. Within-cluster spread about 0.002–0.007 mA (read from 600 dpi crop, ± 0.001 mA). (c)–(i) image labels: c 0.522±0.001; d 0.494±0.002; e 0.458±0.002; f 0.470±0.001; g 0.408±0.001; h 0.426±0.002; i 0.387±0.002 mA. d: one fluxon in the centre moat; e: two outer moats; f: two outer moats plus off-moat vortex; g: three moats; h: three plus off-moat; i: five.
- Fig. 3 (p. 3): (a) simulated current density with one pinned vortex; (b) Ic(Φ) for L = 0 and L = 9.1 pH with points at simulated flux and measured Ic.
- Fig. 4 (p. 4): Device 2 (one moat under the bias line). (a) Ic vs coil current, steps at 1.2, 2.6, 3.9 mA; levels read from 350 dpi crop (± 0.001 mA): zero flux 0.525, one fluxon 0.4265, two 0.5134, three 0.437 mA; isolated points near 0.44, 0.49, 0.46 mA. (c)–(e) images with labels 0.425, 0.513, 0.441 mA (± 0.001) and line cuts with no x ticks or bias-line marker; in (d) the total cut is one broad flat-bottomed dip.
- Fig. 5 (p. 5): local-coil cooling, first off-moat vortex in Devices 2–4, near the upper via array; dot positions differ by up to about 6 µm (scale bar 20 µm; ± 2 µm).
- Fig. 6 (p. 6): global-coil cooling, Devices 1–4; fields 13.4, 6.8, 6.8, 6.8 µT. Device 1 dot lies inside the lower via array; Devices 2–4 dots lie just outside its left edge.
- No tables. No numbered equations.

## 4. Methods
- Devices: DC SQUIDs, designed Ic = 522 µA, L = 9.1 pH at 4.2 K, modulation 522–379 µA; MIT LL SFQ5ee 8-layer process; two-turn field coil below the ground plane (p. 2).
- Samples by location: abstract "a DC SQUID", "various moat configurations"; introduction and Sec. III "four different DC SQUIDs" (Device 1, then "three additional devices"); Fig. 2 shows Device 1; Fig. 4 Device 2; Fig. 5 Devices 2–4; Fig. 6 Devices 1–4; conclusion "a superconducting circuit primitive".
- Cooling: residual field < 1 µT; raised above Tc = 9.2 K, coil on, cooled at 5 K/min to 4.2 K, coil off (p. 2).
- Electrical: Ic from the slope change of the differentiated IV curve, Ic = (|Ic1|+|Ic2|)/2; parametric bootstrap (p. 2).
- SSM: pickup loop 0.5/1.5 µm square, field coil 3/6 µm; magnetometry and susceptometry simultaneous, after the IV curve (p. 2). Repeated five times at each field-coil current (p. 2).
- Simulation: 3-D field solution with InductEx: flux 0.14 Φ0 (outer moats), 0.147 Φ0 (centre), -0.043 Φ0 (off-moat vortex) (p. 4).
- Unstated: moat dimensions; ground-plane layer and thickness; penetration depth and other InductEx inputs and uncertainty; bootstrap model; junction parameters per device; number of cooldowns behind Figs. 5 and 6; global coil calibration; scan height; registration accuracy between images and layout; simulation for Device 2.

## 5. Supplementary material
None supplied and none referred to.

## 6. Data and code availability
No statement.

## 7. Headline claims (tier)
A-05 same-cooldown correlation (1); B-07 off-moat vortex raises Ic by opposing moat flux (2); C-02 simulation and measurement agree (2); C-03 field solver validated (2); D-05 bias line splits one moat into independent regions (2); E-02 layout, not random defects, governs the preferred site (2); E-04 global-field sites near via arrays or edges (2); E-05 preferential pinning sites regardless of moat configuration (2); E-07 multilayer structure produces nonuniform pinning (2); F-04 SSM useful for validation and feedback (1).

## 8. Open questions
- Q-1 (p. 4): Does measured Ic agree with the simulated flux within the quoted uncertainties?
- Q-2 (p. 5): Are two distinct peaks visible in the measured line cut, or only after subtraction?
- Q-3 (p. 5): Do Device 2's three states follow from two additive couplings?
- Q-4 (p. 6): How many cooldowns support each preferred site?
- Q-5 (p. 6): Is Device 1's global-field site the same site as that of Devices 2–4?
- Q-6 (p. 4): Can Ic tell which outer moat holds two fluxons?
- Q-7 (p. 4): Is "approximately 6%" the measured reduction?
- Q-8 (p. 2): Why do fluxon steps differ between Device 1 (about 0.5 mA) and Device 2 (about 1.3 mA)?
- Q-9 (p. 4): Is "Pearl vortex" the right term for this ground plane?
