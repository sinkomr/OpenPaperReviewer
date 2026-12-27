# Extraction

## 1. Bibliographic header

- Title: Pair distribution function oscillations at electrostatically stabilized nanocrystal surfaces reflect nanocrystal lattice periodicity
- Authors as printed: Vivian R. K. Wall, Andrew Yang, Bryan A. Sanchez Monserrate, Ahhyun Jeong, Christian P. N. Tanner, Joshua Portner, John P. Davis, Tim B. van Driel, Burak Guzelturk, Gihan Kwon, Olaf J. Borkiewicz, David T. Limmer, Dmitri V. Talapin, Karena W. Chapman, Simon J. L. Billinge, Naomi S. Ginsberg
- Server: arXiv (cond-mat.mtrl-sci), arXiv:2611.22946v1, submitted 17 Nov 2026. Publicly available.
- Notices: none found on https://arxiv.org/abs/2611.22946v1 (one version, no withdrawal).

## 2. Abstract (arXiv listing; same wording as the PDF)

Nanocrystals (NCs) stabilized electrostatically by short, multivalent inorganic ligands exhibit rich interactions and phase behavior believed to hinge on the configuration of ions at the NC surface, yet these molecular details have not previously been measured. Here we use double-difference pair distribution functions (ddPDFs) of total X-ray scattering to determine the configuration of Sn$_2$S$_6^{4-}$ ligands on PbS NCs suspended in multivalent electrolyte. The measured ddPDFs exhibit a $\sim$3-$\mathring{\mathrm{A}}$ wavelength oscillation that extends $\sim$10 $\mathring{\mathrm{A}}$. Comparison with a PbS NC model decorated with Sn$_2$S$_6^{4-}$ ligands indicates ligands are aligned $\sim$radially, suggesting bidentate binding. Calculated partial PDFs show that the oscillatory signal is dominated by nanocrystal-Pb to ligand-Sn correlations. A simplified model that replaces the ligand with a strongly scattering Pt atom near the NC surface confirms the oscillation period in the ddPDF originates from the NC lattice constant. Nanocrystal lattice periodicity therefore merits consideration when interpreting ddPDFs of colloidal NCs.

## 3. Figures and tables

- Fig. 1 (p. 2): a, NC solution PDF with fitted bulk-PbS model; b, dPDF with morphed solvent PDF; c, ddPDF with cosine fit. The fit curve spans about 2.7 to 9.1 Å; its period, fitted here to the red curve's pixels (600+ dpi embedded image), is 2.75 ± 0.1 Å. Text: "a period of ∼3 Å".
- Fig. 2 (p. 4): a, model NC with 80 ligands; b, ddPDF and Pb-Sn partial (stated PCC 0.75, 3-8 Å); c, partial PDFs; d, ddPDF with one- and two-layer models (two-layer PCC 0.61). First Sn-S peak at about 2.35 Å in c, at about 2.0 Å in d.
- Fig. 3 (p. 6): a, Pt-atom dPDFs to 60 Å; b, lattice constant 5.0, 5.9, 7.0 Å; c, position of first minimum vs Pt distance (about 2.3 to 6.2 Å over 3 to 7 Å); d, Fourier spectra with a/√3 = 2.9, 3.4, 4.0 Å; e, schematic.
- Eqs. 1-4 (SI p. 3): PDF definitions. Eq. 5 (SI p. 4): Pearson correlation coefficient.
- Fig. S1: SAXS, measured and model, about 5.9 nm. Fig. S2: I(Q), F(Q), G(r) example. Fig. S3: a, APS and NSLS-II ddPDFs; b, 0, 15, 30 mM added salt; c, PbS (APS) and CdSe (NSLS-II) ddPDFs. Fig. S4: a, PCC map over ion-centre distance (5.0-6.5 Å) and tilt (0-90°): 85th/90th percentile outlines touch 6.5 Å; 90th reaches about 38-40° tilt, 95th about 22°; best bin r = 0.505 near 6.35 Å, 6°. b-e, single ion and 80-ligand model. Fig. S5: (100) occupancy. Fig. S6: 85th, 90th, 95th percentile models. Fig. S7: with and without K+. Fig. S8: atom near a gridded sphere, σ = 0.01-0.5 grid units.
- Table S1 (SI p. 12): morph parameters. NC model radius 15.1, 15.4, 15.5 Å (APS PbS 0, 15, 30 mM), 15.5 Å (NSLS-II CdSe), 17.8 Å (NSLS-II PbS); NC stretch -0.03 to 0.001; solvent scale 0.91 to 1.33.

## 4. Methods

- Samples, main text p. 2: "5.9±0.4 nm PbS NCs (Figure S1a) with Sn2S64– ligands in 60:40 v/v mixtures" of NMF and DMF, some with added K4Sn2S6 (< 30 mM); pure solvent and salt backgrounds; CdSe NCs with the same ligands.
- Samples, SI pp. 2-3: APS 11-ID-B: PbS 5.9±0.4 nm, 21 mg/mL, 0, 15, 30 mM salt, 59 keV, 178 mm, at least 6 × 3 min. NSLS-II 28-ID-1: PbS 5.8±0.5 nm and CdSe 5.0±0.7 nm, 15 mg/mL, 74 keV, 201 mm; stock 0.16 M salt.
- Abstract and conclusion name PbS NCs; the conclusion also names CdSe NCs.
- Data shown: Figs. 1, 2 APS 0 mM PbS; Fig. S3 all sets.
- Processing: pyFAI/PDFStream (APS), GSAS-II (NSLS-II), xPDFsuite; empty tube subtracted; bulk PbS PDF morphed (scale, stretch, smear, radius) and subtracted; solvent PDF morphed (scale, stretch, smear) and subtracted.
- Model: 25 × 25 bins of single ion over a PbS slab, 6,250 orientations; 80 ligands on (111) facets from the 90th percentile region; PdfFit; calculated curve stretched below 4.5 Å in Fig. S4e; scored by PCC over 3-8 Å.
- Not stated: Qmin and Qmax; termination or damping treatment of the bulk model; fit ranges and residual values of the morphs; whether PCC 0.66 and 0.75 are computed before or after the stretch below 4.5 Å; uncertainty of the cosine-fit period; number of independent preparations.

## 5. Supplementary material

Ancillary file PDF_Paper_SI.pdf (15 pages), obtained and read. All cited items (S1-S8, Table S1) present.

## 6. Data and code availability

No statement found in the paper or SI.

## 7. Headline claims

1. ddPDFs show a ~3 Å oscillation extending ~10 Å (abstract; tier 2).
2. Ligands are aligned ~radially, suggesting bidentate binding (abstract; tier 2).
3. The oscillatory signal is dominated by NC-Pb to ligand-Sn correlations (abstract; tier 2).
4. A Pt-atom model confirms the period originates from the NC lattice constant (abstract, title; tier 2).
5. Lattice periodicity merits consideration when interpreting ddPDFs (abstract; tier 1).

## 8. Open questions

- Q-1 (pp. 2, 5): Does the fitted period (about 2.75 Å from Fig. 1c) agree with the (111) spacing of 3.4 Å?
- Q-2 (SI p. 12): Why is the fitted core-envelope radius about half the SAXS radius?
- Q-3 (pp. 3-4): Do the models agree with the data outside the 3-8 Å window used to select them?
- Q-4 (p. 3; SI p. 9): Is the ligand-surface distance bounded from above, given that the preferred region touches the search limit?
- Q-5 (p. 3; SI p. 9): How does "tilt ≲25°" follow from a 90th percentile region reaching about 40°?
- Q-6 (p. 3): What residual does core subtraction leave, with no ligand-free or powder control?
- Q-7 (p. 5): Is CdSe ligand grafting density lower, as suggested?
- Q-8 (p. 5): Is the CdSe control like for like (beamline, concentration, size)?
- Q-9 (SI p. 6): SI text refers to an 80th percentile model not shown in Fig. S6; "(Å)" for 5 Å is missing its number (SI p. 6).
- Q-10 (p. 2): Is ref. 14, cited here, retracted?
