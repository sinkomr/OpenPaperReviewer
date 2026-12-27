# Group A: Samples and microstructure

Sources opened for this group: C-001 (Ref. [16], arXiv:2309.06385, full text). The SEM images and the grain statistics are not in the paper under review; its captions "Shown in Ref. [18]:" point to a fuel-cell paper, and the text means Ref. [16].

### A-01: A "simple, robust and completely reproducible" route

**Claim (verbatim).** "We developed a simple, robust and completely reproducible route to prepare a set of very good granular superconducting properties of the system samples" (Conclusion, p. 33)

**Internal evidence.** The paper describes the route in prose (pp. 3-6) but with inconsistent or missing parameters: anneal time is "one to two hours" on p. 6 and "48 hours" on p. 33 (A-07); the cooling-rate calculation is not shown (A-02); the density difference is printed as 0.56 g/cm^3. Over 50 samples are said to have been made, but only two (x = 10 and 20) are described, with no yield, no spread of Tc, grain size or Ic between samples, and no repeat of any measurement on a second sample. The Nb concentration varies strongly by "cocoon" migration (p. 4), which the paper calls "very difficult" to control (p. 9), which sits badly with "robust".

**Literature.** None needed; the same group's earlier paper (C-001) gives the same route.

**Alternatives.** None applicable; this is a statement about method.

**Standard practice.** A reproducibility claim normally shows several samples from independent batches with their spread (P-19), and gives the parameters (P-2).

**Strongest reading.** The authors made two samples (x = 10, 20) with micron-scale Nb grains in Cu by arc and RF melting followed by an anneal; reproducibility and robustness are not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6 versus p. 33 (anneal time); p. 5 (calculation not shown); p. 9 ("very difficult"); Table 1 (two samples)
- **Would settle it:** a table of Tc, TcJ, grain statistics and Ic for several samples from separate batches, and the full thermal protocol.
- **Summary:** reproducibility is asserted; two samples are shown and the protocol is internally inconsistent.

### A-02: Cooling rate of about 2800 K/s

**Claim (verbatim).** "we estimate the cooling rate (we will not reproduce the algebraic calculations here, we will show theresult)" (Eqs. 1-3, p. 5)

**Internal evidence.** The result (Eq. 3, approx 2800 K/s) is a ratio of temperature differences over lengths, labelled dT/dl, not a rate in time; no inputs are listed other than a drop time of 0.3 to 0.5 s and a final temperature of 1000 C. The start temperature is not given in this paper. Eq. 1 uses sigma called "the Wien constant" and Eq. 2 calls K a "thermal diffusivity"; the Cu conductivity is given as "3.8 J/cm^2 C", which has the wrong units. A simple estimate with the drop time shows the order of magnitude is plausible: (1800 C - 1000 C)/0.3 s is about 2700 K/s if the start is 1800 C, the value Ref. [16] gives as the melt temperature (C-001).

**Literature.** C-001 repeats "2,800 C/s" with the same lack of derivation, and gives the drop time as "~ 0.03s-0.05s", ten times shorter than the 0.3 to 0.5 s in this paper, so the same rate cannot follow from both sets of inputs.

**Alternatives.** The true cooling rate depends on contact with the crucible, which the estimate ignores.

**Standard practice.** An estimated rate should list inputs and uncertainty (P-4, P-16).

**Strongest reading.** A cooling rate of order 10^3 K/s is plausible for a drop into a cooled Cu crucible; the figure 2800 K/s is not derivable from what is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 4-5, Eqs. 1-3; C-001
- **Would settle it:** the inputs and the calculation, or a measured cooling curve.
- **Summary:** an order-of-magnitude rate is plausible; the quoted value rests on a calculation not shown.

### A-03: SEM statistics d_m, D_m and rho

**Claim (verbatim).** "Through our analysis we obtainedthe following microstructural results found in the graph of Ref. [16]:" (p. 6; values d_m approx 1.2 um, D_m ">2.2 um", rho = 1.785 grain/um^2)

**Internal evidence.** The three values cannot all be true. Grains of mean diameter above 2.2 um have an area of at least 3.8 um^2 each, so a close-packed arrangement gives at most 0.24 grain/um^2; with the stated 1.2 um spacing between them (centre spacing about 3.4 um) the density is about 0.10 grain/um^2. A density of 1.785 grain/um^2 means 0.56 um^2 per grain (0.84 um disk). The inequality is also reversed relative to the source: the paper prints "D_m > 2.2 um"; Ref. [16] prints "D_m < 2.2 um" (C-001). None of the SEM images is in this paper; its captions say the grains are "smaller than 1 um" (pp. 4-6), a third value.

**Literature.** C-001 (opened): its Fig. 7 histogram of 85 grains has bins from 1 to 4 um, mean about 2.0 um by my reading of the bins (label <D> = 2.2 um), d_m about 1.2 um, rho about 1.785 grain/um^2. Its micrograph captioned with the cooling rate (x650, 20 um scale bar) shows grains spaced by tens of micrometres, roughly 0.01 grain/um^2 by my rough count (within a factor of two), not 1.785.

**Alternatives.** rho may use another area unit, or d_m be an edge distance; neither is stated.

**Standard practice.** Image statistics state the grain count, area, scale and method (P-27); absent here.

**Strongest reading.** The Nb grains are micron-scale (about 1 to 4 um across, mean about 2 um); the density and spacing figures are not consistent with the sizes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6 (D_m, d_m and rho together); pp. 4-6 captions; C-001
- **Would settle it:** the grain-size histogram and a stated count per unit area, with the scale bar, for each sample.
- **Summary:** the printed d_m, D_m and rho are mutually incompatible and differ from the source.

### A-04: "three-dimensional arrays of nanometric Nb Josephson junctions embedded in a normal Cu matrix"

**Claim (verbatim).** "three-dimensional arrays of nanometric Nb Josephson junctions embedded in a normal Cu matrix" (Abstract, p. 1; title)

**Internal evidence.** Three parts: (i) Nb particles in a Cu matrix; (ii) nanometric; (iii) a 3D array of Josephson junctions. For (ii) the paper's own statistic is D_m ">2.2 um" (p. 6) and the Conclusion gives 1.0475 um (p. 33); the source histogram runs from 1 to 4 um (C-001). None is below 100 nm; "nano" appears only as a name. The grains are ten or more times larger than the coherence length the paper estimates (122 nm), and the paper itself says the grain radius is much greater than lambda(T) (p. 25). For (i), the SEM images are not in this paper and the composition (EDS) is "elsewhere". For (iii), the two-step magnetization (B-01) is typical of weakly coupled grains but the junction nature (Josephson link through Cu, a 3D array) is inferred, not shown by a transport measurement of a Josephson characteristic.

**Literature.** C-001 for the structure; C-002 and C-003 (abstracts) for the granular-Josephson picture itself, which the paper's model [23] has long described for grains of diameter above the coherence length.

**Alternatives.** Percolating Nb filaments and Nb-rich dendrites (C-001 Fig. 9 shows dendritic structure at the surface) instead of isolated spheroids; regions of different Tc in a continuous Nb network.

**Standard practice.** A claim of a junction array needs images of the arrangement, size statistics, and an electrical signature of weak links, such as an I(V) with a clear junction type or a flux-quantum signature (P-12, P-27).

**Strongest reading.** Micron-scale Nb particles dispersed in Cu, whose magnetization shows the two-step response of weakly coupled grains. Nanometric size is contradicted by the paper's own statistic; a Josephson-junction array is a plausible interpretation, not an established one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6 (D_m > 2.2 um), p. 33 (1.0475 um), pp. 8-12; C-001
- **Would settle it:** SEM and EDS images with size histograms showing grain size and the connectivity of the Nb, plus an independent weak-link signature.
- **Summary:** Nb grains in Cu are plausible, but micron-scale, not nanometric, and the junction array is inferred.

### A-05: Regular spacing of the grains

**Claim (verbatim).** "there is a very good regularity in the spacing between the grains of Nb in the Cu matrix" (p. 6)

**Internal evidence.** No spacing distribution is given, only a mean (1.2 um); no micrograph is in this paper. The source micrographs (C-001) show a quasi-random dispersion with a broad size distribution (1 to 4 um in its histogram).

**Literature.** C-001.

**Alternatives.** The regularity is judged by eye.

**Standard practice.** Regularity is quantified by a nearest-neighbour distribution or a pair-correlation function (P-27).

**Strongest reading.** The grains are dispersed through the Cu; regularity of spacing is unquantified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-001
- **Would settle it:** the nearest-neighbour distance distribution from the SEM images.
- **Summary:** regularity is asserted from images that are not shown and never quantified.

### A-06: Defects and grain boundaries "have no impact whatsoever"

**Claim (verbatim).** "imperfections (or singularities) such as defects, grain boundaries, dislocations and defects on atomic scale have no impact whatsoever on the consistency of superconductivity in the samples" (p. 8)

**Internal evidence.** The only support is Eqs. 4-5, an estimate of the condensation energy in a volume xi^3 (about 1 eV by the paper's number; with the stated inputs I get about 2 eV, the same order). That energy compares the cost of destroying pairs with kB T; it says nothing about how scattering, strain or boundaries change Tc, Hc2 or xi. The paper's own data contradict the broad statement: Tc is lowered by 1.05 K from the bulk (Sec. II.II) which the authors attribute to dissolved Cu, i.e. to an impurity effect; and the interpretation of the whole paper rests on the weak links (Cu barriers) between grains, which are a form of interface defect.

**Literature.** Standard theory: pair breaking by non-magnetic impurities does not change Tc of an s-wave superconductor (Anderson's theorem, recalled, not opened here), but defects do change xi, Hc2 and pinning. The claim as written ("no impact whatsoever") is stronger than that.

**Alternatives.** Not applicable.

**Standard practice.** A claim of no effect needs a measurement across samples with different defect densities (P-6).

**Strongest reading.** The energy needed to break all pairs in a coherence volume is large compared with kB T; no consequence for defects follows from it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, Eqs. 4-5; p. 19 (Tc lowered by 1.05 K); pp. 25-26 (weak links)
- **Would settle it:** samples with different annealing or defect density measured the same way.
- **Summary:** a coherence-volume energy estimate cannot show that defects have no effect, and the paper's own data show effects.

### A-07: 48-hour anneal

**Claim (verbatim).** "leave the system remain in this state for 48 … hours until by difference of density and performance of viscous (and diffusion) forces" (Conclusion, p. 33)

**Internal evidence.** The Methods (p. 6) say "We let the system stay in this temperature for one to two hours" at 1100 C, with ramps of 100 C/h up and 250 C/h down. The two statements describe different anneals; one is 24 to 48 times longer. A 1100 C anneal is above the Cu melting point the paper itself gives (1083 C, p. 3), so the matrix would be liquid, and "close to Cu melting" (p. 33) is inconsistent with that. The same sentence appears in Ref. [16] with 48 h (C-001), so the inconsistency exists between the two papers' Methods and Conclusion as well.

**Literature.** C-001.

**Alternatives.** The shorter anneal might be one stage of a longer one; the paper does not say.

**Standard practice.** One protocol per sample, with time, temperature and atmosphere stated (P-2, P-15).

**Strongest reading.** The paper gives two incompatible anneal times for the same step.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6 ("one to two hours") versus p. 33 ("48 hours"); p. 3 (Cu melts at 1083 C)
- **Would settle it:** the actual anneal log for each sample.
- **Summary:** methods and conclusion give anneals of 1 to 2 h and 48 h for the same step.

### A-08: Precipitate size and spacing in the Conclusion

**Claim (verbatim).** "The precipitates of Nb that we obtained with the use of these techniques have sizes" (Conclusion, p. 33; <D_m> approx 1.0475 um, <d_m> approx 1.20 um)

**Internal evidence.** The sizes given in the Conclusion (<D_m> approx 1.0475 um) disagree with those in Sec. II.I (D_m ">2.2 um", p. 6), and with the SEM histogram of the source (C-001: mean about 2.0 to 2.2 um, no grain below 1 um). The text of Ref. [16] contains the same 1.0475 um in its Conclusion as the mean SEM size (C-001) while its own histogram and abstract give 2.2 um; so the 1.0475 um figure is not supported by the SEM statistics in either paper. The same number is derived here from the 24 Oe period (E-09). The paper does not say which came first or how the SEM value was obtained to five figures.

**Literature.** C-001.

**Alternatives.** A different definition of D_m (equivalent area diameter, median, number-weighted) could move the value by a factor of order 1, but not from 2.2 to 1.05 and no definition is given.

**Standard practice.** A mean diameter has the number of grains and a standard deviation (P-3, P-27).

**Strongest reading.** SEM statistics in the paper and its source support grain diameters of about 2 um (1 to 4 um); 1.0475 um is not supported by them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-03
- **Basis:** paper: p. 6 versus p. 33; C-001
- **Would settle it:** the grain-size histogram with the number of grains and its mean and standard deviation.
- **Summary:** the Conclusion's mean diameter disagrees with the paper's own p. 6 value and with the source histogram.

### A-09: Compositions investigated

**Claim (verbatim).** "Cu-x wt% Nb, x = 3, 5, 15 and 20), with emphasis on the Cu10wt%Nb and Cu20wt%Nb compositions" (Abstract, p. 1)

**Check.** Data are shown only for x = 10 (Figs 1-2, 7-8, 10-11) and x = 20 (Figs 3-6, 9, 12-18; Table 1 lists these two only); the abstract lists x = 3, 5, 15, 20 and omits 10 from the list while giving it "emphasis". Nothing is said about x = 3, 5 and 15 beyond the statement that more than 50 samples were prepared (p. 5). The arXiv metadata abstract says "emphasis on the 5 and 15 compositions" (00_extraction, section 1). The statement that these compositions were investigated is not supported by data in the paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 1; Table 1 (p. 5); Figs 1-18
- **Would settle it:** the data for x = 3, 5 and 15, or a corrected list.
- **Summary:** only x = 10 and x = 20 are shown.

## Group A summary

- Verdicts: 0 Supported, 3 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-08 (for E-09 and E-02); A-04 (for E-05)
- Registry changes made in this phase: none
