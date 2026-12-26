# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used in the paper: pulsed zero-field 139La NQR (new data); numerical diagonalisation of the I = 7/2 Hamiltonian with quadrupole and Zeeman terms (new simulations); 57Fe Mössbauer hyperfine field vs temperature with an order-parameter fit (two new points, the rest reused). Ad hoc items were written for NQR and for the Mössbauer order-parameter fit; the simulation is covered by the NQR items.

### Core cards (all apply except where noted)

- P-1 (C-AVAILABILITY 1) Are data for the main results available and is their location stated? Applies: whole paper. The paper has no availability statement.
- P-2 (C-AVAILABILITY 2) Is the analysis described well enough to repeat it? Applies: Sec. III–IV.
- P-3 (C-UNCERTAINTY 1) Does each headline quantity carry an uncertainty, and how was it obtained? Applies: B(0) = 1.127(10) T; α, β, Tc; peak positions.
- P-4 (C-UNCERTAINTY 2) Are uncertainties propagated into derived quantities (B from line shift, γ, νQ)? Applies: p. 3–4.
- P-5 (C-UNCERTAINTY 3) Is the calibration of each instrument described (frequency scale, temperature)? Applies: Sec. III.
- P-6 (C-CONTROLS 1) Is there a control in which the effect should be absent? Applies: spectra at 100.4 K above TN.
- P-7 (C-CONTROLS 2) Protection against expectation (blinding, order): dropped as not applicable to a spectroscopic measurement on one material; the model was fixed in advance by [9].
- P-8 (C-CONTROLS 3) Is every ordinary alternative to the headline interpretation tested by a measurement? Applies: EFG change, impurity phase, other magnetic structures.
- P-9 (C-PROCESSING 1) Is each processing step described (Gaussian apodization, windowing, offsets, I·T scaling)? Applies: Sec. III, Fig. 3.
- P-10 (C-PROCESSING 2) Is unprocessed data shown or available? Applies: Fig. 3.
- P-11 (C-PROCESSING 3) Do the features survive reasonable processing choices? Applies: peak positions and intensities.
- P-12 (C-EVIDENCE 1) Tier-3 claims: none in this paper; the question is answered by "not applicable", but the evidence for the tier-2 headline claims is judged against it.
- P-13 (C-EVIDENCE 2) Does more than one independent measurement support each headline claim? Applies: two-site model (NQR, NMR [9], Mössbauer [9], neutron [16]).
- P-14 (C-EVIDENCE 3) Does each conclusion in the abstract and final section match a result in the body? Applies: abstract; Summary, p. 4–5.
- P-15 (C-EVIDENCE 4) Is any value beyond an established limit or far from reference values? Applies: B = 1.127 T at La, γ = 6.06 MHz/T, β, α.
- P-16 (C-CONSISTENCY 1) Same samples and values everywhere? Applies: abstract vs methods vs figures (frequency and temperature ranges; "dipolar" vs "transferred" fields).
- P-17 (C-CONSISTENCY 2) Can derived numbers be recomputed? Applies: line positions from B(T) and νQ; B(0) from the highest line; limits from the simulation.
- P-18 (C-CONSISTENCY 3) Do figures show what the text says? Applies: Fig. 3 (spacing νQ, temperature independence of La 1), Fig. 4.
- P-19 (C-CONSISTENCY 4) Separate measurements, separate data? Applies: spectra at different temperatures in Fig. 3.
- P-20 (C-STATISTICS 1) Sample size and unit of replication: how many independent samples? Applies: one batch of polycrystalline material.
- P-21 (C-STATISTICS 2) Effect sizes with uncertainties instead of thresholds. Applies: spacing and shift values.
- P-22 (C-STATISTICS 3) Analysis choices disclosed (which spectra shown, frequency windows scanned)? Applies: Fig. 3.
- P-23 (C-STATISTICS 4) Does scatter fit the measurement (noise on baselines, peak widths)? Applies: Fig. 3.

### Ad hoc items

- P-24 (ad hoc, NQR) In zero-field NQR of a spin I = 7/2 nucleus with axial symmetry (η = 0), are all observed lines within the allowed set {νQ, 2νQ, 3νQ} unless an additional interaction is present, and does a Zeeman field parallel to V_zz give an equidistant ladder of spacing νQ? Applies: the lines at 13.1 and 16.2 MHz. Benchmark: C-003 (Hussain [17], for the NQR line set), C-001 (Günther [9], for the Hamiltonian and parameters η = 0, νQ = 3.1 MHz). Both are opened sources in this run.
- P-25 (ad hoc, NQR) Is the intensity of each line corrected for the frequency dependence of the excitation and detection chain (Q of the LC circuit, ω² factors, T dependence) before intensities are compared between lines or temperatures? Applies: "considerably reduced in intensity", I·T axis. Benchmark: none of the opened sources states a procedure; unverified judgement.
- P-26 (ad hoc, NQR) Is the frequency resolution (step, window, apodization) stated and used to bound the claims on constancy of a line position? Applies: "temperature independent within the frequency resolution". Benchmark: C-003 (Hussain [17] states its La 1 line is constant "within a few per mil").
- P-27 (ad hoc, NQR) Are the magnetic structures that predict one, two or no La site tested against the spectra, and is the field at La attributed to dipolar or transferred coupling by calculation? Applies: Sec. IV. Benchmark: C-001 (Günther [9] calculates dipolar couplings for three models), C-002 (McCabe [16] states collinear and 2-k models fit powder diffraction equally well).
- P-28 (ad hoc, Mössbauer fit) For a phenomenological order-parameter fit, are the fit statistics (reduced χ²), the data range and the data source stated, and is the exponent α a physically interpretable quantity in a gapped antiferromagnet? Applies: Fig. 5. Benchmark: C-001 (Günther [9] gap 55 K, fit above 0.6 TN). Unverified judgement for the interpretation of α.

Dropped: P-7 as stated. No user concerns (standard review).

## Part B: Reference triage

Record checks used the DOI or an identifier-free bibliographic search on Crossref (records only) and arXiv; the paper's reference list has no DOIs.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [9] Günther et al., PRB 90, 184408 (2014) | basis of the model (two sites, fields, structure), source of numbers (νQ, 35 mT, factor 30, Mössbauer data in Fig. 5) | p. 1–2, 4–5, Fig. 2, 3, 5 | matches (Crossref DOI 10.1103/PhysRevB.90.184408; arXiv:1404.0249) | none found | high |
| [17] Hussain et al., PRB 103, L081105 (2021) | comparison/benchmark; the result the paper disputes | p. 2–4, Fig. 3 | matches (Crossref; arXiv:2010.00968; the arXiv v1 title differs: "…nematic fluctuations") | none found | high |
| [16] McCabe et al., PRB 89, 100402 (2014) | one of two supports of the structure in Fig. 2 | p. 1–2, 4–5, Fig. 2 | matches (Crossref; arXiv:1402.2684) | none found | high |
| [12] Free and Evans, PRB 81, 214433 (2010) | one of several supports (TN; earlier collinear order) | p. 1 | matches (Crossref) | none found | medium |
| [14] Landsgesell et al., JPCM 25, 086004 (2013) | support for "earlier neutron diffraction studies … collinear" | p. 1 | matches (Crossref); the title is La2O3FeMnSe2, not the pure Fe compound | none found | medium |
| [11] Ni et al., PRB 82, 214419 (2010) | one of several supports for TN = 90 K | p. 1 | matches (Crossref DOI 10.1103/PhysRevB.82.214419, found after the bibliographic search failed; the title concerns La2O3Mn2Se2) | none found | low |
| [13] Lei et al., PRB 86, 125122 (2012) | one of several supports for TN | p. 1 | matches (Crossref DOI 10.1103/PhysRevB.86.125122, found by DOI after the bibliographic search failed) | none found | low |
| [8] Wei et al. PRM 9, 024402 (2025) | background (Mn analogue altermagnet) | p. 1 | matches (Crossref) | none found | low |
| [7] Jiang et al., Nat. Phys. 21, 754 (2025) | background | p. 1 | matches (Crossref) | none found | low |
| [18] Freelon et al., npj Quantum Mater. 6 (2021) | background (orthorhombicity) | p. 2 | matches (Crossref) | none found | low |
| [19] Yang et al., Nat. Commun. 14, 2260 (2023) | background (pressure transition) | p. 2 | matches (Crossref) | none found | low |
| [10] Momma and Izumi, J. Appl. Cryst. 44, 1272 (2011) | tool (figure) | Fig. 1 | matches (Crossref) | none found | low |

Background, low priority, one line: [1]–[6], [15] (ChemInform record of the JACS paper found; the JACS record itself was not looked up) — none showed a mismatch or a notice among those checked; [1]–[6] were not looked up (no identifier in the paper).

Incomplete or placeholder citations: none found. The Fig. 2 caption credits Hussain et al. [17] with the La 1 and La 2 labelling "consistent with" [9]; Fig. 2's field directions are Günther's.

Relevant work not cited: none that I can name from sources opened in this run.
