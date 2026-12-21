# Phase 1: Checklist and reference triage

No technique cards installed (ablation). Concerns from intake: none (standard review).

## Part A: Checklist

### Core cards (all seven selected)

Card files: checklists/core/availability.md, uncertainty.md, controls.md, processing.md, evidence.md, consistency.md, statistics.md.

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data behind the main results available and is their location stated? | C-AVAILABILITY 1 | whole paper; no statement given |
| P-2 | Is the analysis described well enough to repeat (or code available)? | C-AVAILABILITY 2 | Eq. 3 fits, Rietveld, XPCS analysis (SM Sec. I) |
| P-3 | Does each headline quantity carry an uncertainty with a stated origin? | C-UNCERTAINTY 1 | Tables I, II; Fig. 3a,b (no error bars); T2D-3D; nu; gamma, tau_F |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | rotation angle and bond length from refined positions; ISF from g2 (baseline, contrast) |
| P-5 | Is instrument calibration described? | C-UNCERTAINTY 3 | sample temperature, energy calibration, detector, wavevector scale |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | XPCS stability on a charge Bragg peak; structural trend above TN; non-magnetic baseline for c(T) |
| P-7 | Protection against expectation (blinding, order randomisation, fixed analysis) | C-CONTROLS 2 | temperature ordering, fit choices. Mostly not applicable (single-sample physics); kept for fit-range and ROI choice |
| P-8 | Is each ordinary alternative to a headline interpretation tested by measurement? | C-CONTROLS 3 | 2D/3D assignment of Pk1/Pk2 and of fast/slow channels; gamma > 1 origin; structure "driving" dynamics |
| P-9 | Is every processing step described? | C-PROCESSING 1 | background subtraction in Fig. 2a, XPCS background/high-pass/offset, baseline g_infinity, Rietveld |
| P-10 | Is unprocessed data shown or available? | C-PROCESSING 2 | raw g2 (SM Figs. 7-9), raw rocking curves (SM Fig. 4) |
| P-11 | Do features survive changes of processing choices? | C-PROCESSING 3 | fit ranges, baseline, ROI choice, g_infinity |
| P-12 | Is evidence strong enough for tier-3 claims? | C-EVIDENCE 1 | claims on 2D/3D dynamic channels and structural "driving" |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | magnetostructural scaling (powder vs crystal); dynamics (XPCS alone) |
| P-14 | Is each conclusion matched to a result in the body? | C-EVIDENCE 3 | abstract and Sec. VI |
| P-15 | Are values beyond established limits accounted for? | C-EVIDENCE 4 | gamma up to 2.4; rotation values vs neutron structure; benchmark exponents |
| P-16 | Same quantity, same value throughout? | C-CONSISTENCY 1 | TN, T3D, T2D-3D, g_infinity, energy, SM figure references |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | correlation lengths, Q separations, rotation from Table I |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Fig. 3c ordinate; Fig. 2b; Fig. 4 panel lettering |
| P-19 | Do separate panels show separate data? | C-CONSISTENCY 4 | Fig. 4e-g vs SM Fig. 7; Fig. 4h vs SM Fig. 9, 11; Fig. 3a vs SM Table I |
| P-20 | Sample size and unit of replication | C-STATISTICS 1 | one crystal and one powder; no repeats |
| P-21 | Effect sizes with uncertainties, not thresholds | C-STATISTICS 2 | exponent comparisons to universality classes |
| P-22 | Analysis choices disclosed | C-STATISTICS 3 | fit window 100-250 K vs data to 243 K; T > 340 K baseline; percentile ROIs; which T are shown |
| P-23 | Scatter consistent with the measurement | C-STATISTICS 4 | Fig. 3a,b,c; Fig. 2b; ISF scatter in Fig. 4e-g |

Dropped: none outright. P-7 is kept but marked mostly not applicable.

### Techniques used in the paper, with no card

Resonant X-ray diffraction with critical-scaling analysis; Rietveld refinement of high-energy X-ray powder data; X-ray photon correlation spectroscopy (XPCS) with intermediate scattering function fitting; Landau and linear-response theory. These matter to the headline, so ad hoc items follow. A benchmark marked "unverified judgement" is standard practice recalled by the reviewer, with no source opened.

| Item | Question | Source | Benchmark | Where |
|---|---|---|---|---|
| P-24 | Is the exponent fitted in a range restricted to the critical region, with TN fitted or fixed independently and the dependence of beta on TN and range shown? | ad hoc | Vale et al. 2015 (C-001, opened): fits one power law of the intensity, with a scan of beta against TN | Fig. 2a, 3a, 3c; Tables I, II |
| P-25 | Are the universality-class benchmarks quoted correctly and compared with uncertainties (2D XY, 2D XY with fourfold anisotropy h4, 3D XY, 3D Heisenberg)? | ad hoc | C-001 (opened) | Sec. IV.A.1, IV.B.2 |
| P-26 | Is the octahedral rotation or bond length from X-ray powder data given with uncertainties, and compatible with a neutron-determined structure? | ad hoc | Ye et al. 2013 (C-006, opened): neutron rotation 11.8(1) deg and in-plane Ir-O 1.981 A at 4 K | Fig. 3a,b; SM Table I |
| P-27 | Is Rietveld quality adequate (Rwp, goodness of fit, positive Uiso, parameter correlation)? | ad hoc | unverified judgement | SM Table I |
| P-28 | Are speckle contrast and baseline of g2 determined and shown for each temperature, and is the sensitivity of gamma to the baseline tested? | ad hoc | Shpyrko et al. 2007 (C-004, opened) defines g2 = 1 + A|F|^2 with A the coherence factor | Sec. IV.C; SM Figs. 7-9, 11 |
| P-29 | Are relaxation times well inside the measurement window (usable lags well below the window length)? | ad hoc | unverified judgement | Fig. 4i; window 1800 s |
| P-30 | Is the stability of the set-up (beam heating, sample drift) tested, for example on a charge Bragg peak under the same conditions? | ad hoc | unverified judgement | Sec. II; SM Sec. I |
| P-31 | Is a two-channel fit justified over a one-channel fit by residuals or a model-comparison statistic? | ad hoc | unverified judgement | Fig. 4e-g |
| P-32 | Is the cited soft-matter model for compressed relaxation applied within its regime, with predicted and observed exponents compared? | ad hoc | Bouchaud and Pitard 2001 (C-005, opened) and Shpyrko 2007 (C-004) | Sec. V.1-V.2 |

## Part B: Reference triage

Record checks: every reference with a journal volume and page was resolved to a DOI through Crossref and run through `scripts/verify_citations.py` (60 identifiers; 58 matched on first author and year, 2 mismatched: [62], [63]). The paper gives no titles, so titles were compared by hand where the reference was read. Notices: none attached to any record, except that the Crossref record of [36] lists a Publisher Correction (10.1038/s41467-019-10314-w) with a different article number; nothing the paper cites it for depends on the correction. Books [28], [30], [57] were not checked (no identifier).

### Priority references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [25] Vale et al., Phys. Rev. B 92, 020406 (2015) | source of beta benchmark and of the 2D XY h4 interpretation; basis of method (two-component line shape); comparison | Sec. IV.A.1, IV.B.2, Sec. I | matches | none | high |
| [24] Fujiyama et al., PRL 108, 247212 (2012) | support for 2D fluctuations and XY anisotropy; comparison | Sec. I, IV.A.1 | matches | none | high |
| [18] Ye et al., PRB 87, 140406(R) (2013) | support for (1 2 0) sensitivity; structure benchmark | Sec. I, IV.A | matches | none | high |
| [38] Zafar et al., Phys. Rev. Research 8, L032024 (2026) | sole citation (with [39]) for c-axis anomaly at TN; corner-sharing network statement | Sec. IV.B.1, VI | matches (DOI 10.1103/g3cv-g5zj) | none | high |
| [50] Dean et al., Nat. Mater. 15, 601 (2016) | only support for the 2D-fast, 3D-slow assignment | Sec. IV.C.1, V.2 | matches | none | high |
| [48] Shpyrko et al., Nature 447, 68 (2007) | basis of fitting form; compressed-exponent benchmark gamma about 1.5 | Sec. IV.C, V.1 | matches | none | high |
| [61] Bouchaud and Pitard, EPJE 6, 231 (2001) | theoretical basis for compressed exponent | Sec. V.1 | matches | none | high |
| [59] Cipelletti et al., PRL 84, 2275 (2000) | theoretical/empirical basis for gamma = 1.5 | Sec. V.1 | matches | none | high |
| [32] Vale et al., J. Phys.: Condens. Matter 31, 185803 (2019) | benchmark 3D exponents | Sec. IV.A.1 | matches; the work concerns Sr3Ir2O7 | none | medium |
| [29] Sharma et al., PRMaterials 5, 064409 (2021) | basis of Landau derivation of strain vs M | Sec. III | matches | none | high |
| [37] Abeykoon et al., PRL 111, 096404 (2013) | source of the high-T baseline method for c(T) | Sec. IV.B.2, Fig. 3 | matches; the work concerns La1.67Sr0.33NiO4 | none | medium |
| [39] Crawford et al., PRB 49, 9198 (1994) | co-support for c-axis anomaly | Sec. IV.B.1 | matches | none | medium |
| [13] Liu et al., PRB 92, 054428 (2015) | theoretical phase diagram (Fig. 1e); rotation-canting locking | Fig. 1e, Sec. IV.B.2 | matches; listed again as [40] | none | medium |
| [20] Porras et al., PRB 99, 085125 (2019) | pseudospin-lattice coupling | Sec. I, IV.B.2 | matches | none | medium |
| [31] Zhou et al., PRX 7, 041018 (2017) | co-support for (1 2 0) sensitivity to in-plane order | Sec. IV.A | matches; title concerns correlation effects and hidden electronic order | none | medium |
| [47] Chen et al., PRL 110, 217201 (2013) | jamming of AFM domains with compressed exponents | Sec. IV.C.1 | matches | none | medium |
| [51], [55], [49], [52]-[54] | support for compressed exponent as collective relaxation | Sec. IV.C | match | none | low |
| [41] Wilson et al., PRB 79, 184519 (2009); [42] Sharma et al., JPCM 34, 435402 (2022) | support for distortion proportional to M^2 | Sec. IV.B.2 | match | none | medium |
| [43]-[45] | support for orbital overlap statement | Sec. IV.B.2 | match | none | low |
| [56] Kubo, Rep. Prog. Phys. 29, 255 (1966); [57] Coleman (book); [58] Palmer et al., PRL 53, 958 (1984) | theoretical basis of Eq. 4 and gamma discussion | Sec. V.1 | [56], [58] match; [57] not checked | none | medium |
| [19], [34], [35], [36] | cited together for "scale-invariant critical disorder" in FWHM growth | Sec. IV.A.1 | match | [36] has a publisher correction on its record | low |
| [62] "Falcao, Biscarini, Degiorgio, Piazza, Phys. Rev. E 66, 011405 (2002)" | co-support for gamma > 1 | Sec. V.1 | mismatch: the volume and page resolve to Gotze and Sperl, "Logarithmic relaxation in glass-forming systems" | none | low (record problem) |
| [63] "El Shawish et al., PRL 121, 177601 (2018)" | co-support for gamma > 1 | Sec. V.1 | mismatch: same volume and page as [49]; no other record found | none | low (record problem) |
| [23], [64], [26], [27] | background and support for ultrafast spin dynamics and susceptibility | Sec. I, V.2 | match | none | low |

Background references [1]-[12], [14]-[17], [21], [22], [33], [46], [60]: record matches; low priority. Reference [33] (Kosterlitz 1974) is cited for the 2D XY exponent; [30] (Goldenfeld) is a book. No reference was found to carry an expression of concern or retraction.

### Incomplete or placeholder citations

- [13] and [40] are the same paper listed twice.
- [49] and [63] carry the same volume and page; [62] resolves to a different paper.
- The main text cites "SM Fig. S6" for the 100 K specular measurement, but the SM shows 200 and 205 K in Fig. 6 and 100 K in Fig. 7; the SM caption of Fig. 9 contains "Fig. ??".

### Relevant work not cited

- [C-011] Boseggia et al., J. Phys.: Condens. Matter 25, 422202 (2013), "Locking of iridium magnetic moments to the correlated rotation of oxygen octahedra in Sr2IrO4 revealed by x-ray resonant scattering": expected because the paper's argument rests on locking of canting to rotation; Crossref record found in this run (metadata only). Not used as the basis of any verdict.
