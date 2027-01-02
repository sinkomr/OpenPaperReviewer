# Phase 0: Extraction

## 1. Bibliographic header

- Title: Fresnel diffraction imaging of surface nanostructure using coherent resonant X-ray scattering
- Authors: L. Burgard, C. Neupane, A. Balodhi, S. Bista, S. Butun, R. Jangid, A. Barbour, N. Basit, D. F. Agterberg, M. Weinert, C. Mazzoli, M. G. Kim
- Server: arXiv:2608.17377v1 [cond-mat.mtrl-sci], submitted 18 Aug 2026; PDF dated 19 Aug 2026; 7 pages; publicly available (CC BY 4.0, per the listing).
- The listing gives a journal reference: J. Appl. Phys. 138, 013902 (2025), doi:10.1063/5.0273192. The publisher PDF returned HTTP 403, so the published version was not opened; this review is of arXiv v1. The published abstract in the Crossref record differs only trivially ("the Fresnel diffraction integral", lower-case "x-ray").
- Notices: none on the arXiv listing (https://arxiv.org/abs/2608.17377); the Crossref record of the published version carries no update; OpenAlex does not flag a retraction.

## 2. Abstract (verbatim)

"We investigated surface nanostructures on an antiferromagnet MnBi2Te4 using a novel imaging technique, direct (real)-space and real time coherent X-ray imaging (direct-CXI). This technique has provided new insights into antiferromagnetic textures, including the formation of anti-phase antiferromagnetic (AFM) domains and thermal dynamics of AFM domains and domain walls. While this method produces real-space images of AFM textures without requiring a complex imaging retrieval process, its underlying imaging mechanism has not been fully understood, limiting a deep understanding of AFM textures and the information they contain. By investigating the well-defined structural characteristics of the nanostructures fabricated on MnBi2Te4, we elucidate the imaging principle of this novel technique. We find that the observed images can be well explained by Fresnel diffraction integral. Using a simple model from classical optics, our calculations successfully reproduce the experimentally observed images of the nanostructures. This demonstrates that direct-CXI not only provides straightforward real-space imaging but also contains phase information through its Fresnel diffraction integral."

## 3. Figures, tables, equations

- Fig. 1 (p2): schematic (synchrotron, FZP, sample, CCD), optical and SEM images.
- Table I (p2): SEM widths. 1.005(3) µm, 814.5(8) nm, 509.6(1) nm, 292.9(1) nm, 165.4(8) nm, 135.3(9) nm for targets 1 µm, 800, 500, 200, 100, 50 nm.
- Fig. 2 (p3): (a)-(d) images at Q=(0,0,1.5) for 1 µm, 500, 100, 50 nm; 2 µm scale bar = 81.8 image pixels (measured on the page at 600 dpi), 24.4 nm/pixel. (e)-(h) line cuts (2-3 per stripe) and blue calculated curves. Model first maxima at ±55, ±42, ±33, ±33 pixels (read from the vector paths, ±0.5). Model centre values 0.19, 0.46, 0.96, 1.15; data medians within 3 pixels of centre 0.09-0.16, 0.31-0.86, 1.22-1.43, 0.97-1.27.
- Eq. (1) (p3): intensity behind an opaque strip in terms of Fresnel integrals C and S.
- Fig. 3 (p4): 800 nm and 50 nm images (a, c) and calculated images with added random noise (b, d); scale bar 80 pixels.
- Table II (p4): "Magnification × 48"; fit widths 1.31(1) µm, 1.19(3) "nm", 589(18) nm, 380(15) nm, 219(11) nm, 181(16) nm.
- Fig. 4 (p5): (a)-(d) images in the tail of (0,0,3); scale bar 98.5 pixels (20.3 nm/pixel). (e)-(h) line cuts and blue curves.
- Fig. 5 (p5): (a, b) images, both panels labelled "(b)"; (c) cut across the 500 nm stripe: maxima ≈345 and ≈310 at ≈-40 and +38 pixels, minimum ≈5; (d) cut across an AFM domain wall: maxima ≈295 and ≈325 at ≈-35 and +32 pixels, minimum ≈50 (read from the cropped panel, ±10 counts, ±3 pixels).
- Text, p2: D = 340 mm, FZP-to-sample 8.4 mm, λ = 1.94 nm, xmax ≈ 22 µm, observed spacing of first and second bright lines ≈ 900 µm, magnification ≈ 41.
- Text, p3: field of view "approximately 5 µm".
- Text, p5: Fresnel number 1 at stripe width ≈550 nm.

## 4. Methods

- Samples: one MnBi2Te4 single crystal (flux growth, Mn:Bi:Te = 1:10:16; p2) with Cr stripes. Stripe list in Sec. II and Tables I, II: 1 µm, 800, 500, 200, 100, 50 nm. Figures 2 and 4 show 1 µm, 500, 100, 50 nm; Fig. 3 shows 800 and 50 nm; Fig. 5 shows 500 nm. No data are shown for 200 nm; no line cut for 800 nm.
- SEM: Hitachi S-4800, 3 kV; Quartz PCI and Igor Pro.
- X-ray: CSX 23-ID-1, E = 640 eV (Mn L3), T = 15 K, stripes parallel to the incident beam, FZP focusing, Q = (0,0,1.5) and tail of (0,0,3), exposures 0.02-0.5 s.
- Analysis: Eq. (1), least squares with "m and D as fitting parameters".
- Not stated: Cr film height; detector pixel size; FZP focal length and focus-to-sample distance; how line cuts were extracted, averaged and normalised; intensity scale and offset of the fits; fit ranges; how widths enter the fit; the fit values of D; fit parameters for Fig. 4.

## 5. Supplementary material

None referred to; no ancillary files on the listing.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. The Cr stripes were imaged with direct-CXI (conclusion) — tier 1.
2. The resonant and structural-peak images show the same essential features (conclusion, Results) — tier 2.
3. Calculations successfully reproduce the observed images (abstract) — tier 2.
4. The imaging principle is elucidated; images are well explained by the Fresnel integral (abstract) — tier 2.
5. The images contain phase information (abstract) — tier 2.
6. For geometrical objects the technique is in the Fresnel limit above ≈500 nm (conclusion) — tier 2.

## 8. Open questions

- Q-1 (p2): Is a magnification of 41 compatible with a 900 µm fringe spacing and a ≈5 µm field of view?
- Q-2 (p2): Is FZP-to-sample distance the distance that sets the magnification, or focus-to-sample?
- Q-3 (p4): Is the relation between ν and x dimensionally and numerically right (factor √π, position of m)?
- Q-4 (p4): Can m and D both be determined from one line cut?
- Q-5 (p4): Do the blue curves of Fig. 2 correspond to the widths of Table II?
- Q-6 (p4): Table II gives "1.19(3) nm" for 800 nm; is the unit µm?
- Q-7 (p5): Are the two profiles in Fig. 5(c, d) "very different"?
- Q-8 (p5): Does Ref. [47] report a 500 nm wall thickness?
- Q-9 (p3): Is the (0,0,3) data of Fig. 4(g, h) consistent with the calculated second bright fringe?
- Q-10 (p3): Are the Cr stripes opaque at 640 eV at their (unstated) height?
- Q-11 (p5): Fig. 5 has two panels labelled (b).
