# Phase 0: Extraction

## 1. Bibliographic header
- Title: High-resolution top-down nanopatterning of NbN thin films for superconducting metamaterials
- Authors as printed: Francesca Incalza, Davide Mondin, Dip Joti Paul, Matteo Castellani, Alejandro Simon, Rocco A. Vitalone, Dmitri N. Basov, Karl K. Berggren
- Venue: arXiv preprint, arXiv:2611.21848v1 [cond-mat.supr-con], 16 Nov 2026; 10 pages; publicly available.
- Notices: none on https://arxiv.org/abs/2611.21848v1 (single version v1; no withdrawal or comment field). No published version found.

## 2. Abstract (verbatim, PDF)
"Periodic nanopatterning offers a route to tailoring vortex motion and the electromagnetic response of superconducting films, providing a basis for superconducting metamaterials. Here, we report a high-resolution top-down nanopatterning process for ultrathin epitaxial NbN films on sapphire substrates. Electron-beam lithography using hydrogen silsesquioxane (HSQ) and ZEP 530A resists was optimized through proximity-effect correction and adhesion-layer integration. Dense superconducting nanowire grids with pitches down to 70 nm were fabricated, alongside millimeter-square areas patterned with 100-nm-pitch hole arrays with high pattern fidelity. A thin Si capping layer was found to significantly improve HSQ adhesion on epitaxial NbN. The nanopatterns were successfully transferred into ∼5-nm-thick NbN films by reactive ion etching (RIE). Structural and dimensional characterization was performed using scanning electron microscopy (SEM), transmission electron microscopy (TEM), and atomic force microscopy (AFM), enabling cross-validation of nanoscale feature dimensions and etch quality. Electrical transport measurements reveal periodic resistance minima and switching-current oscillations at magnetic fields set by the hole-array pitch, consistent with enhanced vortex pinning when the vortex configuration matches the patterned lattice. Cryogenic THz time-domain spectroscopy further reveals a reduced superfluid density in the nanopatterned region relative to pristine NbN, while both regions have a spectroscopic superconducting transition near 14 K. These results establish a robust fabrication platform for superconducting nanopatterns targeting vortex pinning, metamaterials, and quantum-device applications."

The listing abstract reads "5-nm-thick" where the PDF reads "∼5-nm-thick"; otherwise the same.

## 3. Figures, tables, equations
Values from Figs. 2, 5, 6, 7 were read from the PDF's vector objects (marker coordinates calibrated on tick marks and grid lines) or 300 dpi crops.
- Fig. 1 (p2): (a) process schematic; (b) SEM, 504 nm strip, 70 nm grid (HSQ10, Au coated); (c) ZEP resist, 100 nm pitch; (d) same after transfer and strip. The SEM files embedded for (c), (d) are the same micrographs as Fig. 3(c), (d) (pixel correlation 0.999 and 1.000); scale bars in all four agree with a 100 nm pitch.
- Fig. 2 (p4): PEC comparison at 70 nm pitch. Printed: no PEC w=18.6, ROC=10.2; dose 20.0, 8.8; shape 16.0, 9.1; ODUS 19.4, 7.7 (nm); no uncertainties; about 100 openings per device.
- Fig. 3 (p6): (a) optical, 2 mm² area, 500 µm fields; (b) SEM at field junction; (c) resist holes; (d) after strip, bright spots (charging). Resist hole diameter 47–52 nm (text); NbN "approximately 30 nm" (text). Reviewer reading of the (c) data: equivalent diameter 44–47 nm (threshold dependent), σ ≈ 1 nm over 40 holes. In (d) the apparent spot diameter runs from about 26 to 56 nm with the threshold.
- Fig. 4 (p6): (a) cross-section TEM, 70 nm pitch, holes 48 nm, subwires 22 nm, one lamella (HSQ6); (b) AFM; (c) line profile, peaks 11–16 nm.
- Fig. 5 (p7): R(T) and I–V, 3 patterned + 1 unpatterned, HSQ11. TC = 12.7, 12.8, 12.6 vs 12.865 K. Isw = 63, 44, 42 vs 135 µA (positive branch; reading ±3 µA). Normal resistance at 15 K about 4.6–6.1 kΩ vs 3.0 kΩ. 3.2 K.
- Fig. 6 (p7): HSQ14, 70 nm pitch, TC 12.2 K. (a) R(H) at 10, 11, 11.25, 11.5, 11.75 K: minima at H/H0 = integers within ±0.03. (b) Isw(H) at 4 K, 15 sweeps per point: about 50.5 µA at H=0, about 52.2 µA at H/H0 = ±0.5; falls above |H/H0| ≈ 3 to about 36 µA at 6.
- Eq. (1) (p7): H0 = Φ0/(µ0 a²); a=70 nm gives 4220 Oe (recomputed, agrees).
- Fig. 7 (p8): THz |ET/EN|, phase, and ρs(T)/ρs,0 pristine. Pristine frequency points spaced ≈0.11 THz, patterned ≈0.049 THz. Patterned/pristine ρs at 9.2 K plotted 0.645 ± 0.005; text says ≈0.62. |r| maxima ≈1.01 THz pristine, ≈0.92 THz patterned.

## 4. Methods
- Film: epitaxial δ-NbN, reactive DC magnetron sputtering, c-cut sapphire 650 µm, 800 °C [7] (p2). Thickness by ellipsometry: "A chips" 5–6 nm, "B chips" 6–7 nm (p3; A and B not defined).
- Sample lists: 18 HSQ chips HSQ1–HSQ18; 6 ZEP chips ZEP1–ZEP6 (p2–3). Data shown from HSQ6 (TEM), HSQ10 (PEC, SEM), HSQ11 (transport), HSQ14 (field), ZEP4 (SEM, 6.2 nm), ZEP6 (THz, 6.5 nm). Abstract: "∼5-nm-thick"; conclusions: no list.
- EBL: ELS-F125, 125 kV; HSQ 1 nA, 6400 µC/cm², 1 nm step (A chips); ZEP single-spot 20 nA, 1.02 µs dwell, no PEC; 300 nm unpatterned stitching strips. PEC: BEAMER/TRACER, 10 nm FWHM short-range Gaussian.
- Develop: HSQ 25% TMAH 2 min RT; salty 4% NaCl/1% NaOH 30 s; 50 °C test; ZEP o-xylene 60 s 0 °C. RIE CF4, ≈30 s (HSQ, 10 mTorr), 45 s (ZEP). Strip NMP 70 °C.
- Si cap: nominally 2 nm, in situ, half-masked chip, tested with 40 nm pitch lines in 1% HSQ (p3).
- SEM, TEM (FIB lamella, ImageJ), AFM (tapping) (p4). Transport: four-terminal R(T), logistic fit; Isw both polarities; MPMS, 100 nA 0.436 Hz, ±60 µA sweeps (p5). THz-TDS Menlo PCA, 0–6 THz (p5). ρs from ω Im[1/r], 0.3–0.6 THz; prefactor 1+n+Z0 GN differs by 5% between regions (p9).
- Unstated: which chips and devices carried the Si cap; PEC used for transport and TEM devices; film thickness of HSQ11; reference strip length; THz time window, windowing, zero padding, spot size and aperture, G_N and substrate index; how the 30 nm NbN hole diameter was measured; fit ranges; number of devices fabricated and yield.

## 5. Supplementary material
None supplied and none referred to. No ancillary files on arXiv.

## 6. Data and code availability
"available from the corresponding author upon reasonable request"; no code statement.

## 7. Headline claims (tier)
H1 70 nm pitch grids fabricated (2); H2 mm² 100 nm hole arrays with high fidelity (2); H3 Si cap improves HSQ adhesion (1); H4 transfer into ~5 nm NbN (2); H5 resistance minima at matching fields (1); H6 minima show enhanced pinning (2); H7 switching-current oscillations consistent with pinning (2; in Phase 2 treated as supporting evidence for H6, not a separate headline); H8 hole array controls field dependence (1); H9 reduced superfluid density (2); H10 robust platform (2). Claim ids are fixed in Phase 2.

## 8. Open questions
- Q-1 Where are the capped/uncapped adhesion data? (p3, p5)
- Q-2 Are Isw maxima at integer H/H0 or elsewhere? (p7–8, Fig. 6b)
- Q-3 How was the ≈30 nm NbN hole diameter obtained? (p6, p8)
- Q-4 THz text gives 30 nm for ZEP6, whereas SEM chips listed are ZEP4: was ZEP6 imaged? (p3, p8)
- Q-5 Why do THz regions have different frequency spacing, and is the substrate echo inside the window? (p8)
- Q-6 Does 62% (text) match Fig. 7(e)? (p8–9)
- Q-7 What are "A chips" and "B chips"? (p3)
- Q-8 Cross-references "Fig. 2(c)", "Fig. 4", "Fig. 4(b)" point to the wrong figure (p3, p6): intended Fig. 3?
- Q-9 No data for the salty-developer 30 nm pitch result or the 50 °C development test. (p3, p5)
- Q-10 Can Little-Parks-type TC oscillation account for Fig. 6(a)? (p7–8)
- Q-11 Are Fig. 1(c,d) and Fig. 3(c,d) the same micrographs? (p2, p6)
- Q-12 Is there any uncertainty on w, ROC, TC, ρs? (p4, p7, p9)
No text addressed to a reviewer or AI system was found.
