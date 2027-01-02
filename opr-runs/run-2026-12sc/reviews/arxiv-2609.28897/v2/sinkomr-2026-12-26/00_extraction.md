# 00 Extraction

## 1. Bibliographic header

- **Title:** Characterization and Active Control of Position-Dependent Timing Dynamics in Superconducting Strip Single-Photon Detectors
- **Authors as printed:** Sahil R. Patel, Kristen M. Parzuchowski, Eli Mueller, Boris Korzh, Emanuel Knehr, Adam N. McCaughan, Martin J. Stevens, Matthew D. Shaw, Jason P. Allmaras
- **Server:** arXiv, physics.ins-det; identifier arXiv:2609.28897; version reviewed v2 (7 Oct 2026; v1 24 Sep 2026). Public, CC BY 4.0. 19 pages.
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2609.28897v2) as fetched in this run. The paper states it has not been peer reviewed.

## 2. Abstract (as in the PDF)

"Superconducting strip single-photon detectors (SSPDs) have emerged as scalable, wide-strip variants of traditional nanowire counterparts. Despite practical advantages—including improved optical fill factors and enhanced signal-to-noise ratios—the fundamental detection physics governing these micro-scale geometries remains largely unexplored. Here, we investigate the underlying photoresponse of a 20 µm-wide tungsten silicide SSPD, demonstrating a slew-rate-corrected timing jitter of 13.2 ps at 532 nm and 20.4 ps at 1550 nm, alongside saturated internal detection efficiency up to 1550 nm. Using focused free-space optical scanning, we reveal that detector timing jitter is strongly influenced by a spatially dependent slew rate between edge and center absorption events. To mitigate this impact, we utilize a parallel superconducting rail architecture to actively redistribute supercurrent. This in-situ tuning minimizes the latency mismatch and mitigates thermally activated intrinsic dark counts, extending the device's ability to operate at higher temperatures. Finally, comparing these dynamics with time-dependent Ginzburg-Landau (TDGL) modeling elucidates the physical origins of the position-dependent photoresponse, highlighting how superconducting rails or specialized readout electronics can mitigate negative impacts on timing jitter."

The arXiv listing's abstract differs in one number: it gives "20.5 ps at 1550 nm" where the PDF (abstract, text, Fig. 1b) gives 20.4 ps.

## 3. Figures, tables, equations

No tables, no numbered equations. Values marked "read" were measured in this run from the figure images embedded in the PDF (about 390 ppi).

- **Fig. 1a (p. 5):** normalized PCR vs bias current at 532, 775, 1064, 1550 nm, plus background counts (right axis, log). Plateaus to ≈665 µA at all four; 1550 nm reaches ≈0.97 by ≈510 µA. Background ≈ 1e3 to 4e3 between 500 and 630 µA, upturn above ≈640 µA. Temperature not stated.
- **Fig. 1b:** "slew-rate-corrected" latency histograms with exponentially modified Gaussian fits: 13.2 ps (532 nm), 20.4 ps (1550 nm) FWHM, at 645 µA (p. 5). Read: fitted curves' half-maximum widths about 13.5 ± 0.5 and 21 ± 1 ps. The 532 nm data show a shoulder at +20 to +30 ps above its fit.
- **Fig. 1c,d:** surface and map of normalized counts vs leading-edge slew rate (−5.5 to −7.5 ×10^8 V/s) and transverse coordinate (−15 to +15 µm), 532 nm. Read (1d): slow cluster at −5.8 ×10^8 V/s at 0 µm; fast clusters at −7.2 ×10^8 V/s at about −9.4 and +10.7 µm (dashed lines). At 0 µm the fast-slew band is nearly empty (≈0.02 of normalized counts against ≈0.12 in the slow band).
- **Fig. 2a (p. 6):** five pulses, amplitude ≈ −0.3 V, falling over ≈0.4–0.5 ns, thresholds −20, −50, −100 mV. Caption: "Pulses were taken with the optical spot located at the center of the wire"; in-figure arrow "Closer to edge".
- **Fig. 2b:** delay histograms at three thresholds, spot at centre. Read FWHM: ≈35 ps (−20 mV), ≈42 ps (−50 mV), ≈59 ps (−100 mV); the −20 mV curve is asymmetric (half-maximum at −20 and +14 ps; quarter-maximum at −31 and +21 ps). Peaks at −100 mV near −33 and +1 ps.
- **Fig. 2c:** −100 mV, spot "Center / Off Center / Edge" (no µm values). Left-peak heights ≈0.69, 0.85, 0.96 (≈0.71, 0.87, 0.98 of the right peak); peaks near −20 and +15 ps.
- **Fig. 2d:** |slew| vs delay, single pulses, spot near edge. Clusters ≈940 mV/ns at ≈ −16 ps and ≈715 mV/ns at ≈ +6 ps.
- **Fig. 3a,b (p. 8):** −100 mV histograms, 1550 nm, 0 and 14.4 mA rail, Center/Off Center/Edge. Text/caption: FWHM 48.8 → 28.4 ps (which spot position not stated). Read FWHM: 0 mA 49–52 ps; 14.4 mA 26–30 ps. 0 mA peaks near −13 and +11 ps.
- **Fig. 3c,d:** |slew| vs delay, spot near centre, 0 and 14.4 mA, −100 mV. Read by colour-weighted centroid in each slew band (±2 to 3 ps): 0 mA, fast band (905–965 mV/ns) −10 ps, slow band (690–745) +5 ps, so fast minus slow ≈ −15 ps. 14.4 mA, fast band +8 ps, slow band −7 ps, so fast minus slow ≈ +16 ps (Phase 7 re-measurement: −14 to −16 ps at 0 mA; +12 ps for the densest core and +17 ps with the long-delay tail at 14.4 mA). Slew values of the two clusters (≈930 and ≈715 mV/ns) are the same at both rail currents. In 3d the fast cluster has a tail to +60 ps.
- **Fig. 4 (p. 10):** TDGL order-parameter snapshots and voltage traces, 4 µm wire, y0 = 0 to 1950 nm, no rail. τ|Δ| = ħ/kB Tc (≈2.5 ps at Tc = 3.1 K, computed here). Edge trace rises about 10 τ before the centre trace.
- **Fig. 5 (p. 11):** PCR (1064 nm, subtracted) and background counts vs bias at (a) 1.0 K, rail 0–7.23 mA, and (b) 1.625 K, rail 0–14.46 mA. Read: 1.0 K plateaus extend to ≈650 µA at all rail currents. 1.625 K: data end at ≈378 µA (0 mA) and ≈414 µA (14.46 mA); PCR half-rise ≈355 µA (0 mA) and ≈370 µA (14.46 mA); normalized PCR ≥0.95 over ≈369–378 µA (0 mA) and ≈389–414 µA (14.46 mA); background upturn begins ≈368 µA (0 mA) and ≈400 µA (14.46 mA). All ±3 µA.

## 4. Methods

**Samples.** Abstract: "a 20 µm-wide tungsten silicide SSPD". Results (p. 3): "a 20 µm-wide and 300 µm-long WSi SSPD [14]". Conclusion (p. 12): "wide-strip WSi SSPDs". Methods: "The SSPD". One device; all experimental figures are of it (implicitly).

- He-4 sorption fridge, base 0.9 K; room-temperature bias tee; Mini-Circuits ZFL-1000LN+ amplifier; Swabian Time Tagger Ultra; Keysight oscilloscope (80 GS/s, 32,768 traces per position); 5 Ω, 470 nH shunt (p. 14).
- Free-space coupling through BK7 windows and 1.9 µm and 1.6 µm short-pass filters; 1064/532 and 1550/775 nm lasers; attenuated to ≈30 kcounts/s; wire edges "verified by a >50% decrease in the count rate (∼10 kcounts/s)".
- Beam moved by a room-temperature micrometer, "approximately 20 µm transerse sweep" (p. 4).
- Slew rate from 10% and 90% crossings; delay at −100 mV threshold relative to the laser sync.
- TDGL: Tc = 3.1 K, D = 0.7 cm²/s, Rsq = 843 Ω, Tsub = Tc/2, τ0 = 13.1 ns, τesc = 300 ps, γ = 94, τDC = 0.62 ps, grid 4 nm, width 4000 nm, IB = 0.8 Idep, 1 µH, 50 Ω, 0.12 eV in a 10 nm circle.

**Not stated:** the slew-rate correction procedure; optical spot size at any wavelength; how degrees of micrometer rotation were converted to µm; laser pulse width; instrument response function; number of events in Fig. 1b; bias, rail current, temperature and spot position for several panels (Fig. 1c, 2a–d); wavelength of Fig. 2; device Tc and film thickness; rail geometry and material; µm positions of "Center/Off Center/Edge"; switching currents; how PCR was "subtracted"; uncertainties on any value.

## 5. Supplementary material

None supplied; the text refers to none. The arXiv page lists no ancillary files.

## 6. Data and code availability

Data on reasonable request; TDGL code "not available for public distribution".

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Slew-corrected jitter 13.2 ps (532 nm), 20.4 ps (1550 nm) | abstract, p. 4, Fig. 1b | 2 |
| H2 | Saturated IDE up to 1550 nm | abstract, p. 3, Fig. 1a | 1 |
| H3 | Jitter strongly influenced by spatially dependent slew rate (edge vs centre) | abstract, p. 4, Figs. 1–2 | 2 |
| H4 | Spot-position coordinate dictates the output slew rate | conclusion, Fig. 1c,d | 2 |
| H5 | Rail in-situ tuning minimizes the latency mismatch | abstract, p. 8, Fig. 3 | 2 |
| H6 | Rail mitigates thermally activated dark counts and extends operating temperature | abstract, p. 11, Fig. 5 | 2 |
| H7 | TDGL comparison elucidates the physical origin | abstract, p. 9, Fig. 4 | 2 |

## 8. Open questions

- Q-1 (p. 8): In Fig. 3c,d, does the fast-minus-slow delay shrink with the rail, or change sign at about the same size?
- Q-2 (p. 4): What is the slew-rate correction behind 13.2 and 20.4 ps?
- Q-3 (p. 4): What is the optical spot size relative to the 20 µm strip, and how are Center spots that are already bimodal (Figs. 2b,c, 3a) reconciled with Fig. 1d, where the centre shows almost no fast-slew events?
- Q-4: Why do slew values in Fig. 1d (580, 720 mV/ns) differ from Figs. 2d, 3c (715, 940 mV/ns)?
- Q-5 (p. 6): Were Fig. 2a pulses all taken at the centre, as the caption says, or at different positions, as the arrow says?
- Q-6 (p. 4): The sweep is "approximately 20 µm", but Fig. 1c,d spans 30 µm. Which?
- Q-7 (p. 8): Where are the data for the reversed rail current?
- Q-8 (p. 11): What measurement shows the rail's heating is within the thermal budget?
- Q-9 (p. 9): Was any TDGL simulation run with a rail or with a non-uniform current profile?
- Q-10 (p. 11): What is the device Tc behind "∼0.3Tc" and "∼0.5Tc"?
- Q-11 (abstract): Is the 1550 nm jitter 20.4 or 20.5 ps?
- Q-12 (p. 10): How much of the measured 10–90% slew is set by the amplifier and readout bandwidth?

No text addressed to a reviewer or AI system was found.
