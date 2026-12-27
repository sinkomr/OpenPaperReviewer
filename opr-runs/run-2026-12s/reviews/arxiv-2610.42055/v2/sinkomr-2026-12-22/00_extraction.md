# Extraction

## 1. Bibliographic header
- Title: Generation and spectroscopic characterization of continuous-wave 148.4-nm light in strontium tetraborate
- Authors as printed: Ming Guan, Yang Wang, Heng Tu, Zhengrong Xiao, Zhong Zuo, Hengzhi Zhang, Kaifeng Zhou, Songpo Xu, Shaogang Yu, Xin Tong, Jiyong Yao, Jun Shen, Zhiqiang Zhang, Linqiang Hua, Xiaojun Liu
- arXiv:2610.42055v2 [cond-mat.mtrl-sci], 3 Nov 2026 (v1 30 Oct 2026). Public. 7 pages, 6 figures.
- Landing page https://arxiv.org/abs/2610.42055v2: no correction, withdrawal or retraction notice seen. No ancillary files.
- Scope check: reports new measurements (experimental optics of a crystal); in scope.

## 2. Abstract (verbatim, p. 1)
"Continuous-wave (CW) radiation at 148.4 nm is required to drive the 229Th isomeric transition of a solid-state nuclear clock, and frequency doubling of 296.8-nm light is its most direct source. We generate CW 148.4-nm light by random quasi-phase matching in strontium tetraborate and characterize it with a compact CaF2 prism spectrometer, which reaches picowatt sensitivity without filters or a grating and reads the wavelength from the rotation angle of a solar-blind photomultiplier. The observed harmonic profile has an angular FWHM of 0.36°, corresponding to a convolution-limited spectral width of about 0.6 nm rather than the intrinsic linewidth. The directly estimated output is 1.9 nW at room temperature; scaling the measured temperature dependence gives an inferred 4.8 nW at the best observed temperature. The conversion varies by an order of magnitude across the crystal and is strongly structured in temperature: between 30 °C and 50 °C it shows several maxima only a few degrees apart, so a small excursion moves the output from a maximum to a minimum. These measurements provide valuable information on the realization and characterization of a high-quality 148.4-nm light source, and pave the way for the future development of high-performance nuclear optical clocks."

## 3. Figures, tables, equations
- Fig. 1 (p. 2): layout. SBO on 4-axis stage, Lens 2, two dichroics, baffle tube with 1 mm slit, CaF2 60° prism, CsI PMT (R10454) behind 100 µm slit at ~150 mm; chamber.
- Eq. (1),(2) (p. 2): prism refraction and dispersion. Text p. 3: "about 1.7 nm/° at 148.4 nm and 30 nm/° at 296.8 nm".
- Fig. 2 (p. 3): deflection angle vs wavelength, D2 lamp (blue, 134-176 nm, δ = 56° to 41°) and calculation (green). Read ±0.3°: at ~140 nm blue ≈ 51°, green ≈ 48.9°. Inset: 148.22 nm feature, σ = 1.34 nm, FWHM 3.16 nm.
- Eq. (3) (p. 3): 4th-order polynomial λ(θPMT), coefficients to 4 figures.
- Eq. (4),(5) (p. 3): εdet = 0.2 (SBO) × 0.8 × 0.6 × 0.6 × 0.8 × 0.2 ≈ 0.9 %; P = N Eγ/εdet.
- Fig. 3 (p. 4): angular scan, vacuum and air, log axis; upper wavelength axis 140 (40°), 144, 150 (44°), 158 (46°), 171, 191, 221, 265 (54°), 328 (56°), 413 nm. Read ±20 %: harmonic peak 1.4×10^4 cps; pump peak ≈ 4.3×10^6 cps (vacuum), ≈ 3×10^6 (air); baseline near 43.8° ≈ 1.2-2×10^3 cps.
- Fig. 4 (p. 4): SHG peak height and background vs pump 125-1110 mW; fit y = ax². Read ±0.01 Mcps: red curve 0.81 Mcps at 1000 mW, data 1.06 Mcps at 1110 mW. Inset: σ = 0.152°, FWHM 0.36°, peak 0.72 Mcps above base.
- Fig. 5 (p. 5): (a) 148.4-nm map, X 0-7 mm, Z 0-8 mm, normalized: hot region X ≈ 0.3-2, Z ≈ 3.7-8 at 0.7-1.0; lower area ≈ 0.25-0.3; upper middle ≈ 0.03-0.1 (±0.05). (b),(c) photographs before and after ~30 h at ~1 W in vacuum.
- Fig. 6 (p. 5): (a) count rate vs time, ≈2000-7000 cps; (b) temperature 31.5 → 52 °C (t ≈ 290 s) → 32 °C; (c) rate vs temperature, one curve with error bars: 34 °C 6400, 37 °C 2600, 42 °C 6300, 46 °C 4500, 47 °C 5200, 51 °C 3700 (±100 reading). Time-trace peaks: heating t ≈ 55, 160, 300 s; cooling t ≈ 480, 950 s.
- Sec. 3.5 (p. 5): σ = 0.15°, integral "about twelve times the peak"; peak 1.1 Mcps → 13 Mcps → 1.9 nW; ×2.5 → 4.8 nW.

## 4. Methods
- Sample: one SBO crystal, Czochralski, a-pulled boule 45×10×15 mm³; one 1 mm a-cut plate, polished, uncoated, XRD oriented. Sample lists: Sec. 2.1 one plate; Sec. 3.3 "the same crystal" (Fig. 5); conclusion "strontium tetraborate". All figures show this one plate (Fig. 2 is lamp only).
- Pump: 296.8 nm (Preci-Laser), f = 300 mm lens, 100-1100 mW. Collimation f = 150 mm; two dichroics; baffle; prism PS863; PMT R10454 on rotation stage; amplifier ×25; PXIe-5160; ROOT histograms.
- Atmosphere: pumped to 1e-3 Pa, back-filled with dry N2; vacuum used for Fig. 3 and irradiation.
- Calibration: D2 lamp L2D2 with VS7550 spectrometer on the rotation arm.
- Unstated: pump linewidth and model; spot size in crystal; polarization; crystal orientation relative to beam; scan step and dwell time; how temperature was measured and set ("heated to approximately 52 °C"); pump power for Figs. 3, 5, 6; atmosphere of Fig. 5(a); source of εSBO, εLens2, εDCM, εprism; uncertainty of any power; number of repeats.

## 5. Supplementary material
None supplied; none referred to.

## 6. Data and code availability
Data "are not publicly available at this time but may be obtained from the authors upon reasonable request"; no code statement.

## 7. Headline claims
| Claim | Location | Tier |
|---|---|---|
| CW 148.4 nm generated by RQPM in SBO | abstract, concl. | 2 |
| Spectrometer: picowatt sensitivity without filters or grating | abstract, concl. | 2 |
| Spectrometer reads wavelength from PMT angle | abstract | 1 |
| Angular FWHM 0.36° | abstract, concl. | 1 |
| Spectral width ≈ 0.6 nm, convolution limited | abstract, discussion, concl. | 1 |
| 1.9 nW output at room temperature | abstract, discussion, concl. | 2 |
| 4.8 nW at best temperature | abstract, discussion, concl. | 2 |
| Order-of-magnitude spatial variation | abstract, concl. | 1 |
| Several temperature maxima a few degrees apart | abstract, concl. | 2 |
| Source must be stabilized on a chosen maximum | discussion, concl. | 1 |
| Output decays / crystal colours under vacuum irradiation | discussion, concl. | 2 |

## 8. Open questions
- Q-1: Is 1.9 nW the power inside the crystal or at its exit (p. 3, p. 5, p. 6)?
- Q-2: Where does εSBO ≈ 0.2 come from (p. 3)?
- Q-3: Is the 2.5 factor (max/min of Fig. 6) applicable to the state in which 1.9 nW was measured (p. 5)?
- Q-4: Does Eq. (2) give 1.7 nm/° at 148.4 nm (p. 3)?
- Q-5: Do the text values of pump count rate and fit coefficient a match Figs. 3 and 4 (p. 4)?
- Q-6: Where is the hysteresis loop in Fig. 6(c) (p. 5)?
- Q-7: Where are the data for the loss over three scans (p. 4)?
- Q-8: Can the 1 mm uncoated plate act as an etalon that modulates the signal with temperature (p. 5)?
- Q-9: Were the Fig. 5 photographs taken under the same illumination (p. 5)?
- Q-10: Do refs [15],[16],[26],[27] support the intro's numbers (p. 1)?
