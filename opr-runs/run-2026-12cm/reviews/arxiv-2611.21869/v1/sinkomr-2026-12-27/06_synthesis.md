# Review of "Magnon-Phonon-Polariton Optomechanics in a van der Waals Magnet"

| | |
|---|---|
| Paper | arXiv:2611.21869v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports optical pump-probe measurements on suspended CrSBr, in which a magnetic field tunes a magnon through a 16.8 GHz breathing mode, and fits a coupled-mode model to obtain V/2π = −43 MHz. The observations hold: thickness-set breathing modes, field-tunable magnons, and a phonon signal that grows several-fold at the crossing. The attribution to magnon–phonon coupling and the sign in the paper's convention also hold. The magnitude is less secure than stated: it has no uncertainty, depends on an optical response taken as constant with field, and the model falls about a factor of two short of the data at +1 GHz detuning.

**In plain language.** The researchers shake a tiny suspended crystal with laser pulses and watch its magnetic and mechanical vibrations. When the two have the same pitch, the mechanical one rings louder. That is a real and interesting observation, and linking the two vibrations explains it. The number given for how strong the link is should be read as a rough value.

## 2. What the paper establishes

- Suspended CrSBr slabs carry breathing modes whose frequencies follow the local thickness, with Q of a few hundred (C-01, C-02, C-04, C-05). The line scan with AFM heights is a clean demonstration.
- Field-tunable coherent magnons are seen in a supported region, and breathing modes at zero field, which separates the two signatures (B-01, B-03).
- In one device the phonon-frequency amplitude is strongly enhanced when the magnon approaches it, with an asymmetry in detuning (D-04, D-05).
- The enhancement comes from magnon–phonon coupling, and its asymmetry fixes the sign of V for gP, gM > 0 (E-06, E-05). In reviewer refits the sign survives a relative launch phase and a field-dependent optical response.
- In the fitted weak-coupling regime, net transfer goes from the fast-decaying magnon to the phonon, whatever the precise value of V (F-01).
- Magnon escape from the spot is a plausible main loss: the velocity of ref. [57] scaled to this thickness gives a linewidth close to the fitted one (F-02).
- The model is written out in closed form. A re-implementation from eq. (S47) and Fig. S2 reproduces the published simulation of Fig. 5(c).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The model matches the data only qualitatively (E-02)

On the common axis of Fig. 5(b,c), the data give 31 at +1 GHz detuning and the paper's simulated curve 15. The second maximum is at +2.7 GHz with 23 in the data and +2.4 GHz with 15 in the model; the dip is 3 against 7. "Accurately reproduces all main features" and "excellent fit" are true of the shapes, not of the values. An overlay with residuals would show this.

![Measured cross-section and the paper's simulation, with their difference](figures/fig5b_vs_model.png)

*What to look at: the shoulder between +0.5 and +1.5 GHz, which the simulation misses by about half. Replotted by the reviewer from Figs. 5(b) and 5(c) of Drawer et al., arXiv:2611.21869 (coordinates taken from the figure file), overlaid on one axis, with the difference below.*

#### I-2: The magnitude of V and gM/gP depend on untested assumptions and have no uncertainty (E-04, E-07)

- The signal contains V through V·gM/gP at the phonon frequency. gM/gP is fitted from line amplitudes and runs from 10 to 28 across the sweep. Because gM is fitted field by field and gP only at 1 T, any field dependence of the optical response ends up in the ratio.
- The lasers are fixed while the polariton moves. With a quadratic field law and 17 meV at 1.6 T, the shift from 1.2 to 1.45 T is about 4.4 meV, comparable to the 4.6 meV bandwidth of a 400 fs pulse (reviewer estimate). No reflectivity against field is shown for this sample.
- Reviewer refits of the paper's model to the Fig. 5(b) cross-section are compatible with 43 MHz under the paper's assumptions (best values 28 to 48 MHz, depending on how residuals are weighted). Reading the ratio's field dependence as optical instead moves the best value between 22 and 90 MHz, with somewhat worse fits. These are not the authors' whole-map fit.

The supportable statement is a coupling of a few tens of MHz within this model. Reflectivity against field, a repeat at another laser detuning, and fit covariances would settle it.

## 4. Minor and cosmetic points

- D-07: with the quoted 1 ns lifetime, a single decay predicts an early-to-late ASD ratio of 34, close to the observed 40. The factor indicates a second component only for a shorter early lifetime, as the widths in Fig. S2(b) suggest; Figs. 4(d) and S3 do show late magnon signal.
- E-05: "attractive" holds for gP, gM > 0, as p. 7 says; the abstract omits the condition. A launch phase is not discussed, though with equal drive strengths it cannot reverse the inference.
- F-03: ref. [57] gives velocity proportional to thickness (1.1 km/s at 132 nm), about 0.6 km/s at this thickness. "Several km/s" applies to thicker crystals. The escape argument survives.
- F-04: from eqs. (S10)–(S11) the exceptional point is at |V| = |γM − γP|/4, not /2. V is about four times below it near resonance.
- F-05, F-07: the patterning prediction and the quantum-transduction outlook have no quantitative support. The model cooperativity is about 0.16, and a 16.8 GHz mode at 4 K holds about 4.5 thermal quanta.
- E-01: momentum-dependent rates appear in the general equations; the evaluated formula uses two fitted magnon modes and constant phonon and polariton rates.
- E-03: V is the last fitted parameter, but field-dependent curves α(B) and gM(B) are fitted before it.
- B-02: "Q on the order of 100" is shown by no linewidth; the resonance sample gives 40 to 50 at 1 T.
- D-06: 0.5 GHz is narrower than a 1.8 ns window allows for a 1 ns decay; the fitted widths imply 0.5 to 0.8 ns.
- D-08: the late blueshifting line in Fig. S3 is faint and grows with delay.
- E-08 (cosmetic): gM/gP varies by a factor of 2.8, not two.
- A-03 (cosmetic): ref. [34] is about Raman polarization, not twist. Under A-02, ref. [35], a first-principles study of magnetism, does not support self-hybridized polaritons; ref. [24] does.
- Not judged as claims: p. 8 says the Fig. 5(b) signal drops below 6 µV GHz⁻¹ at −1 GHz, where the plot shows about 7; eq. (S45) omits a 2V gP gM cross term at the magnon frequencies that eq. (S39) contains (effect on the phonon cross-section below 0.1 %); the thickness of the Fig. 4 sample is not given; "suspended part of the CrSBr slab" does not say which slab gave 43 GHz; lines near 37 and 43 GHz in Fig. 4(d) are not discussed; the Fig. S2 caption cites eq. (S46) where (S47) seems meant.

## 6. References

[24], [25], [27] and [50] support their use (preprint versions for the first three). [57] supports the escape mechanism, but not the quoted velocity at this thickness. [51] (abstract only) reports magnon–phonon coupling of up to 1.5 GHz with propagating acoustic phonons in bulk CrSBr, which the paper does not compare with its 43 MHz. [34] and [35] do not support the sentences they are attached to. [24] and [37] have published author corrections; the text of the one on [24] could not be fetched. One web search found no earlier experiment coupling CrSBr breathing modes to magnons.

## 7. Methods

The optics, the zero-field and supported-region comparisons and the thickness-resolved line scan are sound. The gaps are the unmeasured field dependence of optical transduction, a fit without uncertainties or residuals, one resonance device and one sweep, undisclosed background-subtraction parameters, and no data or code statement.

## 8. What would settle the open questions

1. Reflectivity against field on the Fig. 4 spot, and the sweep repeated at a second laser detuning (smallest set for the Major findings, with item 2).
2. A global fit with free launch phase, covariances and an overlaid residual plot.
3. A second membrane whose phonon frequency puts the crossing at a different field.
4. Phonon linewidth and frequency against field: the model predicts roughly 10 MHz of added width at resonance, a direct and sign-independent handle on |V|.
5. A pump–probe separation scan for the magnon velocity, and a spot-size series for the loss.
6. Deposited traces and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: polaritons couple to magnons and phonons | established |
| C-05: high-Q breathing modes in suspended membranes | established |
| D-04: phonon signal enhanced at the crossing | established |
| E-04: \|V\|/2π = 43 MHz | established in part |
| E-05: attractive interaction | established (for gP, gM > 0) |
| E-06: resonance originates from magnon–phonon coupling | established |
| F-01: predominantly one-way energy flow | established |
| F-02: back-action limited by magnon losses | established |
| F-06: optical interface to magnetic excitations | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The layered anti-ferromagnet CrSBr hosts self-hybridized exciton–polar… | 1 | Supported | none | High |
| A-02 | Strong exciton–photon coupling further produces self-hybridized excito… | 1 | Supported | none | High |
| A-03 | The magnetic state can additionally be modified by strain and pressure… | 1 | Partially Supported | Cosmetic | Medium |
| A-04 | All three resonances red-shift with external field up to a maximum shi… | 1 | Supported | none | High |
| B-01 | the fundamental out-of-plane magnon frequency tunes from 25 GHz for ex… | 1 | Supported | none | High |
| B-02 | Its quality factor in the range of 1 T is on the order of 100.… | 1 | Unsupported | Minor | Low |
| B-03 | We also observe a much fainter contribution from the second harmonic o… | 1 | Supported | none | Medium |
| C-01 | By fitting an exponentially decaying sinusoid to the trace, we obtain … | 2 | Supported | none | Medium |
| C-02 | We see pronounced resonances at 43 GHz, 128 GHz, and 210 GHz, which co… | 2 | Supported | none | High |
| C-03 | Due to vanishing overlap integrals of the optical intensity pattern of… | 1 | Supported | none | Medium |
| C-04 | We thus deduce a LA phonon speed of sound of 2.3 km s−1… | 2 | Supported | none | High |
| C-05 | suspended CrSBr membranes supporting high-Q breathing-type acoustic ph… | 2 | Supported | none | High |
| D-01 | coherent oscillations with a period of ∼ 50 ps ensue that rapidly deca… | 1 | Supported | none | High |
| D-02 | a small residual coherent signal from the previous pump pulse remains … | 1 | Supported | none | Medium |
| D-03 | We find two magnon branches: a dominant one at 20 GHz for B = 1 T and … | 1 | Supported | none | High |
| D-04 | At a field of 1.35 T, the magnon and phonon modes are tuned in resonan… | 2 | Supported | none | High |
| D-05 | the phonon ASD in fig. 4(c) is consistently larger for positive detuni… | 2 | Supported | none | Medium |
| D-06 | The magnon signature in fig. 4(b) features a linewidth of ∼ 0.5 GHz, c… | 1 | Partially Supported | Minor | Medium |
| D-07 | This factor being much higher than expected from the lifetime extracte… | 2 | Partially Supported | Minor | Medium |
| D-08 | We find that the long lived magnon component undergoes a delay-depende… | 2 | Partially Supported | Minor | Low |
| E-01 | we use realistic, momentum-dependent dissipation rates for all three i… | 1 | Partially Supported | Minor | Medium |
| E-02 | Including only the three interactions outlined in fig. 1(a), the model… | 2 | Partially Supported | Major | High |
| E-03 | This is the only independently fitted parameter in our model… | 1 | Partially Supported | Minor | High |
| E-04 | we determine a magnon–phonon interaction strength of V /2π = −43 MHz… | 2 | Partially Supported | Major | Medium |
| E-05 | Its negative sign, corresponding to an attractive interaction, follows… | 2 | Supported | none | Medium |
| E-06 | the resonance itself originates from magnon–phonon coupling.… | 2 | Supported | none | Medium |
| E-07 | allows us to quantify the relative polariton–magnon and polariton–phon… | 2 | Partially Supported | Major | Medium |
| E-08 | While the ratio varies by a factor of two over the explored detuning r… | 1 | Contradicted | Cosmetic | High |
| E-09 | the coherent magnons are generally excited with displacements one orde… | 2 | Supported | none | Medium |
| F-01 | At the magnon-phonon resonance, we find predominantly unidirectional e… | 2 | Supported | none | Medium |
| F-02 | the possible back-action is limited by kinetic losses of coherent magn… | 2 | Supported | none | Medium |
| F-03 | most of the magnons with high in-plane momenta escape the probe region… | 2 | Partially Supported | Minor | Medium |
| F-04 | /V / is not too far from the hybridization condition /γM − γP //2… | 2 | Contradicted | Minor | High |
| F-05 | Reducing these losses by lateral patterning of the CrSBr membrane shou… | 3 | Unsupported | Minor | Medium |
| F-06 | Our study enables direct interfacing of collective magnetic excitation… | 2 | Supported | none | High |
| F-07 | paving the way for quantum-coherent transduction in the GHz range with… | 3 | Unsupported | Minor | Medium |
| F-08 | its large potential for simultaneous magnon–polariton, phonon–polarito… | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [24] Dirnberger et al. 2023 | full_text | confirmed |
| C-002 | [25] Bae et al. 2022 | full_text | confirmed |
| C-003 | [27] Bae et al. 2024 | full_text | confirmed |
| C-004 | [57] Sun et al. 2024 | full_text | confirmed |
| C-005 | [51] Shen et al. 2025 | abstract | confirmed |
| C-006 | [34] Mondal et al. 2025 | full_text | confirmed |
| C-007 | [35] Wang et al. 2023 | abstract | confirmed |
| C-008 | [50] Das et al. 2026 | full_text | confirmed |
| C-009 | JCGM 100:2008 | none | unverified |
| C-010 | Wilkinson et al. 2016, FAIR | metadata | unverified |
| C-011 | Berk et al. 2019 | abstract | confirmed |
| C-012 | Ruello and Gusev 2015 | metadata | unverified |

## Appendix C: Limits of this review

- Published versions of [24], [25], [27], [34], [57] were not opened; preprints were read. [35] and [51] were read as abstracts.
- The correction notices on [24] and [37] were not read in full ([37]'s summary concerns reference order).
- Refs. [1–6], [10], [14], [20], [21], [26], [29], [32], [36], [39–41], [45], [55] were checked for record only; others without printed identifiers were not checked.
- Fit parameters were read from the raster Fig. S2 and Fig. 5(b,c) from the figure file; refits use the late-window cross-section only, not the authors' full map.
- Raw data and code are not available. The ad hoc checklist benchmarks are reviewer judgement.
