# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Direct observation of reversible ionic polarization at a buried solid-state battery interface.
- **Authors (as printed):** Giovanni Ceccio, Romana Mikšová, Jiri Vacik (Nuclear Physics Institute of the Czech Academy of Sciences, Husinec-Řež); Zoltan Szaraz, Josef Dobrovodský, Pavlina Zavadilová, Pavol Noga (Advanced Technologies Research Institute, Slovak University of Technology, Trnava; P. Noga also CIDR, SRM University-AP); Ivan Mastronardo (CNR-ITAE and University of Messina).
- **Venue:** arXiv preprint, cond-mat.mtrl-sci, REVTeX/APS style (header "APS/123-QED").
- **Identifier:** arXiv:2609.12626, version v1, submitted 11 Sep 2026; the PDF is dated "September 14, 2026".
- **Public:** yes (arXiv).
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2609.12626v1), fetched 2026-12-21, lists only v1, shows no comments field, no ancillary files, and no withdrawal, correction or other notice.
- **Length:** 11 pages, 3 figures, no tables, no numbered equations, 23 references.

## 2. Abstract (verbatim, from the PDF, p. 2)

"Electric fields control ionic distributions at solid-solid interfaces. However, whether buried interfaces possess an intrinsic ionic reversibility has remained experimentally unresolved. Here, we directly observe reversible ionic polarization at the buried amorphous LiCoO2/Li1.5Al0.5Ge1.5P3O12 electrolyte interface. By combining the Elastic Recoil Detection Analysis (ERDA) method, utilizing time-of-flight (ToF) measurements and nanometer-scale resolution, with the Neutron Depth Profiling (NDP) method for the absolute quantification of lithium, we show that an applied bias of ±1 V results in a reversible redistribution of approximately 9.3% of lithium in the interface region, while conserving its total content. Upon polarity reversal, the lithium redistribution is completely reversed, indicating reversible interfacial ionic polarization rather than irreversible lithium loss or permanent interphase formation. These results demonstrate that buried interfaces in solid-electrolyte systems can behave as electrically reconfigurable ionic regions with an intrinsic reversible freedom for ion motion, thereby providing direct microscopic insight into the physics of space-charge formation and low-voltage interfacial response in solid-state electrochemical systems."

The arXiv listing abstract is the same text; it writes "+-1 V" for "±1 V" and loses the line-break hyphen in "solid-electrolyte" ("solidelectrolyte"). No difference of substance.

## 3. Figures and tables

All values below read off plots were taken from the embedded figure images (native 127–138 ppi, extracted with `pdfimages`) and checked against a 400 dpi `pdftoppm` render of p. 6. Curves were digitized by colour; reading uncertainty ≈ ±0.5 at.% in concentration and ±50 × 10^15 at./cm² in depth, plus the curves' own point-to-point noise of about ±1 at.%.

- **Fig. 1 (p. 4).** Schematic of the stack, top to bottom: Cu current collector / LiCoO2 cathode / LAGP solid electrolyte / Fe2O3 anode / Cu current collector / Al2O3 ceramic substrate. No thicknesses on the figure.
- **Fig. 2 (p. 5).** ToF-ERDA elemental depth profile (H, Li, O, Al, P, Fe, Co, Cu, Ge), concentration (at.%) vs depth (10^15 at./cm²), 0–6000. Caption: "Elemental profile from the ToF-ERDA analysis, the two Cu peaks delimit the sample multilayer structure." Text (p. 4) says this is the pristine state.
  - Top Cu ≈ 95–98 at.% from 0 to ~800; falls from 82% (depth 1000) to 25% (1500).
  - Li and Co rise together from ~1000 and track each other: Li/Co = 0.93–1.11 between depths 1250 and 2500 (digitized). Li peak ≈ 19–20 at.% at depth ≈ 1900–2000; Co ≈ 18–19 at.% at the same depth; O ≈ 45–50 at.%.
  - P peaks ≈ 9 at.% at ~3250, Ge ≈ 5 at.% at ~3000–3250 (LAGP); Fe peaks ≈ 11 at.% at ~3600–3750; second Cu peak ≈ 34–35 at.% at ~4100; Al and O rise to ≈ 33% and ≈ 56% beyond 5000 (substrate). H ≈ 3–6 at.% from 1250 to 3750.
  - Li at the depth of the P/Ge maximum (3000–3250): ≈ 4–6 at.%; at the Fe peak: ≈ 2 at.%.
  - Digitized Li areal density (integral of at.%/100 over depth, 0–5750): ≈ 3.3 × 10^17 Li/cm²; Co: ≈ 3.1 × 10^17 Co/cm².
  - Widths of the transitions: top Cu from 82% to 25% over ~500 × 10^15 at./cm²; Co from 17% (depth 2250) to 5% (3000) over ~750 × 10^15 at./cm².
- **Fig. 3 (p. 6).** "Lithium depth profile for several biasing conditions, showing the reversible migration of Li ions between the cathode and the electrolyte." Inset title "Li depth profile during biasing". Four curves: "Li, 0V, 1st" (black), "Li, 1V" (red), "Li, 0V, 2nd" (green), "Li, -1V" (blue). Concentration (at.%) 0–30 vs depth (1×10^15 at./cm²) 0–6500. No error bars; no other elements shown.
  - 0 V 1st: rises from ~1250; ≈ 20–22 at.% from 2000 to 3000; 14.8% at 3500, 7.5% at 4000, 3% at 4500; flat floor ≈ 1.5–2.5% from 4750 to 6250.
  - 1 V: lower plateau ≈ 18–19 at.% from 2250 to 3250 (16.3% at 2000); crosses the 0 V curves at depth ≈ 3300–3450; higher tail: 10.7% at 4000, 6.8% at 4500, 5.5% at 5000, 3.7% at 5500, ≈ 2.2% at 6000.
  - 0 V 2nd and −1 V: within ≈ ±2 at.% of 0 V 1st everywhere; −1 V is ≈ 2 at.% higher at 1750 and ≈ 2–3 at.% lower at 3500–3750 than 0 V 1st.
  - Digitized Li areal densities, 0–6250: 0 V 1st 5.09 × 10^17; 1 V 5.23 × 10^17 (+2.8%); 0 V 2nd 5.08 × 10^17 (−0.2%); −1 V 4.97 × 10^17 (−2.2%) Li/cm².
  - Li lost from the depths where the 1 V curve lies below 0 V 1st: 4.4 × 10^16 Li/cm² = 8.7% of the 0 V 1st total; gained where it lies above: 5.8 × 10^16 = 11.4%. Same metric between 0 V 2nd and 0 V 1st: 4.4% lost, 4.2% gained; between −1 V and 0 V 1st: 6.9% lost, 4.6% gained.
  - Centroid depth of Li: 0 V 1st 2883, 1 V 3091, 0 V 2nd 2825, −1 V 2775 (× 10^15 at./cm²). Fig. 2 Li centroid: 2166.
- **Values stated in the text (no figure or table behind them):**
  - NDP total Li areal density "2.21 ± 0.08 × 10^16 atoms cm−2", pristine, calibrated against NIST SRM 2137 (p. 4).
  - Redistributed fraction "approximately 9.3% of the total lithium content in the system" (p. 5; repeated pp. 6–7, 8 and abstract, where it is "9.3% of lithium in the interface region").
  - "2.06 × 10^15 Li atoms per cm−2"; "For the 5 mm2 area analyzed by ToF-ERDA ... approximately 1 × 10^14 lithium atoms, equivalent to a reversible ionic charge of 1.7 × 10−5 C" (p. 5).
  - Total stack thickness "approximately 450 nm" (p. 3; repeated p. 8).
  - Thermal neutron flux 6 × 10^7 n cm−2 s−1 (p. 4).
  - ToF-ERDA: 45 MeV iodine beam, 6 MV tandem, scattering angle 40.6°, incident and exit angles 20.3° to the surface (p. 4); beam area "approximately 5 mm²" (pp. 5, 7).
  - Bias: "+1 V to the anode", then removal, then "−1 V"; "±1 V" (pp. 4–6).

## 4. Methods (as stated)

- **Sample.** One multilayer, "Al2O3/Cu/Fe2O3/LAGP/LCO/Cu", deposited "on polished Al2O3 polycrystalline ceramic substrates using ion-beam sputtering at the LEIF (Low Energy Ion Facility)" (p. 3). Deposited at room temperature, "ensuring the formation of an amorphous thin multilayer" (p. 3). Total ≈ 450 nm.
  - Sample list as given: abstract — "the buried amorphous LiCoO2/Li1.5Al0.5Ge1.5P3O12 electrolyte interface"; methods — "an Al2O3/Cu/Fe2O3/LAGP/LCO/Cu arrangement" (p. 3), "The same multilayer structure" (p. 4); results — Fig. 2 and Fig. 3 (one sample, one structure); conclusion — "the buried amorphous LCO/LAGP interface of a solid-state battery" (p. 8). One sample throughout; no count of samples or of measured spots is given. Figs. 2 and 3 show data for this sample only.
- **NDP.** HK3 channel of the LVR-15 reactor, NPI Řež; thermal flux 6 × 10^7 n cm−2 s−1; calibration with NIST SRM 2137 boron standard; measured "Prior to the application of an electric voltage" (p. 4). No NDP spectrum or profile is shown. NDP measured once, before biasing.
- **ToF-ERDA.** 6 MV tandem, ATRI MTF STU Trnava [16]; 45 MeV I; 40.6° scattering, 20.3° in/out; beam ≈ 5 mm² (pp. 4, 7). Depth scale in 10^15 at./cm².
- **Biasing.** +1 V "to the anode", then bias removed, then −1 V (pp. 4–6). Fig. 3 title says "during biasing".
- **Data processing.** "Integration of the lithium signal across the LCO and LAGP layers" (p. 5); 9.3% "redistributed" (p. 5).

**Left unstated:**
- Individual layer thicknesses and how they were measured; the nominal and measured composition of each layer; any structural characterization (XRD, TEM, electron diffraction) of the claimed amorphous state.
- Electrical details of the bias: how the buried Cu collector was contacted; which terminal is the reference; duration of each bias step; current or charge passed; open-circuit voltage before and after; any electrochemical characterization (impedance, cycling) of the cell.
- Whether the bias was applied during or before each ERDA measurement (the Fig. 3 title says "during"); the sequence timing; the time at 0 V before the second 0 V measurement.
- ERDA ion fluence per measurement, whether all four measurements were on the same spot, beam current, sample temperature, vacuum, detector, energy calibration, stopping powers and the code used to convert spectra to depth profiles (e.g. Potku or similar), the depth resolution at the LCO/LAGP depth, the Li detection limit and the background.
- How the 9.3% was computed (which reference curve, which integration limits, what denominator), and its uncertainty.
- The uncertainty on "total lithium content remains constant within experimental uncertainty" (p. 5): no value.
- The NDP analysis: whether 2.21 × 10^16 is total Li or 6Li, the isotopic abundance assumed, and the area probed.
- Number of samples, number of bias cycles, number of spots: none stated.

## 5. Supplementary material

None supplied and none referred to in the text. The arXiv page lists no ancillary files.

## 6. Data and code availability

No statement in the paper.

## 7. Headline claims

1. Reversible ionic polarization is directly observed at the buried amorphous LCO/LAGP interface (title; abstract s3; conclusion p. 8). Tier 3.
2. ToF-ERDA with nanometer-scale resolution combined with NDP absolute Li quantification (abstract s4; pp. 3–4). Tier 2.
3. ±1 V produces a reversible redistribution of ≈ 9.3% of lithium (abstract s4; pp. 5–6, 8). Tier 2.
4. Total Li content is conserved (abstract s4; p. 5; p. 8). Tier 2.
5. On polarity reversal the redistribution is completely reversed (abstract s5; p. 6). Tier 2.
6. The response is reversible polarization rather than Li loss or permanent interphase formation (abstract s5; pp. 6–7). Tier 2.
7. Buried interfaces can behave as electrically reconfigurable ionic regions with an intrinsic reversible freedom for ion motion (abstract s6; conclusion p. 8). Tier 3.
8. The result is the first direct experimental evidence of reversible field-driven Li redistribution at a buried solid-state interface (p. 3; "direct microscopic evidence", p. 8). Tier 3.
9. The NDP/ToF-ERDA combination "demonstrates" internal redistribution and "provides direct evidence for an interfacial ionic polarization process" (p. 8). Tier 2.

## 8. Open questions

- Q-1. The NDP total Li areal density (2.21 × 10^16 cm−2, p. 4) is 15–23 times smaller than the Li areal density obtained by integrating the ERDA profiles of Fig. 2 (≈ 3.3 × 10^17) and Fig. 3 (≈ 5.1 × 10^17). Which is right, and is the NDP figure the 6Li content rather than total Li?
- Q-2. Fig. 2 (pristine) and Fig. 3 "0V, 1st" are both described as the initial distribution (p. 4) but differ: Li centroid 2166 vs 2883 × 10^15 at./cm², areal density 3.3 vs 5.1 × 10^17 cm−2, and Fig. 3's curve is broader. Are they different spots, different samples or different analyses?
- Q-3. How was 9.3% computed, against which reference curve, and with what uncertainty (pp. 5–6)?
- Q-4. The abstract says "±1 V" produces the redistribution and that it is reversed "upon polarity reversal", but in Fig. 3 the profile returns at "0V, 2nd" (bias removed) and −1 V looks like the 0 V curves. Does −1 V produce any redistribution of its own?
- Q-5. What is the polarity convention? "+1 V to the anode" (p. 4) would, for simple Li+ electromigration, drive Li+ away from the anode, toward the cathode; the observed shift is from the cathode toward depth (toward the anode).
- Q-6. NDP was measured only before biasing (p. 4). What measurement supports "conservation of the total lithium content" after biasing beyond the ERDA integrals, and what is its uncertainty (p. 5, p. 8)?
- Q-7. The 1 V excess in Fig. 3 extends from ≈ 3400 to ≈ 6000 × 10^15 at./cm², a depth range that in Fig. 2 spans LAGP, Fe2O3, the lower Cu and the top of the substrate. Is that consistent with "accumulation at the adjacent LCO/LAGP interface on the electrolyte side" (p. 5) and "a nanometer-scale region" (p. 6)?
- Q-8. What depth resolution does the ToF-ERDA have at the buried LCO/LAGP depth (≈ 150–300 nm below the surface at 20.3° incidence)? Fig. 2's transitions are 500–750 × 10^15 at./cm² wide. What does "nanometer-scale resolution" (abstract) mean quantitatively?
- Q-9. Was any current measured during biasing? A Li+ displacement of 2.06 × 10^15 e/cm² (≈ 330 µC/cm²) at 1 V is large for an electrostatic double layer; is it charge-compensated by electrons through the external circuit (a faradaic process)?
- Q-10. Ion-beam fluence, number of spots and whether all four measurements were on the same spot are not given. How were beam-induced Li migration or loss excluded beyond the recovery of the profile (p. 6)?
- Q-11. No structural characterization supports "amorphous" (p. 3, abstract). Is there XRD/TEM?
- Q-12. Only one sample and one bias cycle are shown. Was the effect reproduced?
- Q-13. Fig. 2 shows Li co-located with Co throughout the LCO layer; the text (p. 4) says "Lithium is concentrated primarily at the cathode/electrolyte interface". Which layer region is meant?
- Q-14. Reference [1] has no venue, volume or pages.
- Q-15. Unit typo "2.06 × 10^15 Li atoms per cm−2" (p. 5).
- No text addressed to a reviewer or to an AI system was found.
