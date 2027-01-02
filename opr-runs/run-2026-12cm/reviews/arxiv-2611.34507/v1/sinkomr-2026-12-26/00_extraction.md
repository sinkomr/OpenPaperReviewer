# Phase 0: Extraction

## 1. Bibliographic header

- Title: AFM metrology for 3D high aspect ratio semiconductor structures
- Authors as printed: Hokyun Chin, Shihwei Yu, Lucas Rencker, Omid Tajalizadehkhoob, Khalid El Maghawry Elsayed, Po-Cheng Wu, Duygu Akbulut, Niranjan Saikumar, Hamed Sadeghian
- Server: arXiv, arXiv:2611.34507v1 [cond-mat.mtrl-sci], submitted 25 Nov 2026. Public.
- Related DOI on the listing: 10.1117/12.3054048 (SPIE, Metrology, Inspection, and Process Control XXXIX, 2025; record confirmed, full text not reached).
- Notices: the arXiv listing shows no correction or withdrawal. The publisher page could not be reached, so notices there were not checked.

## 2. Abstract (verbatim)

"Transistors have long been the foundation of the semiconductor industry, with continuous architectural innovations enabling the scaling of integrated circuits while maintaining high performance. Advancements in deposition and lithographic techniques have further expanded design possibilities, while increasing structural complexity demands stricter process control. Atomic force microscopy (AFM) offers a rapid and reliable metrology solution, providing high-resolution measurements and robust statistical analysis of critical parameters. In this work, we present clearly resolved individual profiles of lines and spaces in high aspect ratio (HAR) gate all around FET (GAAFET)-type structures on both the nanosheet (NS) region and in the isolation region between the nanosheets and we present a comprehensive statistical evaluation of their critical dimensions."

The listing abstract matches.

## 3. Figures (no tables or numbered equations)

- Fig. 1, p. 2: SEM image of a representative HAR probe (300 nm bar) and a 3D tip model. Read from the embedded image (threshold width, +-3 nm, includes SEM blur): about 10 nm wide 30 nm above the apex, 14 nm at 100 nm, 20 nm at 190 nm, 23 nm at 280 nm.
- Fig. 2, p. 2: raw (grey) and tip-deconvolved (green) profile across 7 gates, pitch about 61 nm, floor near -303 to -307 nm. Read from the embedded image (+-1 nm): the deconvolved space between gates is wider than the raw one by 5.5-7 nm between z = -50 and -290 nm; at z = -290 nm raw about 0-3 nm, deconvolved about 8 nm.
- Fig. 3, p. 3: design schematic, 2D map with device, gate-only and dummy regions, 3D renderings.
- Fig. 4, p. 4: map of a shifted region with cross-sections across gates and across nanosheets; floor near -300 nm.
- Fig. 5, p. 5: gate height for 10 line segments. Device lines 1-4: 302.4 +- 1.2 nm (sigma) off-NS, 205.7 +- 3.8 nm on-NS. Dummy, line 5 only: 302.3 +- 2.7 nm off-NS, 206.0 +- 3.4 nm on-NS. Gate-only, segments 6-10: label "302.1 nm +-1.6 nm(sigma)". Bar tops read from the embedded chart (+-0.4 nm): device 301.4, 301.4, 301.4, 302.6; dummy 302.2; gate-only 299.3, 301.4, 301.8, 303.0, 301.8.
- Fig. 6, p. 6: (b) gate CD against z: about 18 nm at -5 nm to 53 nm at -300 nm; on-NS curves end at -200 nm; gate-only about 1.5-2.3 nm above the others at -5 to -60 nm. (c) CD differences: largest 1.24 nm (device, on-NS minus off-NS, -200 nm); dummy minus device reaches about -1.1 nm. The gate-only region is not in (c). (d) CDU, +-0.1 nm reading: device 3.5-4.2 nm and dummy 2.0-3.6 nm (gap 0.5-2.1 nm) down to -200 nm; off-NS device 4.3-6.4 nm below -220 nm; on-NS points at -220 nm of 9.5 nm (device) and 4.4 nm (dummy).

## 4. Methods (as stated)

- Samples: nanosheet GAAFET-type structures, "expected depths of approximately 300 nm", provided by imec (pp. 1, 3, 7). One measured region is shown (Fig. 3) plus a "slightly shifted region" (Fig. 4). Sample lists: abstract: NS region and isolation region; results: device area, gate-only region, dummy region; conclusion: "GAAFET-type architectures containing stacked nanosheets". Data are shown for device, dummy and gate-only regions.
- Instrument (pp. 1-2): AFM with four parallel scan heads, FFTP mode, force-distance curve at each pixel, topography from Z-sensor data "at specific points of FDC"; HAR probes; AVIS and ECU; 300 mm wafer handling.
- Processing (pp. 2, 6): custom tip deconvolution; custom extraction of parameters; CDU defined as the standard deviation of gate CD.
- Not stated: probe model, apex radius, cone angle and how the tip shape used in deconvolution was obtained; tip wear; deconvolution algorithm; pixel size and scan size per region; scan time; imaging force and set-point; which FDC points define height; levelling; calibration of X, Y, Z; number of CD samples behind each mean and CDU; number of dies, wafers and repeat scans; measurement repeatability; any reference measurement.

## 5. Supplementary material

None supplied and none referred to. The arXiv listing shows no ancillary files.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Individual line and space profiles are clearly resolved on the NS and isolation regions (abstract; tier 2).
2. A comprehensive statistical evaluation of the critical dimensions is presented (abstract; tier 2).
3. The measurements capture full depth and lateral CD on GAAFET-type architectures (conclusion; tier 2).
Supporting claims that matter: deconvolved lateral dimensions are accurate (Fig. 2); gate heights of 302 nm and 206 nm (Sec. 3); CDU about 2 nm larger in device than dummy (Sec. 3).

## 8. Open questions

- Q-1: Why is the gate-only height uncertainty +-1.2 nm in the text (p. 4) and +-1.6 nm in Fig. 5 (p. 5)?
- Q-2: What tip shape was used for deconvolution, and how was it measured (p. 2)?
- Q-3: Has any depth or CD been compared with an independent reference?
- Q-4: How many scan lines, lines, fields and repeats enter each CD and CDU value (p. 6)?
- Q-5: Is the device/dummy CDU difference affected by the dummy region being one gate line (p. 5)?
- Q-6: What is the on-NS CDU point at -220 nm, below the on-NS gate height of 206 nm (Fig. 6d)?
- Q-7: Where is the basis for "tens of wafers per hour" (p. 1)?
- No text addressed to a reviewer or AI system was found in the text or page images.
