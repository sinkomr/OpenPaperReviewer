# Review of "Parity-dependent coupling of molecular spin chains to a superconductor"

| | |
|---|---|
| Paper | arXiv:2608.22736v1 |
| Notices on the paper | none found on the arXiv listing. A journal version exists (Nature 658, 617, 2026; record checked only, not opened) [C-012] |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM spectroscopy of triangulene spin-1 chains (N = 3 to 14) grown on superconducting Au films on Nb(110). Odd chains show sub-gap (Yu-Shiba-Rusinov) weight on their end units; even chains up to N = 10 instead show singlet-triplet steps outside the gap; and removing one end spin of an even chain brings a sub-gap state out at the other end. That core result is supported, mostly by one chain per length. The quantitative layer is weaker than the text states: agreement with the two-site model is qualitative (the chain shown as the example lies far outside the model band, and the bands use calculated rather than measured exchange). The spin excitations fix the size of the inter-edge coupling and show, without quantifying it, the intensity alternation expected from its sign. Several numbers and statements disagree between text, figures and supplement.

**In plain language.** Short molecular chains carry a small magnet at each end. On a superconductor, chains with an odd number of links show a tell-tale signature of those magnets talking to the superconductor, and short even chains do not. The explanation offered is reasonable and well founded in theory, but the data do not test its numbers as tightly as the wording suggests.

## 2. What the paper establishes

- Intact chains can be made on a superconducting gold film that keeps the Au(111) surface character (A-01, A-03).
- Sub-gap weight follows chain parity from N = 3 to 11 and sits on the end units (B-01, B-02, D-06, F-01); at N = 5 it is marginal.
- Singlet-triplet energies fall with length (6.3 to about 0.5 meV for N = 4 to 12), and the reverse transition in odd chains is weaker (B-04, B-05).
- Dehydrogenating one end of a chain removes the singlet-triplet steps and leaves a sub-gap state at the other end (C-01). This same-chain control is the strongest single piece of evidence.
- The two-site model's limits are correct: renormalized coupling tends to zero for a singlet and 2/3 for a triplet (D-02); the underlying parity of the ground spin is established theory (D-01).
- The extra-gap excitations independently give the size of the inter-edge coupling, and their strong-even, weak-odd intensities match the theoretical sign (D-04). Intensity ratios are not quantified and no field dependence is measured, so the sign check is qualitative.
- Collective spin modes appear at free-chain energies (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Agreement with the model is qualitative (D-03)

The text says the model reproduces the measured binding energies with the exchange values J extracted from the spectra. Recomputing Eqs. S8-S9 shows that the plotted bands follow the calculated (BLBQ) J, not the measured one (even-N upper edge at N = 12: 0.18 meV from calculated J, matching the figure; 0.24 meV from the measured 0.65 meV; no measured J exists for N = 14). The N = 11 chain shown as the odd-chain example has δE ≈ 0.7 to 0.8 meV; the band there is 0.22 to 0.47 meV, and reaching it needs JK ≈ 1.1 to 1.3 meV against the quoted 0.6 ± 0.2. The paper notes that a few cases fall outside and that JK varies from site to site and between ends; that can explain the scatter, but it also means the model is not tested without a JK for each chain. The odd band spans a factor of two, so points inside it fix the scale of JK and do not test the J dependence. What would resolve it: per-chain JK, bands computed with measured J, and residuals.

## 4. Minor and cosmetic points

- A-02: the text says the Au spectra reproduce the Nb bulk gap; Fig. 1d shows about ±2.3 mV against ±2.85 mV, as the caption itself says.
- B-07: the stated fit numbers give ∆ − ε = 0.73 meV (0.70 from Fig. S2c), not 0.78, and against the stated 0.8 meV the difference is about 9 %, not below 3 %. The peaks drawn in Fig. S2b (about 0.74 mV) are closer to the fit, so the numbers in the text may be slips.
- B-09: Fig. 3e plots an N = 3 value with no feature marked or visible in the N = 3 spectra shown, and N = 9 to 11 values 0.2 to 0.3 meV above the caption values.
- B-03, B-06: the "even chains show nothing sub-gap" statement holds to N = 10; the onset of weak YSR weight is given as N = 12 (p. 7), as N ≥ 14 (Fig. 3 caption) and plotted as zero at N = 12 (Fig. 3d). No detection limit is stated.
- B-08: the herringbone explanation of the scatter is not tested.
- C-02: JK = 0.6 ± 0.2 meV is given without the number of chains or the meaning of the interval.
- C-03: the data place one passivated end on the weak-coupling side, but JK/∆ is about 0.5, not ≪ 1.
- E-02, E-03, E-04: "decoupled" is inferred from energies matching a free chain; "perfectly reproduced" rests on a visual overlay for one chain; no fit supports an exponential onset law.
- F-02: localization is consistent with edge states; ref. [43] concerns a different model.
- F-03: no coherence or control property is measured.
- A-04: ref. [32] reports on-surface synthesis on a superconducting Ag/Nb surface [C-009].
- F-04: "topological order" should be symmetry-protected topological phase [C-011].
- D-05: the Fig. 2 caption's "J*K below the dGSJ peaks" should be 3J*K/4.
- Wording and references: "Fig. 1a" is cited for the herringbone (it is Fig. 1c); "Section S6" does not exist; the annealing temperature is 300 °C in Fig. 2a and 200/340 °C in S1; Fig. S1b's axis reads mV; the supplement lists one Science paper twice.

## 6. References

Refs. [13], [10], [46], [34] support their use [C-001, C-002, C-003, C-007]; [49] supports the dehydrogenation method [C-005]. [47], [52] and [32] support narrower statements [C-004, C-006, C-009]. [43] does not support the topological origin of the observed states [C-008]. Ref. [36] (a thesis) was not read. [13] carries a publisher correction whose content was not read.

## 7. Methods

Chain identification by bond-resolved imaging and the same-chain passivation control are sound. Gaps: one chain per length mostly; no uncertainties on δE or J; overlapping-peak fits not shown; no field or temperature dependence; no data or code statement.

## 8. What would settle the open questions

1. Fig. 3d redrawn with measured J, per-chain JK and error bars (I-1).
2. Field dependence on one odd and one even chain, or quantified ST/TS intensities (would sharpen D-04).
3. A table of every chain and end with energies; the N = 3 excitation plotted in Fig. 3e; fits for N = 5, 12, 14.
4. δE measured on one odd chain before and after passivation (tests 2/3 renormalization).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: chains synthesized on the superconducting substrate | established |
| B-01: odd chains show sub-gap YSR resonances | established |
| D-03: the model reproduces the measured binding energies | established in part |
| D-04: excitations independently validate the mechanism | established (sign check qualitative) |
| D-06: parity-dependent coupling of edge spins | established |
| F-01: edge states remain robust | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Au films keep Au(111) surface properties | 1 | Supported | none | High |
| A-02 | Gap on Au/Nb versus bare Nb | 1 | Contradicted | Minor | High |
| A-03 | Intact chains on the superconducting substrate | 2 | Supported | none | High |
| A-04 | Why synthesis on superconductors was hard | 1 | Partially Supported | Minor | Medium |
| B-01 | Odd chains show sub-gap YSR resonances | 2 | Supported | none | Medium |
| B-02 | Sub-gap states sit on the terminal units | 2 | Supported | none | High |
| B-03 | Even chains: no sub-gap states, only ST excitations | 2 | Partially Supported | Minor | High |
| B-04 | ST excitation energy falls with length | 2 | Supported | none | High |
| B-05 | TS peaks are much weaker than ST | 1 | Supported | none | High |
| B-06 | Emergent YSR at N=12 and 14 | 2 | Partially Supported | Minor | Medium |
| B-07 | How binding energies are obtained and their fit check | 2 | Partially Supported | Minor | Medium |
| B-08 | Origin of the scatter in binding energies | 2 | Unsupported | Minor | Medium |
| C-01 | Removing one edge spin releases a YSR state at the other end | 2 | Supported | none | High |
| C-02 | Single-edge JK value | 2 | Partially Supported | Minor | Medium |
| C-03 | Edge spins are in the weak-coupling regime | 2 | Partially Supported | Minor | High |
| D-01 | Ground spin alternates with parity | 1 | Supported | none | High |
| D-02 | Two-site model: renormalized Kondo coupling | 2 | Supported | none | High |
| D-03 | Model reproduces measured binding energies | 2 | Partially Supported | Major | High |
| D-04 | Spin excitations as independent validation of the mechanism | 2 | Supported | none | Medium |
| D-05 | Fig. 2 caption: YSR offset from dGSJ | 1 | Contradicted | Cosmetic | High |
| D-06 | Parity-dependent coupling of edge spins | 2 | Supported | none | Medium |
| E-01 | Collective spin modes detected | 2 | Supported | none | Medium |
| E-02 | Collective modes decoupled from the superconductor | 2 | Partially Supported | Minor | Medium |
| E-03 | Spatial distribution reproduced by BLBQ | 2 | Partially Supported | Minor | Medium |
| E-04 | Onset of CS excitations: exponential, Landé-like | 2 | Unsupported | Minor | Medium |
| F-01 | Edge states remain robust | 2 | Supported | none | Medium |
| F-02 | YSR localization establishes topological origin | 2 | Partially Supported | Minor | Medium |
| F-03 | Route to molecular spin qubits | 2 | Partially Supported | Minor | Medium |
| F-04 | Protection by topological order | 1 | Partially Supported | Cosmetic | Medium |
| B-09 | Experimental |J| values in Fig. 3e | 2 | Contradicted | Minor | Medium |
## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Mishra et al., Observation of fractional edge excitations in nanographene spin chains, Nature 598, 287 (2021) | full_text | corrected |
| C-002 | C.-H. Huang, J. Ortuzar, M. A. Cazalilla, Superconducting spin-singlet qubit in a triangulene spin chain, Phys. Rev. B 113, 064503 (2026) | full_text | confirmed |
| C-003 | F. von Oppen, K. J. Franke, Yu-Shiba-Rusinov states in real metals, Phys. Rev. B 103, 205424 (2021) | abstract | confirmed |
| C-004 | S. Trivini et al., Cooper pair excitation mediated by a molecular quantum spin on a superconducting proximitized gold film, Phys. Rev. Lett. 130, 136004 (2023) | full_text | confirmed |
| C-005 | C. Zhao et al., Tailoring magnetism of graphene nanoflakes via tip-controlled dehydrogenation, Phys. Rev. Lett. 132, 046201 (2024) | full_text | confirmed |
| C-006 | A. Machens et al., Even-odd effect in short antiferromagnetic Heisenberg chains, Phys. Rev. B 87, 144409 (2013) | abstract | confirmed |
| C-007 | F. Delgado, C. D. Batista, J. Fernández-Rossier, Local probe of fractional edge states of S=1 Heisenberg spin chains, Phys. Rev. Lett. 111, 167201 (2013) | abstract | confirmed |
| C-008 | A. A. Aligia et al., Probing boundary spins in the Su-Schrieffer-Heeger-Hubbard model, Phys. Rev. B 112, 235156 (2025) | abstract | confirmed |
| C-009 | J.-C. Liu et al., Proximity-induced superconductivity in atomically precise nanographene on Ag/Nb(110), ACS Mater. Lett. 5, 1083 (2023) | abstract | confirmed |
| C-010 | H. Schmid, J. F. Steiner, K. J. Franke, F. von Oppen, Quantum Yu-Shiba-Rusinov dimers, Phys. Rev. B 105, 235406 (2022) | abstract | confirmed |
| C-011 | F. Pollmann, E. Berg, A. M. Turner, M. Oshikawa, Symmetry protection of topological phases in one-dimensional quantum spin systems, Phys. Rev. B 85, 075125 (2012) | abstract | confirmed |
| C-012 | K. Vaxevani et al., Parity-dependent coupling of molecular spin chains to a superconductor, Nature 658, 617 (2026) | metadata | unverified |

## Appendix C: Limits of this review

- Sources were read as arXiv versions; published versions were not opened. Several were read only as abstract and introduction (see Appendix B).
- The journal version of this paper was not opened; its figures or numbers may differ from v1.
- Raw spectra, fits and code are not available; values read from figures carry reading uncertainties.
- Ref. [36] and ref. [30] were not checked.
