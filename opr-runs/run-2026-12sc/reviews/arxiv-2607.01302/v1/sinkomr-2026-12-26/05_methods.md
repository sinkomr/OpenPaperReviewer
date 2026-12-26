# Methods deep-dive

## Topic 1: Structure (SXRD, STEM, SHG, EDS)

**What the paper does.** HAADF-STEM of lamellae (Fig. 1d-f, S3, S4), SXRD images (Fig. S2), SHG polar plots and a map on exfoliated flakes (Fig. 1c, S7).

**What standard practice requires.** A new polytype is established by a refinement with space group and atom positions, as done for the related Ba superlattices [C-002].

**Assessment.** Sound: SXRD shows two incommensurate sublattices; STEM shows registry of Nb columns; the SHG power law confirms a second-order process. Gap: no refinement; S positions not resolved; one flake of unstated thickness; D3h cannot describe the composite crystal.

**Claims affected.** A-01, A-05, A-06, A-07.

**What would close it.** Superspace refinement; ABF or iDPC STEM; thickness-dependent SHG.

## Topic 2: Magnetotransport data sets and criteria

**What the paper does.** Four-wire resistance; Bc2 at 0.25, 0.50 and 0.75 RN (Figs. 2, S9, S10, 3c).

**What standard practice requires.** Each curve tied to a crystal, contacts, current, temperature and criterion, with replication.

**Assessment.** Gap. Zero-field R/RN at 1.4 K is about 0.8 (Figs. 2a, S8a, S10a), 0.38 (Fig. 2c) and 0.18 (Figs. 2b, 3c). The in-plane field at 0.75 RN and 0.2 K is about 10.4 T in Fig. 2c and 3.8 T in Fig. S10a. Field values in Fig. S10c and Fig. 3c differ widely. Crystal identity, current and field alignment are not given. Sound: several criteria are plotted and the raw R(T) and R(B) curves are shown, which makes these checks possible.

**Claims affected.** B-01, C-01, C-06, C-07, C-09, D-04.

**What would close it.** A table of devices and measurement conditions per panel; raw data.

## Topic 3: Derived quantities (GL lengths, anisotropy, Ising fit, mobility)

**What the paper does.** GL lengths, anisotropy, an Ising pair-breaking fit and a magnetoresistance mobility (pp.9, 28-31).

**What standard practice requires.** Stated equations, inputs and uncertainties; consistency with independent estimates [C-001] [C-005].

**Assessment.** Gap. No equation or uncertainty is given. Recomputation: xi_parallel about 60 nm against 41.35 nm; mobility 1.3e3 (from the plotted MR) or 50 (Drude) against 5.67e5 cm2/Vs; fitted HSO 36 to 84 T depending on criterion.

**Claims affected.** B-04, B-05, C-03, C-04, C-05, C-06, C-07.

**What would close it.** Publish equations, Tc and BP used, fit errors, and Hall data.

## Topic 4: Hall measurement and anomalous-metal controls

**What the paper does.** Plots Rxy/RN and Rxx/RN against field (Fig. 3a,b), Arrhenius plot (Fig. 3d) and phase diagram (Fig. 3e).

**What standard practice requires.** Hall resistance antisymmetrized in field with a noise floor [C-003]; filtering and low-excitation checks for resistance saturation [C-004].

**Assessment.** Gap. The Rxy trace is even in field; no normalization, noise, current, filter or thermometry information.

**Claims affected.** D-02, D-03, D-04, D-05, D-07.

**What would close it.** Antisymmetrized Hall resistance in ohms; filtered and unfiltered R(T) and V(I).

## Topic 5: ARPES

**What the paper does.** Fermi surface, dispersions and photon-energy dependence (Fig. 4, S11).

**What standard practice requires.** A claimed splitting is shown as resolved branches with its size.

**Assessment.** Sound for kz: contours are straight from 35 to 107 eV. Gap for spin: no splitting is resolved or quantified; no 2H reference; no calculated overlay.

**Claims affected.** E-01, E-02, E-03, E-05, E-06, C-10.

**What would close it.** High-resolution or spin-resolved ARPES at K; a calculation overlay.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** Representative data without stated sample numbers or error bars on derived values; no data or code statement was found in the text examined.

**What standard practice requires.** Sample counts, uncertainties and data access.

**Assessment.** Gap.

**Claims affected.** B-01, C-07.

**What would close it.** State numbers of crystals and deposit source data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | not enough detail to tell | Topic 6 |
| P-2 | Uncertainties on headline quantities | departs | C-07; Topic 3 |
| P-3 | Control with effect absent | departs | C-09; Topic 2 |
| P-4 | Alternatives tested by measurement | departs | D-04, C-09, B-02 |
| P-5 | Processing steps described, robust | departs | D-02, C-06; Topics 3, 4 |
| P-6 | Evidence proportional to claims | departs | E-06, D-04 |
| P-7 | Agreement across figures and text | departs | B-01, C-01, D-06; Topic 2 |
| P-8 | Recomputed numbers agree | departs | B-04, C-03, C-04 |
| P-9 | Extreme values accounted for | departs | B-04 |
| P-10 | Crystal behind each figure | departs | B-01; Topic 2 |
| P-11 | Hall antisymmetry and noise floor | departs | D-02; Topic 4 |
| P-12 | Filtering and low-current checks | not enough detail to tell | D-04; Topic 4 |
| P-13 | Ising fit stability and splitting | departs | C-05, C-06, C-10 |
| P-14 | Clean limit from mean free path | departs | B-05 |
| P-15 | Refinement fixing layer orientation | departs | A-01; Topic 1 |

## Effect on verdicts

No verdict changed in Phase 5. Changes made in Phase 7 are logged in 07_verification.md.
