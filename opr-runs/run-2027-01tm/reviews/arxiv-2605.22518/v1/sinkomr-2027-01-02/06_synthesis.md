# Review of "Observation of magnetically switchable quantum geometric photocurrents"

| | |
|---|---|
| Paper | arXiv:2605.22518 v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports THz emission from the antiferromagnet MnPSe3 pumped above its gap, and assigns it to two Néel-vector-odd photocurrents: a linearly excited injection current and a circularly excited shift current. The field-cooling selection of the Néel domain and the reversal of the linearly pumped emission with that domain are well shown. A helicity-odd signal appears below T_N, but its reversal with the domain is only inferred from total signals, not shown. The other weak part is the temperature test said to separate the two currents: the fitted injection amplitude of the angle scans falls far faster with temperature than the paper's own linear-pump sweep (Fig. 1g). The frequency test has the same mathematical form as a small amplitude and timing difference between the two pump helicities; the paper's 75 K scan argues against a difference that large but is not a dedicated test. Pump-energy proportionality is not shown, and the priority statement needs narrowing.

**In plain language.** Shining light on this magnetic crystal makes it emit a terahertz pulse, and flipping the magnetic order with a small field during cooling flips the pulse. That part is convincing, and there is reasonable evidence for a second kind of current driven by circularly polarized light, although its flip is not shown directly. The paper also says the two currents change differently with temperature. Two of its own measurements of the first current disagree on how it changes, so that test is not settled.

## 2. What the paper establishes

- An in-plane field applied during cooling selects one of the two 180° Néel domains, ten times out of ten for each field sign, with zero-field and along-spin controls (A-02, A-04).
- The linearly pumped emission appears at T_N, reverses with the domain and, under PT symmetry, is naturally a magnetic injection current (B-01, B-02, B-04).
- A helicity-odd signal is present below T_N and absent above it, including in the 75 K scan of the surface signal (C-02, C-04). It does not simply follow the helicity-even term with temperature. Its frequency dependence fits a shift current against a relaxing injection current (E-02).
- The circularly pumped emission reverses with the domain (C-01) and is mostly helicity independent (C-05). The background is flat from 70 to 76 K (D-07).
- The QWP angle analysis and the rate-equation model are correct in form (C-07, E-01, F-05), and the background on selection rules is sound (A-01, F-06, G-01, G-03). The lifetime comparison holds for the quoted value (E-04).

## 3. Main problems

No Critical finding.

### 3.1 Major

#### I-1: The temperature test does not yet separate the two currents (D-05, D-04, D-06)

A1, the fitted helicity-independent amplitude, is reported as (T_N−T)^1.07 and C as (T_N−T)^0.41, and the difference is attributed to a temperature-dependent lifetime. Fig. 1g is the linearly pumped signal itself. Digitized here, after removing its 1.7 V/cm paramagnetic level, it keeps about 0.65–0.75 of its 40 K value at 61 K. A1 keeps 0.24 in the half-wave-plate fits (the values plotted in Fig. 2e) and 0.13 in the quarter-wave-plate fits. The linear-pump points of Fig. 2c show the same without a fit (about 8.9 V/cm at 40 K, 1.15 at 61 K). Power laws fitted to Fig. 1g give β of about 0.25–0.4, close to C.

In the authors' favour: A1 and C come from the same quarter-wave-plate scans and differ plainly there, and the half-wave-plate series also gives a fast-falling A1. A different fluence, spot or heating could set Fig. 1g apart, but the paper states no such difference, which is why confidence is Medium. No lifetime was measured as a function of temperature. **Resolution:** explain the difference from Fig. 1g, measuring the fixed-polarization signal and the angle scans in one cooldown; measure τ(T).

![Fig. 1g signals against the fitted A1 and C, each normalized to 40 K](figures/temperature_conflict.png)

*The fitted A1 (squares) falls far faster than the linearly pumped signal of Fig. 1g (dots); C (triangles) is closer to the dots. Redrawn by this review from values digitized from Figs. 1g, S4b and S4d of Tian et al., arXiv:2605.22518; Fig. 1g has 1.7 V/cm subtracted and domain 2 sign-flipped.*

#### I-2: The emission is not shown to be second order in the pump field (C-06)

In Fig. S3b the fitted A1 and C rise about 3.8 and 4.5 times for twice the pulse energy, with lines that reach zero near 5 µJ. A photocurrent of this order should be proportional to pump energy below saturation, and heating would more likely act the other way. The caption mentions a heating calibration that is not described. This does not by itself overturn the assignments, but the pump energy used for Figs. 1–3 and a series to low energy are needed.

#### I-3: The priority statement needs narrowing (G-02)

Dong et al. (Nature Materials, online 18 May 2026, three days before this preprint's date) report an intrinsic photocurrent in PT-symmetric bilayer CrSBr that reverses with the antiferromagnetic state, modelled as magnetic injection [C-009]. Only the abstract was read. The works are near simultaneous, and no prior report of a circular shift current was found.

#### I-4: Reversal of the circular shift current is inferred, not shown (C-03)

The abstract and p. 2 state that both currents reverse with the antiferromagnetic order. (RCP−LCP)/2, or the fitted C, is shown for one domain state only. Fig. 2a gives total circularly pumped traces for both domains. Digitized, the negated domain 2 trace is closer to the RCP-like domain 1 trace (rms 1.0 V/cm) than to LCP (2.8) and crosses zero with it, which favours reversal if both used one helicity. That helicity is not stated, and under linear pumping the two domains already differ by about 1.6 V/cm rms (Fig. 1f), so the margin is small. Symmetry predicts the reversal. **Resolution:** plot (RCP−LCP)/2 for both field-cooled domains.

## 4. Minor and cosmetic points

- Caveat on a supported claim: the linear frequency dependence alone does not prove a shift current (E-02). With amplitudes (1±a) and times differing by d for the two helicities, the difference is a·S − (d/2)·dS/dt, the form of Eq. 4; the digitized Fig. 2d gives |a| = 0.09 and d = 42 fs. Against such an artifact, the 75 K scan (Fig. S2b) limits the helicity difference there to about 5% (two standard errors, our fit), and 42 fs is a large delay for a waveplate. A reference-emitter measurement would close it.
- The lifetime 223 ± 48 fs has no stated error origin and rests on the model (E-03).
- Eqs. 1 and S18: the y component of the η″ terms disagrees with Eqs. S16 and S23 (F-01). The measured x component is unaffected.
- p. 3 swaps the real and imaginary combinations for η″ and σ relative to the Methods (F-02).
- Eq. S20 uses θ_L measured from y, while φ is measured from x (F-04).
- The promised analysis bounding mirror-breaking terms is absent; φ0 is never reported (F-03).
- The 75 K linear scan (Fig. S2a) has a constant term that C3 does not allow (B-03).
- The 0.41 exponent has no uncertainty (D-02); the ref. 45 preprint gives 0.29 ± 0.01 (D-03).
- A1 and A2 in Fig. 2e match the half-wave-plate fits (Fig. S4d), although the caption also points to Fig. 2c (D-01).
- The substrate DMI explanation is untested, and its reach into a thick crystal is not addressed (A-03).
- "Electric readout" is an optical readout (G-05); "light harvesting" has no supporting number (G-04).
- Cosmetic, not registered as claims: Fig. S2 says cos2φ where Eq. 3 has sin2φ; references 17/23 and 19/21 are duplicates; "which which", "spit into".

## 5. References

Refs. 11, 8, 37, 43, 24, 25 and 50 support their use, as read in their arXiv versions. Ref. 43 concerns integrated shift response in PT-symmetric topological insulators, which must be magnetic [C-005]. Ref. 45 supports T_N and the two-domain SHG readout, but its preprint exponent is not 0.41 [C-001]. Refs. 17/23 and 19/21 are duplicated. Background references without identifiers were not checked.

## 6. Methods

SHG domain readout with quadrupole-background separation and field-cooling controls is sound. The THz design (two domains, QWP and HWP scans, above-T_N reference) is good. Gaps: no dedicated null test for the helicity difference; no fluence, pump polarization or crystal orientation for the main THz figures; subtraction and source of the temperature series not fully documented; no uncertainties on the exponents; the origin of ±48 fs is not given.

## 7. What would settle the open questions

1. (I-1.) Fixed-polarization signal and QWP scans against temperature in one cooldown, with pump settings stated; τ at several temperatures.
2. (I-2.) Fluence dependence down to low energy.
3. (I-4.) State the helicity of Fig. 2a and show (RCP−LCP)/2 for both domains and, with the same waveplate sequence, on a reference emitter.
4. State crystal orientation, Néel direction, fitted φ0 and pump settings; deposit raw traces and fit scripts.

## 8. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: field selects the domain | established |
| B-01: linear-pump signal reverses | established |
| B-04: linear injection current observed | established |
| C-02: circular shift current exists | established |
| C-03: circular shift current reverses | established in part |
| D-05: temperature dependences differ | established in part |
| E-02: frequency dependence confirms assignment | established, with a caveat |
| G-02: first demonstration | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Symmetry of MnPSe3 and what it allows | 1 | Supported | none | High |
| A-02 | An in-plane field selects the Néel domain | 2 | Supported | none | High |
| A-03 | Mechanism of the field selection | 2 | Unsupported | Minor | Medium |
| A-04 | No deterministic selection without a transverse field | 1 | Supported | none | High |
| B-01 | Linear-pump signal reverses with the domain | 2 | Supported | none | High |
| B-02 | The signal onsets at T_N | 1 | Supported | none | High |
| B-03 | Paramagnetic signal is a surface response | 1 | Partially Supported | Minor | Medium |
| B-04 | Linear injection current is observed | 3 | Supported | none | Medium |
| C-01 | Circular-pump signal reverses with the domain | 2 | Supported | none | High |
| C-02 | A circular shift current exists | 3 | Supported | none | Medium |
| C-03 | The circular shift current reverses with the Néel vector | 3 | Partially Supported | Major | Medium |
| C-04 | No circular photocurrent above T_N | 1 | Supported | none | Medium |
| C-05 | Injection dominates under circular pumping | 1 | Supported | none | High |
| C-06 | Pump-energy dependence | 1 | Cannot Evaluate | Major | Medium |
| C-07 | Polarization dependence separates the channels | 1 | Supported | none | High |
| D-01 | The two injection amplitudes track each other | 2 | Partially Supported | Minor | Medium |
| D-02 | Temperature law of the helicity-odd term | 2 | Partially Supported | Minor | Medium |
| D-03 | Agreement with the SHG exponent | 2 | Unsupported | Minor | Medium |
| D-04 | Temperature law of the injection amplitude | 3 | Contradicted | Major | Medium |
| D-05 | Temperature dependence separates shift from injection | 3 | Partially Supported | Major | Medium |
| D-06 | Lifetime explains the different exponents | 3 | Unsupported | Major | Medium |
| D-07 | The lattice background is temperature independent | 1 | Supported | none | High |
| E-01 | Model time profiles | 1 | Supported | none | High |
| E-02 | Frequency dependence confirms the assignment | 3 | Supported | none | Medium |
| E-03 | Injection relaxation time | 3 | Partially Supported | Minor | Medium |
| E-04 | Lifetime compared with topological semimetals | 2 | Supported | none | Medium |
| F-01 | Form of the injection-current expression | 1 | Contradicted | Minor | High |
| F-02 | Definitions of the coefficients | 1 | Contradicted | Minor | High |
| F-03 | Mirror-breaking terms are small | 2 | Unsupported | Minor | Medium |
| F-04 | Angle convention of the selection rules | 1 | Partially Supported | Minor | High |
| F-05 | Shift and injection directions | 1 | Supported | none | High |
| F-06 | Other PT magnets forbid the circular shift | 1 | Supported | none | High |
| G-01 | Predicted interchange of light polarizations | 1 | Supported | none | High |
| G-02 | First demonstration | 2 | Partially Supported | Major | Medium |
| G-03 | The currents are tied to quantum geometry | 2 | Supported | none | Medium |
| G-04 | Applications | 1 | Unsupported | Minor | Medium |
| G-05 | Photocurrent as a readout of the domain | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Z. Ni et al., doi:10.1038/s41565-021-00885-5 | full_text | confirmed |
| C-002 | H. Watanabe and Y. Yanase et al., doi:10.1103/PhysRevX.11.011001 | full_text | confirmed |
| C-003 | J. Ahn et al., doi:10.1038/s41567-021-01465-z | full_text | confirmed |
| C-004 | Y. Zhang et al., doi:10.1038/s41467-019-11832-3 | full_text | confirmed |
| C-005 | W. J. Jankowski and R.-J. Slager et al., doi:10.1103/PhysRevLett.133.186601 | full_text | confirmed |
| C-006 | D. Rees et al., doi:10.1126/sciadv.aba0509 | full_text | confirmed |
| C-007 | Z. Ni et al., doi:10.1038/s41535-020-00298-y | full_text | confirmed |
| C-008 | Z. Ni et al., doi:10.1038/s41467-020-20408-5 | full_text | confirmed |
| C-009 | Y. Dong et al., doi:10.1038/s41563-026-02593-8 | abstract | confirmed |

## Appendix C: Limits of this review

- Published versions of refs. 45, 11, 8, 37, 43, 24, 25, 50 were not opened; arXiv versions were read, in relevant parts. The D-03 finding rests on a preprint value.
- Dong et al. was read as an abstract only.
- Refs. 44, 46, 47 and the background references were not opened.
- Values from figures were digitized by this review; no raw data are available. Reading errors are roughly ±0.3 V/cm for Figs. 1g and 2, ±0.01 a.u. for Figs. S3b and S4.
- The Fig. 2a comparison (C-03) and the Fig. S2b fit (C-02) are this review's analyses of digitized points.
- The heating calibration, pump settings and crystal orientation are not in the paper.
