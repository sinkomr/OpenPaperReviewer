# Phase 0: Intake and extraction

Intake: standard review, stated in the request (automated run; no question asked). No concerns given.

## 1. Bibliographic header

- **Title:** Heat-Driven Voltage Amplification in a Superconducting Tunnel Junction
- **Authors:** G. Trupiano, F. Antola, G. De Simoni, F. Giazotto
- **Affiliation (as printed):** Istituto Nanoscienze-CNR, NEST-SNS, Piazza San Silvestro 12, 56127 Pisa, Italy
- **Venue:** arXiv preprint, category cond-mat.supr-con
- **Identifier:** arXiv:2612.11548 (arXiv DOI 10.48550/arXiv.2612.11548, registration pending)
- **Version reviewed:** v1, submitted 7 Dec 2026 (the only version listed on the abstract page on 2026-12-12)
- **Public:** yes
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2612.11548) was opened on 2026-12-12. It shows a single version, comments "10 pages, 8 figures", no ancillary files, and no withdrawal, correction or other notice.

## 2. Abstract (verbatim)

"Amplifying weak electrical signals near millikelvin devices is limited by the cooling power available at these temperatures. We demonstrate quasi-static thermoelectric voltage amplification using an asymmetric aluminum-based superconducting tunnel junction at a bath temperature of 25 mK. Heating the electrode with the larger superconducting gap drives a quasiparticle current against the junction voltage, enabling the junction to deliver DC electrical power. At an estimated heating power of 100 pW applied to this electrode, the measured DC current–voltage characteristic exhibits a region of negative differential resistance that enables voltage amplification with a series load. Changing the load at 25 mK, we obtain voltage gains that exceed 10 dB for an input with a maximum amplitude of 1 µV. Amplification is also observed at bath temperatures up to 200 mK. These results establish bipolar superconducting thermoelectricity as a mechanism for direct voltage-to-voltage amplification at mixing-chamber temperatures."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| I. Introduction | pp. 1-2 | Motivation (cryogenic amplifiers, cooling budget), bipolar thermoelectricity, NDR versus power generation, theoretical proposal [24], novelty statement |
| II. Results and discussion | pp. 2-5 | Device A, equilibrium gaps (Fig. 2), heated DC characteristic with NDR and absolute negative conductance (Fig. 1c), heating-power estimate, load-line gain model (Eq. 1), gain at three loads (Fig. 3), gain at 25/100/200 mK (Fig. 4), gain versus normalized load and linearity (Fig. 5), Device B, heat budget and bandwidth caveats |
| III. Conclusions | p. 5 | Summary and outlook |
| References [1]-[26] | pp. 5-6 | |
| Appendix A: Experimental methods | pp. 7-8 | A1 fabrication; A2 cryogenic and electrical setup; A3 thermal driving (Eq. A1, Fig. 6); A4 voltage reconstruction and gain (Eqs. A2-A6) |
| Appendix B: Equilibrium spectra and gaps | p. 9 | Tunnelling current (Eq. B1), gap reconstruction (Eq. B2), BCS fits (Eq. B3) |
| Appendix C: Additional amplification measurements | pp. 9-10 | Device B gain (Fig. 7) and waveforms (Fig. 8) |

## 4. Figures, tables and equations

- **Fig. 1(a):** false-colour SEM of Device A and circuit (Vin, RL, VT, IT, heater bias VB through Rs = 1 MΩ). Basis of the device description.
- **Fig. 1(b):** schematic DoS and occupations. Illustrative only.
- **Fig. 1(c):** "smoothed" measured DC I-V at 25 mK, PH ≃ 68 pW, with NDR regions shaded (about -83 to -10 µV and +10 to +82 µV), load line and operating point (≈ 42 µV, ≈ -1.3 nA). Basis of NDR and absolute-negative-conductance claims.
- **Fig. 1(d):** load-line construction from the DC curve; 2 µV p-p input gives 4.90 µV p-p output for RL = 11 kΩ. Basis of the 7.8 dB construction.
- **Fig. 2(a):** unheated I-V at TB = 25-300 mK; inset VΣ and Vm versus TB. **Fig. 2(b):** reconstructed Δ1(T), Δ2(T) with BCS fits. Basis of gap values and ratio.
- **Fig. 3:** phase-folded, current-reconstructed output waveforms at RL = 11, 12.5, 14 kΩ, 1 µV peak input, 25 mK; gains 7.7 ± 0.4, 9.8 ± 0.4, 11.4 ± 0.8 dB; LTHD 33, 30, 23 dB. Basis of the >10 dB claim.
- **Fig. 4:** waveforms at 25, 100, 200 mK, 2.5 µV peak input; 8.6, 5.8, 4.3 dB. Basis of the temperature claim.
- **Fig. 5(a):** G versus x = RL,eff/|rd| for all Device A measurements with Gdiff = -20 log10(1 - x). **Fig. 5(b):** LTHD versus G. Basis of the circuit-model agreement and gain-linearity trade-off.
- **Fig. 6:** Device A I-V at 25 mK for PH = 0, 22, 73, 590, 2300 pW and the 68 pW curve. The PH = 0 trace is the unheated control.
- **Fig. 7:** Device B G versus x at 25 mK. **Fig. 8:** Device B waveforms (G 3.5-14.2 dB).
- **Eq. (1)/(A4)-(A6):** differential gain gV = 1/(1 - x). **Eq. (2):** LTHD from harmonics 2-5. **Eq. (A1):** PH = Ptot/2. **Eq. (A2):** δVT = δVin - RL,eff δIT (output reconstruction). **Eq. (A3):** G = 20 log10|gV|. **Eq. (B1):** quasiparticle tunnelling current. **Eq. (B2):** Δ1 = e(VΣ - Vm)/2, Δ2 = e(VΣ + Vm)/2. **Eq. (B3):** BCS gap equation.

## 5. Methods summary

- **Samples:** two devices, A and B, "fabricated with the same nominal design". Al (20 nm) / AlOx / Cu (11 nm)-Al (29 nm) junctions by two-angle shadow evaporation on Si/SiO2; Cu faces the barrier; 500 nm sputtered Cu quasiparticle trap. Areas ≈ 50 and 55 µm²; RT ≈ 57 and 68 Ω (from high-current branches at 100 mK). Two auxiliary heater junctions on the Al electrode.
- **Unstated:** how many devices were fabricated and measured, and how many showed the effect; whether A and B are on the same chip or from the same evaporation run.
- **Cryostat:** Oxford Triton 200 dilution refrigerator; bath temperatures 25, 100, 200 mK for amplification; 25-700 mK for unheated spectra. Thermometer type, location and calibration unstated. Electron temperatures not measured ("Electrode electronic temperatures were not measured directly").
- **Magnetic field:** "nominally in-plane" field to suppress the Josephson current; its magnitude is not stated, nor whether Fig. 2 spectra were taken in field.
- **Electrical:** Yokogawa source through a 10⁻⁵ divider driving room-temperature load and junction; transimpedance and voltage amplifiers, DVMs; junction-voltage line filtered DC-3 Hz. Rseries = 0.70 kΩ (filters + cables), no uncertainty given. Divider output impedance, amplifier models, gains, offsets and noise floor unstated.
- **Heating:** heaters in series, biased via room-temperature 1 MΩ; PH = IH VH / 2 assuming equal partition between electrodes of each heater junction. IH ≈ 125 nA, IH VH ≈ 137 pW for the main curve.
- **Gain measurement:** stepped quasi-static acquisition alternating modulated and adjacent reference points; output reconstructed from current via Eq. (A2), not taken from the measured junction voltage; gain from a linear fit of δVT against δVin; waveforms averaged over ten cycles; uncertainties are standard deviation (Figs. 3, 4) or standard error (Fig. 5) over ten cycles. rd from local cubic smoothing of an independently measured DC characteristic.
- **Distortion:** LTHD from harmonics 2-5; Fig. 5(b) only includes points whose harmonic power is at least five times the noise estimate.
- **Processing unstated:** what "smoothed" means for Fig. 1(c); whether offsets were subtracted or curves symmetrized.

## 6. Supplementary material

The appendices ("Supporting information") are included in the PDF. The main text refers to no other supplementary item. The arXiv page lists no ancillary files. Nothing is missing.

## 7. Data and code availability

No data- or code-availability statement.

## 8. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Quasi-static thermoelectric voltage amplification at 25 mK | Abstract; Sec. II; Sec. III | 2 |
| H2 | Heating the larger-gap electrode drives current against the voltage; junction delivers DC power | Abstract; p. 3 | 2 |
| H3 | NDR in the measured DC I-V at an estimated heating power of 100 pW (68 pW in the text) | Abstract; Fig. 1(c) | 2 |
| H4 | Gains exceeding 10 dB for 1 µV peak input; gain controlled by load | Abstract; Fig. 3, 5 | 2 |
| H5 | Amplification at bath temperatures up to 200 mK | Abstract; Fig. 4 | 2 |
| H6 | First experimental demonstration of amplification driven by bipolar superconducting thermoelectricity | p. 2 | 2 |
| H7 | Establishes the mechanism / viability for direct voltage-to-voltage amplification at mixing-chamber temperatures | Abstract; p. 2 | 2 |
| H8 | Gain follows the differential circuit prediction 1/(1 - x); reproduced in a second device | Fig. 5(a), 7 | 2 |

## 9. Open questions

- Q-1: The abstract gives "an estimated heating power of 100 pW"; the text, Fig. 1(c) and Fig. 6 give 68 pW, and Fig. 4 "approximately 70 pW". Which value is meant?
- Q-2: The PH = 0 trace in Fig. 6(a) sits at about -0.15 nA between 10 and 90 µV. Is this an instrumental current offset, and was it subtracted from the heated curves or the operating-point current?
- Q-3: What does "smoothed" mean for Fig. 1(c)? Were curves symmetrized or offset-corrected?
- Q-4: Why is the output reconstructed from the current (Eq. A2) rather than taken from the measured junction voltage, which the setup also records? Does the direct VT agree?
- Q-5: What are the uncertainties of Rseries = 0.70 kΩ, RL and the 10⁻⁵ divider, and how do they propagate into G and x?
- Q-6: What magnetic field was applied, and were the Fig. 2 gap spectra taken at the same field as the amplification data?
- Q-7: How was Vm extracted at 25-100 mK (Fig. 2a inset) where the thermally activated matching peak should be negligible?
- Q-8: The response at 22 and 73 pW is nearly identical (Fig. 6a). What hot-electrode temperature does this correspond to, and why does it not change with a threefold power change?
- Q-9: Device B: what are its DC characteristic, heating power and heater-off control? How many devices were made and measured?
- Q-10: Was amplification measured at negative-bias operating points (the bipolar counterpart)?
- Q-11: What is the output impedance of the stage (RL‖rd), and how would it load a following stage? Input-referred noise and bandwidth are stated as not measured.
- Q-12: Are the per-cycle gain uncertainties only statistical (no systematic term)?

No text addressed to a reviewer or an AI system was found.

## 10. Summary

The authors build an aluminium tunnel junction whose two sides have different superconducting gaps (about 185 and 87 µeV). Heating the larger-gap side with about 68 pW at a 25 mK bath makes the junction's current flow against the applied voltage over a range of small voltages and gives a region where current falls as voltage rises (negative differential resistance). Putting a resistor in series with the junction turns this into voltage gain: with loads of 11-14 kΩ, a 1 µV input yields 7.7-11.4 dB of quasi-static gain, more as the load approaches the magnitude of the negative resistance, as a simple circuit formula predicts. Gain persists at 100 and 200 mK and is seen in a second device. Distortion grows with gain. Bandwidth and noise were not measured.
