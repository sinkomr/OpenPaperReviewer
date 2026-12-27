# Group B: Force constants from the harmonic model

### B-01: The harmonic effective-mass estimate

**Check.** The model sets ωi² = ki/Mi with Mi the displacement-weighted mean mass, so "ki" is ωi²Mi: an index of how much of the frequency is not explained by mass for an assumed eigenvector. It is not the force constant of a named bond or of any lattice-dynamical model, and it contains no information beyond the frequencies and the assumed mass weights. As a relative index it is legitimate and its use is standard in a crude form; the paper says (p. 10) that the trends are "model-dependent variations in the estimated vibrational stiffness rather than direct evidence of individual bond strengthening or weakening". The abstract and conclusion do not carry that qualification. Benchmark for a proper treatment: force constants fitted to a phonon density of states [13] (unverified, C-001). (P-2, P-28)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7 and p. 10
- **Would settle it:** the same analysis for the eigenvectors from a lattice-dynamics calculation for each composition.
- **Summary:** A valid scaling index; not a bond force constant, as the paper itself says on p. 10.

### B-02: Sb2Te3 A1g vectors for the whole series

**Claim (verbatim).** "displacement vectors for … were used to approximate the whole concentration series [29]" (p. 7–8)

**Internal evidence.** The vectors are not given. I inverted Fig. 2 to find the cation share a of the effective mass, M = a·m(cation) + (1 − a)·m(Te): A1g2 at x = 1 gives a ≈ 0.61, and A1g1 gives a ≈ 0.39, so the paper evidently used non-equal weights for the A1g modes, but these numbers are my inference, not the paper's. The Eg modes use equal displacement and reproduce Fig. 2 (Eg2 at x = 1: 0.893 recomputed, 0.894 read from Fig. 2). The paper's own schematic (Fig. 1, from [25]) shows Bi2Te3-type motion. The paper concedes that eigenvector changes upon alloying are not considered (p. 10).

**Literature.** The cited reference [29] is titled "Ultrafast measurements of mode-specific deformation potentials of Bi2Te3 and Bi2Se3". Verification (Phase 7): I opened its arXiv preprint (arXiv:2307.12132, full text; C-007). Its Table II gives normalized A1g eigenvectors for Bi2Te3 (from X-ray diffraction: A1g(1) Bi 0.44, Te 0.56; A1g(2) Bi 0.56, Te 0.44) and for Bi2Se3 (from DFT) only; the string "Sb" occurs only in its reference list. It gives no Sb2Te3 vectors, so it does not contain what the paper cites it for. (The earlier draft of this review said the source could not be opened; that statement is replaced.) If Table II values are the cation and anion weights in M (my assumption, not stated by either paper), the Bi2Te3 weights give x = 1 indices of 0.95 for A1g1 and 1.09 for A1g2 (my calculation from Fig. 1b), against 0.976 and 1.065 plotted: the same range, not the paper's numbers, and not a test of them.

**Alternatives.** Bi2Te3-type vectors, composition-dependent vectors, or vectors from a virtual-crystal calculation, each of which changes the A1g force constants (sensitivity in B-05). The paper tests none.

**Standard practice.** A method that depends on eigenvectors should state them and test the dependence (P-28).

**Strongest reading.** The paper applied one set of A1g weights, fixed for all x, and reports the result as an index. The adequacy of the choice is asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7–8, p. 10, Fig. 2; C-007
- **Would settle it:** the numerical vectors, and Fig. 2 recomputed for Bi2Te3 vectors and for vectors from a calculation at each x.
- **Summary:** The A1g vectors that decide the A1g2 result are unnumbered, untested and not in the cited source, which gives Bi2Te3 and Bi2Se3 vectors only.

### B-03: Eg1 and A1g1 constant

**Claim (verbatim).** "remain practically constant, taking into account the approximate nature of the calculations, throughout the compositional range." (p. 8)

**Internal evidence.** Fig. 2 shows A1g1 between 0.963 and 0.994 for x = 0.2–1.0 and Eg1 at 0.977 (x = 0.2) and 0.970 (x = 1.0): a spread of about 3 %, small for the 2 cm⁻¹ resolution (A1g1 at 65 cm⁻¹: 1 cm⁻¹ shifts k by 3 %). Two limits: Eg1 is plotted at two compositions only (A-02); and the A1g1 constancy depends on the A1g weight used. Using equal displacement for A1g1 gives 0.92 at x = 1, an 8 % decrease (my calculation from Fig. 1b); the plotted 0.976 requires a ≈ 0.39.

**Literature.** Compared with [13] in B-07.

**Alternatives.** Mass-only scaling is built into the model, so constancy means "frequency follows the assumed mass".

**Standard practice.** No uncertainties are drawn (P-3, P-4).

**Strongest reading.** Under the stated vector choices, A1g1 and Eg1 indices vary by less than about 4 % in the compositions plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 2, Fig. 1a
- **Would settle it:** Eg1 frequencies for all compositions and an uncertainty band on Fig. 2.
- **Summary:** Holds within about 4 % for the chosen vectors; Eg1 has two plotted compositions only.

### B-04: Eg2 softening of about 10 %

**Claim (verbatim).** "strongly and monotonically decreases by ∼10%" (p. 8–9; the Eg2 force constant, "with increasing Sb concentration between x=0 to 1")

**Internal evidence.** Fig. 2: 0.965, 0.93, 0.909, 0.907, 0.896, 0.894 for x = 0.2 … 1.0, monotonic, ending 10.6 % below 1. My recomputation from Fig. 1b with equal displacement gives 0.893 at x = 1.0, so Fig. 2 is reproducible. The index falls because the frequency rises (10 %) less than the mass argument predicts (mass-only would give 1.16). The sign depends on the assumed weights: from the same recomputation the index is flat at a ≈ 0.30 cation share and rises for smaller shares. With equal displacement the sign is decrease. The paper says "∼10 %" and the abstract says "profound softening", a strong word for a 10 % model-dependent index without uncertainties.

**Literature.** Bessas et al. [13] find a softening of the Sb–Te force constant (about 20 % per the paper) above 100 cm⁻¹ (C-001, abstract-level, unverified).

**Alternatives.** Eigenvector change on alloying (acknowledged by the paper).

**Standard practice.** P-3, P-4.

**Strongest reading.** For equal cation and anion displacement the Eg2 index decreases monotonically by about 10 % from Bi2Te3 to Sb2Te3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. 1b
- **Would settle it:** a lattice-dynamics eigenvector for Eg2 at each x.
- **Summary:** About 10 % decrease holds under equal displacement; "strongly/profound" overstates a model-dependent index.

### B-05: A1g2 stiffening with maximum near x = 0.7

**Claim (verbatim).** "the higher-frequency … mode shows a distinctly different non-monotonic evolution, with an initial sharp increase, reaching a maximum near x=0.7, followed by a slight decrease." (p. 9)

**Internal evidence.** Fig. 2 (A1g2): 1.09, 1.10, 1.113, 1.088, 1.073, 1.065 at x = 0.2, 0.5, 0.7, 0.8, 0.9, 1.0. Three questions. (i) Size of the rise: 6.5–11 % above Bi2Te3. (ii) Is the maximum resolved? The peak is above its neighbours by 1.4 % (x = 0.5) and 2.3 % (x = 0.8). A ± 2 cm⁻¹ error in the A1g2 position at x = 0.7 changes the index by ± 2.5 % (my calculation, k ∝ ω²). The paper's own two ambient values for this band at x = 0.7 differ by 2.2 cm⁻¹ (157.1 from Fig. 1b, 159.3 from the ambient point of Fig. 4b, 159.2 in Table I). The A1g2 band is weak and noisy at x = 0.2–0.8 (Fig. 1a, Fig. 3a). So the maximum is not resolved. Phase 7 check: with cation share a = 0.61 and the Fig. 1b frequencies, the A1g2 index at x = 0.2, 0.5, 0.7, 0.8, 0.9, 1.0 is 1.093, 1.100, 1.087, 1.092, 1.078, 1.067, and x = 0.7 is not a maximum; using 159.2 cm⁻¹ (Table I, the ambient point of Fig. 4b) for x = 0.7 and Fig. 1b elsewhere gives 1.089, 1.100, 1.117, 1.092, 1.078, 1.067, which matches Fig. 2 (1.09, 1.10, 1.113, 1.088, 1.073, 1.065) to a root-mean-square difference of 0.003. So the plotted maximum appears to depend on using 159.2 rather than 157.1 cm⁻¹ for x = 0.7, a 2.1 cm⁻¹ choice (my inference from the recomputation; the paper does not say which value entered Fig. 2). (iii) Is the sign of the rise secure? Using the same peak frequencies with a cation share a of the effective mass, the x = 1 index k(1)/k(0) is 1.52 at a = 0, 1.13 at 0.5, 1.07 at 0.61, 1.00 at 0.74 and 0.89 at a = 1 (my calculation from Fig. 1b, masses 208.98, 121.76, 127.60). So the "stiffening" requires a cation share below about 0.74 for the whole series; the paper's Sb2Te3 vector (inferred a ≈ 0.61) lies on the stiffening side but not by a large margin.

**Literature.** The paper compares with the roughly 20 % Sb–Te softening of [13] (C-001) and calls the A1g2 trend "exactly the opposite". No cited work reports the A1g2 vector for the alloys.

**Alternatives.** An artefact of the assumed vector (above); peak-position uncertainty on a broad, noisy band; overlap with the Te impurity band near 140 cm⁻¹ (Fig. 1a); real bonding changes (the paper's reading, untested).

**Standard practice.** Uncertainties on frequencies and on the index, and a vector-sensitivity test (P-3, P-4, P-11, P-25, P-28). None given.

**Strongest reading.** With the Sb2Te3 A1g2 weights, the A1g2 index is 7–11 % above the Bi2Te3 value for x ≥ 0.2; whether it has a maximum near x = 0.7 is not resolved, and the sign of the change depends on the assumed weights.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 2, Fig. 1b, Fig. 4b, Table I, p. 10
- **Would settle it:** fitted A1g2 positions with uncertainties, and the index recomputed with calculated eigenvectors at each x.
- **Summary:** A1g2 index is above Bi2Te3's under the chosen vector; the x = 0.7 maximum is within peak-position error and the sign depends on the vector.

### B-06: Agreement of Eg2 softening with [13]

**Check.** Fig. 2 gives about 10 % softening for Eg2; the paper quotes about 20 % for the Sb force constant relative to Bi from [13] and says this "well explains" it. The directions agree. The sizes differ by a factor of two, and [13] describes a force constant of the Sb–Te bond fitted to the whole density of states above 100 cm⁻¹, whereas Eg2 here is one zone-centre mode of an alloy; "well explains" is qualitative. [13] could not be opened (C-001: record confirmed, content unverified), so the comparison rests on the paper's account. (P-28)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 10, Fig. 2; C-001
- **Would settle it:** the force constants of [13] applied to the Raman frequencies, side by side with Fig. 2.
- **Summary:** Same direction as [13], half the size; "well explains" is qualitative.

### B-07: Agreement for the low modes "strengthens the validity"

**Claim (verbatim).** "our simplified model accurately reproduces an almost concentration-independent force constant for the low frequency … modes (both below 100 cm−1) in full agreement with the comparative study of the PDOS in Ref. [13], further strengthens the qualitative validity of our approach." (p. 10)

**Internal evidence.** The paper states that [13] reproduced the Sb2Te3 density of states below about 100 cm⁻¹ from the Bi2Te3 one by mass scaling (p. 10). The paper's model is mass scaling by construction: a constant index means the frequency follows the assumed mass. So the two agree by construction; this tests the mass scaling for A1g1 and Eg1 and says nothing about the eigenvector assumptions that decide Eg2 and A1g2. The model does not predict anything the mass-only picture does not.

**Literature.** C-001 (unverified content).

**Alternatives.** Agreement is expected for any mass-weighted model.

**Standard practice.** A validation should include a case where the model could fail (P-6).

**Strongest reading.** The model reproduces mass scaling for the low modes, as it must.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Would settle it:** a test against calculated mode frequencies or eigenvectors for a composition not used to set the vectors.
- **Summary:** The agreement is built into the model, so it does not validate the A1g2 and Eg2 results.

### B-08: Sensitivity to local structure

**Check.** The statement is hedged ("may reflect") and rests on [30] (neutron diffraction of bond lengths) and [31] (a thin-film phonon study; the paper's reference list prints "Sb2Te2", the Crossref record reads "Sb2Te3", so this is a misprint in the paper's list), neither of which I could open (C-012, C-014: Crossref records only). No measurement here probes local structure. Because the premise (a real non-monotonic A1g2 index) is itself unresolved (B-05), the interpretation has nothing established to explain. (P-8)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: p. 10 (no local-structure data)
- **Would settle it:** EXAFS or diffraction bond lengths on the same powders, with calculated mode frequencies.
- **Summary:** A hedged suggestion with no test, resting on an unresolved A1g2 trend.

## Group B summary

- Verdicts: 0 Supported, 5 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (B-03, B-05), B-05 (B-08, D-05, D-07)
- Registry changes made in this phase: none
