# Phase 0: Extraction

## 1. Bibliographic header

- Title: Ta-based S-I-S junctions for integrated superconducting electronics
- Authors as printed (p. 1): "Northrop Grumman Quantum Computing Team"; list in acknowledgements (p. 13): T. Borman, C. Bullock, C. Chason, B. Christensen, J. Cochran, E. Din, E. Donohue, J. Flagg, A. L. Graninger, E. Jones, S. Keebaugh, E. Kennedy, R. Klaes, J. Kula, J. Lapano, M. Loving, C. Pasco, D. Pathak, T. Pham, T. Pillsbury, R. Pownall, P. Quarterman, J. Ruf, J. Simmons, N. Siwak, J. Strand, Y. M. Yang
- Venue: arXiv preprint (cond-mat.supr-con); comment "26 pages, 12 figures, to be submitted to Physical Review Applied"
- Identifier: arXiv:2611.04982, version v3 (9 Nov 2026); the PDF is dated September 9, 2026
- Publicly available: yes
- Notices: the abstract page https://arxiv.org/abs/2611.04982v3 shows no correction, withdrawal or retraction notice and no ancillary files.

## 2. Abstract

As in the PDF (p. 1):

> Josephson junctions built around metal-oxides other than AlOx or NbOx have gained a resurgence of interest given needs to address loss-mechanisms in superconducting qubits. In this work we show that S-I-S Josephson junctions with a TaOx tunnel barrier and α-Ta electrodes can be grown using seed layer engineering and fabricated to satisfy a wide range of critical current densities, thus demonstrating that they are an interesting candidate to develop and evaluate for application in classical and quantum superconducting electronics. Further, we show that these TaOx junctions can be fully realized with industry compatible methods at wafer scale using a combination of cryogenic test and room temperature wafer probing techniques.

The arXiv listing has a different abstract (it repeats the conclusions):

> In this work, we have presented S-I-S Josephson junctions with α-Ta electrodes and a TaOx barrier. We grew base and top α-Ta electrodes using seed layer engineering, showing both Nb and TaNx are viable seed layer choices, and particularly emphasize that at room temperature a re-seed layer is required to nucleate α-Ta for the top electrode. However, we note that the choice of seed layer can have subtle implications on the electrical tunneling behavior of the junctions. We used room-temperature probing of variable junction areas, combined with Ambegaokar-Baratoff physics, to characterize the wafer scale critical current densities. For 0.4 μm² junctions, we found junction spreads as low as 2.0% across the 20 x 20 mm chip relevant for device performance. The entire process was carried out using standard industry foundry processing using 150 mm wafer tooling, which is an important step towards proving that Ta-based junctions can be implemented at scale. We have successfully fabricated and tested junctions with α-Ta electrodes and a TaOx insulating tunnel barrier, demonstrating that this is a material platform which merits further investigation and studies for potential application in classical and quantum superconducting technologies.

## 3. Figures and tables

Values marked "digitized" were read from the vector drawing commands of the PDF (pdftocairo -svg), so the reading error is that of the plotted marker position, well under 2% unless stated.

- **Fig. 1 (p. 4)**: (a) XRD of Ta on Si, TaNx/Ta, Nb/Ta; (b) ρ(T) with inset; (c) normalized magnetic moment vs T, 5 Oe perpendicular. Printed: Tc 4.30 K (Nb), 4.05 K (TaNx) from resistivity; 4.25, 4.00 K onset from moment. ρ(295 K)/ρ(5 K) = 25/8.3 = 3.0 (Nb), 28/12 = 2.3 (TaNx) (p. 2); β-Ta film ρ ≈ 180 μΩ·cm. In (c) the plotted curves reach −1 at about 2.6 K; a second trace of each colour lies flat at 0 from 2 to 6 K.
- **Fig. 2 (p. 5)**: XRD of base electrode, S-I-S without re-seed, S-I-S with re-seed, log scale, for Nb and TaNx. Inset stack: (100) Si / 50 Å seed / 1 kÅ Ta / 20–30 Å TaOx / 30 Å Ta buffer / 30 Å seed / 1 kÅ Ta. β peaks at 33.4° and 35.8° only without re-seed; α(110) near 38.1° in all.
- **Fig. 3 (p. 7)**: schematic; tilted SEM of a "2 µm2" junction.
- **Fig. 4 (p. 8)**: STEM HAADF, EELS map (Nb), EDS map (TaNx).
- **Fig. 5 (p. 9)**: (a, d) I–V at 0.25 K, 18 s and 20 s; (b, e) I–V 2–4.5 K with dashed line cuts at 0.95 and 0.87 μA; (c, f) Vsg(T) with fits. Current axes are in μA.
  - Digitized from (a, d): zero-voltage branch extends to |I| = 0.33–0.37 μA (Nb, 18 s), 0.08–0.10 μA (Nb, 20 s), 0.11 μA (TaNx, 18 s), 0.10 μA (TaNx, 20 s).
  - Digitized V/I at 2 mV: 505, 911, 546, 712 Ω (same order). Slope of the branch above 1.55 mV: 407, 738, 512, 666 Ω.
  - Digitized current at |V| ≈ 0.8 mV: ≈0.04, ≈0.02, ≈0.12, ≈0.06 μA.
  - (c): data 2.0–4.0 K; fitted curve falls to zero near 4.66 K; fit saturates at 1.42 mV; 0.25 K point at 1.39 mV. (f): data 2.0–3.5 K; fitted curve falls to zero near 4.2 K; fit 1.07 mV; 0.25 K point 1.08 mV.
  - Text (p. 9): widths 20–80% δV = 0.16 (0.21) mV at 2 K and 0.04 (0.10) mV at 0.25 K, Nb (TaNx).
  - Text (p. 8): average Rsg/RN at 0.8 mV = 42.5 (Nb), 15.2 (TaNx).
- **Fig. 6 (p. 11)**: Ic estimated from room-temperature RN vs design area, (a) Nb, (b) TaNx. Design areas plotted (digitized): 0.349, 0.499, 0.709, 1.00, 1.41, 3.14 μm². Panel (a) has a legend entry "16 s" but only six series (17–22 s); no 16 s series is drawn.
  - Digitized Ic (μA) and Ic/A:

| Series | Ic at 0.35 μm² | Ic at 3.14 μm² | Ic/A small (A/cm²) | Ic/A large (A/cm²) | least-squares slope (A/cm²) | intercept (μA) | Fig. 7 Jc (A/cm²) |
|---|---|---|---|---|---|---|---|
| Nb 17 s | 0.349 | 2.757 | 100 | 87.9 | 86.1 | 0.064 | 74.1 |
| Nb 18 s | 0.275 | 2.055 | 78.8 | 65.5 | 63.6 | 0.066 | 54.9 |
| Nb 19 s | 0.211 | 1.569 | 60.6 | 50.0 | 48.5 | 0.052 | 42.1 |
| Nb 20 s | 0.164 | 1.212 | 47.2 | 38.6 | 37.4 | 0.042 | 32.6 |
| Nb 21 s | 0.133 | 0.952 | 38.0 | 30.3 | 29.3 | 0.036 | 25.6 |
| Nb 22 s | 0.105 | 0.765 | 30.1 | 24.4 | 23.6 | 0.027 | 20.7 |
| TaNx 16 s | 0.487 | 3.472 | 140 | 110.6 | 106.5 | 0.148 | 86.0 |
| TaNx 18 s | 0.230 | 1.626 | 66.1 | 51.8 | 49.8 | 0.071 | 40.7 |
| TaNx 20 s | 0.186 | 1.317 | 53.3 | 42.0 | 40.3 | 0.057 | 33.1 |

- **Fig. 7 (p. 12)**: Jc (log) and barrier thickness vs oxidation time. Digitized Jc (A/cm²): Nb 3.4 s 6.7e4; 5.2 s 2.6e4; 6.9 s 5.6e3; 16.2 s 45; 17–22 s as above; 24.7 s 9.2. TaNx 16 s 86, 18 s 41, 20 s 33. Digitized thickness (Å): Nb 11.1, 19.2, 20.8, 26.1, 26.2, 26.4, 26.8, 27.0, 27.2, 27.5, 28.4 (3.4 to 24.7 s); TaNx 25.8, 26.7, 27.2. Caption: "Measured Jc"; text: "calculated Jc".
- **Text equations (pp. 10–11)**: Ic = π(Δ1+Δ2)/4eRN; RN(295 K)/RN = 0.4; Ic = π(Δ1+Δ2)·0.4/4eRN(295 K); fit 2Δ(0)tanh(1.74√(Tc/T − 1)).
- **Spread (p. 12)**: MAD-based SD of 1/RN(295 K) per 5 × 5 mm chip; "The most central chip on each wafer had the lowest variation", 2.0%–3.9%. No figure or table.
- **Ic of 40 nA (pp. 2, 12)**: "measuring an Ic of 40 nA with a junction area of 0.4 µm2 (Jc of 10 A/cm2)".
- **Supp. Fig. 1 (p. 22)**: α(220) 2θ-ω, rocking curves (FWHM insets: Nb 2.9°, 2.3°, 3.2°; TaNx 7.1°, 6.4°, 6.7°), integrated intensities 1.7 (1.4) with re-seed, 1.1 (1.0) without, 1 = base only. 2θ 81.5° (81.4°) base, 81.7° (81.55°) S-I-S; bulk 82.5°; strain +0.8 to +1.1%.
- **Supp. Fig. 2 and Supp. Table 1 (p. 23)**: XRR on Si/Ru(25)/Ta(100)/TaOx/Ru(25) at 3.4, 5.2, 6.9, 10.6, 16.2, 24.7 s; TaOx thickness 12, 19, 20, 23, 26, 28 Å; TaOx interface 3–5 Å.
- **Supp. Fig. 3 (p. 24)**: EELS and EDS line scans; O peak ≈27 at.% (Nb), ≈33 at.% (TaNx); EELS traces are exactly 0 or 100% away from the layers.
- **Supp. Fig. 4 (p. 25)**: Vsg(T) of both seeds, with the Nb fit rescaled by the film Tc ratio.
- **Supp. Fig. 5 (p. 26)**: m(H) and Hc2(T); linear extrapolation Hc2(0) = 1.19 T (TaNx), 0.91 T (Nb); ξ = 16.6, 19.0 nm.

## 4. Methods

- Substrates: 150 mm Si(100), dilute HF pretreatment (p. 18). "high-resistance Si" (p. 19).
- Sputtering: Canon-Anelva, base < 5e-9 Torr, working pressure < 5e-4 Torr, water-cooled 25 °C; targets >99.99%. TaNx by reactive sputtering, R = Ar/(Ar+N2) = 0.4, 0.5 < x < 1 (p. 18).
- Barrier: Ar + O2 plasma oxidation in a separate chamber (p. 18); power, pressure, gas ratio not stated.
- XRD/XRR: Cu Kα1, REFL1D modelling (p. 18); 2θ-ω with ω offset −0.5° for Fig. 2.
- Junctions: 248 nm DUV, BCl3/Cl2 etch, PECVD SiOx, Nb wiring, Al pads by evaporation and lift-off; twenty-six 20 × 20 mm reticles per wafer, each diced into sixteen 5 × 5 mm chips (p. 19).
- Microscopy: PFIB SEM; Ga FIB lift-out; 200 keV STEM, EDS, EELS (p. 19).
- Transport: ADR 0.25 K, four-terminal, Keysight source and DMM, 26 Hz low-pass filters; PPMS 2–300 K, ETO digital lock-in; room temperature Keithley S530 with switch matrix (p. 20).
- Magnetometry: MPMS3, ZFC then warm in 5 Oe to 6 K, then field cool (p. 20).

Samples as listed:
- Abstract (PDF): "S-I-S Josephson junctions with a TaOx tunnel barrier and α-Ta electrodes"; listing abstract: "For 0.4 μm² junctions".
- Methods: no sample list.
- Results: "All Ta-based films ... 150 mm (100)-Si"; Nb- and TaNx-seeded stacks Si/seed(50 Å)/Ta(1 kÅ)/TaOx(t)/Ta(30 Å)/seed(30 Å)/Ta(1 kÅ); "areas between 0.4 and 3.1 µm2"; "individual ... devices with a designed area of 3.1 µm2" at 0.25 K; "Each wafer contained approximately 28,500 individual junctions, covering six distinct design areas"; "we fabricated multiple wafers with varied plasma oxidation time".
- Conclusion: "Nb and TaNx"; "0.4 µm2 junctions".
- Data shown: cryogenic I–V for 18 s and 20 s of each seed (four curves; one temperature series per seed); room temperature Nb 17–22 s (Fig. 6), TaNx 16, 18, 20 s; Fig. 7 adds Nb 3.4, 5.2, 6.9, 16.2, 24.7 s.

Left unstated: number of junctions measured per point and per wafer; number of wafers; yield or fraction of opens and shorts; meaning of the error bars in Fig. 6; number of devices behind the average Rsg/RN and the 0.4 resistance ratio, and the data for that ratio; whether room-temperature probing is two- or four-terminal and any series resistance; per-chip spread values away from the central chip; measured (not design) junction dimensions; plasma conditions; which barrier time the STEM and temperature-dependent devices had.

## 5. Supplementary material

Supplied inside the PDF (pp. 21–26): supplementary text, Supp. Figs. 1–5, Supp. Table 1. Ref. [40] is "Supplementary Materials". No item cited in the main text is missing.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | TaOx-barrier, α-Ta-electrode S-I-S junctions can be grown by seed-layer engineering and show S-I-S tunneling | abstract p. 1; p. 8; p. 13 | 2 |
| H2 | Both Nb and TaNx are viable seeds; a re-seed layer is required for an α-Ta top electrode | p. 13 | 2 |
| H3 | Junctions satisfy a wide range of critical current densities; Jc tunable | p. 1; p. 12 | 2 |
| H4 | Ic of 40 nA measured in a 0.4 µm² junction (Jc 10 A/cm²) | pp. 2, 12 | 2 |
| H5 | Spread as low as 2.0% across the 20 × 20 mm chip for 0.4 µm² junctions | p. 13; listing abstract | 2 |
| H6 | The process is wafer-scale, industry-compatible, standard foundry processing on 150 mm tooling | p. 1; p. 13 | 1 |
| H7 | Wafer-scale Jc can be characterized by room-temperature probing with Ambegaokar-Baratoff estimates | pp. 1, 10; p. 13 | 2 |
| H8 | TaOx barriers are uniform; 1/RN scales proportionally with area | pp. 11–12 | 2 |
| H9 | Seed choice affects tunneling behaviour (sum-gap voltage, leakage) | p. 13; p. 10 | 2 |

## 8. Open questions

- Q-1 (pp. 9, 11): How do the zero-voltage currents of Fig. 5(a, d) compare with the Ambegaokar-Baratoff Ic used for Jc?
- Q-2 (pp. 2, 12): Was 40 nA measured, or is it 10 A/cm² times 0.4 µm²?
- Q-3 (pp. 11–12): Do the Jc values of Fig. 7 equal the slopes of Fig. 6, as the Fig. 6 caption says?
- Q-4 (p. 11): Is 1/RN proportional to design area, or is there an offset?
- Q-5 (p. 11): Where is the Nb 16 s series listed in the Fig. 6(a) legend?
- Q-6 (p. 12): Why is Nb 16.2 s (45 A/cm²) below Nb 17 s (74 A/cm²) and about half of TaNx 16 s (86 A/cm²)?
- Q-7 (pp. 12, 13): Is 2.0% a spread across 20 × 20 mm or on one 5 × 5 mm chip?
- Q-8 (p. 11): What data support RN(295 K)/RN = 0.4 "across growth conditions", including at 3.4–7 s?
- Q-9 (p. 10): What Tc did the Vsg(T) fits return, and do they agree with the film Tc?
- Q-10 (p. 12): How many XRR points define the "linear growth regime" at ≥ 16 s, and how were the other thicknesses obtained?
- Q-11 (p. 3): Does a broad zero-field-cooled transition show lower-Tc crystallites?
- Q-12 (pp. 2, 5): What fixes the phase of the 30 Å Ta buffer, and is its oxygen-barrier role tested?
- Q-13 (p. 21): Is the top electrode "primarily α-Ta" for TaNx, with an integrated intensity of 1.4 of 2?
- Q-14 (pp. 5, 6, 23): TaOx thickness is given as 10–30 Å, 20–30 Å and 12–28 Å; which applies where?
- Q-15 (p. 7): Which design area is the "2 µm2" junction of Fig. 3(b)?
- Q-16 (p. 1): Why does the arXiv listing abstract differ from the PDF abstract?
