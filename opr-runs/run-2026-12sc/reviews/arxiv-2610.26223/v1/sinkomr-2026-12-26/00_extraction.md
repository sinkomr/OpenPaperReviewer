# Phase 0: Extraction

## 1. Bibliographic header

- Title: Sidewall Metrology Protocol for Superconducting Qubit Devices
- Authors as printed: Jørgen Garnæs, Henrik S. Guttesen, Astrid T. Rømer, Oscar Danielsson, Emily P. Duggan, Zhenhai Sun, Asen Lyubenov Georgiev, Li Wei Chang, Morten Kjaergaard, Mark Bieler, Lukas Grünhaupt, Sabbir A. Khan
- Venue: arXiv preprint (quant-ph); identifier arXiv:2610.26223v1, submitted 19 Oct 2026; 22 pages; public.
- Notices: the arXiv abstract page shows v1 only, with no withdrawal notice and no ancillary files.

## 2. Abstract

"Sidewall morphology is a potentially important factor influencing superconducting qubit performance, yet its quantitative characterization remains challenging due to the absence of standardized measurement protocols. In this work, we develop a scanning probe microscopy-based measurement framework for the quantitative characterization of superconducting qubit sidewalls. The framework introduces a refined root mean square lateral sidewall roughness descriptor and a new curvature-equivalent radius for quantifying vertical sidewall morphology. The descriptors and measurement procedures are applied to different components of qubit devices, forming the basis of a proposed sidewall characterization protocol. This provides a foundation for quantitative comparisons of fabrication processes across laboratories, enabling future investigations of correlations between sidewall geometry and qubit performance."

The listing abstract is the same.

## 3. Figures, tables and equations

- Fig. 1 (p. 2): device layout; tilted-AFM schematic (50° wedge); VSP and LSP.
- Eqs. 1-3 (pp. 2): T1dielectric = ω Σ p_i tan δ_i (as printed); participation ratio; |E| ∝ 1/ρ.
- Fig. 2 (p. 5): three sidewall-region detection methods on one JJ electrode and one resonator-coupling profile.
- Fig. 3 (p. 6): LSP maps and Rq. Values read from panels enlarged at 450 dpi (±0.2 nm in f, ±1 nm in g, ±0.3 nm in h):
  - (f) Cap and electrode, devices 1-7: 0.8 to 2.5 nm.
  - (g) Capacitor pad and resonator coupling: about 3.5 to 9.5 nm except capacitor pad of device 6, about 23 nm.
  - (h) Readout resonators: devices 1-7 about 3.9-9.3 nm; device 8: 9.3, 10.5 (probe 1), 6.9 (probe 2); device 9: 8.7 (probe 2), 12.9, 12.1 (probe 3); device 10: 9.4 (probe 3); device 11: 6.9, 6.4 (probe 3); device 12: 10.6, 11.4, 11.0, 11.0 (probe 3).
- Fig. 4 (p. 7): (a) capacitor-pad VSPs, devices 1-7; devices 1, 2, 4 reach z ≈ 400 nm, device 3 ends near 280 nm, devices 5-7 near 300 nm (±15 nm). (b) JJ cap profiles, devices 1-5 and 7. (c) one profile, "device 2", top near 265 nm, ρOBS = -21.80, -37.14, 40.51, 52.84 nm. (d) Rρ: capacitor pads 51-151 nm, electrodes 35-82 nm (±3 nm); error bars up to about ±20 nm; no electrode point for device 6.
- Fig. 5 (p. 8): angle PDFs; medians 51°, 79° (JJ), 47°, 21° (coupling); IQR 53°, 27°, 28°, 13°.
- Table I (p. 8): protocol elements. Table II (p. 9): variability, standard uncertainty u and residual s: probe-to-probe Rq 10-20% → ≤4%; Rρ 5-8 nm → 3-5 nm; degradation 5-15% → ≤4%; particles ≲50% → <2%; parameters ≲20% → ≤4%; processing ≲10% → ≤4%.
- Table III, App. A: qualitative decoherence table.
- Fig. 6: tilted AFM schematic. Eq. B1: XLSP ≈ ZAFM cos θ, θ "the angle between the substrate normal and the AFM measurement direction". Eqs. B4-B15: Rq, curvature, correction ρ = ρOBS + ρprobe, Rρ, ρmin.
- Eqs. C2-C5: probe radius = half the mean of six smallest observed protrusion radii; u = ρUB/(2√3).
- Fig. 7 (p. 19): 93-profile average on the tip characterization sample; six protrusion radii 21.4-22.2 nm.
- Fig. 8 (p. 20): 128 single profiles; smallest protrusion radius averages 8.5 nm, depression 5.4 nm; inverse mean κOBS 22.3 nm.

## 4. Methods

Samples, as listed:
- Sec. VI.A: transmon devices on high-resistivity Si, 200 nm e-beam Al, wet etched (Transene D); Manhattan junctions; "two chips containing a total of six aluminum readout resonators ... type 2 ... device number 8-12" on c-plane sapphire, 100 nm Al, etched in MF D 332.
- Sec. VI.C: "seven test qubits distributed over two chips"; "five readout resonators" on two chips.
- Figs. 3-4: devices 1-7 (qubits and their resonators) and 8-12 (type 2). No conclusion list.

Instruments and processing: Park NX20, intermittent-contact mode, non-contact probes (k ≈ 45 N/m, nominal radius < 10 nm), sample on 50° wedge; 4096 pixels per line; at least 32 profiles per area; linear elements λC = 8 µm, λS = 25 nm; JJ electrodes λC = 0.25 µm, λS = 25 nm (Rq), 8 nm (Rρ); JJ cap λS = 8 nm, no L-filter. SPIP for Rq; Python for Rρ, width, angle. Sec. III.B instead says λS = 8 nm for capacitor and 25 nm for electrode profiles.

Unstated: number of profiles and independent images behind each plotted point; meaning of error bars in Figs. 3f-g and 4d; filter applied before the height-based detection; sign and axis convention of θ for the tilted scan; how trace/retrace and phase criteria were met; code.

## 5. Supplementary material

Appendices A-H are part of the PDF. No other supplementary item is referred to.

## 6. Data and code availability

"The data supporting the findings in the study can be made available upon reasonable request to the corresponding authors." No code statement.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Quantitative sidewall characterization lacks standardized protocols | Abstract | 1 |
| A refined RMS lateral roughness descriptor is introduced | Abstract, V | 2 |
| A new curvature-equivalent radius is introduced | Abstract, V | 2 |
| Descriptors and procedures are applied to device components, basis of a protocol | Abstract | 1 |
| Foundation for comparisons across laboratories | Abstract, V | 2 |
| Consistent and physically meaningful measures of sidewall geometry | V | 2 |
| Methods for sidewall position and average angle established | V | 2 |

## 8. Open questions

- Q-1 (pp. 6, 18-20): Is the 10.9 nm probe radius compatible with a characterizer of radius < 5 nm, a 21.7 nm averaged observation and an 8.5 nm single-profile observation?
- Q-2 (p. 15): Is X = Z cos θ the right projection for the stated θ?
- Q-3 (p. 5): Do the Rq ranges in Sec. III.A match Fig. 3?
- Q-4 (p. 6): Does Fig. 3h support ≤4% probe-to-probe variation?
- Q-5 (p. 9): How does Table II give 15-30% combined uncertainty?
- Q-6 (pp. 6, 10-11): Which λS was used for capacitor and electrode Rρ?
- Q-7 (p. 5-7): Is the differing capacitor profile device 4 or device 3?
- Q-8 (pp. 7, 9): Why do some capacitor steps reach 400 nm for a 200 nm film, and why is device 2 about 400 nm in Fig. 4a and 265 nm in Fig. 4c?
- Q-9 (p. 2): Is Eq. 1 written with the right dimension?
- Q-10 (pp. 10, 11): Six type-2 resonators or five?
- Q-11 (pp. 13-14): Refs. [16]/[19] are the same work; [28]/[45] are the same work.
