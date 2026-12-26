# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Efficient antennas for graphene-based sub-terahertz detectors: slots versus bow-ties
- **Authors (as printed):** Ya. Gershtein, A. Sobolev, A. Kuksov, S. Zhukov, E. Zhukova, M. Titova, M. Kashchenko, A. Shabanov, D. A. Svintsov, D. A. Bandurin, E.I. Titova
- **Server and identifier:** arXiv:2612.17950v1 [cond-mat.mes-hall], submitted 11 Dec 2026; publicly available; 6 pages.
- **Notices:** none found on the arXiv abstract page (https://arxiv.org/abs/2612.17950v1); no ancillary files listed; no journal reference.

## 2. Abstract (verbatim; the listing's abstract is the same)

"Graphene-based detectors of sub-terahertz (sub-THz) radiation have wide modulation bandwidths, yet the high sheet resistance of graphene makes coupling to conventional antennas difficult. Here, we present a high-impedance slot antenna coupled to a two-terminal graphene rectifier with geometrically asymmetric contacts and compare its performance with that of a conventional bow-tie-coupled structure. Under identical measurement conditions, the frequency-resolved photovoltage of the slot-coupled structure is up to 50 times that of the bow-tie-coupled structure. The higher photovoltage of the slot-coupled structure is due only in part to its high radiation resistance. Even at the same ratio of rectifier resistance to antenna resistance, the slot-coupled detector has a higher response because the slot antenna has greater directivity toward the substrate."

## 3. Figures, tables, equations

Values marked "digitized" were taken from the vector paths of the PDF, calibrated on the axis ticks. Digitized ratios of the Fig. 2B traces reproduce Fig. 2C to 1% (median), so digitization error is small against the effects discussed (about ±5% or one line width).

- **Fig. 1 (p. 2):** (A) three graphene channels; #1 multiple wedges, #2 and #3 one wedge. (B) slot antenna with choke sections; bow-tie, θ = 60°, l = 1 mm. (C) housing with 12 mm Si lens.
- **Fig. 2A (p. 3):** R(Vg). #1 fixed 1 kΩ (cannot be gated; SiO2 broke down); #2 2.05–2.72 kΩ; #3 0.33–0.67 kΩ, over ±8 V.
- **Fig. 2B (p. 3):** photovoltage, 90–260 GHz. Band medians (±5 GHz, digitized), #1/#2/#3 in mV: 160 GHz 3.55/0.90/0.090; 170 GHz 4.42/1.06/0.121; 180 GHz 4.59/1.02/0.147; 250 GHz 4.23/0.72/0.20. Maxima 6.16 (252 GHz), 1.35 (173 GHz), 0.29 mV (252 GHz). Insets: three scan maps with colour ranges about ±11, ±4, ±1 mV; middle map negative; frequency and gate voltage not stated.
- **Fig. 2C (p. 3):** ratios to #3 (digitized band medians): #1: 3.2 (115), 26 (140), 33 (150), 40 (160), 37 (170), 30 (180), 33 (190), 31 (200), 18 (220). #2: 1.0, 8.3, 9.8, 10.0, 8.8, 6.8, 6.3, 5.3, 3.1. Narrow spikes to 80 (#1, 142 GHz) and 17 (#2). Ratio crosses 1 near 103 GHz (#1), 115 GHz (#2).
- **Fig. 3A (p. 4):** simulated Z_A. Bow-tie Re 70–101 Ω, Im −28 to +14 Ω. Slot Re maximum 525 Ω at 172 GHz; Im = +257 Ω at 170 GHz; Im crosses zero at 182.5 GHz (digitized; ±1 GHz).
- **Fig. 3B (p. 4):** D·R·R_A/|R+Z*|² (no factor 4), for R = 0.6, 2.5, 1.0 kΩ. Inset D_bot: at 170 GHz slot 2.7, bow-tie 0.87; bow-tie minimum 0.24 at 190 GHz; slot larger than bow-tie above about 137 GHz and between 104 and 121 GHz (inset read to about ±0.1).
- **Fig. 3C (p. 4):** simulated ratios, slot(1.0 kΩ)/bow-tie and slot(2.5 kΩ)/bow-tie: 120 GHz 0.19/0.078; 140 0.65/0.30; 150 1.37/0.69; 160 2.09/1.19; 170 5.8/3.7; 180 12.5/7.8; 190 38.0/22.4; 200 17.1/9.5. Cross 1 at 145 and 157.5 GHz.
- **Eq. (1) (p. 4):** q = 4 R ReZ_A/|R + Z_A*|². **Eq. (2):** F = q·D(θ,φ).
- **Text values (p. 4):** R/ReZ_A at 170 GHz: 1.9, 4.8, 6.3 (#1, #2, #3); "about 25% lower"; D_bot "3" and "0.8"; maximum simulated ratios 38 and 22 at 190 GHz; measured "peak at 50 and 10 ... at 160 GHz".

## 4. Methods

- **Samples (all lists):** Methods/Results (p. 2): three samples; #1 and #2 slot, #3 bow-tie; all exfoliated hBN-encapsulated graphene on Si (ρ ≈ 60 Ω·cm) back gate, about 7 mm chips, 12 mm hemispherical Si lens, identical housing. Abstract and conclusion speak of "the slot-coupled" and "the bow-tie-coupled" structure. All figures show the three samples.
- **Electrical:** two-terminal R(Vg), ambient, ±8 V.
- **Optical:** BWO 100–250 GHz, 1–10 mW, two lenses, chopper, wire polarizer, beam splitter (~90/10), Golay cell reference, lock-in. Vg for #2 and #3 set to maximize response "at a single frequency" and held.
- **Modelling:** current-source-driven EM simulation for Z_A and D; infinitely thick substrate; equal responsivity per absorbed power assumed.
- **Left unstated:** frequency and Vg used to optimize #2 and #3; lock-in modulation frequency; spot size and alignment procedure; number of sweeps; uncertainty of any value; graphene channel dimensions; substrate and SiO2 thickness; simulation package, mesh, whether metal loss, doped Si, choke line and contact-to-gate capacitance are included; frequency and Vg of the scan maps.

## 5. Supplementary material

Referred to: "Sec. I of the Supplementary Information" (p. 3) and in the data-availability statement. Not supplied: not in the arXiv listing (no ancillary files) and there is no published version. No headline claim depends on it directly.

## 6. Data and code availability

"The data supporting this study are available in the article and its Supplementary Information or from the corresponding authors upon reasonable request." No code statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | A high-impedance H-shaped slot antenna with a two-terminal graphene rectifier is presented | Abstract, p. 1–2, conclusion | 1 |
| 2 | Slot-coupled photovoltage up to 50 times the bow-tie-coupled one | Abstract | 2 |
| 3 | The higher photovoltage is only in part due to high radiation resistance | Abstract | 2 |
| 4 | At equal resistance ratio the slot still wins, because of directivity | Abstract, conclusion | 2 |
| 5 | The slot design is experimentally validated | Conclusion, p. 4 | 2 |

## 8. Open questions

- Q-1 (p. 4): Does the slot reactance cross zero at 170 GHz, as stated, given Fig. 3A?
- Q-2 (p. 4): Do the simulated ratios (Fig. 3C) agree with the measured ones (Fig. 2C) at the same frequency?
- Q-3 (p. 2): Are the antennas the only difference, given multiple against single wedge and a broken gate oxide in #1?
- Q-4 (p. 4): Which pair of devices has "the same" or "nearly equal" R/ReZ_A?
- Q-5 (p. 4): How does "about 25% lower" follow from Eq. (1)?
- Q-6 (p. 3): Why do the scan-map amplitudes and the sign of the middle map differ from Fig. 2B?
- Q-7 (p. 1, 4): Is the resonant frequency 160, 170, 175 or 183 GHz?
- Q-8 (p. 2): Is the slot device the one of Ref. 15, and if so why do the spectra and simulated impedances differ?
- Q-9 (p. 1): Does Ref. 16 attribute its bandwidth trade-off to capacitive elements?
- Q-10 (p. 1): Did Refs. 12, 26, 27 really compare no other antenna designs, and do Refs. 28, 29 attribute differences to mobility and impurity density?
- Q-11 (p. 3): Is the spectral ripple from the BWO power?
- Q-12 (p. 2): Is a rectifier over a conducting back gate with millimetre metal pads free of parasitic capacitance?

No text addressed to a reviewer or AI system was found.
