# Review of "Native-oxide-driven layer asymmetry, two-step switching and exchange bias in Co/Ir/Co trilayers"

| | |
|---|---|
| Paper | arXiv:2610.33595, version v2 (18 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-19; no correction, concern or retraction; no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50), unmodified |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0 to 6). Phase 7 ran in a fresh sub-agent on the same model identifier, started without an effort setting; its effort was not shown to either the sub-agent or the parent: effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies sputtered Si/Co(tCo)/Ir(5 nm)/Co(tCo) trilayers (tCo = 2, 4, 6, 10 nm) without a cap and argues that a native CoO-rich oxide on the top Co layer makes the two nominally identical Co layers magnetically inequivalent (the top layer about 1.1 nm thinner in magnetic thickness), splits the zero-field-cooled magnetization step into two for the 4 and 6 nm stacks, and pins the metallic Co below it, giving a coercivity above 1 kOe and a loop shift of about 50 Oe in the 4 nm stack. What holds: the 10 nm stack has a Co²⁺-rich surface layer of about 2 nm (A-07); the ZFC steps are ferromagnetic depinning and not superparamagnetic blocking (D-07); the 4 nm stack has HC = 1.13 kOe and a +48 Oe shift at 175 K that are gone by 250 K (C-01, E-01); and a few quantitative checks reproduce. What does not: the oxide is measured on one stack and assumed for all; the 1.1 nm top–bottom asymmetry follows from unverified equalities and the paper's own magnetization data give a non-constant inactive thickness; the two ZFC stages are not shown to be the two layers; and the oxide's role is not shown by any oxide-free control. The single most important reason is the missing control: the paper's own conclusion says the features "should be checked against capped references".

**In plain language.** The authors made stacks of two cobalt films separated by iridium and left the top one exposed to air, so it rusts a little. They measured how the magnetism changes with temperature and say the rust makes the two films behave differently and causes a small magnetic shift at low temperature. The measurements show that the rust is there and that something changes in the magnetism at low temperature. They do not show that the rust is the cause, because there is no comparison with a protected stack, and several numbers that tie the two together are assumptions.

## 2. What the paper establishes

- The stacks are nanocrystalline with no resolved secondary phase (A-01, A-04), with Scherrer sizes of 4.9–6.6 nm (A-02) and total thicknesses that follow nominal values for the 6 and 10 nm stacks and are 2–3 nm larger for the 2 and 4 nm stacks (A-03). The paper states the limits of each technique clearly.
- The 10 nm stack has a Co²⁺-rich top surface with about 70% oxidised Co 2p signal (A-05), and a native oxide of about 2 nm consuming about 1.1 nm of Co follows from the overlayer arithmetic, which reproduces (A-07); the uncertainty is of order 40%.
- MS rises from about 550 to 1250 emu/cc with M0 consistent with bulk Co (B-01, B-02, B-04); the 2 nm stack shows signs of thin or discontinuous Co (B-12).
- HC at 175 K is 445, 1134, 410 and 240 Oe (C-01); the ZFC curves rise in one or two steps with no ZFC maximum and a flat FCW branch (D-01, D-03, D-04), which is ferromagnetic behaviour rather than superparamagnetic blocking (D-07).
- The 4 nm stack shows a loop shift of +48 Oe at 175 K and a coercivity above 1 kOe, both gone by 250 K (E-01, E-09). The paper states its own limits openly: it says the step assignment "cannot be decided from these data" (D-08), calls the −55 Oe shift of the 2 nm stack open (E-07) and recommends capped references (F-04).
- Done well: well-resolved XRR fringes, stated limits of Scherrer and SAED analysis, an explicit and reproducible overlayer estimate, a stated test of the superparamagnetic alternative, and a clean statement of what field-cooled loops would add.

## 3. Main problems

### 3.1 Critical

No finding is Critical. Every headline claim that falls short has a narrower form that its evidence supports.

### 3.2 Major

#### I-1: The oxide is measured on one stack and assumed for all four (A-06, A-08)

The only XPS is a depth profile of the 10 nm stack, with Co species and Ir traces and no O, Si or C trace (Fig. 5a). "Oxidation confined to the top surface" is therefore shown for the Co 2p species of that stack, not for buried interfaces or for the 2, 4 and 6 nm stacks (A-06). The paper assumes "a similar oxide" in all stacks and says it tests this against the magnetization; the magnetization intercept fixes only a sum of dead layers and oxide, so tox = 1.1 nm is an input to the fit and the "test" does not discriminate (A-08). The assumption is stated openly but is then carried as a result ("the two magnetic layers thus differ in thickness by tox ≈ 1.1 nm in every stack", Sec. 3.2.1; "In every stack, about 2.6 nm of Co is magnetically inactive", Sec. 3.2.3), so it is not a limitation the conclusions respect. Where the magnetization can be compared, the stacks differ (I-2). Resolved by XPS (with O 1s) or cross-sectional TEM/EELS on each stack and at the buried interfaces.

#### I-2: The 1.1 nm top–bottom asymmetry follows from unverified equalities, and the magnetization data do not give a constant inactive thickness (A-09, B-06, B-07, B-08)

The headline number is tox. It becomes the magnetic-thickness difference only if the Si/Co interface adds no more inactive Co than a Co/Ir interface (A-09: "which we take as sharp", while the introduction says Co–Si intermixing is expected) and the two Co/Ir interfaces are equal. The Eq. (2) intercept cannot apportion the deficit (B-07), and the paper's bookkeeping is not self-consistent (δ ≈ 0.77 nm in Fig. 7b would imply about 3.1 nm per stack under the usual normalisation, not 2.6 nm). With the paper's own MS values and M0 = 1422 emu/cc the inactive thickness is 2.4–2.7 nm for 2 and 10 nm but 3.1–3.5 nm for 4 nm and 3.9–4.0 nm for 6 nm (B-06, Table 1 vs Fig. 7a, which also disagree for the 4 nm stack by about 6%); XRR shows the 2 and 4 nm stacks 2–3 nm thicker than nominal (A-03), which the moment normalisation may not use. The asymmetry is thus not measured (B-08). Resolved by layer-resolved magnetometry (PNR or XMCD), cross-sectional TEM of the Si/Co interface, and moments normalised by measured thickness.

#### I-3: The causal claims have no control, and separate switching of the layers is not shown (D-08, F-01, F-02)

The two-stage ZFC rise in the 4 and 6 nm stacks is observed (D-03). Assigning the stages to the two layers is a hypothesis; the paper says which step belongs to which layer "cannot be decided from these data", and the single steps at 2 and 10 nm are explained afterwards, so the layer model has no test it could fail (D-08). Step heights are not compared with layer moments (about 48% for the first step of the 4 nm stack against 40% expected for the top layer). Alternatives (two populations in one layer, vertical inhomogeneity, run-to-run differences with one stack per thickness) are not excluded. No capped, etched or oxide-free stack was measured, so "this oxide ... governs their reversal" and "a native oxide produces" are stronger than the evidence (F-01, F-02); the paper's last paragraph says "can create" and calls for capped references. Resolved by the same stacks with a capped (or etched) top layer, a single Co/Si film, and a deliberately asymmetric trilayer.

#### I-4: The oxide-pinning and exchange-bias attribution is not shown (E-03, E-08)

The loop shift is from one zero-field-cooled loop per stack at 175 K, +48 Oe for 4 nm and −55 Oe for 2 nm, against a magnet offset that the paper puts at about 20 Oe and did not measure (E-02, E-03). No field-cooled loop, cooling-field dependence, training or oxide-free comparison is shown. The coercivity attribution is "tentative" in the text but "pins" in the abstract. The paper's last sentence concedes that field-cooled loops "would also establish the sign of the bias and the oxide pinning in the present stacks", but the abstract, Sec. 3.2.3 and the Conclusion state the attribution as established. The paper's own numbers do not fit a top-layer-only origin of the 1.1 kOe: by Table 1 the top layer carries 40% of the 4 nm stack's magnetic thickness, and HC defined at M = 0 is the switching field of the larger layer, the bottom one, 5 nm of Ir away from the oxide; Fig. 6a shows one broad step covering most of the moment (C-03). The 4 nm stack is also the outlier in XRR thickness and inactive thickness, so a run-specific difference is an alternative (E-08). Resolved by field-cooled loops in both polarities on capped and uncapped stacks and a repeat deposition.

#### I-5: The dismissal of a grain-size origin of the coercivity pattern is not shown (C-02, F-03)

The argument is that D changes by about 30% while HC changes almost fivefold. In the random-anisotropy model that the paper cites for L0, HC rises as D^6 (3D) or about D² (2D films) below the exchange length and peaks near D = L0 (Bachleitner-Hofmann et al., arXiv:1610.03630, opened in full; C-003). A 32% change in D gives a factor of 1.7 for the 2D exponent and 5.3 for the 3D one, and the paper's grains are at L0 ≈ 5.8 nm (recomputed from its A and K1). The film is between the 2D and 3D cases. "Interface chemistry thus controls the thickness dependence ... grain size ... at most a secondary role" (F-03) is a hypothesis. The strongest reply is that D rises only 4.98 → 5.22 nm (+4.8%) between the 2 and 4 nm stacks while HC rises 2.5 times, which no D^n law with n ≤ 6 gives (1.3). That narrows the finding but does not remove it: D is an out-of-plane width of a composite Ir/Co reflection without uncertainty, no lateral grain size was measured for the 4 nm stack, and the lateral sizes of the 2 and 6 nm stacks (3.3 and 4.7 nm) differ by 42%. Resolved by HC against measured grain size at fixed thickness, or a model with the film exponent.

## 4. Minor and cosmetic points

- A-10: structure "changes little" holds for crystallite size, not for the 23–24% thickness excess of the 2 and 4 nm stacks.
- B-03: "rather than a reduced moment per Co atom" is not tested; a dead layer and a reduced-moment alloy region give the same intercept.
- B-05: a 0.010 nm change of δ (Fig. 7b, axis 0.768–0.778 nm) has no uncertainty and is within the residuals of a four-point fit.
- B-09: ttop = 0.15 nm is a small difference of uncertain terms (±0.4 nm or more).
- B-10: exchange decoupling at 5 nm is expected (Parkin, C-001); magnetostatic coupling is acknowledged and untested.
- B-11: the 1 nm cut-off for Ir is not in the Parkin abstract that was opened (C-001); only oscillatory coupling, weakest for 5d metals, is established.
- D-02: "sharp" does not describe the 6 nm stack, whose ZFC rise spans roughly 120–270 K.
- D-05, D-06, D-09: the ZFC state is not shown on a moment scale; the HC = 200 Oe check uses four temperatures and a 75 K interpolation; the merged steps at 10 nm are a post-hoc reading.
- E-02, E-04, E-05: the magnet offset is not measured; Ambrose and Chien (C-002) concern the Néel temperature of CoO/SiO2 layers, not blocking in Co/CoO; the 1/t pinning trend is not followed by the 2 nm stack.
- E-06: "3.5 and 7 times thicker than that of the 3 nm stack" refers to a stack that is not in the series; Table 1 gives 1.9 and 3.7, so predicted shifts are 25 and 13 Oe, not 14 and 7 Oe.
- Table 1 gives 863 emu/cc for the 4 nm stack while Fig. 7a shows about 810.
- Fig. 9 has no ordinate scale; the Fig. 1 caption omits the incidence angle; refs. [36] and [37] end in empty parentheses; refs. [17], [56] and [72] are bare DOIs; the Fig. 3 caption and Fig. 9 text refer to "(ii)" panels that are labelled (a)–(h).
- F-05: the novelty statement was not checked.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Opened in this run: [33] Parkin (abstract; supports oscillatory coupling, weakest for 5d metals; the 1 nm cut-off was not seen), [75] Ambrose and Chien (abstract; finite-size scaling of the Néel temperature of CoO layers, not blocking in Co/CoO), [45] Herzer (abstract; D⁶ law, maximum and 1/D fall), [46] Strohmeier (abstract; uniform-overlayer method), [52] Zhang and Willis (abstract; Curie temperature falls with thickness) and, outside the paper's list, Bachleitner-Hofmann et al. (full text; random-anisotropy scaling). Opened but not confirming what the review attaches: [47] (abstract gives no λ value), [53] (abstract does not address active volume), [60] (abstract does not address coercivity enhancement), [65] (abstract concerns superparamagnetic blocking distributions). Records only: [14], [20], [48], [54], [59], [76]. A record check of the other references found 30 matching records (first author, year, journal, volume and page); the registry rate-limited the rest, which are marked not checked. No notice (correction, concern, retraction) was found on any record looked up. Whether background references support their sentences was not examined. The self-citations were checked only as records.

## 7. Methods

See `05_methods.md`. The structural characterisation (Topic 6) is sound for the claims it makes. The XPS, dead-layer analysis, sample set and replication, magnetometry offset, exchange-bias protocol and controls (Topics 1–5, 7, 8) have gaps that bear on the headline claims; internal consistency is mostly good with the exceptions listed in I-2 and E-06; data are "available on request".

## 8. What would settle the open questions

Smallest set that resolves the Major findings (no Critical finding): (1) the four thicknesses with a capped (or oxide-etched) top Co layer in the same protocol (I-1, I-3, I-4); (2) field-cooled loops in both polarities at 5–7 temperatures between 10 and 300 K, with a reference for the magnet offset (I-4); (3) XPS with O 1s on every stack and cross-sectional TEM of the Si/Co interface (I-1, I-2); (4) moments normalised by XRR thicknesses with fit uncertainties, and a layer-resolved measurement (PNR or XMCD) (I-2, I-3). Further: Tsw at three measuring fields and a moment scale on Fig. 9 (D-05, D-06); HC in 10 K steps through 150–260 K; two or more depositions per thickness; HC against measured grain size at fixed thickness (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: oxidation confined to the top surface | established in part |
| A-07: about 1.1 nm of Co forms a CoO-rich layer about 2 nm thick | established (on the 10 nm stack, uncertainty about ±40%) |
| B-08: top layer about 1.1 nm magnetically thinner | established in part |
| D-07: thermally activated switching of continuous layers, not superparamagnetic blocking | established |
| D-08: 4 and 6 nm stacks switch their layers separately | established in part |
| E-08: oxide pins the Co beneath it (above 1 kOe, about 50 Oe) | established in part |
| F-01: the oxide makes the layers inequivalent and governs reversal | established in part |
| F-02: a native oxide produces asymmetry, two-step switching and exchange bias | established in part |
| F-03: interface chemistry controls the thickness dependence; grain size secondary | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The large width of these features indicates nanocrystalline films. | 1 | Supported | none | High |
| A-02 | D increases from 4.9 nm for tCo = 2 nm to 6.6 nm for … | 1 | Supported | none | Medium |
| A-03 | whereas appreciable deviations are observed for the thinner samples | 1 | Supported | none | High |
| A-04 | HRTEM and SAED thus show nanocrystalline stacks with no crystalline secondary phase detected. | 1 | Supported | none | Medium |
| A-05 | accounting for approximately 70% of the fitted Co signal, while the metallic component (778.1 … | 1 | Supported | none | Medium |
| A-06 | oxidation confined to the top surface | 2 | Partially Supported | Major | Medium |
| A-07 | about 1.1 nm of Co forms a CoO-rich layer about 2 nm thick | 2 | Supported | none | Medium |
| A-08 | we assume that they carry a similar oxide | 2 | Unsupported | Major | Medium |
| A-09 | the HF-cleaned Si/Co interface, which we take as sharp | 2 | Unsupported | Major | Medium |
| A-10 | The structure changes little across the series | 1 | Partially Supported | Minor | Medium |
| B-01 | It increases with tCo, from about 550 emu cm−3 for tCo = 2 nm … | 1 | Supported | none | Medium |
| B-02 | MS changes by less than 3% for tCo ≥ 4 nm but by about … | 1 | Supported | none | High |
| B-03 | The strong thickness dependence of MS is consistent with a reduced magnetically active Co … | 2 | Partially Supported | Minor | Medium |
| B-04 | which is consistent with the reported bulk value for hcp Co (1400–1450 emu/cc) | 1 | Supported | none | Medium |
| B-05 | A small but systematic increase in δ of ∼0.768 nm at 175K to 0.778 … | 1 | Unsupported | Minor | Medium |
| B-06 | Each stack thus contains tin ≈ 2 × 0.75 + 1.1 = 2.6 nm … | 2 | Contradicted | Major | Medium |
| B-07 | whereas the bottom layer loses only δ ≈ 0.75 nm | 2 | Unsupported | Major | Medium |
| B-08 | making the top layer’s magnetic thickness about 1.1 nm smaller than the bottom layer’s | 2 | Partially Supported | Major | Medium |
| B-09 | less than one monolayer of magnetic Co (about 0.15 nm) remains in the top … | 2 | Partially Supported | Minor | Low |
| B-10 | which decouples the two Co layers so that each responds to its own interfaces | 2 | Partially Supported | Minor | Medium |
| B-11 | it is significant only for Ir layers thinner than about 1 nm [33] | 1 | Partially Supported | Minor | Medium |
| B-12 | that part of the moment of this stack resides in very thin or discontinuous … | 1 | Supported | none | Medium |
| C-01 | HC is about 1133 for tCo = 4, against about 445, 410 and 240 … | 1 | Supported | none | Medium |
| C-02 | The grain size does not account for this behaviour. | 2 | Unsupported | Major | Medium |
| C-03 | We therefore tentatively attribute the enhancement to coupling between the metallic top Co and … | 2 | Partially Supported | Minor | Medium |
| D-01 | The ZFC magnetization is low at low temperature and rises in one or two … | 1 | Supported | none | Medium |
| D-02 | the magnetization rises in sharp steps between 171 and 248 K | 1 | Partially Supported | Minor | High |
| D-03 | The step is single for tCo =2 and 10 nm and splits into two … | 1 | Supported | none | Medium |
| D-04 | The nearly temperature-independent FCW branch up to 380 K argues against a significant superparamagnetic … | 2 | Supported | none | Medium |
| D-05 | is insufficient to reverse the remanent magnetic state established during zero-field cooling, whereas above … | 2 | Partially Supported | Minor | Medium |
| D-06 | These values lie within 20 K of the observed steps, except for the 6 … | 2 | Partially Supported | Minor | Medium |
| D-07 | marking thermally activated switching of continuous layers rather than superparamagnetic blocking | 2 | Supported | none | Medium |
| D-08 | 4 and 6 nm stacks switch their layers separately | 2 | Partially Supported | Major | Medium |
| D-09 | the two layers behave as bulk-like Co, and their steps merge at 171 K | 1 | Unsupported | Minor | Medium |
| E-01 | The 2 nm stack shows about −55 Oe, and the 6 and 10 nm … | 1 | Supported | none | Medium |
| E-02 | Shifts of this size persist up to 380 K, above the Néel temperature of … | 1 | Partially Supported | Minor | Medium |
| E-03 | The loop shifts arise from exchange coupling between the metallic top Co and the … | 2 | Unsupported | Major | Medium |
| E-04 | places the blocking temperature of the oxide below the bulk Néel temperature of CoO … | 2 | Partially Supported | Minor | Medium |
| E-05 | It is therefore strongest for tCo = 4 nm, where only 2.2 nm of … | 2 | Partially Supported | Minor | Medium |
| E-06 | so the same coupling would shift their loops by only about 14 and 7 … | 1 | Contradicted | Minor | High |
| E-07 | we leave the origin of this shift open | 1 | Supported | none | High |
| E-08 | the antiferromagnetic oxide pins the metallic Co beneath it strongly when 1–2 nm remain … | 2 | Partially Supported | Major | Medium |
| E-09 | so the coercivity enhancement of the 4 nm stack vanishes in the same temperature … | 1 | Supported | none | Medium |
| E-10 | A simultaneous loss of coercivity enhancement and loop shift is characteristic of a ferromagnet … | 1 | Supported | none | Low |
| F-01 | this oxide makes the nominally identical Co layers of sputtered Si/Co/Ir/Co trilayers (tCo = … | 2 | Partially Supported | Major | Medium |
| F-02 | A native oxide produces layer asymmetry, two-step switching, and low-temperature exchange bias. | 2 | Partially Supported | Major | Medium |
| F-03 | Interface chemistry thus controls the thickness dependence; the grain size, which changes by only … | 2 | Partially Supported | Major | Medium |
| F-04 | so these features should be checked against capped references before they are attributed to … | 1 | Supported | none | Medium |
| F-05 | Less attention has gone to how the Co thickness affects the structure, the interface … | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Parkin, Phys. Rev. Lett. 67, 3598 (1991) [33] | abstract | confirmed |
| C-002 | Ambrose and Chien, Phys. Rev. Lett. 76, 1743 (1996) [75] | abstract | confirmed |
| C-003 | Bachleitner-Hofmann et al., arXiv:1610.03630v3 | full text | confirmed |
| C-004 | Strohmeier, Surf. Interface Anal. 15, 51 (1990) [46] | abstract | confirmed |
| C-005 | Tanuma, Powell, Penn, Surf. Interface Anal. 43, 689 (2011) [47] | abstract | unverified |
| C-006 | Biesinger et al., Appl. Surf. Sci. 257, 2717 (2011) [48] | metadata | unverified |
| C-007 | El Khiraoui et al., Physica B 403, 2509 (2008) [54] | metadata | unverified |
| C-008 | Roy, Singh, Kumar, J. Mater. Sci.: Mater. Electron. 34, 762 (2023) [20] | metadata | unverified |
| C-009 | Mamiya et al., IEEE Trans. Magn. 41, 3394 (2005) [65] | abstract | unverified |
| C-010 | Nogués and Schuller, J. Magn. Magn. Mater. 192, 203 (1999) [59] | metadata | unverified |
| C-011 | Herzer, IEEE Trans. Magn. 26, 1397 (1990) [45] | abstract | confirmed |
| C-012 | Meiklejohn and Bean, Phys. Rev. 105, 904 (1957) [60] | abstract | unverified |
| C-013 | Singh and Kumar, J. Mater. Sci.: Mater. Electron. 33, 24942 (2022) [14] | metadata | unverified |
| C-014 | Zhang and Willis, Phys. Rev. Lett. 86, 2665 (2001) [52] | abstract | confirmed |
| C-015 | Sharma et al., J. Nanosci. Nanotechnol. 7, 2041 (2007) [53] | abstract | unverified |
| C-016 | Demirci et al., J. Supercond. Nov. Magn. 25, 2591 (2011) [76] | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; no raw data are available ("on reasonable request"), so values read from plots (MS, ZFC step heights, ΔHEB, XPS fractions) carry reading uncertainties of a few percent and were not recomputed from data.
- Publisher pages for [33] and [75] returned HTTP 403; only abstracts were reached through OpenAlex. Sources [14], [20], [48], [54], [59], [76] were checked at record level only; of the abstracts opened in Phase 7 only [45], [46] and [52] confirm what the review attaches to them. The 1 nm cut-off of [33] and the L0 formula of [45] were not seen; the grain-size finding rests on an open full-text source that reviews the same model.
- Record lookups for most background references were rate-limited and are marked not checked.
- Statements that rest on recollection and were not verified: the usual 1–2 nm thickness of a native CoO layer; the partial reduction of cobalt oxides under Ar⁺ sputtering (not used in any verdict).
- Magnetometry, XPS and TEM details (sample counts, offset, fit models) are unstated by the paper, so several items could only be marked "not enough detail to tell".
- The literature behind the novelty statement (F-05) was not searched.
