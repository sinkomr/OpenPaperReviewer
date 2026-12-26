# Extraction

## 1. Bibliographic header

- **Title:** A Soft Mechanochromic Hydrogel Sensor for Space- and Time-Resolved Pressure Measurements
- **Authors (as printed):** Matteo Milani, Milena Lama, Natan Janke, Philippe Bourrianne, Victoria Waltz, Odile Aubrun, Gustavo S. Luengo, Roberto Santoprete, Jian Ping Gong, Anke Lindner
- **Venue:** arXiv preprint (cond-mat.soft), arXiv:2612.33627v1, dated 20 Dec 2026. 13 pages. Publicly available, CC BY 4.0.
- **Notices:** none found on the arXiv abstract page (https://arxiv.org/abs/2612.33627v1).

## 2. Abstract (verbatim, as extracted)

"We present a deformable pressure sensor, resolved in space and time, based on a soft mechanochromic hydrogel. The sensor consists of three layers: a glass slide, the mechanochromic gel, and a PDMS membrane that encloses the gel. It has an active area of 5 × 5 cm2 , a pressure range of 1–8 kPa, a millimetric lateral resolution, and a temporal bandwidth of at least 100 Hz. A cross-validated calibration combining RGB imaging and hyperspectral microscopy maps the colour to the local compression of the gel and, through a mechanical calibration, to the local pressure within the gel. A simple elastic model rationalises the response of the device and provides design rules for tuning the spatial resolution and the accessible range of applied pressures through the mechanical properties of the two elastic layers. Finally, we demonstrate the versatility of the platform with four examples of possible use: shape recognition from the contact geometry, squeeze flow of a yield-stress fluid, trajectory tracking of a rotating sphere, and simultaneous mapping of contact position, contact area and normal pressure during the sliding of a human finger. These results establish the sensor as a metrological tool at the intersection of rheology, tribology and soft tactile sensing."

The arXiv listing's abstract has the same wording.

## 3. Figures, tables and equations

- **Fig. 1, p.2:** device schematic, photograph, illumination sketch.
- **Fig. 2, p.4:** colour calibration: image (a), spectra at 7 radii (b), peak wavelength against radius (c), wavelength against hue (d; caption: 800 points, linear fit R² = 0.92).
- **Eq. 1, p.3:** Hertz indentation. **Eq. 2, p.4:** ε = (λ0 − λ)/λ0, λ0 ≈ 630 nm. **Eq. 3:** w = hε = N(λ0 − λ), N = h/λ0 ≈ 2000, h = 1.3 ± 0.1 mm; 50 µm ≤ wM ≤ 300 µm (stated).
- **Fig. 3, p.4; Eqs. 4–9, p.5:** bilayer plate-on-foundation model; ℓ, ξ, ℓeff = ℓ − ξ; Fn = πkδ(a + √2 ℓeff)².
- **Fig. 4, p.6:** (a) rheometer force against ∫ε dA, line through the origin, Eeff = 19.9 kPa; data from about 230 to 1360 mN lie above the line at low load (at ∫ε dA ≈ 5 mm², about 230 mN against about 95 mN on the line; reading ± 20 mN). (b) ℓ from FEM against Eq. 4. (c) ξ from FEM, prefactor η = 0.69.
- **Fig. 5, p.6:** (a) w(r) for δ = 300 µm: experiment, model, FEM. (b) force against δ: model, FEM, "optical" points.
- **Fig. 6, p.7:** ℓeff and PM against membrane thickness (model lines, FEM diamonds). Text: ℓeff = 1.77 mm; PM ≈ 8.2 kPa; PM,gel ≈ 4.6 kPa (p.7).
- **Eq. 10, p.7:** PM = PM,gel (1 + √2 ℓeff/a)².
- **Fig. 7, p.7:** pressure against mean hue, six frames; slope 0.073 ± 0.001 kPa per hue unit, R² = 0.995; caption P = ϕFn/A0; limits 0.9 and 7.8 kPa (p.7).
- **Fig. 8, p.8:** (a) 1 Hz PM and area; (b) 100 Hz black-pixel count; (c, d) step indentations.
- **Fig. 9, p.9:** six indenters; half-height contour and inward-shifted contour. Caption sizes: cylinder radius 10 mm; square 10 mm; rectangle 10 × 17 mm; triangle 7 × 17 mm; two cylinders radius 2.5 mm, 10 and 20 mm apart.
- **Fig. 10, p.9:** squeeze flow: profiles (a), gap and |δ| (b), force and pressure (c), images (d–i). Nominal gap ends at 110 µm (p.9).
- **Fig. 11, p.10:** rotating sphere, 10 rpm; normal force from sensor and rheometer, tangential force; µ = 1.5 ± 0.2 (p.10).
- **Fig. 12, p.11:** finger sliding; PM against time (0 to about 8 kPa). Caption contour: 118 µm indentation; text (p.10): P = 5 kPa.
- No tables.

## 4. Methods

- **Gel:** 0.10 M DGI, 2.0 M AAm, 2.5 mM MBAA, 0.030 mM SDS, 2.0 mM Irgacure; 55 °C about 10 h; 0.5 mm spacer; UV 365 nm, 40 °C, 11 h; swelling at least 1 week; hydrolysis in 1 M KOH, 50 °C, up to 90 min; stored in 1 M phosphate buffer pH 6.9 (p.2–3). Sheets 7 × 7 cm², 1.3 ± 0.1 mm.
- **Gel modulus:** spherical indentation, r = 1 mm, 0.5 mm/min, depth ≤ 0.05 mm, ν = 0.5, at least three locations per sample; E ≈ 5 kPa (p.3).
- **Membrane:** black PDMS, 1 wt% pigment, 10 wt% crosslinker, 60 °C 24 h; E = 1.3 ± 0.1 MPa (cited), 1.5 mm (p.3).
- **Optics:** Nikon D5200; IMEC snapscan VNIR hyperspectral camera; RGB to HSV, hue; high-speed monochrome camera for 100 Hz. Rheometer Anton Paar MCR 501 (p.3).
- **Samples per figure:** one device; the paper does not say how many gels or devices were built or which were used for each figure.
- **Unstated:** number of devices; repeats of each experiment; camera frame rates; how hue is filtered or offset; how pressure was computed in Figs. 8, 10, 11, 12; FEM software, mesh and inputs; high-speed camera model; fluid formulation; the sphere radius.

## 5. Supplementary material

None supplied; no ancillary files on arXiv. The text refers to an "SI" for the coefficients α, β, γ (p.5), which was not found. The Zenodo deposit named under data availability was opened (https://doi.org/10.5281/zenodo.25459413, 61 files with a README) [C-001].

## 6. Data and code availability

"The data plotted in the figures of this article are openly available on Zenodo" (p.11). No code statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Deformable full-field pressure sensor, pressure range 1–8 kPa | Abstract | 2 |
| 2 | Millimetric lateral resolution | Abstract | 2 |
| 3 | Temporal bandwidth at least 100 Hz | Abstract, Conclusions | 2 |
| 4 | Cross-validated calibration maps colour to compression and pressure | Abstract | 2 |
| 5 | Elastic model rationalises response and gives design rules | Abstract, Conclusions | 2 |
| 6 | Shape recognition, squeeze flow, tracking, finger pressure mapping | Abstract, Sec. 5 | 2 |
| 7 | Established as a metrological tool | Abstract, Conclusions | 2 |

## 8. Open questions

- Q-1 (p.5–6): does the plotted force–strain relation go through the origin, as the fit used for Eeff assumes?
- Q-2 (p.6): is the "optical" force in Fig. 5b independent of the rheometer data used to fit Eeff?
- Q-3 (p.6): the text gives hgel = 1.3 mm; do the model curves and FEM runs use it?
- Q-4 (p.6–7): is ℓeff = 1.77 mm measured, or computed?
- Q-5 (p.7): is P in Fig. 7a multiplied by ϕ, as the caption says?
- Q-6 (p.8–11): which hue-to-pressure relation gives the pressures in Figs. 8, 10, 11 and 12?
- Q-7 (p.9): Fig. 10b shows gap − |δ|; should the deformed gap not be gap + |δ|?
- Q-8 (p.9): do the recovered contours match the stated indenter sizes?
- Q-9 (p.10): how is the tangential force obtained from torque?
- Q-10 (p.10): 118 µm (caption) or 5 kPa (text) for the Fig. 12 contour?
- Q-11 (p.4): N = h/λ0 is called the number of reflective layers; does that agree with Bragg's law?
- Q-12 (p.4, Fig. 2b): text says 8 spectra; the figure shows 7.
- Q-13 (p.8): text cites Fig. 9d for closely spaced cylinders; the panel is 9e.
