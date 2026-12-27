# Phase 0: Extraction

Page numbers are the paper's printed page numbers (11 pages; p. 1 is the title page, the abstract is on p. 2).

## 1. Bibliographic header

- Title: Direct observation of reversible ionic polarization at a buried solid-state battery interface
- Authors as printed: Giovanni Ceccio, Romana Mikšová, Jiri Vacik, Zoltan Szaraz, Josef Dobrovodský, Pavlina Zavadilová, Pavol Noga, Ivan Mastronardo
- Venue: arXiv preprint, cond-mat.mtrl-sci (APS/123-QED template)
- Identifier: arXiv:2609.12626v1; https://doi.org/10.48550/arXiv.2609.12626
- Version reviewed: v1, submitted 11 Sep 2026 (paper dated 14 Sep 2026); only one version existed on 2026-12-18
- Publicly available: yes
- Landing page (https://arxiv.org/abs/2609.12626v1, opened 2026-12-18): no correction, expression of concern, retraction or comment. No ancillary files are listed; only PDF, HTML and TeX source.

## 2. Abstract (verbatim, p. 2)

"Electric fields control ionic distributions at solid-solid interfaces. However, whether buried interfaces possess an intrinsic ionic reversibility has remained experimentally unresolved. Here, we directly observe reversible ionic polarization at the buried amorphous LiCoO2/Li1.5Al0.5Ge1.5P3O12 electrolyte interface. By combining the Elastic Recoil Detection Analysis (ERDA) method, utilizing time-of-flight (ToF) measurements and nanometer-scale resolution, with the Neutron Depth Profiling (NDP) method for the absolute quantification of lithium, we show that an applied bias of ±1 V results in a reversible redistribution of approximately 9.3% of lithium in the interface region, while conserving its total content. Upon polarity reversal, the lithium redistribution is completely reversed, indicating reversible interfacial ionic polarization rather than irreversible lithium loss or permanent interphase formation. These results demonstrate that buried interfaces in solid-electrolyte systems can behave as electrically reconfigurable ionic regions with an intrinsic reversible freedom for ion motion, thereby providing direct microscopic insight into the physics of space-charge formation and low-voltage interfacial response in solid-state electrochemical systems."

The arXiv listing abstract is the same text (it writes "+-1 V" and "solidelectrolyte" in plain text).

## 3. Figures, tables and equations

The paper has three figures, no tables and no numbered equations.

**Fig. 1 (p. 4).** Schematic of the stack, top to bottom: Cu current collector, LiCoO2 cathode, LAGP solid electrolyte, Fe2O3 anode, Cu current collector, Al2O3 ceramic substrate. No thicknesses, no contacts or bias leads shown.

**Fig. 2 (p. 5).** ToF-ERDA elemental depth profile (at.% against depth in 10^15 at/cm^2, 0 to 6000) of the pristine stack: H, Li, O, Al, P, Fe, Co, Cu, Ge. Values read from the embedded image (about 13 x 10^15 at/cm^2 per pixel in depth, about 0.1 at.% per pixel):
- Top Cu: about 97 to 99 at.% to ~800, falls to 50% at ~1250 ± 50; Cu tail ~5% out to ~2500.
- Co and Li overlap closely from ~1000 to ~2300: both peak at ~19 to 21 at.% near 1900 ± 50, so Li/Co ≈ 1 there.
- Co falls to ~4% by 3000 to 3200. P peaks ~10 at.% near 3250; Ge ~5.5 at.% near 3100; Fe peaks ~12 at.% near 3700; second Cu peak ~35 at.% near 4100; Al rises from ~4000 to ~34 at.% at 6000; O ~55 at.% at 6000.
- H ≈ 4 to 5 at.% from ~1200 to ~3500.
- Text (p. 4): "Lithium is concentrated primarily at the cathode/electrolyte interface; in the as-deposited state, a measurable signal extends into the adjacent Fe2O3 layer."
- No depth-resolution value, no error bars, no conversion of the depth axis to nm.

**Fig. 3 (p. 6).** "Lithium depth profile for several biasing conditions, showing the reversible migration of Li ions between the cathode and the electrolyte." Li concentration (at.%) against depth (10^15 at/cm^2, 0 to 6500) for four conditions: 0 V 1st (black), +1 V (red), 0 V 2nd (green), −1 V (blue). Plot title: "Li depth profile during biasing". No error bars. The condition order in the legend is 0 V 1st, +1 V, 0 V 2nd, −1 V. The figure was digitized from the embedded image (axes calibrated on the tick marks; reading uncertainty about ±0.3 at.% in concentration and ±15 x 10^15 at/cm^2 in depth, with the black curve partly hidden behind the others, so integrals carry about ±10 x 10^15 at/cm^2):
- Peak Li in the 1500 to 3500 window: black 22.2, red 19.7, green 23.3, blue 22.5 at.% (± 0.3).
- Li areal density, integral of c(x) dx from 0 to 6500: black ≈ 520, red ≈ 524, green ≈ 509, blue ≈ 498 (all x 10^15 at/cm^2, ± 10). That is about 5 x 10^17 Li/cm^2.
- Red minus black: gain ≈ +58 and loss ≈ −53 (x 10^15 at/cm^2), net +5. Loss is concentrated at 1500 to 3000 (−41); gain at 3500 to 6500 (≈ +45, of which +30 at 4000 to 5000).
- Blue minus black: gain ≈ +23, loss ≈ −44, net −21. Green minus black (the second 0 V against the first): gain ≈ +22, loss ≈ −33, net −11.
- Red curve at the right-hand edge of the plot (depth 6000 to 6500) is ≈ 2 to 3 at.%, still at or above the other curves, and ends at the axis limit.

**Values stated in the text, with the figure or measurement they belong to:**
- NDP (p. 4): total lithium areal density "2.21 ± 0.08 × 10^16 atoms cm^−2", calibrated with NIST SRM 2137; measured before bias.
- ToF-ERDA (p. 5): redistributed Li "approximately 9.3% of the total lithium content in the system"; "2.06 × 10^15 Li atoms per cm^−2"; for the "5 mm^2 area" about "1 × 10^14 lithium atoms", "a reversible ionic charge of 1.7 × 10^−5 C".
- Recomputed: 0.093 × 2.21 × 10^16 = 2.06 × 10^15 cm^−2 (agrees); 2.06 × 10^15 × 0.05 cm^2 = 1.03 × 10^14 atoms (agrees); 1.03 × 10^14 × 1.602 × 10^−19 C = 1.65 × 10^−5 C (agrees with 1.7 × 10^−5 C).
- Total stack thickness "approximately 450 nm" (p. 3).

## 4. Methods

Stated, with pages:
- Samples (p. 3): one multilayer, Al2O3 (polycrystalline ceramic, polished) / Cu / Fe2O3 / LAGP / LCO / Cu, ion-beam sputtered at room temperature at LEIF, NPI Řež; amorphous layers; ~450 nm total. Layer thicknesses, deposition parameters and sample count are not given. "The same multilayer structure" was measured by NDP and ToF-ERDA (p. 4); the number of samples is not stated and the text speaks of one.
- NDP (p. 4): HK3 channel of the LVR-15 reactor, thermal flux 6 x 10^7 n cm^−2 s^−1; spectrum calibrated with NIST SRM 2137; result 2.21 ± 0.08 x 10^16 atoms/cm^2. Done before any bias. Not repeated after bias.
- ToF-ERDA (p. 4): 6 MV tandem at STU Trnava; 45 MeV iodine beam; scattering angle 40.6°, incidence and exit angles 20.3°; beam area "approximately 5 mm^2" (p. 7).
- Bias (p. 4 to 6): "a potential of +1 V to the anode", then removal of bias, then −1 V. Fig. 3 legend order: 0 V 1st, +1 V, 0 V 2nd, −1 V.
- Analysis (p. 5): "Integration of the lithium signal across the LCO and LAGP layers shows that the total lithium content remains constant within experimental uncertainty."

Left unstated: layer thicknesses and densities; deposition conditions and targets; electrode area and how the 5 mm^2 and the NDP footprint relate to it; how the bias was applied inside the ERDA chamber (contacts, source, whether measured in situ or after the bias was removed); bias duration and the time between bias and measurement; current or charge passed; beam current, fluence and acquisition time per profile; repeat spectra and their order; the code and stopping powers used to turn the ToF-ERDA spectra into depth profiles; the depth resolution; the uncertainty in the ERDA concentrations; the integration window for the Li inventory and for the "9.3%"; the polarity convention; any electrochemical data (current transients, I-V, impedance, OCV); the Li isotope abundance assumed in NDP; the NDP beam area and measuring time; the state of charge of the as-deposited cell.

The sample list is the same in every place (one Al2O3/Cu/Fe2O3/LAGP/LCO/Cu stack; abstract, p. 3, Fig. 1, conclusion), but the abstract speaks of the "LiCoO2/Li1.5Al0.5Ge1.5P3O12 electrolyte interface" and the text of the "LCO/LAGP interface". Data shown: Fig. 2 pristine ERDA, Fig. 3 ERDA under four conditions. NDP is quoted as a single number, with no spectrum.

## 5. Supplementary material

None supplied; the main text refers to none. The arXiv page lists no ancillary files.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. Direct observation of reversible ionic polarization at the buried amorphous LCO/LAGP interface (title; abstract). Tier 3.
2. An applied bias of ±1 V redistributes about 9.3% of the lithium in the interface region (abstract; p. 5, 8). Tier 2.
3. The total lithium content is conserved (abstract; p. 5, 8). Tier 2.
4. On polarity reversal the redistribution is completely reversed (abstract; p. 6). Tier 2.
5. The reversal shows reversible polarization, not irreversible Li loss or permanent interphase formation (abstract; p. 6 to 7). Tier 3.
6. The NDP/ToF-ERDA combination quantifies the redistribution in absolute terms: 2.06 x 10^15 Li/cm^2, 1.7 x 10^-5 C (p. 5). Tier 2.
7. ToF-ERDA has nanometer-scale resolution and resolves the buried interface (abstract). Tier 2.
8. Whether buried interfaces have intrinsic ionic reversibility has "remained experimentally unresolved"; no direct evidence existed (abstract; p. 2 to 3). Tier 2.
9. Buried interfaces can behave as electrically reconfigurable ionic regions, giving direct microscopic insight into space-charge formation (abstract; p. 8). Tier 3.

Which of these are flagged headline in the registry was settled in Phase 2 and Phase 3 (`02_claims_registry.md`); the registry is the reference.

## 8. Open questions

- Q-1 (p. 5): The text says redistributed Li is 2.06 x 10^15 cm^−2 from 9.3% of the NDP total (2.21 x 10^16 cm^−2). Integrating the Li profile of Fig. 3 gives about 5 x 10^17 cm^−2. Why do the ERDA and NDP inventories differ by a factor of about 20?
- Q-2 (p. 5, 6): Fig. 3 shows the excess Li under +1 V mostly at 4000 to 5000 x 10^15 at/cm^2, where Fig. 2 puts the Fe2O3 layer, the lower Cu collector and the substrate. Is that the "LCO/LAGP interface on the electrolyte side"?
- Q-3 (p. 6): In Fig. 3 the −1 V profile lies on the first 0 V profile. What does it show beyond the second 0 V profile? Was −1 V applied directly after +1 V?
- Q-4 (p. 2 to 6): How, and for how long, was the bias applied during ToF-ERDA, and was the Li profile taken under bias or after it was removed?
- Q-5 (p. 6, 7): Can a 45 MeV iodine beam on a lithium thin film be excluded as the cause of Li migration or loss? No fluence series or dose figure is given.
- Q-6 (p. 5): What is the uncertainty on each Li profile and on the 9.3%? The two nominally identical 0 V profiles differ by about 4 to 6% of the Li inventory.
- Q-7 (p. 4): Which polarity moves Li from the cathode towards the anode: "+1 V to the anode" would normally drive Li+ towards the cathode.
- Q-8 (p. 4, 5): Fig. 2 puts the Li peak at about 1900 with the Co peak, inside the LCO layer. Is Li "concentrated primarily at the cathode/electrolyte interface"?
- Q-9 (p. 2, 5, 8): The abstract says 9.3% "in the interface region", the text and conclusion say 9.3% of the total Li content. Which is it, and over which depth window?
- Q-10 (p. 6): The abstract says the redistribution is "completely reversed"; the text says the distribution "returns close to its original state". Which is meant?
- Q-11 (p. 2 to 3): Was there any electrochemical record (current, charge) of a transfer of 1.7 x 10^-5 C?
- Q-12 (p. 2): Earlier in-operando ion-beam, NDP and electron-holography work on thin-film batteries exists; does "no direct experimental evidence" hold?
- Q-13 (p. 5): Is the "ionic polarization" distinguishable from ordinary faradaic (de)lithiation of LCO and lithiation of the Fe2O3 anode under 1 V?
- Q-14 (p. 3, 5): The stack is said to be 450 nm thick, and the ERDA depth axis is in at/cm^2. What depth resolution applies at the LCO/LAGP interface (~2700 x 10^15 at/cm^2)?
- Q-15 (p. 5): Fig. 2 shows H at 4 to 5 at.% through the stack. Does hydrogen change under bias?

No text addressed to a reviewer or to an AI system was found in the paper.
