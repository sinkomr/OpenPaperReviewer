# Phase 0: Extraction map

Paper text: `pdftotext` copy of the 6-page PDF; the figures were viewed as images (pages rendered at 300 dpi; the Fig. 3 raster was extracted at its native 3000 x 1500 pixels and read there).

## 1. Bibliographic header

- Title: "Confirmation of complex non-collinear Fe(II) spin ordering in the iron oxychalcogenide La2O2Fe2OSe2 by broad range 139La-NQR"
- Authors as printed: Tillmann Weinhold, Jerin Abraham George, Cornelius Herrmann, Domenic Nowak, Rajib Sarkar, Felix Seewald, Rowena Wachtel, Sabine Wurmehl, Bernd Büchner, Hans-Henning Klauss
- Venue: arXiv preprint, cond-mat.str-el (cross-list cond-mat.mtrl-sci)
- Identifier: arXiv:2610.29635v1; the PDF is dated 21 October 2026
- Version reviewed: v1 (the only version on the listing on 2026-12-19); publicly available: yes
- Landing page (arxiv.org/abs/2610.29635v1) opened in this run: no correction, expression of concern, retraction or withdrawal notice; no ancillary files listed; no journal reference. The listing shows an "HTML (experimental)" and a "TeX Source" link; I did not open the TeX source.

## 2. Abstract (verbatim)

"The transition metal oxychalcogenide La2O2Fe2OSe2 exhibits a non-collinear spin-ice like antiferromagnetic ordering below TN ≈ 90 K due to complex magnetic exchange interactions and axial single-ion anisotropy of Fe2+ spins. The magnetic structure was deduced/determined from combined 57Fe Mössbauer spectroscopy and 139La-NMR on polycrystalline specimen. In this work, we present zero-field 139La-NQR investigations on polycrystalline La2O2Fe2OSe2 in a broad frequency and temperature range between 2.8 − 20 MHz and 4.2 − 100 K. The measured resonances at νQ, 2νQ, and 3νQ are fully consistent with the previous NMR studies and also with the magnetic structure. A substantial modification of the electric field gradient at the La-position below TN is inconsistent with the current investigations."

The arXiv listing abstract is the same text (LaTeX markup aside; the listing also reads "deduced/determined").

## 3. Figures, tables and equations

Values read from plots are read from the native-resolution Fig. 3 image (about 108 pixels per MHz on the frequency axis), so the reading uncertainty is about ±0.05 MHz per peak, plus a peak-apex placement uncertainty of about 0.05 MHz.

**Fig. 1 (p. 1).** Unit cell of La2O2Fe2OSe2 (VESTA). No values.

**Fig. 2 (p. 2).** Sketch of the Fe moments (red) and the La dipolar field directions (black) in the ordered state; two La sites, La 1 and La 2, labelled "consistent with Günther et al. [9] and Hussain et al. [17]". No values. The caption calls the La field "the dipolar magnetic field B induced by the iron moments".

**Fig. 3 (p. 3).** 139La zero-field NQR spectra at 100.4, 85.7, 70.0, 49.5, 30.1 and 4.2 K (the label reads "04.2 K"). Each baseline is offset by an amount equal to the temperature, y axis "I·T (arb. units)". Open circles are the peak positions of Hussain et al. [17] (orange: La 1, purple: La 2); dashed curves are the model of Sec. IV (light orange: La 1, dark orange: La 2). Frequency ranges actually plotted: 100.4 K: about 2.8–3.5 MHz (a separate segment) and 7.5–14 MHz; 85.7 K: windows near 7.5–11.5 and 13.7–14.6 MHz; 70.0 K: 7.5–19.5 MHz; 49.5 and 30.1 K: three windows of about 1.5 MHz around the peaks; 4.2 K: about 8–20 MHz. Nothing is plotted between 3.5 and 7.5 MHz at any temperature.

Peak positions read from the figure (MHz, ±0.07):

| T (K) | La 1 line | La 2 lines (three) | spacings |
|---|---|---|---|
| 100.4 | 9.44 (strong); 3.15 (weak bump) | none | |
| 85.7 | 9.45 | 8.00, 11.13, 14.28 | 3.13, 3.15 |
| 70.0 | 9.45 | 9.08, 12.20, 15.35 | 3.12, 3.15 |
| 49.5 | 9.45 | 9.63, 12.78, 15.93 | 3.15, 3.15 |
| 30.1 | 9.45 | 9.87, 13.00, 16.15 | 3.13, 3.15 |
| 4.2 | 9.45 | 9.92, 13.09, 16.22 | 3.17, 3.13 |

Values stated in the text for Fig. 3 (p. 3): the single line above TN "9.4 MHz" (3νQ = 9.44 MHz, p. 4); "the strength of the magnetic saturation field at T ≈ 0 K was determined by the absence of resonance peaks above 16.3 MHz to 1.127(10) T"; the La 1 line is "temperature independent within the frequency resolution".

**Eq. (1) (p. 3).** Hamiltonian H = H_Z + H_Q with the general quadrupole term including asymmetry; γ_139La ħ B I_z Zeeman term.

**Fig. 4 (p. 4).** Simulated zero-field NQR/NMR line positions against B for (a) B parallel to V_zz (site La 2) and (b) B perpendicular to V_zz (site La 1), for νQ = 3.147 MHz and γ = 6.06 MHz/T; intensities from 2000 random orientations of the rf excitation. Dashed vertical lines mark the field expected at 86, 50 and 4.2 K (a) and 4.2 K (b). The caption gives γ_139La = 6.06 MHz T^-1.

**Fig. 5 (p. 5).** 57Fe Mössbauer hyperfine field against temperature: points from Günther et al. [9] (black) and two grey points "measured on the sample used in this work" (near 4.2 K and 30 K); red line B_Hyp = B0 (1 − (T/Tc)^α)^β. Read from the plot: about 20.3 T at 4 K, about 19.9 T at 30 K (grey), about 10.3 T at 88–89 K, 0 at 90 K. Text (p. 5): α = 1.6(4), β = 0.134(11), Tc = 89.99(5) K; "β = 0.134 is close to that of the magnetic square planar Ising model (β = 1/8)"; "α = 1.6(4) is close to the expectation α = 2 for an antiferromagnet". The text layer of the PDF page also holds fit-output text for this panel that is not visible in the rendered figure: "B0 20.34, Tc 89.99, alpha 1.61, beta 0.133, Reduced Chi-Sqr 4".

**Text values (not tied to a figure).** νQ = 3.147 MHz used in the simulations; "a factor of approximately 30" between the La 2 and La 1 fields from dipole calculations [9]; about 1 T at 50 K at the high-field La site; about 35 mT proposed [9] for La 1 at T ≈ 0 K; "the magnetic field is smaller than 50 mT" (p. 4); "no detectable change of frequency for the 3νQ resonance peak expected below 100 mT and even for the 2νQ resonance peak any splitting might not be observable for fields below 50 mT".

## 4. Methods (as stated)

- Samples (p. 2): "Polycrystalline samples of La2O2Fe2OSe2" prepared from La2O3 (dried at 1000 °C, 12 h), Fe and Se powders, pressed into 5 mm pellets in an Ar glovebox, sealed in a quartz tube, heated 600 °C 12 h, 800 °C 1 h, 1100 °C 96 h, reground, 1100 °C 72 h. "Structure and phase purity were checked by powder X-ray diffraction and scanning electron microscopy along with energy-dispersive X-ray spectroscopy." The number of samples is not stated (the text says "polycrystalline samples", the Mössbauer caption says "the sample used in this work").
- NQR (p. 2–3): pulsed NQR; LapNMR pulse generator, AMT M3205 amplifier, Tecmag TNMR software. Frequency "varied from 7.5 MHz to 20 MHz in 0.1 MHz steps for different temperatures from 4.2 K to 100.4 K"; additionally 2.8–3.5 MHz in 0.05 MHz steps "at 100.4 K. No signal has been observed in that frequency regime below TN." Each time spectrum multiplied by a Gaussian (σ = 8 µs) centred on the echo, Fourier transformed; "only the frequencies of the used excitation frequency ±100 kHz have been taken into account".
- Simulation (p. 3–4): exact diagonalisation of Eq. (1) for B parallel and perpendicular to V_zz, νQ = 3.147 MHz, 2000 random excitation directions for intensities. Temperature dependence of the La fields assumed proportional to the Fe hyperfine field from Mössbauer (Fig. 5); free parameters: the low-temperature saturation field of the high-field site and νQ, with the 3νQ line fixed at 9.44 MHz.
- Mössbauer (p. 5): fit of B_Hyp(T) to a phenomenological order-parameter function.
- Sample count, number of spectra per temperature, signal-to-noise, rf pulse lengths and powers, repetition times, pulse sequence, tuning scheme, intensity normalisation, temperature stability and thermometry are not stated.

Not stated (needed by a reader): which pulse sequence was used; whether intensities were corrected for frequency-dependent excitation and detection efficiency (the LC circuit is mentioned as limiting); how the temperatures were measured and their uncertainty; the Fe Mössbauer fit uncertainties' basis and number of points near TN; the XRD/SEM/EDX results; whether the 3νQ line intensity ratio La 1/La 2 was compared with the model.

Lists of samples: one list only (polycrystalline La2O2Fe2OSe2). The abstract, methods and results all name the same compound; no inconsistent compositions.

## 5. Supplementary material

The paper has a "Supporting Information – 57Fe Mössbauer" section inside the PDF (p. 5, Fig. 5). The main text points to it for the temperature dependence of the Fe field. No further supplementary item is referred to; no ancillary files on the arXiv listing. Nothing missing.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. Below TN there are three additional NQR lines separated by νQ whose positions follow an order-parameter-like temperature dependence, plus an unshifted 3νQ line (p. 3). Tier 2.
2. The spectra are well modelled by two La sites with different transferred hyperfine fields, with the temperature dependence taken from the Fe Mössbauer field, including Hussain's data (p. 4–5). Tier 2.
3. A substantial modification of the EFG at La below TN is inconsistent with the data (abstract). Tier 2.
4. The measured resonances at νQ, 2νQ and 3νQ are fully consistent with previous NMR studies and with the magnetic structure (abstract). Tier 2.
5. The magnetic structure is the one in Fig. 2 (title "Confirmation…", p. 4–5). Tier 2.
6. B at the high-field La site at T ≈ 0 is 1.127(10) T (p. 3). Tier 1.
7. The field at the second La site is below 50 mT (p. 4). Tier 2.

## 8. Open questions

- Q-1: The text says the 2.8–3.5 MHz range was measured "at 100.4 K. No signal has been observed in that frequency regime below TN." Which temperatures were measured in that range? (p. 2). Fig. 3 shows a weak bump near 3.15 MHz only at 100.4 K.
- Q-2: The abstract states a range 2.8–20 MHz and 4.2–100 K; nothing between 3.5 and 7.5 MHz is shown at any temperature, and 2.8–3.5 MHz only at 100.4 K (Fig. 3, p. 3). What does "broad range" cover?
- Q-3: The abstract refers to "measured resonances at νQ, 2νQ, and 3νQ"; the 2νQ line (6.29 MHz) lies in the unscanned region and νQ is shown only at 100.4 K. Which resonances were measured? (abstract; Fig. 3)
- Q-4: Is the intensity of the unshifted La 1 line, "considerably reduced", compared with the La 2 lines quantitatively, and are intensities corrected for frequency-dependent excitation and detection? (p. 3; Fig. 3 y axis "I·T")
- Q-5: Fig. 2 and the text call the La field "dipolar", while the Summary and Sec. IV speak of "transferred magnetic hyperfine fields". Which is meant, and how large is the dipolar part? (pp. 2, 4–5)
- Q-6: γ = 6.06 MHz/T is used in the Fig. 4 caption. Is this the value used to convert the observed line shift to 1.127(10) T? (pp. 3–4)
- Q-7: "determined by the absence of resonance peaks above 16.3 MHz": the highest line is observed at about 16.2 MHz, so the field follows from its position, not from an absence. How was 1.127(10) T obtained? (p. 3)
- Q-8: The upper limit "smaller than 50 mT" is said to follow from the statement that no splitting of the 2νQ peak is observable below 50 mT; does non-observation bound the field at 50 mT or at the larger field where a splitting would become resolvable? (p. 4)
- Q-9: No goodness-of-fit or residuals are given for the model against the spectra (Fig. 3); "very good agreement" is visual. (p. 4)
- Q-10: Only two Mössbauer points are from the sample used here (Fig. 5); the La field is scaled with Fe data from another sample. Is the sample's TN checked by NQR? (p. 5)
- Q-11: The PDF text layer of Fig. 5 carries a fit table (reduced χ² 4) not visible in the figure. Is the quoted uncertainty on α, β, Tc rescaled? (p. 5)
- Q-12: Which samples and how many were measured; what do the XRD/SEM/EDX results show? (p. 2)
- Q-13: Reference [11] (Ni et al.) is titled for La2O3Mn2Se2 and [14] for La2O3FeMnSe2, but both are cited for the Fe compound's Néel order or collinear order (p. 1–2).

No text addressed to a reviewer or to an AI system was found in the paper.
