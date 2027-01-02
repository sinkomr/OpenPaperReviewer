# Review of "Electrothermal behavior of superconducting nanowires buried in a commercial CMOS process"

| | |
|---|---|
| Paper | arXiv:2609.35624v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures switching and retrapping currents of TiN nanowires in the polysilicon-resistor layer of a 22 nm FD-SOI process between 0.15 and 1.19 K. The measurements and the main arithmetic hold up: the wires are strongly hysteretic, the retrapping current of the 50 um wires follows a (Ths^n - Tb^n)^1/2 law with n about 4 to 5 with an effective coefficient near 8 W/(m^2 K^4), and a length series shows that the contacts matter only below a few micrometres. The main weakness is the physical meaning of the coefficient. The data cannot tell phonon escape into the surrounding stack from electron-phonon transfer inside the film, and the estimate that dismisses the latter needs an unstated coupling four times the highest in the list of measured metal values examined here. The quoted thermal conductivity of about 20 mW/(m K) is the value at Tc, about 2.5 times the average the model calls for.

**In plain language.** A thin superconducting wire buried inside an ordinary computer chip, once driven into its resistive, self-heated state, stays there down to a small current because it loses heat poorly. The measurements show this well. They do not show where the bottleneck for the heat is: between the wire and its surroundings, or between the electrons and the atoms inside the wire.

## 2. What the paper establishes

- Strong hysteresis with Isw/Ir of 7.4 to 9.8 and a normal domain that spans most of the 50 um wire down to retrapping (A-05).
- Ir scales with width (A-06) and follows (Ths^n - Tb^n)^1/2, n = 4 to 5; a constant-kappa contact-cooling law is ruled out (B-01, B-02, B-03). This review reproduced the fits from the plotted points.
- An effective areal coefficient of about 8 W/(m^2 K^4) under the stated conventions (B-05).
- The length dependence matches neither 1/l nor a constant, turning over at a few micrometres at both widths, and an interpolation form follows it (D-04, D-05). This is the strongest evidence in the paper.
- The free-exponent fit is reported alongside n = 4, the effective nature of the coefficient is stated, and the dependence on width and on the Ths convention is discussed.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The bottleneck is not identified, and the electron-phonon estimate is unsupported (C-06, C-07)

Footprint scaling and the length plateau show that contact conduction does not set Ir in long wires. Phonon escape into the stack and electron-to-phonon transfer within the film both scale with footprint, and the fitted exponents (4.8, 5.0) are what clean-limit electron-phonon cooling gives. The paper argues electrons and phonons are nearly equilibrated (31 mK) but states no coupling constant. Its numbers imply about 1.6 x 10^10 W m^-3 K^-5 (this review's back-calculation), against 0.04 to 4 x 10^9 listed for metal films [C-004]. The data themselves need at least about 2 x 10^9 to carry the measured heat flux out of electrons at 1.3 K (3 nm film, no other volume taking part); a value near that bound would make electron-phonon transfer the whole bottleneck. So the paper's "order-of-magnitude" caveat is wide enough to reverse the conclusion. TiN relaxation times from thicker films [C-003] convert to about 1 x 10^8, below what these data allow, so they settle nothing here. The question is open. If heat flow is electron-phonon limited, the deficit against mismatch models says nothing about the buried interfaces.

*Resolution:* state and source the coupling; better, measure electron temperature by noise thermometry, or compare two TiN thicknesses.

#### I-2: The thermal conductivity is the value at Tc, not the average along the wire (D-01)

19.9 mW/(m K) equals L0 Tc/(R_sq t). Eq. (1) requires the average of kappa over Tb to Ths. Wiedemann-Franz alone gives 11; with superconducting suppression about 7.4 to 8.6. The paper does label 19.9 as kappa(Tc) on p. 4, but the abstract does not, and Eqs. (3) and (5) use it as the average. This changes eta and l*. The crossover of a few micrometres survives, partly because a second factor (D-07) offsets it.

*Resolution:* integrate kappa(T) and solve the one-dimensional problem with both loss channels.

## 4. Minor and cosmetic points

- Tc = 1.2 K is given without data or variant; the companion paper reports 0.75 and 1.1 K and assumes 6 nm thickness (A-03).
- "Reproducible sweep to sweep" has no statistics (A-04).
- The (3) on SigmaK is scatter only (B-05); "no resolved temperature dependence" sits uneasily with n = 4.96(17) (B-06); prefactor values are not an independent check (B-07); the 3 % flux agreement is automatic (B-04, verdict Supported).
- With Ths = Tc the n = 4 law misses the data by up to 30 %, so "7.9 or 12" overstates the ambiguity (C-08).
- The TiN/SiO2 benchmarks and the 31(21) ratios could not be checked (C-01, C-02); the 62.8/51.4 stack values have no inputs (C-03); "12 times below" looks like about 10 from the source preprint (C-04).
- The thesis kappa value could not be checked (D-02).
- Fig. 5's 50 um currents are 5-7 % below Fig. 2's, without comment (D-06).
- Eq. (4)'s short-wire limit is half of Eq. (1) (D-07).
- The 234 um spreading length has no stated model (D-08).

## 6. References

Ref. 8 supports its uses. Ref. 18 supports the method and the NbN comparison in part; its supplement could not be reached. Ref. 30 reports values that, converted by this review, give a coupling too weak to apply to this film. Ref. 24 could not be accessed. Fourteen records with DOI or arXiv identifiers that were looked up matched.

## 7. Methods

The transport measurement and length series are sensible and the arithmetic reproduces. Gaps are acquisition details, film characterisation, combined uncertainties, separation of series thermal resistances, and inputs for three side calculations.

## 8. What would settle the open questions

1. Electron noise thermometry in the resistive state, or a second TiN thickness (I-1). No finding is Critical; this is the most decisive step for the Major ones.
2. The coupling constant used and its source (I-1).
3. kappa(T) integrated, with a one-dimensional two-channel solution (I-2).
4. R(T), variant and thickness of the measured film.
5. Device and cooldown identification for Figs. 2 and 5, sweep statistics, and deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: strong hysteresis, normal hot spot | established |
| B-01: constant-kappa limit rejected | established |
| B-02: n = 4 form follows the data | established |
| B-05: SigmaK = 7.9 W/(m^2 K^4) as effective coefficient | established |
| C-06: vertical phonon cooling into the stack | established in part |
| D-01: kappa about 20 mW/(m K) | established in part |
| D-04: neither length limit | established |
| D-05: two-channel model, l* about 3.5 um | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film buried in the front-end-of-line | 1 | Supported |  | Medium |
| A-02 | Cited superinductor work | 1 | Supported |  | High |
| A-03 | Film parameters Tc, thickness, sheet resistance | 1 | Unsupported | Minor | Medium |
| A-04 | Reproducibility of retrapping current | 1 | Unsupported | Minor | High |
| A-05 | Strong hysteresis sustaining a normal hot spot | 1 | Supported |  | High |
| A-06 | Linear width scaling | 1 | Supported |  | High |
| B-01 | Constant-kappa longitudinal limit rejected | 2 | Supported |  | High |
| B-02 | n = 4 form follows the data | 2 | Supported |  | High |
| B-03 | Free-exponent fits | 1 | Supported |  | High |
| B-04 | Fluxes agree between n = 4 and n = 5 | 1 | Supported |  | High |
| B-05 | Effective cooling coefficient value | 2 | Supported |  | High |
| B-06 | No resolved temperature or width dependence | 1 | Partially Supported | Minor | High |
| B-07 | Prefactors as an independent check | 1 | Partially Supported | Minor | High |
| C-01 | Tabulated mismatch coefficients | 1 | Cannot Evaluate | Minor | Medium |
| C-02 | Deficit against single-interface mismatch models | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | Ideal buried-stack benchmark | 2 | Unsupported | Minor | High |
| C-04 | Factor 12 below lowest comparable nanowire | 2 | Partially Supported | Minor | Medium |
| C-05 | Dane NbN results | 1 | Supported |  | High |
| C-06 | Vertical phonon cooling into the stack sets long-wire retrapping | 2 | Partially Supported | Major | Medium |
| C-07 | Electron-phonon estimate | 2 | Unsupported | Major | Medium |
| C-08 | Hot-spot-temperature convention | 1 | Partially Supported | Minor | High |
| C-09 | Width sensitivity | 1 | Supported |  | High |
| D-01 | Film thermal conductivity | 2 | Partially Supported | Major | Medium |
| D-02 | Thesis estimate of kappa | 1 | Cannot Evaluate | Minor | Medium |
| D-03 | kappa t independent of thickness | 1 | Supported |  | High |
| D-04 | Length dependence matches neither limit | 2 | Supported |  | High |
| D-05 | Two-channel form reproduces the length dependence | 2 | Supported |  | Medium |
| D-06 | Plateau currents agree with the 50 um data | 1 | Partially Supported | Minor | High |
| D-07 | Short-wire limit of the two-channel form | 1 | Partially Supported | Minor | High |
| D-08 | Substrate spreading length | 1 | Unsupported | Minor | High |
| D-09 | Crossover length for strong vertical cooling | 1 | Supported |  | High |
| D-10 | Low coefficient explains current and crossover | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dane et al. 2022 (preprint read) | full_text | confirmed |
| C-002 | Swift et al. 2025 | full_text | confirmed |
| C-003 | Kardakova et al. 2013 (preprint read) | full_text | confirmed |
| C-004 | Giazotto et al. 2006 (preprint read) | full_text | confirmed |
| C-005 | Skocpol et al. 1974 | metadata | unverified |
| C-006 | Bardeen et al. 1959 | metadata | unverified |
| C-007 | Swift thesis 2025 | none | unverified |

## Appendix C: Limits of this review

- Ref. 18's supplement (TiN/SiO2 values, per-device coefficients) was not reachable: publisher host blocked by the network settings, the PMC file returned an interstitial, the Europe PMC service timed out.
- Ref. 24 (thesis) was not reachable.
- Refs. 18 and 30 and the review source were read as preprints.
- The BRT integral, the sound speeds in C-01 and the standard definition gamma = pi^2 kB^2 N0/3 are from the reviewer's knowledge, not from a source opened here.
- No raw data; refits use the plotted points of Fig. 3 and Fig. 5.
- No human has checked this review.
