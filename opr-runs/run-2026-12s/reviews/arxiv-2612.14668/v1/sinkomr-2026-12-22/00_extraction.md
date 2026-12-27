# Extraction

## 1. Bibliographic header

- Title: Phase-inversion Duality in the Percolating Metal-Insulator Transition of a Correlated Oxide
- Authors (as printed): Rivu Parvez, Aniket Bajaj, Anudeep Tullibilli, Pavan Nukala, Bhavtosh Bansal
- Server / identifier: arXiv:2612.14668v1 (cond-mat.str-el), submitted 7 Dec 2026; paper dated 10 Dec 2026. Public.
- Related DOI on the listing: 10.1103/xjtt-xqtw. The publisher page returned HTTP 403, so it was not read.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2612.14668v1). No ancillary files are listed.
- Text addressed to a reviewer or AI system: none found.

## 2. Abstract (verbatim, from the PDF; the listing carries the same text)

"Correlation-driven metal-insulator transitions in metal oxides have been studied for decades. Typically, the resistance across the hysteretic transition changes by orders of magnitude within a narrow temperature window. Here, the insulating and the metallic phases coexist, with the metallic fraction continuously increasing as the temperature is raised. We have studied percolation in thin film VO2 across this transition, monitoring both the sample resistance and the metallic phase fraction. The nucleation pathways are sensitive to the temperature sweep rate with hysteresis in the conductivity versus the phase fraction plots measured during heating and cooling. These plots show a clear manifestation of the duality of the two-dimensional conductivity on account of their high symmetry. The cooling (metal-insulator) and the heating (insulator-metal) transitions show Keller-Dykhne-Mendelson phase-inversion relationship, as if occurring on Sykes-Essam matching lattices. The Efros-Shklovskii-Straley scaling collapse of the data indicates a critical percolative transition, despite the hysteresis. The experiments are reproduced with simulations of a square lattice resistor network with correlated disorder. Our work highlights how the ill-understood spinodal nucleation can be connected to correlated percolation and is a step toward elucidating the percolative conduction in neuromorphic Mott switching devices."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): (a) R(T) at 1, 7, 15 K/min, 330-375 K; R about 4e4 ohm at 330 K, 17 ohm at 375 K. (b) normalized reflectivity at 521 nm, 1 at 330 K, 0 at 375 K. (c-e) normalized conductivity vs p with GEM fits.
  - Read from the panels rendered at 900 dpi (reading uncertainty about ±0.15 K). Temperature at R = 300 ohm, heating/cooling: 1 K/min 353.3/346.0 K; 7 K/min 353.8/345.7 K; 15 K/min 354.4/345.1 K. Loop widths 7.3, 8.1, 9.3 K.
  - Temperature at normalized reflectivity 0.5, heating/cooling: 1 K/min 352.0/345.1; 7 K/min 352.3/345.3; 15 K/min 352.4/345.0 K. Loop widths 6.9, 7.0, 7.4 K.
- Fig. 2 (p. 2): (a) sigma(p) at 1, 3, 5, 7, 10, 13, 15 K/min, both branches, and the product sigma_heat(p) sigma_cool(1-p), which lies between about 4e-4 and 6e-4. (b) thresholds from sigma = sqrt(h) (stars) and from GEM (circles): pc1 0.49 -> 0.41, pc2 0.52 -> 0.58, pc1+pc2 = 0.99-1.01 (reading ±0.005). GEM values 0.48 -> 0.375 and, fixed by construction, pc2 = 1 - pc1.
- Fig. 3 (p. 3): sigma h^(-t/(t+s)) vs (p-pc) h^(-1/(t+s)), t = s = 1.3; main panel x in [-1,1], y about 0.5 to 1.9; inset full range, curves fan out at |x| of a few and more.
- Fig. 4 (p. 4): (a) 1 K/min data vs uncorrelated 40x40 network (mismatch away from p = 0.5). (b) trial-and-error simulation matched to the data, with snapshots. (c) number of clusters; heating peak about 27 near p = 0.28, cooling peak about 23 near p = 0.70.
- Eq. 1 (p. 2): McLachlan GEM. Eq. 2 (p. 2): sigma_heat(p,h) sigma_cool(1-p,h) ≈ h.
- Fig. EM1 (p. 8): four lock-ins, reference about 9 Hz, 521 nm LED, two photodiodes. Fig. EM2 (p. 9): 100x100 network with circular correlated patches, r = 0.625-2.0.
- Figs. S1-S3 (p. 10): XRD, rocking curve (FWHM about 0.08 deg), AFM (rms about 4 nm). Fig. S4-S5 (p. 12): four-contact network, comparison with Kirkpatrick data. Fig. S6-S8 (p. 13): matched simulations, finite size, cluster numbers. Fig. S9 (p. 14): about 100 nm film at 2 K/min; heating and cooling nearly overlap; GEM t = 0.78, pc = 0.8875.
- Table S1 (p. 16): magnet-percolation analogy.

## 4. Methods

- Samples: about 40 nm VO2 (020) on Al2O3 (0006) by PLD (248 nm, 1.2 J/cm2, 3 Hz, 600 C, 1e-2 mbar O2, V2O5 target); one about 100 nm film (Fig. S9). Number of 40 nm samples measured: not stated; the figures appear to show one.
- Transport: four-probe van der Pauw, lock-ins at about 9 Hz, 100 Mohm preamplifier, 5.2 kohm current-sense resistor. Cryostat ±10 mK, ramps up to 20 K/min.
- Optics: 521 nm LED, sample and reference photodiodes, lock-in.
- Processing: p from reflectivity scaled to 0 and 1 at the ends of the loop; sigma normalized to the metallic value; h taken as temperature independent.
- Analysis: GEM fit (t = 2.25 global, pc per rate); pc from sigma = sqrt(h); scaling with t = s = 1.3.
- Simulation: resistor networks, MATLAB sparse solver, patch radius 1.5, accept if within 3-5% of data; 40x40; run counts "≳100", 61/70 (7 K/min), 46/67 (15 K/min).
- Unstated: lock-in time constants and filter settings; time alignment between resistance and reflectivity channels; position and size of optical spot relative to contacts; thermometer position; validity of linear reflectivity-to-p mapping; repeat cycles and number of samples; uncertainties on pc, t, h; fit residuals.

## 5. Supplementary material

Included in the file (End Matter pp. 8-9, Supplemental Material pp. 10-16). No missing supplementary item found.

## 6. Data and code availability

Data "openly available at Zenodo (https://doi.org/10.5281/zenodo.24921672)". zenodo.org was blocked by this session's network settings, so the deposit was not opened. No code statement.

## 7. Headline claims

1. Sweep-rate dependent hysteresis in sigma(p) (abstract) - tier 2.
2. Rate dependence reflects changing nucleation pathways (abstract, p. 2) - tier 3.
3. Eq. 2 holds between heating and cooling (abstract, p. 2) - tier 2.
4. Heating and cooling pass through statistically equivalent, phase-interchanged microstructures (p. 3) - tier 3.
5. Transitions occur on phase-interchanged dual (matching) lattices (abstract, p. 3) - tier 3.
6. Scaling collapse (abstract, Fig. 3) - tier 2.
7. Collapse indicates a critical percolative transition (abstract) - tier 3.
8. Collapse rules out first-order percolation (p. 5) - tier 3.
9. Experiments reproduced by correlated-disorder network simulation (abstract) - tier 2.
10. Manifestations of percolation-theory results in correlated percolation across the VO2 transition (p. 4) - tier 3.

## 8. Open questions

- Q-1 Are the resistance and reflectivity channels aligned in time, given that the R(T) loop widens with sweep rate much more than the reflectivity loop? (Fig. 1a,b, p. 2)
- Q-2 How linear is 521 nm reflectivity in metallic fraction for this film? (p. 2)
- Q-3 Why does a thicker film give pc = 0.89? (p. 14)
- Q-4 Is the sum pc1 + pc2 = 1 independent of Eq. 2? (p. 3)
- Q-5 With h nearly constant, what does the collapse test? (Fig. 3)
- Q-6 How do t = 2.25 (GEM) and t = 1.3 (scaling) fit together? (pp. 2-3)
- Q-7 How much does h vary over 330-374 K? (p. 2)
- Q-8 Does the two-dimensional Bruggeman formula really lack the symmetry? (p. 2)
- Q-9 Are refs [37] and [39] the same entry? (p. 7: yes, identical)
