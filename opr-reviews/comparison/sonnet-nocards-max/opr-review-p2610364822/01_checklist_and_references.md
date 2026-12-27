# Phase 1: Checklist and reference triage

Paper: arXiv:2610.36482v2. Review mode: standard (no user concerns). Today: 2026-12-15.

## Part A: Checklist

**Cards used.** All seven core cards (availability, uncertainty, controls, processing, evidence, consistency, statistics). Technique and claim cards: no technique cards installed (ablation). So no technique or claim card was selected.

**Techniques used in the paper (all count as techniques with no card):**

1. dc magnetization in a SQUID magnetometer: M(T) at 15, 35, 65 and 150 Oe (Figs. 1-2), M(H) loops at 2 K and 3 K (Figs. 9-13).
2. ac susceptibility on a PPMS, 75 Hz, 5 Oe excitation, 1-5 Oe dc field (Figs. 3-6).
3. Four-terminal magnetotransport: R(T,H,theta) (Figs. 14-15) and I-V curves with a 10^-7 V critical-current criterion (Figs. 16-18).
4. Micro-Hall-sensor calibration of the applied field and of the magnet residual field (Sec. II.III).
5. Scanning electron microscopy (backscattered electrons) of grain size and spacing (images only in Ref. [16]).
6. Arc melting, RF levitation melting and annealing synthesis of Cu-Nb alloys (Sec. II.I, Sec. IV).
7. Effective-medium (pseudo-phase) Josephson-array modelling and a flux-area argument (Eqs. 38-62).

**Items dropped.** None dropped. Item P-7 is kept only in part: randomization and blinding plainly do not apply to measurements on a few alloy samples, so the item is applied to its last clause (choices fixed before the data were seen).

**Items from the core cards** (question; source; where it applies):

| Item | Question (short) | Source | Where it applies in the paper |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is it said where? | C-AVAILABILITY 1 | Whole paper; the section headed "Supplementary material"; the Ic(H) curve and the Cu20wt%Nb phase diagram ("Ref. [XX]") |
| P-2 | Is the analysis described precisely enough to repeat it? | C-AVAILABILITY 2 | Extraction of Tc, TcJ, Hc values and Ic; fit of Eqs. 45-55; flux-area argument (Eqs. 57-62) |
| P-3 | Does each reported quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Tc(0) = 8.2 K; Hc1, Hc2, Hc1J, Hc2J (given to 0.01 Oe); ΔH ≈ 24 Oe; Ic and Jc |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | xi, lambda, kappa (Eqs. 5-18); E_J (Eqs. 31-37); ⟨a⟩ and ⟨d⟩ (Eqs. 57-62) |
| P-5 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | Hall sensor and magnet residual field (Sec. II.III); magnetometer and ac-susceptibility calibration, thermometry |
| P-6 | Is there a control in which the claimed effect should be absent? | C-CONTROLS 1 | Double transition; Ic(H) oscillations; Hall-sensor field correction |
| P-7 | Were choices fixed before the data were seen (randomization and blinding not applicable)? | C-CONTROLS 2 | Criteria for Tc, for Hc values and for Ic; which curves are shown; choice of H1 and of the exponent in Eq. 55 |
| P-8 | Is each ordinary alternative to each headline interpretation tested by measurement? | C-CONTROLS 3 | Abstract sentences on the double transition, quantum interference, the 3D Josephson array |
| P-9 | Is every step from raw data to plotted or quoted result described? | C-PROCESSING 1 | M(T), M(H), chi'(T) normalisation and units; "normalized" R; extraction of Ic from I-V; correction of the field axis; fit of Eq. 45 |
| P-10 | Is the unprocessed data shown or available beside the processed version? | C-PROCESSING 2 | Ic(H) (absent); R(T); M(T); I-V curves (raw ones are shown) |
| P-11 | Do the features the claims rest on survive reasonable processing choices? | C-PROCESSING 3 | 10^-7 V criterion only; onset criterion for Tc; H1, exponent and zeta in the fit |
| P-12 | For each tier-3 claim, is the evidence stronger than for a routine result? | C-EVIDENCE 1 | Quantum-interference oscillations; 3D Josephson-junction array; quantum fluctuations |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Double transition (M(T), chi'(T), R(T)); oscillations (I-V only) |
| P-14 | Does each conclusion correspond to a specific result in the body? | C-EVIDENCE 3 | Abstract and Sec. IV against Secs. II-III |
| P-15 | Does any value lie beyond established limits or far from others' best values, and is it accounted for? | C-EVIDENCE 4 | Hc2 = 15 kOe, Hc1 = 400 Oe, kappa = 2.858 against pure Nb; "nanometric" grains of about 1 μm; rho of 10^-24 Ω cm; Jc |
| P-16 | Does each quantity have the same value and units wherever it appears? | C-CONSISTENCY 1 | Grain size; anneal time; Tc and TcJ in Figs. 1-8; Hc2 (1.5 T and 15 kOe); maximum fields; sample labels in captions |
| P-17 | Can the quoted derived numbers be recomputed from the inputs? | C-CONSISTENCY 2 | Table 1 density; Eqs. 5, 7-10, 12-14, 17-18, 20, 26, 32-37, 48, 59-62; Jc values |
| P-18 | Does each figure show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs. 7-8, 12-13, 14-18; the figures that exist only as "Ref. [XX]" captions |
| P-19 | Where two figures are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 17 and 18 (same sample, 4 K); Figs. 14 and 15; Fig. 12 and its "inset" Fig. 13 |
| P-20 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | Two samples out of more than 50; one sample per composition and per measurement |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Characteristic fields and temperatures; "excellent agreement" statements |
| P-22 | Are exclusion, selection and stopping choices fixed in advance or disclosed? | C-STATISTICS 3 | Which curves are shown; fields chosen for each angle; fit parameters |
| P-23 | Is the scatter what the measurement should give? | C-STATISTICS 4 | M(H) loops, I-V noise, Ic(H) features of about 24 Oe against a 5 Oe field step |

**Ad hoc items for techniques without a card** (up to five per headline technique; each names a benchmark, which goes through Phase 7):

| Item | Question | Technique | Benchmark source | Applies to |
|---|---|---|---|---|
| P-24 | Is the Ic criterion given as an electric field with the voltage-tap spacing, and is Ic(H) shown as a curve with its scatter? | Critical current from I-V | Talantsev et al., AIP Advances 7, 2017 (C-018): Ic is defined with a threshold electric field, convention 1 μV/cm | Figs. 16-18; Ic(H) figure |
| P-25 | Are heating, contact resistance, current ramp rate and self-field excluded as shapers of the I-V curves at currents up to about 0.2 A? | Critical current from I-V | Unverified judgement (standard four-terminal practice) | Figs. 16-18 |
| P-26 | For oscillations of about 24 Oe: is the field step at most a quarter of the period, is the field history (sweep direction, remanence) shown, and is the period reproduced? | Ic(H) oscillations | Buisson, Giroud and Pannetier, Europhys. Lett. 12, 727 (1990) (C-015): sharp Ic spikes at integer and fractional flux per cell | Abstract; Sec. III |
| P-27 | Does the period equal Φ0 divided by an independently measured loop area, and does it change with the geometry? | Interference interpretation | Buisson et al. (C-015); Abílio et al., PRL 83, 5102 (1999) (C-016) | Eqs. 57-62 |
| P-28 | Does the cited model for a random three-dimensional network predict oscillations, or a central peak and decay? | Interference interpretation | Raboutou, Peyral and Rosenblatt, AIP Conf. Proc. 58 (1980) (C-013): model reproduces "the critical current peak at H=0"; Rosenblatt et al. (C-012) | Eqs. 38-56 |
| P-29 | Are Hc1, Hc2, Hc1J, Hc2J defined by a stated criterion, corrected for demagnetization, and compared with pure Nb? | dc magnetization | Alekseevskiy et al., arXiv:2506.01330 (C-001); Finnemore et al., Phys. Rev. 149, 231 (1966) (C-002) | Figs. 9-13; Table 2 |
| P-30 | Is chi' given with units and normalisation, and is its dependence on excitation amplitude and dc field shown and read with the critical-state models? | ac susceptibility | Araújo-Moreira, Ortiz and de Lima, J. Appl. Phys. 80, 3390 (1996) (C-008) | Figs. 3-6 |
| P-31 | Is the field dependence of the lower transition compared with a Josephson-coupling description, as done for double transitions in other granular superconductors? | ac and dc magnetization | Wen et al., PRL 82, 410 (1999) (C-006); de Lima et al., EPL 51, 174 (2000) (C-007) | Figs. 1-8 |
| P-32 | Are grain size and spacing given with the number of grains counted, the imaging conditions and uncertainties, and are the values compatible with each other (areal coverage at most 1)? | SEM statistics | The authors' own full report, de Almeida et al., arXiv:2309.06385 (C-019); standard practice otherwise unverified judgement | Sec. II.I; Eqs. 57-62 |
| P-33 | Are the sensitivity, linearity and offset of the Hall sensor and the magnet remanence shown, so that 1 Oe fields can be trusted? | Hall-sensor field calibration | Unverified judgement (standard practice) | Sec. II.III |

**User concerns.** None (standard review). No item tagged `user`.

## Part B: Reference triage

Records were checked through Crossref, OpenAlex and arXiv (web access available). A "matches" result means authors, title, venue, year and volume agree with the record found. "Notices: none found" means no correction, expression of concern or retraction was attached to the record that was found.

### References that matter to the argument

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [16] de Almeida, Aguiar, Passos, J. Electr. Electron. Eng. 3(2), 2024 | Source of the synthesis, SEM images, grain statistics (one of several supports for A-02 to A-04, E-09; basis of the sample description) | Intro; Sec. II.I (several times); Sec. III | Mismatch: the DOI given, 10.33140/JEEE, is a journal-level identifier. The work is at arXiv:2309.06385 and SSRN 10.2139/ssrn.4797006 (same title and authors) | none found | high |
| [23] Rosenblatt et al., AIP Conf. Proc. 58, 33 (1980), with items (a)-(f) | Theoretical basis of the effective-medium model and the Ic(H) fit (Eqs. 38-56); supports headline claims | Intro; Sec. III; Sec. V | Matches for [23], (a), (b), (c), (e), (f). For (e) the record lists the authors as Raboutou, Peyral, Rosenblatt (paper: Rosenblatt, Peyral, Raboutou). (d) not checked: Crossref rate limit | none found | high |
| [34] Wen et al., PRL 82, 410 (1999) | Support for the double-transition interpretation (B-03); also cited for the exponential critical-state model | Sec. II.II; Sec. III | Matches | none found | high |
| [35] de Lima et al., EPL 51, 174 (2000) | Support for the double-transition interpretation (B-03) | Sec. II.II | Matches | none found | high |
| [18] Kulkarni et al., Int. J. Hydrogen Energy 37, 19092 (2012) | Cited for the intrinsic Josephson effect; named as the source of six SEM and photo captions | Intro; six captions (pp. 4-6) | Matches the record found, but the record is a fuel-cell paper, which does not match the use; the text elsewhere names Ref. [16] as the source of the images | none found | high |
| [1] Onnes, Commun. Phys. Lab. Leiden (1911, 1922) | Source of Tc of bulk Nb, "(9.25 ± 2.02) K", the baseline for the 1.05 K depression (C-05) | Intro; Secs. II.I and III | not checked (historical report, no identifier) | not checked | high |
| [47] Bean and Livingston, PRL 12, 14 (1964) | Cited for the Bean critical-state model | Sec. III | Matches; the title is "Surface Barrier in Type-II Superconductors" | none found | medium |
| [46] Araújo-Moreira, Ortiz, de Lima, J. Appl. Phys. 80, 3390 (1996) | Exponential critical-state model for ac susceptibility (paper cites [34] for it) | Sec. III | Matches | none found | medium |
| [45] Chen and Goldfarb, J. Appl. Phys. 66, 2489 (1989) | Critical-state models of susceptibility (Kim model) | Sec. III | Matches (C-027) | none found | medium |
| [14] Fihey et al., J. Mater. Sci. 11, 2307 (1976) | Cooling rate and precipitate size; phase diagram; solubility | Intro; Sec. II.I; Sec. II.II | Matches | none found | medium |
| [24] Roberge and Fihey (1977), [25] Li et al. (1998), [26] Tsuei et al. (1973) | Solubility of Nb in Cu and Cu in Nb, the source of the 1.05 K depression argument | Sec. II.I; Sec. II.II | Matches | none found | medium |
| [19] Buisson et al. (1990), [20] Abílio et al. (1999), [21] Itzler et al. (1994) | Wire networks as a reference system; also the benchmark for the interference interpretation | Intro | Matches | none found | medium |
| [36] Deutscher and de Gennes, in Superconductivity (1969); [38] Lynton (1969); [39] Blatter et al., Rev. Mod. Phys. 66, 1125 (1994) | Sources of v_F, of the xi formula, of lambda_0 for Nb (Table 2, 470 Å) and of E_J; numbers feed C-02 to C-06 | Secs. II.II, II.III, III | [39] matches; [36] and [38] are books, not checked | [39] none found | medium |
| [40] Schmidt (1997); [41] Maxwell (1873); [42] Larrimore web page; [43] Kittel (1996) | Resistivity of superconductors (10^-24 Ω cm), the Maxwell estimate, Cu resistivity, "Debye" temperature dependence | Sec. II.III | Books and a web page, not checked | not checked | medium |

### Background references (low priority, one line)

[2] Onnes and Tuyn, [9], [10] (news item), [12] (news forum item), [13], [15], [22] (thesis; not cited in the text), [28], [29], [33], [37], [44]: not checked (books, reports, news items or old papers with no identifier). [3] Flokstra (2018), [4] Chen (2017), [5] Gedik (2003), [6] Barba-Ortega (2016), [7] Drees (2014), [8] Bozat and Gedik (2003), [11] Miyata (2015), [17] Bednorz and Müller (1986), [27] Meissner and Ochsenfeld (1933), [30] Josephson (1962), [31] Giffard et al., Prog. Quantum Electron. 4, 301 (1976), [32] BCS (1957): record matches in Crossref, OpenAlex or arXiv. No notice found on any of them. Only [16] and [18] differ from their use (see above).

### Incomplete or placeholder citations in the text

- "Ref. [XX]" appears 11 times (pp. 13 and 29-32), standing in for the Cu20wt%Nb phase diagram, the Ic(H) oscillation curve and its fit, and the M(H) inset. No reference [XX] exists.
- Six figure captions on pp. 4-6 begin "Shown in Ref. [18]" while the text says the images are in Ref. [16].
- References to figures and graphs that do not exist or do not match: "figure 19" (Fig. 12 caption), "graph 25" and "graph 15" (Sec. II.II), "figure 26" (Sec. III), "see ... the references [36] [40]" next to a printed "??", and "equation 46?".
- Ref. [16] carries an incomplete DOI (see above); [42] is a web page with no date.

### Relevant work the paper does not cite (only where a source was opened)

- Alekseevskiy et al., arXiv:2506.01330 (C-001): measured Hc1, Hc2, kappa, xi and lambda of high-purity Nb with a full parameter table; the paper compares its derived xi, lambda and kappa with "pure Nb" using only books [36] and [38].
- Talantsev et al., AIP Advances 7 (2017) (C-018): the electric-field definition of the critical current; relevant because Ic here is defined by a bare voltage of 10^-7 V with no tap spacing.
- Bean, Rev. Mod. Phys. 36, 31 (1964) (C-010): the source of the critical-state model cited as Bean and Livingston [47].

### Reading list for Phase 4 (high priority, plus main outside supports)

[16], [23] (items read: main entry, (c), (e)), [34], [35], [46], [47], [18], [1], and [19], [20], [21]. [38], [39] and [36] could not be read (books and a paywalled review): this limit is stated in the synthesis.
