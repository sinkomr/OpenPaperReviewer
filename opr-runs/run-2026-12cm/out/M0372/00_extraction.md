# Extraction

## Bibliographic header

- Title: Deformation of a circular dielectric elastomer actuator: experiments and a finite-elasticity approximation
- Authors (as printed): Idan Z. Friedberg, Dar Richin, Aviv Reuveny, Gal deBotton
- Server: arXiv (cond-mat.soft), arXiv:2611.39485v1, submitted 29 Nov 2026; publicly available.
- Notices: none found on https://arxiv.org/abs/2611.39485v1 (no withdrawal, comment, journal reference or ancillary files listed).

## Abstract (verbatim; the listing's abstract is the same)

"The deformation of a circular dielectric elastomer actuator is studied analytically and experimentally. In the limit of large prestretch and loss of tension in the actuated disk, the response of the circumferential passive annulus coincides with a previously published solution of a plane-stress problem of a membrane with a hole. This provides an estimate for the electrode coverage ratio that maximizes the actuation ratio. The same solution is modified so that it can be used at finite prestretch, with the electrode stretch retained as a measured input. Circular samples were prestretched onto a rigid frame, coated with transparent hydrogel electrodes, and tested under increasing voltage while full-field displacements were recorded by digital image correlation. The measured displacement is essentially radial, and the deformation inside the coated disk is nearly homogeneous. The electrode stretch extracted from the inner slope, inserted into the finite-prestretch estimate, reproduces the measured radial displacement throughout the passive ring. The agreement with the ideal-dielectric description of the disk then yields an upper bound on the ratio of the shear modulus to the relative permittivity, restricting the admissible range of either parameter once the other is known."

## Figures, tables, equations

- Fig. 1, p. 3: reference, prestretched and actuated configurations.
- Eq. (5), p. 4: disk stress. Eq. (6): infinite-stretch annulus field. Eqs. (7)-(9): loss-of-tension stretch, actuation ratio, optimum. Eq. (9) prints (re0/ro)opt = √5 − 2 ≈ 0.49 and Δmax = (√5−1)/2 (√5−2) ≈ 0.30 (checked on a 400 dpi crop).
- Fig. 2, p. 5: photographs at 0 V and 7000 V. A wide black strip with a copper end lies across the membrane from near the centre to the frame; neither text nor caption mentions it.
- Eqs. (10)-(11), p. 5: finite-prestretch annulus estimate.
- Fig. 3, p. 7: u_r map at 7000 V, DIC pixels; peak about 30; straight-edged patches near the top and left of centre.
- Fig. 4, p. 7: u_r/u and u_θ/u maps; colour scale 0 to 1.
- Fig. 5, p. 8: all DIC points, 50 annular means ± 1 SD, model, 7000 V. Read from the embedded 8400-px raster (uncertainty about ±0.1 px on means): r0 = 5.9 px, u = 1.67 ± 0.96; 15.0, 2.40 ± 0.68; 24.3, 3.89 ± 0.65; 51.8, 7.87 (model 6.28); 97.6, 13.29 (11.85); 171.1, 22.46 (20.78); 180.2, 23.39 ± 2.41; 226.1, 25.91 (27.48); 317.9, 14.94 (14.27); 409.6, 4.83 (5.56); 446.3, 1.56 ± 1.03 (2.72); 455.5, 0.90 ± 1.02 (2.04). Model kink at r0 ≈ 226 px.
- Fig. 6, p. 8: annular means and model at 4, 5, 6, 7 kV; u_r/re0 peaks of the means about 0.027, 0.047, 0.074, 0.115 (± 0.001).
- Fig. 7, p. 9: (a) bound (14) against λe, dashed line 8 kPa; (b) region below μ = 8 εr kPa for εr 3 to 7.
- Table 1, p. 10: V0, λe, bound (kPa): 2000, 1.004, 12.56; 3000, 1.012, 10.21; 4000, 1.029, 8.05; 5000, 1.050, 7.74; 6000, 1.079, 7.80; 7000, 1.121, 7.96.
- Eqs. (12)-(14): centre-finding objective, stress change, bound.

## Methods as stated

- Material: VHB 4910; referential thickness H0 = 1 mm (p. 5).
- Sample lists: abstract "Circular samples were prestretched onto a rigid frame"; Sec. 3.1 "Square sheets of VHB 4910 with side length 45 mm"; Sec. 4 "Experiments were carried out with electrodes whose radius is approximately re0 ≈ 14mm"; conclusion "Circular VHB 4910 membranes were prestretched onto a rigid frame". The number of specimens is not given; figures and Table 1 show one set of data per voltage.
- Prestretch λo = 80/45 ≈ 1.77; square frame, outer side 80 mm, circular opening 60 mm (ro = 30 mm).
- Speckle: acrylic marker on one face. Electrodes: PVA/NaCl/glycerol hydrogel discs on both faces, after Peng et al. (2018).
- Drive: high-voltage amplifier under LabVIEW, output monitored; 1000 V steps to 7000 V (p. 7).
- DIC: DICe; reference after prestretch and electrode application; second image after voltage; unreliable points removed; centre from Eq. (12) with points below 0.1 of mean magnitude removed; N = 50 annuli.
- λe from the slope of u_r(r0) for r0 < 2/3 re0.

Left unstated: number of specimens and repeats; time under voltage before imaging and loading history; time between prestretch and test; temperature; camera, pixel scale, subset and step, DIC noise floor; slope-fit procedure (intercept free or fixed); electrode thickness and stiffness; uncertainties on λe, re0, H0, λo and the bound; the electrode lead.

## Supplementary material

None supplied or referred to.

## Data and code availability

No statement.

## Headline claims

1. Loss-of-tension annulus response equals the holed-membrane solution (abstract; tier 1).
2. This gives an estimate of the optimal electrode coverage (abstract, Sec. 2; tier 2).
3. The finite-prestretch modification with measured λe (abstract, Eq. 10; tier 2).
4. Displacement essentially radial (abstract; tier 1).
5. Deformation in the disk nearly homogeneous (abstract; tier 1).
6. The estimate reproduces the measured displacement through the passive ring (abstract, Sec. 5; tier 2).
7. Upper bound on μ/εr (abstract, Sec. 5; tier 2).

## Open questions

- Q-1: Do the closed forms of Eq. (9) equal the quoted decimals? (p. 4)
- Q-2: Does Eq. (10) differ from the small-strain Lamé form, and so does agreement with it test anything finite-elastic? (p. 5)
- Q-3: What is the strip across the membrane in Fig. 2, and does it affect the DIC field? (p. 5, 7)
- Q-4: How many specimens were tested? (p. 7)
- Q-5: How long was voltage held before imaging? (p. 6)
- Q-6: Why do the annular means not extrapolate to zero at r0 = 0? (p. 8)
- Q-7: Why does the bound depend on voltage below 4 kV? (p. 9-10)
- Q-8: Is "between 30-50 kPa" a range when Eq. (14) gives only an upper limit? (p. 9)
- Q-9: Is "scaled with the applied voltage" meant as proportionality? (p. 8)
- Q-10: Text says meaningful deformations from 4000 V, but Table 1 uses 2000 and 3000 V. (p. 7, 10)

No text addressed to a reviewer or an AI system was found. The acknowledgements state use of an AI tool in preparing the manuscript.
