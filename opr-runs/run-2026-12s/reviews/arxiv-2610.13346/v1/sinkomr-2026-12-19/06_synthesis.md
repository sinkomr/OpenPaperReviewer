# Review of "Interplay of disorder and spin liquid physics in the triangular-lattice antiferromagnet YbZn2GaO5"

| | |
|---|---|
| Paper | arXiv:2610.13346, version v1 (9 Oct 2026) |
| Notices on the paper | none found on the arXiv abstract page; the related-DOI journal page was not read |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0-6); Phase 7 (separate agent, same model id): effort 10, the value of the session's reasoning_effort setting, whose scale the tool does not name |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It is a draft for a qualified person to check.

## 1. Summary

The paper reports 71Ga NMR (spectra, Knight shift, quadrupolar broadening, T1 from 1.3 K) and zero- and longitudinal-field muSR (to 30 mK) on single crystals of YbZn2GaO5, a candidate Dirac spin liquid that was reported to be free of Ga/Zn disorder. Its main results hold: two Ga NMR lines in a 1:2 weight, a broad quadrupolar background, and relaxation that persists to 30 mK without freezing, so the crystals contain substantial Ga/Zn mixing and the spins stay dynamic. The independent neutron study cited by the paper gives the same size of mixing. The abstract's closing inference, that the persistent dynamics "may indicate the survival of QSL-like excitations despite such disorder", is hedged and stands as worded: nothing measured here separates a spin liquid from a disorder-induced state, and the paper's own Sec. IV says so. The residual weaknesses are in the details: the NMR relaxation was taken at 1.85-9 T, where the magnet is about half polarised, the muSR background is fixed and undetermined, and the link between disorder and the distributed dynamics is a hypothesis. No finding reaches Major or Critical.

**In plain language.** The material was thought to be a clean crystal in which spins might form a quantum liquid. Nuclear and muon probes show that the two metal ions Ga and Zn are in fact strongly mixed on their sites, to roughly the extent of a random arrangement. The spins nevertheless keep fluctuating down to 0.03 K above absolute zero and do not freeze. Whether the fluctuations are a spin liquid or a disorder effect is not settled by these measurements.

## 2. What the paper establishes

- **Site mixing (B-01, B-02, B-03, B-04, B-05, B-07, B-09, B-10, F-01, F-05):** two Ga environments with weights 1:2 at all temperatures, with shifts, hyperfine couplings (about -14 and +71 mT/muB measured, recomputed from Fig. 1d), T1 and T2 that differ; a broad satellite background of width comparable to nuQ. The site assignment and the neutron refinement of Ref. 19 [C-003] give nearly the same Ga fraction on the Zn site (0.34 against 0.35(1)), and an NMR weight of 0.66-0.67 against 0.64 predicted from the neutron values. This is two independent methods agreeing.
- **Relaxation of Ga (C-02, C-03, C-04, C-05, C-07):** left-peak 1/T1 follows T^0.55-0.6 from 30 K to 1.3 K without a gap or anomaly at theta_CW, at 1.85-9 T; the high-T regime has E_A = 19(1) meV.
- **No order and no freezing of the bulk (D-01, D-02, D-05, D-06, D-10, E-01):** ZF decays are smooth to 0.03 K with constant initial asymmetry; lambda saturates at 0.30 us^-1 below 0.3 K; relaxation persists to 3.5 T, so it is dynamic. The recomputed Redfield plateau and roll-off of the second LF component (0.099 us^-1, 0.50 T) match Fig. 2e (E-04).
- **Distributed dynamics (E-03, E-06, E-07, E-08):** single-channel LF models fail (chi2_red 137 and 57), a two-component model fits (1.2), and the time-field scaling collapses over 0.01-0.5 T.
- **The closing inference (F-02):** as hedged ("may indicate"), it says no more than that persistent dynamics are compatible with QSL-like excitations, and Sec. IV p. 7-8 states that the data cannot tell this from a disorder effect.
- **Statements taken from other work (F-07, F-09, F-10, A-01, A-04)** match their sources or are limitations the paper states.

Practice done well: raw spectra and asymmetries are shown; the Supplement gives the demagnetisation correction, the two-exponential ZF alternative and the 2D+0D alternative with parameters; fixed parameters (tau1, A_b, f, m) are disclosed; the paper compares its numbers with Ref. 18; and it states that the effect of disorder on the dynamics is an open question.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None. The finding that Phase 3 rated Major (F-02, the closing inference of the abstract) was re-rated in Phase 7: the limitation it describes, that the data do not separate a spin liquid from a disorder-induced state, is stated by the paper in Sec. IV (p. 7: "it is difficult to determine the extent to which disorder influences the low-energy dynamics"; p. 8: "remains an open question requiring further investigation"), and the abstract's wording ("may indicate") matches it. The point is carried as a caveat in Sec. 4 and in Sec. 8.

## 4. Minor and cosmetic points

- **F-02 caveat (claim Supported as hedged):** persistence of dynamics (D-10), a power-law 1/T1 to 1.3 K (C-03) and a two-channel LF response (E-09) are not specific to a spin liquid, and the paper gives no model prediction to compare with. Ref. 18 [C-002], on which the QSL reading leans, finds a similar entanglement crossover in the disordered YbZnGaO4 and attributes the larger value in YbZn2GaO5 to the absence of disorder, which this paper's NMR removes. The NMR relaxation was measured at 1.85-9 T: M is about 1.1 muB per Yb at 5 T and 2 K (Fig. 1d), against a saturated 2.1(1) muB near 15 T in Ref. 18 [C-002], and the Zeeman energy at 9 T is about three times J1 (C-03, Topic 5).
- **F-06:** the 25 % neutron contrast is correct (Ref. 19 [C-003]), but Ref. 16 [C-001] itself calls it enough to make mixing "easier to detect" and Ref. 19 refines occupancies with it; "does not allow us to reliably determine" is the paper's judgement, and the paper then uses the Ref. 19 refinement as corroboration.
- **x = 0.68 +- 0.02 (B-06):** statistical only; it depends on the line assignment (the reverse assignment gives 0.32), and differs by 0.08 from the neutron 0.60(1). The weight 2/3 is that of a random Ga distribution, not stated by the paper.
- **A-03:** replication on two other crystals is asserted; the spectra are not shown.
- **B-08, B-11:** quadrupolar parameters are a qualitative parametrisation with no uncertainty on the widths; the CEF randomness at Yb is shown by Ref. 19, not by Ga NMR.
- **C-01:** the 1/T1 ratio of 5 holds at 7-60 K and drifts 30-40 % above 100 K; no right-peak data below 7 K.
- **C-06:** E_A = 19 meV is half the 38 meV CEF level and the process is not tested.
- **D-03, D-04:** the 1/3-tail test depends on A_b = 0.07, held fixed, whose assignment the paper doubts; with A_b near zero the long-time level would match a frozen state.
- **D-07:** Delta = 2.73 x 10^8 s^-1 recomputes, but its uncertainty (+-0.01 quoted, about +-0.08 from lambda alone) is understated and nu >> Delta follows from the assumed nu.
- **D-08, D-09:** "beta < 1 at all temperatures" holds under about 6 K only; the link to Ga/Zn disorder is not tested.
- **E-02, E-09:** the power-law plus Redfield and 2D+0D two-component forms fit equally; the identity of the channels is model-dependent (E-09); "the only consistent way" is too strong.
- **E-05:** lambda rises by 1.9, while the quoted 2000-fold slowing comes from a fitted Delta2 60 times smaller than the high-T Delta.
- **E-07:** gamma = 0.3 implies x = 0.70 by Ref. 32 [C-004]; the fit gives 0.54(11) and 0.79(3).
- **E-10, E-11:** the disorder-dynamics link is a hypothesis; the NMR-muSR difference is attributed to field without considering the different probe frequency.
- **F-03, F-04, F-08, F-11:** "ruled out" and "supports a QSL phase" and "fingerprints" are stronger than the sources; the T^2 heat-capacity inference of Ref. 16 is not reassessed with the mixing found.
- **Cosmetic:** the Fig. S3 caption says "saturation-recovery" for an inversion recovery; A_L = -6 against -14 + 7 = -7; the PDF is dated 12 Oct 2026 and arXiv 9 Oct 2026.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given.

## 6. References

Opened in full text: Ref. 16 [C-001] (supports as used; J1 is a comparison scale; it calls the Zn/Ga neutron contrast enough to detect mixing, which bears on F-06), Ref. 18 [C-002] (supports in part: the QFI statement, which it ties to the absence of disorder, and the E_A difference), Ref. 19 [C-003] (supports), Ref. 32 [C-004] (supports as method). Ref. 37 [C-005] was read as an abstract only (supports). Not opened: Refs. 9, 12, 21, 22, 24-26, 28, 30, 31, 33-35, 41 [C-006 to C-019]; the statements that rest on them are marked unverified, and for 10 of them only a record lookup matched. The Phase 1 record lookups of 22 further references matched; [22] could not be looked up. Citation verification is therefore partial.

## 7. Methods

Sound: raw spectra and decays shown; weights constant with T; couplings reproduce from the figures and sample geometry; the Redfield plateau, roll-off and Delta recompute; alternatives presented in the Supplement. Gaps: no T2 or per-point weight uncertainty; a qualitative site assignment; the fixed and large muSR background; field-to-field scatter in low-T 1/T1; NMR at a field comparable to the exchange scale and half the saturation moment; about 14 LF points for models with four to five parameters; data "on reasonable request".

## 8. What would settle the open questions

1. (Smallest set for the F-02 caveat.) LF-muSR and ZF-muSR, with A_b free or measured, on crystals of different Ga/Zn mixing, and NMR 1/T1 below 1 T at 1.3-5 K.
2. A calculated hyperfine and EFG for the 4f and 2b sites, T2 values and per-point weight uncertainties, and the 80 K spectra of the other crystals.
3. A model prediction for lambda(T) and 1/T1(T) for a Dirac liquid and for a random-singlet state, and the temperature dependence of the LF parameters.
4. Resonant X-ray diffraction on the NMR crystal.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: two inequivalent 71Ga crystallographic sites | established |
| B-07: broad distribution of quadrupolar frequencies | established |
| B-10: clear evidence of Ga/Zn site mixing | established |
| C-03: power-law 1/T1 consistent with persisting dynamics | established (at 1.85-9 T, to 1.3 K) |
| D-10: dynamics persist to 30 mK, no freezing | established |
| F-01: substantial structural disorder | established |
| F-02: persistence may indicate QSL-like excitations despite disorder | established as hedged (persistence shown; not selective for a QSL, as the paper says) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystals from the batch of Ref. 16 | 1 | Supported |  | Medium |
| A-02 | Repetition time set to avoid saturation | 1 | Supported |  | Medium |
| A-03 | Two other crystals show the same intensity ratio | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Sensitivity of muons to internal fields and order | 1 | Supported |  | Medium |
| B-01 | The central line splits into two peaks on cooling | 1 | Supported |  | High |
| B-02 | Two inequivalent 71Ga sites, unlike the ideal structure | 2 | Supported |  | High |
| B-03 | Line fractions of 1/3 and 2/3 | 2 | Supported |  | Medium |
| B-04 | Hyperfine couplings of -6 and 78 mT/muB | 2 | Supported |  | Medium |
| B-05 | Right line is the 4f (Zn) site | 2 | Supported |  | Medium |
| B-06 | Composition x = 0.68 +- 0.02 | 2 | Partially Supported | Minor | Medium |
| B-07 | Broad quadrupolar background | 2 | Supported |  | High |
| B-08 | Quadrupolar parameters | 2 | Partially Supported | Minor | Medium |
| B-09 | Broad distribution reflects random charge | 2 | Supported |  | Medium |
| B-10 | Clear evidence of Ga/Zn site mixing | 2 | Supported |  | High |
| B-11 | Local CEF randomness | 2 | Partially Supported | Minor | Medium |
| C-01 | Same 1/T1 temperature dependence on both lines | 1 | Partially Supported | Minor | Medium |
| C-02 | Power-law exponent 0.58(3) for T <= 30 K | 2 | Supported |  | Medium |
| C-03 | Power law consistent with persisting dynamics | 2 | Supported |  | Medium |
| C-04 | Activation energy 19(1) meV | 1 | Supported |  | Medium |
| C-05 | A field-induced mechanism ruled out | 2 | Supported |  | Medium |
| C-06 | Raman-like process with the 38 meV level | 1 | Unsupported | Minor | Medium |
| C-07 | No clear field dependence | 1 | Supported |  | Medium |
| D-01 | Smooth decay down to 30 mK, no oscillation | 1 | Supported |  | High |
| D-02 | No long-range magnetic order | 1 | Supported |  | High |
| D-03 | Absence of the 1/3 tail means no freezing | 2 | Partially Supported | Minor | Medium |
| D-04 | A_b = 0.07 is sample-holder background | 1 | Unsupported | Minor | Medium |
| D-05 | lambda and beta saturate below 0.3 K | 1 | Supported |  | High |
| D-06 | Persistent, gapless dynamics | 2 | Supported |  | Medium |
| D-07 | Field width and fast-fluctuation regime | 1 | Partially Supported | Minor | High |
| D-08 | beta < 1 at all temperatures | 2 | Partially Supported | Minor | Medium |
| D-09 | Distributed rates understood as Zn/Ga disorder | 2 | Unsupported | Minor | Medium |
| D-10 | Dynamics persist to 30 mK without freezing | 2 | Supported |  | Medium |
| E-01 | Relaxation persisting to 3.5 T is dynamic | 1 | Supported |  | High |
| E-02 | Two components are the only consistent description | 2 | Partially Supported | Minor | Medium |
| E-03 | x1 = 0.54(11) | 1 | Supported |  | Medium |
| E-04 | Second component Delta2/2pi = 0.73(11) MHz | 1 | Supported |  | High |
| E-05 | Pronounced slowing of the dynamics | 2 | Partially Supported | Minor | Medium |
| E-06 | Collapse onto a universal curve | 2 | Supported |  | Medium |
| E-07 | Scaling indicates a broad distribution of timescales | 2 | Supported |  | Medium |
| E-08 | 2D+0D model fits comparably | 1 | Supported |  | Medium |
| E-09 | Two-channel dynamics | 2 | Partially Supported | Minor | Medium |
| E-10 | Distributed dynamics linked to Zn/Ga disorder | 2 | Unsupported | Minor | Medium |
| E-11 | NMR-muSR difference due to strong field effects | 2 | Unsupported | Minor | Medium |
| F-01 | Substantial structural disorder is established | 2 | Supported |  | High |
| F-02 | QSL-like excitations may survive despite disorder | 2 | Supported |  | Medium |
| F-03 | Spin-glass scenario ruled out | 2 | Partially Supported | Minor | Medium |
| F-04 | QFI based on Ref. 18 supports a QSL phase | 1 | Partially Supported | Minor | Medium |
| F-05 | Agreement with a neutron study | 1 | Supported |  | High |
| F-06 | Neutron contrast too weak to fix site occupancies | 1 | Partially Supported | Minor | Medium |
| F-07 | Extent of disorder's influence is hard to determine | 1 | Supported |  | High |
| F-08 | Site mixing established and spin-liquid fingerprints are constraints | 2 | Partially Supported | Minor | Medium |
| F-09 | Magnetically disordered, dynamically fluctuating ground state | 2 | Supported |  | Medium |
| F-10 | Proposed free of structural disorder in Ref. 16 | 1 | Supported |  | High |
| F-11 | T-squared heat capacity probes Dirac cones | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bag et al., PRL 133, 266703 (2024), arXiv:2305.20040 (Ref. 16) | full text | corrected |
| C-002 | Wu et al., PRL 135, 046704 (2025), arXiv:2502.00130 (Ref. 18) | full text | confirmed |
| C-003 | Zhao et al., PRB 113 (2026), arXiv:2507.12592 v1 (Ref. 19) | full text | confirmed |
| C-004 | Keren et al., PRB 64, 054403 (2001), arXiv:cond-mat/0107301 (Ref. 32) | full text | confirmed |
| C-005 | Shimokawa et al., arXiv:2505.11874 (Ref. 37) | abstract only | confirmed |
| C-006 | Slichter, Principles of Magnetic Resonance, 3rd ed. (1990) (Ref. 21), textbook | not reached | unverified |
| C-007 | Suter et al., J. Phys.: Condens. Matter 10, 5977 (1998) (Ref. 22) | not reached | unverified |
| C-008 | Amato and Morenzoni, Introduction to Muon Spin Spectroscopy (2024) (Ref. 24), textbook | not reached | unverified |
| C-009 | Mendels et al., PRL 98, 077204 (2007) (Ref. 25) | record only | unverified |
| C-010 | Uemura et al., PRB 31, 546 (1985) (Ref. 26) | record only | unverified |
| C-011 | Li et al., PRL 117, 097201 (2016) (Ref. 28) | record only | unverified |
| C-012 | Fåk et al., PRL 109, 037208 (2012) (Ref. 30) | record only | unverified |
| C-013 | Quilliam et al., PRB 93, 214432 (2016) (Ref. 31) | record only | unverified |
| C-014 | Kermarrec et al., PRB 84, 100401 (2011) (Ref. 33) | record only | unverified |
| C-015 | Keren et al., PRL 92, 107204 (2004) (Ref. 34) | record only | unverified |
| C-016 | Helton et al., PRL 104, 147201 (2010) (Ref. 35) | record only | unverified |
| C-017 | Li et al., PRL 118, 107202 (2017) (Ref. 9) | record only | unverified |
| C-018 | Ma et al., PRL 120, 087201 (2018) (Ref. 12) | record only | unverified |
| C-019 | Wysin, Demagnetization fields (2012), unpublished notes (Ref. 41) | not reached | unverified |

Status is set in Phase 7 from `citations.json`. "Record only" means that the DOI record matched the reference text and nothing more was read.

## Appendix C: Limits of this review

- Phases 0-6 were done by one agent in one context; Phase 7 by a fresh agent.
- The journal versions of Refs. 16, 18 and 19 were not read, only the arXiv versions; Ref. 19's journal numbers may differ from v1.
- Ref. 37 was read in abstract only. Refs. 9, 12, 21, 22, 24-26, 28, 30, 31, 33-35 and 41 (C-006 to C-019, the textbooks included) were not opened; for ten of them only the record was looked up.
- The Supplemental Material was read as appended to the arXiv PDF; the APS supplement page was not opened. Values read from plots have a reading uncertainty of about +-0.01 to +-10 %, as stated.
- The NMR and muSR raw data are not available, so none of the fits were repeated.
