# Review of "Influence of interfacial roughness amplitude and periodicity on giant chiral asymmetry of domain wall mobility in epitaxial Cu/Pd/Co/Pd(111) films"

| | |
|---|---|
| Paper | arXiv:2611.17932, version v1 (13 Nov 2026) |
| Notices on the paper | none found on the arXiv landing page (checked 2026-12-17) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 (commit 539be44), unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | all (13 sources; 12 opened at abstract or full-text level and confirmed or corrected, 1 dropped; see Appendix B) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Phase 7 verification was done by a separate agent (see `07_verification.md`); a qualified person should still check it.

## 1. Summary

The paper grows Si(111)/Cu(2-7)/Pd(3)/Co(0.7)/Pd(3) films, shows by STM that a thicker Cu buffer gives larger and coarser surface islands, and measures the velocities of the two walls of a reversed domain under out-of-plane and in-plane fields in the creep regime. The velocity ratio rises from about 140 (Cu 2 nm) to about 5e4 (Cu 7 nm), more than ten times the largest value in the authors' earlier Pd-thickness series, while the rms roughness of the two series is comparable, and the authors propose that the larger lateral periodicity of the Cu-series is responsible. What holds: the morphology data, the magnetic parameters and the giant ratio, which Figs. 6b-d show for Cu(7), and the larger asymmetry per nanometre of Cu. What holds only in a weaker form: that rms roughness is insufficient to characterise the asymmetry, and so that lateral periodicity, as opposed to roughness amplitude or other effects of a thicker Cu layer, is the cause. Cu(4) lies on the Pd-series curve of asymmetry against roughness, and the Cu(7) excess (about 6 times the extrapolated Pd-series trend at the same roughness, 12 times the largest measured Pd value) is suggestive, but a steeply rising dependence on roughness within the roughness uncertainty is not excluded.

**In plain language.** The authors made magnetic films whose surfaces are rougher or smoother depending on how thick a copper under-layer is, and measured how fast the edges of a magnetic bubble move in opposite directions. In the thickest-copper film one edge moves about fifty thousand times faster than the other, a very large difference. They suggest the cause is the spacing of the surface bumps and not only their height. The data show the large difference clearly, but they do not yet separate bump spacing from bump height; the excess in the thickest film is suggestive, so that explanation remains a reasonable idea and not a demonstrated result.

## 2. What the paper establishes

- **Structure and morphology (A-01, A-02, A-05, B-01 to B-08).** The Cu(111) buffer grows layer by layer and then as three-dimensional islands near 3 nm (Fig. 1, Fig. 3); Sq rises from 0.12 to 0.63 nm (Cu surface) and 0.24 to 0.84 nm (Co surface) with Cu thickness; the dominant lateral scale rises from about 28 nm to 90 nm and is 2 to 2.6 times the Pd-series value at Cu(4) and Cu(7); the surface is hierarchical, with smaller Pd islands on large Cu islands. Sq of the Cu-series matches that of the Pd-series within the plotted error bars at both ends.
- **Magnetic parameters (C-01 to C-04).** Hc rises 73% and Keff falls 13% along the series; Ms is constant to about 1%; HK of 55 to 59 mT recomputes from the table inputs and agrees with the slope change in v(Hx).
- **Velocity observations (D-01 to D-07, E-01 to E-03).** The two walls move in opposite directions with Hx; A(Hx) flattens above about 90 mT; Asat rises monotonically with Cu thickness (137, 390, 880, 5e4); in Cu(7) the ratio is 4e4 to 8e4 over 90 to 150 mT, and a ratio of at least a few hundred is visible directly in the domain image of Fig. 6a. All samples are in creep (Hz/Hd of 0.5 to 0.66, velocities far below the depinning velocity). Cu(7) exceeds the largest Pd-series Asat by a factor of about 12, and the Cu-series rises more steeply with layer thickness (slope ratio 3.7, recomputed).
- **Mechanism-side groundwork (F-01, F-02, F-06, F-07, G-02).** The DMI fields (2 to 8 mT, D of about 0.07 mJ/m²) are too small by about an order of magnitude to give ln A of 10.8; creep velocity is exponentially sensitive to the barrier; the Larkin-length formula recomputes; the creep asymmetry is nearly absent in the depinning regime (Fig. S2).
- **Done well.** Layered in-situ growth control with RHEED-calibrated rates; STM at three stages of growth; choosing the drive field per sample to equalise the Hx = 0 velocity; fitting the SI creep and depinning laws with the method of [29]; and taking the DMI from the depinning regime, where the method is reliable.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The data do not separate lateral periodicity from roughness amplitude and other effects of the Cu thickness (E-04, E-05, F-03, G-03, G-04)

The paper's central inference is that the asymmetry "cannot be characterized by the rms roughness of the magnetic interfaces alone" (E-04, Partially Supported, Major), from which the Abstract proposes that the enhancement "originates from the different spatial organization of interfacial disorder" (F-03), the Conclusions state that the results "demonstrate" tailoring by "spatial periodicity" (G-04) and that "engineering ... lateral spatial correlations" is an effective approach (G-03), and the order-of-magnitude increase is stated as occurring "as the characteristic roughness periodicity increased" with other parameters "broadly comparable" (E-05). The evidence is Fig. 4a (Sq of the Co surface) set against Fig. 6d (Asat). Reading both at 300 dpi gives, in Asat against Sq: 137 at 0.24 nm; 420 at 0.33 nm (Pd 5); 880 at 0.59 nm (Cu 4); 1180 at 0.69 nm (Pd 10); 4100 at 0.75 nm (Pd 12.5); 5e4 at 0.835 nm (Cu 7), with error bars of ±0.06 to ±0.085 nm on the upper points. Two features matter. First, Cu(4) lies on the Pd-series curve: interpolating between Pd(5) and Pd(10) gives about 880 at Sq = 0.59 nm, equal to the measured value, although the periodicities are 69 and 35 nm. Second, Cu(7) lies far above the Pd-series trend at nearly the same Sq: the Pd-series line of Fig. 6d extrapolated to Pd(15) (Sq 0.82 nm, not measurable because domains merged) gives about 8e3, 6 times below Cu(7), and the measured Pd(12.5) is 12 times below. That excess is the authors' best evidence, and it is suggestive. It does not demonstrate the inference, because the Sq error bars exceed the Sq steps between Pd(10), Pd(12.5), Pd(15) and Cu(7), the local steepness of A(Sq) at the top is unresolved (about 5 per nm in ln A over the whole Pd-series, 21 to 29 per nm over its two top segments), and a single curve that steepens above about 0.7 nm is not excluded. The paper never plots A against Sq or periodicity, and Fig. 6d compares the series by layer thickness. Beyond Sq, Cu thickness itself (7 against 2 nm), strain and intermixing of the Pd and Co (not measured: A-04), the DMI trend of 2 to 8 mT, and the drive conditions of the Pd-series differ and are not excluded. In the body the authors state that the microscopic mechanisms "remain to be established" (p. 18); the Conclusions do not carry that over.

What stands in a narrower form: Cu buffer thickness is an effective knob for the asymmetry (137 to 5e4), and the film with the largest asymmetry has the largest periodicity and lies well above the extrapolated Pd-series trend. Resolution: the asymmetry of Pd(15), or a sample pair with Sq equal to within 0.03 nm and periodicity different by a factor of two or more, measured at the same Hz/Hd; failing that, A plotted against Sq with uncertainties for both series, plus lattice parameters and DMI for both series.

## 4. Minor and cosmetic points

- A-03 (Minor): the azimuthal epitaxial relations are stated but cannot be read from Fig. 2 (no labelled azimuths or Si reference).
- A-04 (Minor): independence of Pd and Co relaxation from Cu thickness is argued from a citation (abstract only reached) and not measured, although RHEED could provide it.
- F-04 (Minor): the "existing chirality-sensitive contribution" is not identified, so the sentence cannot be tested.
- F-05 (Minor): the statement that ln v is linear in Hz^-0.25 is not shown; Fig. S1 is on a linear scale and starts above the Cu(2) and Cu(4) drive fields. The exponent 1/4 is the collective-pinning value.
- F-08 (Minor): the fall of Lc/ξ from 2.9 to 1.4 follows from setting ξ equal to the periodicity; with ξ equal to the DW width Lc is 33 to 37 nm for all samples. [29] derives ξ from fitted kBTd and Hd, which are not reported.
- G-01 (Minor): the "hundreds of times larger" than DMI-type differences has no cited source.
- Wording on p. 14: "highest reliably measured asymmetry in the Pd-series" corresponds to 6600 in the abstract of [19], which would make the ratio 7.6; the abstract of this paper compares with the effective saturated value (about 4100, ratio 12).
- The velocity of the slow wall (4e-6 m/s) is not described: a 2 ms pulse moves it about 10 nm. The Methods give a fixed pulse of 2 ms; the Fig. 6 caption says "sample-dependent duration". Measurement temperature and IP-field alignment are not stated.
- Table 1 has no uncertainties; its column "μ0HD" equals the depinning field (27, 30, 32 mT), not the DMI field of the SI (2, 5, 8 mT); Ms is 1.59 and 1.57 MA/m in Table 1 and 1570 kA/m in the text.
- Cu(3) appears in Figs. 5c, 6a and 6d (A about 390) but nowhere in the text, Table 1, Fig. 3 or Fig. 4.
- Fig. 5b axis is labelled mT with a range of ±2, where T is meant; Fig. S1's x axis is labelled Hx while the caption and text say out-of-plane field.
- The Fig. 5a loops of Cu(4) and Cu(7) slope above the switching field and Cu(7) has remanence about 0.65; the background treatment is not stated.
- No data or code availability statement.

## 5. Concerns raised at intake

Not applicable: standard review; no concerns were given.

## 6. References

[19] (abstract only): supports "several thousand" and the rise with bottom-Pd roughness; the Pd-series values could not be checked. [20] (abstract only): supports the creep-regime character and its fall toward flow. [29] (full text): the Larkin-length formula and fit method are as in the source, but the source obtains ξ from fitted parameters and not from morphology. [27] (full text): supports ξ following the DW width, finds no chiral pinning contribution in its own films, and does not support using the island periodicity as ξ. [22] (abstract only): could not be confirmed for the Cu lattice statement. [23] (full text, relevant parts): consistent with Eq. (1). [24], [25], [26], [28] were read at abstract level and are consistent with their uses. Two works not cited, [C-009] and [C-010] (abstracts only), bear on growth-dependent and length-scale-dependent creep asymmetry.

## 7. Methods

The growth, STM and VSM routes and the symmetry-averaged velocity measurement are standard and clearly described. The creep and depinning fit follows [29], and the DMI was taken from the depinning regime. Gaps that matter: no uncertainties on A, Asat, Hd or the slope ratio; one film per thickness; the slow-wall velocity protocol; the temperature; the drive conditions of the Pd-series; the definitions and statistics of the STM periodicity; the buried interface roughness; and the absence of kBTd and creep exponents that would test the Larkin-length argument. Arithmetic throughout recomputes (Keff, Δ, HK, Lc to within 3%, ratios, slope ratio).

## 8. What would settle the open questions

1. The asymmetry of Pd(15), or a matched-Sq pair differing in periodicity, at the same Hz/Hd (smallest set that resolves I-1); with it, A plotted against Sq and against periodicity with uncertainties for both series.
2. A second film for Cu(7) and one Pd-series film, with the pulse train, displacement and number of walls for the slow wall and an IP-alignment bound.
3. kBTd, Hd, v(Hd) and creep exponents with uncertainties for all samples of both series, and ξ and Lc from them as in [29].
4. In-plane lattice parameters, Cu-Pd intermixing and DMI fields (with uncertainties) for both series.
5. Roughness of the buried Pd/Co and Co/Pd interfaces, with scan sizes and image counts.
6. A data availability statement and the label corrections listed in section 4.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: rms roughness comparable in the two series | established |
| B-06: substantially larger lateral periodicity in the Cu-series | established |
| B-07: hierarchical morphology with growing amplitude and periodicity | established |
| D-02: DW motion in creep in every sample | established |
| D-05: velocity ratio of about 50000 in Cu(7) | established (single film, slow-wall method not described) |
| D-06: asymmetry rises with Cu thickness and roughness | established |
| E-01: more than an order of magnitude above the Pd-series | established (ratio about 12 against the largest Asat) |
| E-02: Cu thickness enhances asymmetry faster than Pd thickness | established |
| E-04: asymmetry cannot be characterised by rms roughness alone | established in part |
| E-05: order-of-magnitude increase with periodicity, other parameters comparable | established in part |
| F-03: enhancement originates from the spatial organisation of disorder | established in part |
| G-03: lateral correlations as an effective design approach | established in part |
| G-04: periodicity can be used to tailor the asymmetry | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Design of the Cu series | 1 | Supported | none | Medium |
| A-02 | Growth mode from RHEED | 1 | Supported | none | Medium |
| A-03 | Epitaxial relations from RHEED | 1 | Partially Supported | Minor | Medium |
| A-04 | Lattice relaxation independent of Cu thickness | 2 | Unsupported | Minor | Medium |
| A-05 | 2D to 3D islands from 2 to 4 nm | 1 | Supported | none | High |
| B-01 | Cu and Pd surface roughness values | 1 | Supported | none | High |
| B-02 | Pd-series periodicity 30 to 38 nm | 1 | Supported | none | Medium |
| B-03 | Cu-series periodicity set during Cu growth | 1 | Supported | none | Medium |
| B-04 | Averaged periodicities and ratios | 1 | Supported | none | Medium |
| B-05 | Comparable rms roughness in the two series | 2 | Supported | none | Medium |
| B-06 | Substantially larger periodicity in the Cu-series | 2 | Supported | none | Medium |
| B-07 | Hierarchical morphology with growing amplitude and periodicity | 1 | Supported | none | High |
| B-08 | Similar roughness at smaller Cu thickness | 1 | Supported | none | High |
| C-01 | Hc rises, Keff falls slightly | 1 | Supported | none | High |
| C-02 | Ha and Hc comparable to the Pd-series | 1 | Supported | none | Medium |
| C-03 | Ms constant at 1570 kA/m | 1 | Supported | none | Medium |
| C-04 | Anisotropy field of 57 mT | 1 | Supported | none | Medium |
| D-01 | Opposite trends of the two walls with Cu thickness | 1 | Supported | none | Medium |
| D-02 | Creep regime in every sample | 2 | Supported | none | Medium |
| D-03 | Shape of v(Hx) for the two walls | 1 | Supported | none | Medium |
| D-04 | Plateau of A(Hx) and the definition of Asat | 1 | Supported | none | Medium |
| D-05 | Velocity ratio of about 50,000 in Cu(7) | 3 | Supported | none | Medium |
| D-06 | Asymmetry rises with Cu thickness and roughness | 1 | Supported | none | High |
| D-07 | Roughness plays an important role in both series | 2 | Supported | none | Medium |
| E-01 | More than an order of magnitude above the Pd-series | 2 | Supported | none | Medium |
| E-02 | Cu thickness enhances asymmetry faster than Pd thickness | 2 | Supported | none | Medium |
| E-03 | Slope ratio of 3.7 | 1 | Supported | none | Medium |
| E-04 | Asymmetry "cannot be characterized by the rms roughness ... alone" | 2 | Partially Supported | Major | Medium |
| E-05 | Order-of-magnitude increase with periodicity, other parameters comparable | 3 | Partially Supported | Major | Medium |
| F-01 | DMI fields are small and neglected | 2 | Supported | none | Medium |
| F-02 | Exponential sensitivity of creep velocity to the barrier | 1 | Supported | none | High |
| F-03 | Enhanced asymmetry originates from the spatial organisation of disorder | 3 | Partially Supported | Major | Medium |
| F-04 | Roughness does not select chirality; it amplifies an existing contribution | 2 | Unsupported | Minor | Medium |
| F-05 | ln v is linear in Hz^-0.25 | 1 | Unsupported | Minor | Medium |
| F-06 | DW width of about 6 nm | 1 | Supported | none | Medium |
| F-07 | Larkin lengths of 81, 117, 130 nm | 1 | Supported | none | High |
| F-08 | Fewer pinning features in a Larkin length; possible crossover | 2 | Partially Supported | Minor | Medium |
| G-01 | Several thousand, hundreds of times larger than DMI-type differences | 2 | Partially Supported | Minor | Medium |
| G-02 | Asymmetry most pronounced in creep, suppressed toward depinning | 1 | Supported | none | Medium |
| G-03 | Lateral spatial correlations as an effective approach | 2 | Partially Supported | Major | Medium |
| G-04 | Periodicity can be used to tailor the giant asymmetry | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

Access is the level reached in this run; status was set in Phase 7 (confirmed, corrected, removed). C-007 is corrected: the review had described [22] as concerning the Cu/Si(111) growth mode; its abstract concerns Co growth on Cu(111) buffers. C-011 is removed: its abstract does not address scan-size dependence of Sq.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jeudy, Díaz Pardo, Savero Torres, Bustingorry, Kolton, Phys. Rev. B 98, 054406 (2018), doi:10.1103/PhysRevB.98.054406; read as arXiv:1709.08009v3, https://arxiv.org/abs/1709.08009 | full_text | confirmed |
| C-002 | Géhanne, Rohart, Thiaville, Jeudy, Phys. Rev. Research 2, 043134 (2020), doi:10.1103/PhysRevResearch.2.043134; read as arXiv:2005.08862v2, https://arxiv.org/abs/2005.08862 | full_text | confirmed |
| C-003 | Skaugen, Murray, Laurson, Phys. Rev. B 100, 094440 (2019), doi:10.1103/PhysRevB.100.094440; read as arXiv:1906.07475v2, https://arxiv.org/abs/1906.07475 | full_text (relevant parts read) | confirmed |
| C-004 | Davydenko et al., ACS Appl. Electron. Mater. 6, 1094 (2024), doi:10.1021/acsaelm.3c01480; abstract via https://api.openalex.org/works/doi:10.1021/acsaelm.3c01480 | abstract | confirmed |
| C-005 | Davydenko et al., Phys. Rev. B 112, 224402 (2025), doi:10.1103/f6y7-qtzc; abstract via https://api.openalex.org/works/doi:10.1103/f6y7-qtzc | abstract | confirmed |
| C-006 | Lemerle et al., Phys. Rev. Lett. 80, 849 (1998), doi:10.1103/PhysRevLett.80.849; abstract via OpenAlex | abstract | confirmed |
| C-007 | Ivanov, Il'in, Davydenko, Zotov, J. Appl. Phys. 110, 083505 (2011), doi:10.1063/1.3651598; abstract via OpenAlex | abstract | corrected |
| C-008 | Davydenko et al., Phys. Rev. B 95, 064430 (2017), doi:10.1103/PhysRevB.95.064430; abstract via OpenAlex | abstract | confirmed |
| C-009 | Lavrijsen et al., Phys. Rev. B 91, 104414 (2015), doi:10.1103/PhysRevB.91.104414; abstract via OpenAlex | abstract | confirmed |
| C-010 | Pellegren, Lau, Sokalski, Phys. Rev. Lett. 119, 027203 (2017), doi:10.1103/PhysRevLett.119.027203; abstract via OpenAlex | abstract | confirmed |
| C-011 | Krim and Palasantzas, Int. J. Mod. Phys. B 9, 599 (1995), doi:10.1142/S0217979295000239; abstract via OpenAlex (one-sentence abstract; used only for the ad hoc item P-27, an unverified judgement) | abstract | removed |
| C-012 | Vaňatka et al., J. Phys.: Condens. Matter 27, 326002 (2015), doi:10.1088/0953-8984/27/32/326002; abstract via OpenAlex | abstract | confirmed |
| C-013 | Kim, Kim, Yoo, Min, Choe, Phys. Rev. B 99, 134401 (2019), doi:10.1103/PhysRevB.99.134401; abstract via OpenAlex | abstract | confirmed |

## Appendix C: Limits of this review

- Full texts of [19], [20], [22], [24], [25], [26], [28] were not reached; only abstracts. Any use of them is at abstract level and is marked in the claim blocks.
- The Pd-series Sq, periodicity, Hc, Ha and Asat values were read from the plots of this paper; the data in [19] were not checked.
- Values read from figures carry reading uncertainties of 10 to 15%; they were read from panels rendered at 300 dpi or more.
- Recalled quantities (bulk Co Ms, typical DMI-only velocity ratios, thin-film Co exchange constants) were not opened in this run and are marked as such where they appear.
- The DMI-size estimate of ln A (F-01) and the misalignment estimate (D-05) are approximate calculations by the reviewer, not published results.
- Raw velocity data, STM images beyond Fig. 3 and the Pd-series measurement conditions were not available. No supplementary material referred to in the text was missing.
- Phase 7 verification confirmed every outside source at the access level shown in Appendix B (12 sources opened, one removed). Abstract-level sources support only what their abstracts say.
