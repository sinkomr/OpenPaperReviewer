# Phase 0: Extraction

## 1. Bibliographic header

- Title: CCAT: Design and Characterization of the 350 GHz Instrument Module
- Authors as printed: Ben Keller, Jordan Wheeler, Cody J. Duell, Darshan A. Patel, Jason Austermann, Baird D. Bankovic, James Burgoyne, Scott Chapman, Steve K. Choi, Rodrigo Freundt, Min Gao, Eliza Gazda, Anthony I. Huber, Johannes Hubmayr, Lawrence T. Lin, Quintin Meyers, Paul Malachuk, Alicia Middleton, Michael D. Niemack, Tilak M. Patel, Anna Vaskuri, Eve Vavagiakis, Michael R. Vissers, Samantha Walker, Yuhan Wang, Ruixuan (Matt) Xie
- Server: arXiv (astro-ph.IM); identifier arXiv:2608.05121; version v1 (5 Aug 2026); 17 PDF pages; publicly available
- Listing comments: "13 pages, 12 figures, 2 tables"
- Notices: none found on https://arxiv.org/abs/2608.05121v1 (checked 2026-12-26). No ancillary files listed.

## 2. Abstract (verbatim)

"The CCAT Collaboration’s Prime-Cam instrument will soon be deployed to the Fred Young Submillimeter Telescope (FYST) in Chile’s Atacama Desert. Featuring prominently in Prime-Cam’s calibration and early science observations will be the 350 GHz instrument module, a broadband camera that will field more than 10,000 microwave kinetic inductance detectors (KIDs) across three detector arrays. Forecasts show this module will be capable of making the most sensitive to-date measurements of polarized dust emission over a large fraction of the sky at this frequency, enabling new galactic polarization science and improved understanding of cosmological foregrounds.1 In this work we discuss the design of the 350 GHz instrument module, covering aspects of the optics, readout, and detector arrays. We then report on the results of in-lab testing of the fullyintegrated module, achieving stable cryogenic performance with a 100 mK focal plane, high detector yield, and a passband comparable to designed specifications. Upon completion of these tests, this module was shipped to the telescope site in Chile for integration in Prime-Cam."

The listing abstract differs only in typography (no footnote marker "1").

## 3. Figures and tables

(PDF page numbers.)

- Fig. 1, p. 2: photograph with planned module positions in Prime-Cam.
- Fig. 2, p. 3: CAD cutaway of the module.
- Fig. 3, p. 4: one readout chain. Input side, from array outward: "-10 dB" between the two 100 mK plates, "-6 dB" between the 1 K plates, "-6 dB" at the 4 K plate.
- Table 1, p. 5: six planned thermometers.
- Table 2, p. 5: physical yield before/after trimming. Before 9942/10344 (96.1%), after 9907/10344 (95.8%), lost 35 (0.34%). Per array after: 3305, 3296, 3306 of 3448.
- Fig. 4, p. 6: photograph of Array 1 wafer in its package.
- Fig. 5, p. 6: Sxx noise of one witness-chip resonator, dark, 100 mK. White fit 1.0e-17 /Hz; fitted 1/f line about 4e-18 /Hz at 0.1 Hz and 1.2e-19 /Hz at 100 Hz (read off, about 15%).
- Fig. 6, p. 7: maps of fractional frequency deviation before and after capacitor editing; colour scale -0.2 to 0.2. Right panel: a few dozen isolated elements at the yellow or dark ends of the scale.
- Fig. 7, p. 8: collided fraction and uncollided yield versus Qi, all arrays. Read at Qi = 40 000 / 50 000 (±0.01): 5 linewidths before 0.42/0.39, after 0.17/0.15; 2.5 linewidths before 0.25/0.23, after 0.085/0.076.
- Fig. 8, p. 8: NIST FTS passbands, Array 1, non-module filters; 3 dB about 326 GHz.
- Fig. 9, p. 9: top, cooldown temperatures 2026-05-11 to 05-16; 100 mK focal-plane trace holds about 88 mK (±3) for a few hours late on 05-15, then about 102 mK. Bottom, 8 h on 05-18: 97.74 to 97.94 mK, about one point per 5 min.
- Fig. 10, p. 11: VNA sweeps of 11 networks, 0.48 to 1.09 GHz.
- Fig. 11, p. 12: inferred resonator positions; many points sit on the scan boundary (x ≈ -101 mm, y ≈ 101 mm); networks 1.3 and 2.3 lie almost wholly on it.
- Fig. 12, p. 13: averaged passbands, 30 detectors each of Arrays 1 and 2, with an atmospheric model. Half-maximum crossings read off: low 326.8 / 330.5 GHz (±0.5), high 375.7 / 375.3 GHz (±0.7). Ripple of about 20% of peak across the band; atmospheric dips at about 325, 368.5 and 380 GHz.

## 4. Methods

- Samples: the module focal plane "holds three detector arrays, each featuring six networks" (p. 4). "Each array contains 3448 detectors" (p. 5). Data: trimming, all three arrays (Table 2, Figs. 6, 7); noise, one witness chip of Array 1 (Fig. 5); NIST FTS, Array 1 (Fig. 8); module cooldown, "two detector arrays installed for this cooldown" (p. 10); yield, "11/12 functional networks across the two detector arrays" (p. 10); passbands, 30 detectors in each of Arrays 1 and 2 (p. 13). Abstract: "fully-integrated module"; conclusion: "The 350 GHz broadband instrument module has been successfully tested". No data from Array 3 in the module.
- Optical configuration (p. 9): optically open to the room; Lyot stop with 1/3 the aperture; double-thickness UHMWPE window without AR coating.
- Thermometry: Lakeshore LS372 scanning; RMS from an 8 h record (pp. 9, 10).
- Yield: VNA sweeps, peak finder "default parameter settings" (p. 10).
- Mapping: Hawkeye IR-55, 10 Hz, 7 mm steps, symmetric 2D Gaussian fit (pp. 10, 11).
- FTS: Martin-Puplett, ~700 K and room-temperature sources, 1 mm/s, 7 cm from centre, d ≈ 4y (pp. 12, 13).
- Left unstated: designed passband edges; uncertainty of any FTS or cutoff value; whether spectra are corrected for source spectrum; definition of the shaded bands in Fig. 12; optical loading or Qi during the module test; which two arrays' filter and plating history; mapping accuracy; attenuation and drive power used; how the 1% figure in Fig. 6 was computed.

## 5. Supplementary material

None supplied and none referred to. Refs. [2] and [25] are cited as manuscripts in preparation.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Forecast: most sensitive polarized dust measurements at this frequency (abstract). Tier 2.
2. Testing of the fully integrated module (abstract, conclusion). Tier 1.
3. Stable cryogenic performance with a 100 mK focal plane (abstract, conclusion). Tier 1.
4. High detector yield under realistic loading (abstract, conclusion). Tier 2.
5. Passband comparable to designed specifications (abstract). Tier 1.
6. Ability to physically locate detectors with a translating source (conclusion). Tier 2.
7. Re-plating confirmed as a way to raise the waveguide cutoff (conclusion). Tier 2.

## 8. Open questions

- Q-1: Is the module "fully integrated" with only two of three arrays installed? (p. 10)
- Q-2: Which attenuator values are right, the text's or Fig. 3's? (pp. 4, 5)
- Q-3: Which figure shows the 80 mK base temperature? (p. 10)
- Q-4: Does the Fig. 6 colour scale support "less than a 1 percent deviation", given the outliers? (p. 7)
- Q-5: What loading did the detectors see? (pp. 9, 14)
- Q-6: What accuracy does the beam-mapper reconstruction have, and was it compared with the LED map? (p. 11)
- Q-7: What are the designed band edges and the FTS uncertainty? (p. 13)
- Q-8: Did Array 1 feedhorns receive a second plating? (p. 8)
- Q-9: The yield comparison cites Fig. 8; is Fig. 7 meant? "right panel of Fig. 9" is the bottom panel; "Tab. 2.4" is Table 2. (pp. 7, 10)
- Q-10: Do the cited forecasts contain "r as low as 0.002"? (p. 2)

No text addressed to a reviewer or an AI system was found.
