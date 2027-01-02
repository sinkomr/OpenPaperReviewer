# Phase 0: extraction

## 1. Bibliographic header

- **Title:** Imaging short- and long-range magnetic order in a quantum anomalous Hall insulator
- **Authors (as printed):** Andriani Vervelaki, Boris Gross, Daniel Jetter, Katharina Kress, Timur Weber, Dieter Koelle, Kajetan M. Fijalkowski, Martin Klement, Nan Liu, Karl Brunner, Charles Gould, Laurens W. Molenkamp, Martino Poggio, Floris Braakman
- **Server and identifier:** arXiv:2603.18906v1 [cond-mat.mtrl-sci], submitted 19 March 2026; dated March 20, 2026 in the PDF. Publicly available.
- **Notices:** the arXiv abstract page for v1, opened in this run, shows one version and no withdrawal, correction or comment notice.
- **Supplement:** ancillary file `Supplemental.pdf` (8 pages, dated March 9, 2026), downloaded from arXiv.

## 2. Abstract (verbatim, line breaks removed)

The quantum anomalous Hall effect has been observed in several magnetically doped topological insulators, where its robustness and macroscopic magnetization properties have been taken to suggest the presence of long-range ferromagnetic order. However, experiments in such systems have found evidence for both longand short-range order, leaving the precise nature of the magnetism in these systems unclear. Here, we use scanning superconducting quantum interference device microscopy to study magnetic domains in V-doped (Bi,Sb)2 Te3 exhibiting a quantum anomalous Hall effect with precise quantization. By imaging stray magnetic fields as a function of applied field, we map the formation and evolution of domains through magnetic reversal. We reconstruct the magnetization configuration underlying the measured stray field and find that magnetic domains and crystallographic grains are of similar size. Moreover, magnetic reversal is found to occur through domain expansion, typical of ferromagnets, rather than through nucleation at random sites. Our measurements thus reveal a coexistence of both local magnetic interactions within crystallographic grains and long-range ferromagnetic coupling between grains. This behavior in V-doped (Bi,Sb)2 Te3 is markedly distinct from that previously reported for Cr-doped (Bi,Sb)2 Te3 .

The arXiv listing's abstract has the same wording.

## 3. Figures, tables and equations

- **Fig. 1a–f, p. 2:** Bzac maps of the full mesa at 130, 160, 190, 200, 220, 255 mT; SQUID–sample distance 260 nm; colour scale ±5 µT.
- **Fig. 1g, p. 2:** edge-averaged Bzac (right axis) against field, with transport ρyx at 4.2 K (left axis, solid line). Read from a 350 dpi crop: imaging zero crossing ≈ +0.21 T (up) and ≈ −0.20 T (down), ±0.01 T; transport zero crossing ≈ ±0.26 ± 0.01 T; ρyx saturates at ≈ ±0.65 ± 0.02 h/e² at 4.2 K.
- **Fig. 2, p. 3:** (a) measured −dBz/dz at 200 mT, scale ±500 T/m, caption distance 150 nm; (b) reconstructed Mz, scale ±4 µB/nm²; (c) binary map, ±2.3 µB/nm²; (d) forward-calculated −dBz/dz. Fit: d = 157 nm, λM = 109 nm, Msat = 2.3 µB/nm².
- **Fig. 3, p. 4:** (a) AFM height of an uncapped reference film, 0–6 nm; (b) random ±2.3 µB/nm² on AFM grains; (c) 3×3 µm² of Fig. 2c; (d) histograms of equivalent square side, AFM-random (mode ≈ 80–90 nm) and SSM (mode ≈ 70–80 nm), sizes > 500 nm not plotted. Colour bars of b and c run orange = −2.3, purple = +2.3; Fig. 2c runs purple = −2.3, orange = +2.3.
- **Fig. 4, p. 5:** differential binarized Bzac for 140→150, 150→170, 170→180, 180→190 mT.
- **Fig. S1:** top-gated Hall bar (100 µm wide) at 30 mK: ρyx and ρxx against gate voltage and field; coercive field ≈ 1.1 T (read from S1c).
- **Fig. S2:** optical image of the mesas.
- **Fig. S3:** 22 Bzac images of a mesa corner, −408 to 407 mT, 260 nm; dashed rectangle in S3a is the averaging area of Fig. 1g.
- **Fig. S4:** dc Bz (±60 µT) and Bzac (±30 µT) at 200 mT, 150 nm.
- **Fig. S5:** minimum MSE and best Msat against d; MSE minimum ≈ 1450; "5% confidence interval" d = 146–171 nm, Msat = 2.0–2.8 µB/nm².
- **Fig. S6:** reconstruction and three random grain assignments, with histograms.
- **Fig. S7:** differential images for nine field pairs, 140→254 mT, from S3c,d,f–h,j–n (S3e at 159 mT and S3i at 200 mT are not used).
- **Fig. S8:** simulated differential image, 212.1→213.1 mT.
- No numbered equations or tables.

## 4. Methods

- **Imaged sample (p. 2):** "a 9 nm thick V0.1(Bi0.2Sb0.8)1.9Te3 layer grown by molecular beam epitaxy on a Si(111) substrate and capped in-situ with a 10 nm thick layer of Te"; Ar-ion-milled mesa of roughly 10 µm × 10 µm (one mesa imaged, S2).
- **Other samples:** "a device fabricated from the same epitaxial layer" (Hall bar, S1: 30 mK; S1 caption says "same wafer as the ones used"); "a Hall bar device fabricated from the same epilayer" at 4.2 K (Fig. 1g); "a reference VBST layer grown under nominally identical conditions, but without the Te capping" (AFM, Fig. 3a). The conclusion names only "VBST".
- **SQUID microscopy (p. 2–3):** 5 K; SQUID–sample distance 150–260 nm; effective loop diameter 80 nm; sample z modulated at 178 Hz, lock-in demodulation; oscillation peak-to-peak amplitude 50 nm (p. 3); field protocol from −1 T; images about every 10 mT.
- **Reconstruction (p. 3–4, S IV):** reverse propagation (ref. 24); Gaussian of standard deviation 40 nm for the loop; Hann filter λM; threshold at zero; forward calculation; MSE; λM = 109 nm chosen over a second, smaller-λM minimum; d scanned 125–180 nm.
- **Domain sizes (p. 4):** watershed segmentation; AFM grains by "a thresholding algorithm".
- **Simulation (S VII):** MuMax3, 2 µm × 2 µm × 9 nm, 5 nm cells, Voronoi grains ≈ 83 nm, Ms = 2.37×10³ A/m with 5% disorder, anisotropy "250 J m⁻¹", Aex,intra 10⁻¹⁴–10⁻¹¹ J/m, Aex,inter 0–5×10⁻¹⁴ J/m, 0.1 mT steps, 5 K agitation for 1 ps.
- **Left unstated:** lock-in amplitude convention, time constant and pixel dwell; pixel size and scan time; how d was "calibrated" (150 nm); binarization threshold and smoothing for Figs. 4 and S7; drift correction and image registration; AFM segmentation parameters; number of domains per histogram; mask used outside the mesa; whether any field point or mesa was repeated.

## 5. Supplementary material

Supplied: Supplemental.pdf (sections I–VII, Figs. S1–S8). Not obtained: Supplemental Material Movie I (main text p. 5); it is not among the ancillary files linked from the abstract page. No headline claim depends on the movie alone.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. Stray-field imaging maps formation and evolution of domains through reversal (abstract). Tier 1.
2. Magnetic domains and crystallographic grains are of similar size (abstract, conclusion). Tier 2.
3. Reversal occurs through domain expansion rather than nucleation at random sites (abstract, p. 5, conclusion). Tier 2.
4. Coexistence of local interactions within grains and long-range ferromagnetic coupling between grains (abstract, conclusion). Tier 2.
5. The behaviour is markedly distinct from Cr-doped (Bi,Sb)2Te3 (abstract, p. 5). Tier 2.
6. The film exhibits a quantum anomalous Hall insulator state (title, abstract); carried as context in claim A-02.

## 8. Open questions

- Q-1 (p. 4): Does Msat = 2.3 µB/nm² in a 9 nm film with 0.1 V per formula unit give 1.4–1.8 µB per V?
- Q-2 (p. 4 / S IV): Is the interval "95%" (main text) or "5%" (supplement)?
- Q-3 (p. 4): Would domain sizes from the same pipeline differ if the true grain size differed?
- Q-4 (Fig. 3): Is the AFM-grain map passed through the instrument response before its sizes are compared with the reconstruction?
- Q-5 (p. 5): Would independently switching grains, imaged at 260 nm, also appear to grow along edges?
- Q-6 (Fig. S7): Why are the 159 and 200 mT images not used?
- Q-7 (Fig. 3b,c vs 2c): Why is the colour bar reversed?
- Q-8 (S VII): Is the anisotropy in J/m³ rather than J/m, and was it chosen to give the measured coercive field?
- Q-9 (p. 5–6): Do the switching times of ref. 19 at 5 K fall far below the imaging time scale?
- Q-10 (p. 5): Do refs. 11, 12 and 14 support the Cr/V contrast as stated?
- Q-11 (p. 2): Is Fig. 1b (160 mT) the right figure for islands first forming at ≈130 mT?
- Q-12 (p. 3): Is the edge stray field proportional to the integral of Mz over the whole sample?
