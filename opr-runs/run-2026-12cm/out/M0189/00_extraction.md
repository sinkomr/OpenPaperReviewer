# Extraction

## 1. Bibliographic header

- Title: Nuclear-Magnetic Interference Identifies Altermagnets and Electronic Band Symmetry
- Authors (as printed): Sijie Xu, Xizhi Fu, Yuan Fang, Navid Qureshi, Han Wang, Zehao Wang, Tingjun Zhang, Yan Wu, Masaaki Matsuda, Chenyang Jiang, Qimiao Si, Junwei Liu, Pengcheng Dai, Tong Chen
- Server and identifier: arXiv:2612.21177v1 [cond-mat.mtrl-sci], dated 13 Dec 2026; 14 pages, 4 figures, 1 table
- Version reviewed: v1. Publicly available: yes
- Notices: the arXiv abstract page (https://arxiv.org/abs/2612.21177v1), fetched in this run, shows no withdrawal or correction and lists no ancillary files.

## 2. Abstract (verbatim; the listing gives the same text)

Altermagnets are compensated collinear magnets whose opposite-spin sublattices are related by crystal rotation or mirror
rather than by inversion or translation, giving rise to a characteristic spin-momentum-locking pattern in electronic bands with
symmetry-enforced nodal planes. Identifying altermagnetism experimentally has relied on material-specific signatures, and the
symmetry of the band splitting has been resolved mainly by photoemission spectroscopy, which probes electronic states near
the surface. Here we establish the nuclear-magnetic interference (NMI), which encodes the relative phase between the nuclear
and magnetic structure factors, as a general bulk probe for identifying altermagnets and determining the symmetry of their spin
splitting. On a domain-engineered single crystal of altermagnetic α-MnTe (95-97% single-domain population), spherical neutron
polarimetry determines the complete complex NMI, which is purely real, a phase forbidden in conventional antiferromagnets
that are symmetric under translation or inversion combined with time reversal. Half-polarized neutron diffraction at 125 Bragg
reflections maps the projected NMI in three dimensions. Because the NMI and the nonrelativistic spin splitting obey the same
sublattice-exchange symmetry, the nodal planes of the map contain every symmetry-enforced spin-degenerate plane of the
electronic bands, a correspondence that calculations confirm for four further altermagnets, metallic and insulating.

## 3. Figures, tables, equations

- Fig. 1 (p. 11): a,b structure and domains; c DFT bands of MnTe without SOC; d Brillouin zone with nodal planes; e,f schematics; g NM* in the complex plane (schematic points); h calculated Re(NM*) map of domain d1.
- Fig. 2 (p. 12): a SNP geometry; b six domains with calculated matrices at (101) as colour circles; c measured matrices (colour circles) after FC along +c and -c and after ZFC; d4 97(1)%, 60(1)%; d1 95(1)%, 58(1)%.
- Fig. 3 (p. 13): a HPND geometry, incident polarization +/- z. b rocking scans at (1-11): I+ peak about 1950 +/- 60, I- about 480 +/- 30, baseline about 35 (arb. u., read at 700 dpi). c I_obs against I_calc for all measured reflections: at I_calc = 0, I_obs from about -45 to +45; at I_calc about +130, I_obs about 100 and 210; at about -135, I_obs about -85 and -155 (+/- 5). d,e observed and calculated projected maps in the low-l region. In e, positions along the h axis (k = 0) and at (-h,0) carry crosses; in d, spheres of either colour appear at several of these positions. Many large spheres of e at k > 0 have no counterpart in d.
- Fig. 4 (p. 14): structures, calculated Re(NM*) maps and DFT bands for CrSb, MnF2, alpha-Fe2O3, CuFeS2.
- Table 1 (p. 10), (101), 300 K, flipping-ratio corrected. Rows Pxx Pxy Pxz Pyx Pyy Pyz Pzx Pzy Pzz.
  - FC (+c): 0.789(5), 0.499(6), 0.023(7), -0.025(7), 1.001(3), 0.022(6), -0.013(6), 0.493(6), 0.843(5)
  - ZFC: 0.787(4), 0.091(6), 0.010(6), -0.011(7), 0.946(3), 0.027(7), 0.001(6), 0.119(6), 0.868(4)
  - calculated d1/d4: 0.849, -/+0.528, 0, 0, 1.000, 0, 0, -/+0.528, 0.849 (moment 1.47 muB at 300 K)
- Eqs. (1)-(3) structure factors and M_perp; (4)-(5) symmetry relations; (6)-(8) polarization matrix; (9)-(10) HPND; (11) Re(NM*) ~ (-1)^((l+1)/2) sin[2 pi (h+2k)/3], l odd; (12)-(13) NMI and band symmetry; (14) MnF2.

## 4. Methods

- Sample: one alpha-MnTe crystal, flux grown, same batch as ref. 38; cuboid 2 x 4 x 5 mm3 with faces normal to [010]; misorientation < 0.5 deg (p. 6). Every list of samples in the paper names this one crystal; Table 1 and Figs. 2-3 show its data. CrSb, MnF2, alpha-Fe2O3, CuFeS2 are calculations only.
- Domain preparation: uniaxial pressure along [010] in a clamp cell; 0.4 T along c, heated above 350 K, cooled to 300 K (p. 6). ZFC from 315 K (p. 4).
- SNP: PHiTPAD on HB-1, 13.5 meV, (h0l) plane, one reflection (101), 300 K, flipping-ratio corrected (p. 6).
- HPND: HB-3A, 1.533 A, Si(220), beam polarization 95%, four-circle goniometer, 125 reflections, 5 K, data not corrected for polarization (pp. 4-6).
- DFT: Quantum ESPRESSO 7.4.1, PBE, PAW, U = 4 eV on Mn and Fe (oxide), no SOC (p. 6).
- Calculated observables: Eqs. (1)-(10) with NIST values, cross-checked with Mag2Pol (p. 5).
- Not stated: pressure value; flipping ratios; counting times; which four matrices or averages give the -c result; crystal orientation relative to the vertical axis for each HPND reflection; whether the crystal stayed in the pressure cell on HB-3A; HPND domain population; magnetic moment and form factor used at 5 K; Debye-Waller factors; scale factor in Fig. 3c; meaning of the crosses in Figs. 1h, 3d, 3e; structural parameters, k meshes and cutoffs for DFT.

## 5. Supplementary material

None supplied and none referred to. No arXiv ancillary files.

## 6. Data and code availability

No statement in the paper.

## 7. Headline claims

1. NMI is a general bulk probe that identifies altermagnets and determines the symmetry of the spin splitting (Abstract; p. 2). Tier 3.
2. A nonzero Re(NM*) is a fingerprint of altermagnetism: real part only in altermagnets (pp. 3, 5; Results and Discussion, supporting claim 1; registered as non-headline after Phase 3 review of the abstract wording). Tier 2.
3. SNP determines the complete complex NMI of alpha-MnTe, purely real (Abstract; p. 4). Tier 2.
4. HPND at 125 reflections maps the projected NMI in three dimensions (Abstract). Tier 2.
5. The nodal planes of the map contain every symmetry-enforced spin-degenerate plane (Abstract; p. 5). Tier 2.
6. Calculations confirm the correspondence for four further altermagnets (Abstract; p. 5). Tier 1.

## 8. Open questions

- Q-1 (p. 3): Is every compensated collinear magnet without PT and tT symmetry an altermagnet?
- Q-2 (p. 10): Why do Pxx and Pzz differ (0.789, 0.843) when Eq. (8) makes them equal?
- Q-3 (p. 10): Why is Pyy = 0.946(3) after ZFC when a d1/d4 mixture requires 1?
- Q-4 (p. 4): Where are the matrix elements behind the 95(1)% d1 value?
- Q-5 (pp. 4, 13): Can the asymmetry at (1-11) be reached with the stated geometry?
- Q-6 (p. 13): Why do reflections with I_calc = 0 show differences in Fig. 3c,d?
- Q-7 (p. 4): Are the nodal planes of the projected map only those of Re(NM*), given that the projection factor vanishes on (h0l)?
- Q-8 (p. 4): Where are the even-l data?
- Q-9 (p. 4): Was the domain population on HB-3A at 5 K checked?
- Q-10 (p. 5): Can domains be imbalanced in altermagnets without a weak ferromagnetic moment?
- Q-11 (p. 6): Where are the data?
