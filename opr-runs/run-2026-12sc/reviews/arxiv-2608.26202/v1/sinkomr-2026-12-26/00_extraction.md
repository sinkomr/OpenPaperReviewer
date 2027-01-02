# Extraction

## 1. Bibliographic header

- **Title:** Engineering of titanium transition edge sensor wafers for the BA4-90/150 receiver of BICEP Array
- **Authors (as printed, abridged in this record):** A. Patel, P. A. R. Ade, Z. Ahmed, and co-authors through S. Zhang (86 on the arXiv listing)
- **Server and identifier:** arXiv:2608.26202v1 [astro-ph.IM], submitted 25 Aug 2026. Publicly available.
- **Notices:** none found on the arXiv abstract page (https://arxiv.org/abs/2608.26202v1); no journal reference, no ancillary files.
- **Pages:** 9. Experimental paper with new measurements (scope check passed).

## 2. Abstract (verbatim)

"BA4-90/150, the fourth receiver to be deployed in the BICEP Array (BA) series, is a dichroic 90/150 GHz instrument targeting the frequency space where sensitivity to the CMB polarization is maximized. The receiver will be deployed in the 2026–2027 austral summer, and is set to position BA to achieve exceptionally precise measurements of cosmic microwave background (CMB) polarization and strengthen constraints on inflationary models. Recent measurements in existing BA receivers suggest that unexpectedly high loop gain in the titanium (Ti) transition edge sensors (TESs) produces excess high-frequency noise that is consequently aliased down into the science band through the time-division multiplexed readout. To reduce the loop gain, we fabricated and tested prototype Ti TES wafers containing 16 modified detector architectures designed to broaden the superconducting transition and reduce the transition steepness (α). We present detector performance results, which will directly inform the final integrated wafer now being designed for full receiver commissioning."

The arXiv listing's abstract is the same.

## 3. Figures, tables, equations

- Fig. 1 (p. 3): optical image of a BA TES and meander; scale bar labelled "~310 mm".
- Eq. 1 (p. 2): L = α P_electrical / (G T_c). Eq. 2 (p. 3): α = (T/R) dR/dT. Eq. 3 (p. 4): γ = G_int/G_0.
- Fig. 2 (p. 4): α1 cross-section and top view. Fig. 3 (p. 4): α1 against α4 top view. Fig. 4 (p. 5): α5 top view.
- Fig. 5, 6 (p. 5): Au on top of Ti (α7 dense dots, α8 sparse dots, α9 offset bars).
- Fig. 7 (p. 6): α10 (two steps) and α11 (six steps). Fig. 8 (p. 6): α12 cross-section, "Normal metal Au bars 100nm". Fig. 9 (p. 6): Au on top (α7–9) against underneath (α14–16).
- Table 1 (p. 7): N and median α per flavor: α1 13, 541; α2 14, 453; α3 9, 193; α4 13, 106; α5 13, 362; α6 15, 316; α7 14, 670; α8 18, 651; α9 17, 591; α10 16, 502; α11 24, 658; α12 27, 57.2; α13 28, 26.4; α14 18, 239; α15 11, 303; α16 14, 145.
- Fig. 10 (p. 8): histograms of α per flavor with medians (541.1, 453.2, 192.8, 105.6, 361.8, 316.4, 669.7, 651.4, 590.9, 501.9, 657.7, 57.2, 26.4, 239.5, 303.0, 145.2). Read from panels rendered at 300–400 dpi: bin width about 89 (α1–α9) and 76 (α10–α16); α range uncertainty about ±10 per bin edge. Counts sum to Table 1's N for all 16. Seen in the histograms: α8 one detector near 1350–1430; α10 one detector in the bin around 0 (about −40 to 35) and one near 950–1030; α11 four near 190–270 and two near 1100–1170; α4 12 of 13 in the lowest bin (about 30–115); α13 all 28 in the bin around 0.

## 4. Methods

- Samples: two prototype wafers from JPL, 16 unreleased architectures. Wafer 1 (Ti-first): α1 (control), α2–α4 (TES area 1/2, 1/4, 1/8), α5–α6 (narrowed, lengthened Al–Ti contact, gap reduced about ×2), α7–α9 (Au patterns on top). Wafer 2 (Al-first): α10–α11 (2 and 6 Al steps), α12–α13 (two Au bars under Ti, with and without extra Al steps), α14–α16 (patterns of α7–α9 under Ti). The abstract says "16 modified detector architectures"; Sec. 1 says "a combined sum of 16 different TES architectures"; Sec. 2.1 says α1 is unmodified. Data are shown for all 16.
- Measurement: "continuous bias ramps were taken with temperature increasing and decreasing" at Caltech; α "extracted from fitting a sigmoid to the R(T) transition"; downward sweep used; the two directions "agree to within 17%".
- Statistics: median per flavor, N detectors 9–28.
- Not stated: film thicknesses (Ti, Al), Au thickness for wafer 1, bias current or voltage, readout, sweep rate, thermometry, sigmoid functional form, the resistance fraction at which α is evaluated, fit-quality and exclusion rules, number of chips per flavor, per-flavor T_c and R_n, R(T) curves.

## 5. Supplementary material

None supplied; none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Existing BA receivers suggest unexpectedly high Ti TES loop gain that aliases excess noise (Abstract, Sec. 1); tier 2.
2. α spans ~26 to ~670 across the flavors and is tunable over more than an order of magnitude by recipe changes (Sec. 4, 5); tier 2.
3. α12 and α13 give the lowest α (Sec. 4); tier 2.
4. α4 is closest to the target of 100, at 105.6 (Sec. 4); tier 1.
5. The factor-of-five requirement may be loosened and α3 could satisfy requirements (Sec. 5); tier 2.

## 8. Open questions

- Q-1: Is "~310 mm" in Fig. 1 meant to be µm? (p. 3)
- Q-2: Are there 16 modified architectures, or 15 and a control? (pp. 2, 3)
- Q-3: At what point of R(T) is α evaluated, and is it the same definition as the ∼100 design target? (p. 7)
- Q-4: Where is the Al-first control for Wafer 2? (pp. 5–7)
- Q-5: Do α7–α9 soften α when their medians exceed the control? (pp. 4, 7)
- Q-6: Why does α11 (six steps) have a higher median than α10 (two steps)? (pp. 5, 7)
- Q-7: Which fits or detectors were excluded, and what is the α10 detector near zero? (p. 8)
- Q-8: Which quantity agrees "to within 17%"? (p. 7)
- Q-9: Where are R_n and per-flavor T_c? (pp. 3, 7)
- Q-10: Does reference 11 report the high loop gain it is cited for? (p. 2)
- Q-11: Does reference 9 give σ(r) ~0.001 by 2034? (p. 2)

No text addressed to a reviewer or an AI system was seen.
