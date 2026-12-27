# Extraction

## 1. Header

- Title: Coherent Electronic Lensing in Proximitized Graphene
- Authors (as printed): Ivan Villani, Samuele Fracassi, Niccolò Traverso Ziani, Maura Sassetti, Matteo Carrega, Vaidotas Mišeikis, Camilla Coletti, Fabio Beltram, Kenji Watanabe, Takashi Taniguchi, Sergio Pezzini, Stefan Heun
- Server: arXiv (cond-mat.mes-hall); arXiv:2610.38476v1, submitted 28 Oct 2026; public
- Landing page https://arxiv.org/abs/2610.38476v1: no withdrawal, correction or comment notice seen; no ancillary files listed. 19 pages (main text pp. 1-9, Supporting Information pp. 10-15, references pp. 16-19).

## 2. Abstract (verbatim)

"Spatially resolved control of coherent electron transport offers a route to understanding and engineering interference phenomena in hybrid superconducting devices. Here, we use Scanning Gate Microscopy (SGM) to investigate Fabry-Pérot (FP) interference in the n-p-n cavity of a ballistic graphene Josephson junction. Spatial maps of the superconducting switching current and normal-state conductance reveal circular interference fringes arising from two distinct effects of the SGM tip potential. A global shift of the Fermi wave vector modulates the FP resonances of the cavity, while a local perturbation produces additional oscillations that persist at fixed Fermi wave vector as the tip bias is varied. An analytical model identifies the origin of this local response with coherent electron lensing, in which the tip modifies the phase accumulated along interfering trajectories. The measured fringe patterns in the switching current indicate that this mechanism affects superconducting transport, consistent with tip-induced shifts of the resonance conditions for Andreev bound states. These results establish SGM as a tunable local lens for controlling interference in superconducting ballistic graphene devices."

The listing abstract matches.

## 3. Figures, tables, equations

- Fig. 1 (p.3). a sketch; b optical image (L = 600 nm, W = 3 µm); c Isw map, VBG = -20 V, Vtip = 10 V; d two V-Ibias curves: Isw = 225 nA, G = 110.2 e²/h; Isw = 193 nA, G = 106.5 e²/h; e G map from the same curves (color scale about 105-112 e²/h); f line cuts near ytip = 0: Isw about 180-240 nA, G about 104-117 e²/h. Read from f at 600 dpi crop: Isw near x = -1.54 µm about 215 ± 5 nA, near -1.21 µm about 195 ± 5 nA.
- Fig. 2 (p.5). a G(VBG) without tip, CNP -6.3 V, G(-20 V) about 76 ± 3 e²/h; inset ∆G. b G(VBG,Vtip), tip at center; dashed CNP line from about (-10.4 V, +10 V) to (-4.8 V, -10 V), i.e. about -7.6 V at Vtip = 0 (± 0.3 V). c ∆G in the hole regime. d ∆G(kF,eff, Vtip), kF,eff about -133 to -77 µm⁻¹. e three line cuts. f FFT of the three cuts vs Lc: peaks about 450 (Vtip = 10 V), 500 (0 V), 540 nm (-10 V), ± 20 nm; full width at half maximum about 200 nm. g model vs data at three kF,eff, Vtip from -7 to 7 V, arbitrary units; caption: η = 0.1 V⁻¹, Lc = 530 nm, W = 3 µm, R = 430 nm, ytip = 0.
- Fig. 3 (p.8). a G(xtip, Vtip), VBG = -20 V; b line cuts from a and f; c-f G maps at Vtip = -10, -5, 7.5, 10 V (scale 70-90 e²/h); g,h zooms; i,j simulations of g,h.
- Eq. 1: Vtip(x,y) ≃ <Vtip> + vtip(x,y). Eq. 2: G = (4e²/h) ∫dkx/2π ∫dx [1 + Feff sin²(kF,eff Lc + δθ)]⁻¹. Eq. 3: δθ = 2(η Vtip) kF,eff [R²/√(R²+∆x²)] arctan[L/(2√(R²+∆x²))].
- Fig. S1 (p.10): Isw map at Vtip = -10 V, 6 µm by 1.2 µm strip, one bright row near y = 0.5 µm.
- Fig. S2 (p.11): DC-fit map (scale 105-112 e²/h) against lock-in map (scale 72-80 e²/h); Pearson r map (maximum about 0.5) with optimum shift (-500, -180) nm; line cuts.
- Fig. S3: polynomial background. Fig. S4: model for R = 100, 250, 430 nm. Fig. S5: simulation geometry.
- Table S1 (p.15): a = 14 nm, t = 67.5 meV, l = 440 nm, m = 80 nm, µleads = 64 meV, α = 27 meV V^-1/2, β = 21.6 meV V^-1/2, R = 436 nm, Vdis = 1.35 meV, ξ = 60 nm, f = 10 %.

## 4. Methods

- One device in the main text: CVD graphene between two 30 nm hBN flakes, Nb edge contacts, L = 600 nm, W = 3 µm (p.2, p.3, p.10). No other sample list is given in abstract, results or conclusion; all figures are for this device.
- Janis cryostat, Attocube AFM head, T = 300 mK; flying mode, tip-graphene distance d = 100 nm ("corresponding to a tip-to-sample distance d = 70 nm", p.2).
- Isw: V-Ibias sweep 0-400 nA at each pixel, voltage threshold (value not given). G: linear fit 300-400 nA, or lock-in 100 nA AC on 2 µA DC (p.4).
- Pixel sizes: DC maps 20 x 80 nm, lock-in 20 x 20 nm (p.11). Three lines averaged for DC line cuts.
- Processing: 2D polynomial background (order not given); FFT (window, padding not given); map alignment by Pearson correlation and cropping.
- Model: semiclassical FP sum, x-slices independent. Simulation: Kwant, coarse-grained tight binding, Lorentzian tip, Gaussian disorder.
- Unstated: Isw threshold; sweep rate and number of sweeps per pixel; polynomial order; FFT settings; how η, R and Lc of the model were chosen; L in Eq. 3; lever-arm value α used for kF,eff; disorder realizations; contact resistance treatment.

## 5. Supplementary material

Supplied inside the PDF (pp.10-15). No further item referred to but missing.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Circular fringes in Isw and G maps (abstract; Fig. 1; tier 2).
2. A global shift of kF modulates the FP resonances (abstract; Fig. 2b,c; tier 1).
3. A local perturbation produces additional oscillations at fixed kF (abstract; Fig. 2d; tier 2).
4. An analytical model identifies the local response as coherent lensing (abstract; Eqs. 2-3; tier 3).
5. The mechanism affects superconducting transport, consistent with ABS resonance shifts (abstract; p.8; tier 2).
6. SGM established as a tunable local lens in superconducting graphene devices (abstract; p.9; tier 3).

## 8. Open questions

- Q-1 (p.2) Are both distances called d intended?
- Q-2 (p.4, p.11) Why do the DC-fit and lock-in conductances differ (about 110 against 76 e²/h)?
- Q-3 (p.4) Is the Isw·Rn product shown anywhere?
- Q-4 (p.5, Fig. 2f) Do the three shown FFT peaks agree with Lc = 460 ± 25 nm?
- Q-5 (p.6) Can the FFT window resolve the Lc change that would move the fringes?
- Q-6 (p.6, Fig. 2g) Is η Vtip up to 1 compatible with a perturbative treatment?
- Q-7 (p.13, S7) Should the WKB integral run from -Lc to Lc?
- Q-8 (p.7) Are equipotentials of the junction-averaged tip potential circular?
- Q-9 (p.8, Fig. 3i,j) Do the simulations reproduce the measured fringes?
- Q-10 (p.8-9) Where is the superconducting-state calculation?
- Q-11 (p.10, Fig. S1) Are circular fringes visible at negative tip bias?
- Q-12 (p.5) CNP is -6.3 V without tip and about -7.6 V with the tip at 0 V: why?

No text addressed to a reviewer or AI system was found.
