# Methods deep-dive

## Topic 1: Sample preparation and characterization

**What the paper does.** Bridgman crystals; a (0k0) XRD scan, Laue image, ρ(T), C(T) (pp.1–2). No number, mass or orientation of the crystals used for µSR.

**What standard practice requires.** Composition and phase purity, RRR, and the identity of the measured samples [C-001].

**Assessment.** Gap. Tc is 0.95 K against about 1.3 K in flux-grown crystals [C-001, C-006], without comment. Disorder or impurities matter both for a proposed triplet state and for the ZF signal.

**Claims affected.** A-03, A-04, A-06, C-05.

**What would close it.** Powder XRD, EDS, RRR and a statement of the Tc difference.

## Topic 2: ZF/LF-µSR

**What the paper does.** 15 temperatures, Kubo-Toyabe × exponential, one LF field of 100 G (p.4).

**What standard practice requires.** Stated field nulling and cooling history, onset compared with Tc, decoupling, and exclusion of impurity and muon-diffusion origins [C-002, C-007].

**Assessment.** Sound: Δ is constant, statistics resolve a change of about 0.05 µs⁻¹, LF decouples. Gap: onset well below Tc; no compensation level or cooling history; no impurity or diffusion test; one data set.

**Claims affected.** C-04, C-05, C-09, C-10.

**What would close it.** Second crystal, zero-field-cooled scan with stated residual field, dense points from 0.4 to 1.2 K, several small LF fields.

## Topic 3: Data processing (fits, PCA, MaxEnt)

**What the paper does.** Fits of Eq. (1); joint PCA with other materials; P(B) insets (pp.3–4). Fit constraints, χ², PCA inputs and MaxEnt settings are left to the missing supplement.

**What standard practice requires.** A described, repeatable procedure, and guides that are not read as fits [C-013].

**Assessment.** Gap. The dashed guides and bands in Fig. 2(b,c) have a kink at Tc built in; the plotted points do not require it. PCA reuses the same spectra.

**Claims affected.** C-04, C-08, D-02.

**What would close it.** A change-point or model comparison for the onset (kink at Tc against smooth rise), with χ².

## Topic 4: TF-µSR and specific heat as gap probes

**What the paper does.** Three TF spectra at 0.1 K; C(T) to 0.2 K with an s-wave fit in the supplement.

**What standard practice requires.** A gap-sensitive temperature dependence with the fit shown [C-004].

**Assessment.** TF-µSR is well used to show type-I behaviour. It carries no gap information here. The C(T) fit cannot be checked.

**Claims affected.** D-01, D-09, D-10.

**What would close it.** Electronic C(T) with competing gap models shown.

## Topic 5: Theory chain (DFT, symmetry, model)

**What the paper does.** DFT topology; GL symmetry elimination; cubic Dirac model with assumed INT pairing (pp.2–5).

**What standard practice requires.** Consistent SOC assumptions [C-002, C-003] and an invariant allowed in the symmetry class [C-005].

**Assessment.** DFT results are plausible and partly corroborated [C-006]. The elimination rejects weak-SOC states on SOC grounds and then adopts one. The model is not fitted to the material and no invariant is given.

**Claims affected.** E-02, E-04, E-07 to E-10.

**What would close it.** SOC-inclusive pairing analysis on a fitted Hamiltonian with invariants.

## Topic 6: Availability

**What the paper does.** No data or code statement; supplement not in the preprint; reference [50] has placeholders.

**What standard practice requires.** Data and supplement available.

**Assessment.** Gap.

**Claims affected.** D-10, E-05.

**What would close it.** Deposit spectra, fits and calculation inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties carried through | departs | C-06, D-04 |
| P-3 | Control without the effect | complies | C-01 (1.5 K spectrum) |
| P-4 | Alternatives measured | departs | C-05; Topic 2 |
| P-5 | Processing described, robust | not enough detail to tell | Topic 3 |
| P-6 | Evidence proportionate to claim | departs | C-05, E-10 |
| P-7 | Abstract matched to results | departs | C-04, D-09, E-10 |
| P-8 | Internal consistency of numbers | departs | C-06, E-08, E-09, B-03 |
| P-9 | Samples, replication, scatter | departs | C-09, A-06 |
| P-10 | Onset at Tc, curve shape | departs | C-04 |
| P-11 | Field zeroing and LF | not enough detail to tell | C-02, C-05 |
| P-12 | Diffusion and impurities excluded | departs | C-05 |
| P-13 | Gap probe sensitive to gap | departs | D-09, D-10 |
| P-14 | Symmetry states, SOC consistency | departs | E-02, E-04 |
| P-15 | Allowed topological invariant | departs | E-07, E-10 |

## Effect on verdicts

No verdict changed.
