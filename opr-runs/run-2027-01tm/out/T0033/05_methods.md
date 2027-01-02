# Methods deep-dive

## Topic 1: Samples and characterization

**What the paper does.** Three batches grown by chemical vapour transport with different times (pp. 3, 11); Hall densities; SdH for B1 and B2.

**What standard practice requires.** Densities and mobilities per measured sample.

**Assessment.** Gap. Densities are shown for one sample per batch (Fig. 1E); no mobility table in the main text, although scattering time enters C_W. The number of samples per batch is not stated. Sound: Hall densities recompute from the source data.

**Claims affected.** B-07, B-08, C-08.

**What would close it.** A table of n, mobility and dimensions for every sample used.

## Topic 2: Longitudinal transport and artefact controls

**What the paper does.** Four-probe with silver paste; cites Figs. S4, S5 (contacts, geometry), S6 (angle), S8 (transverse).

**What standard practice requires.** Tests for inhomogeneous current injection [C-007], [C-008].

**Assessment.** Not assessable: the supplement was not read. Sound in design as described.

**Claims affected.** B-02, B-03, D-02, D-09.

**What would close it.** Reading Figs. S4-S6 and S8; spine and edge voltage contacts.

## Topic 3: Fitting Eq. (1)

**What the paper does.** Five parameters (C_W, C_WAL, gamma, Bc, sigma0) fitted "prior to the QL" (p. 5).

**What standard practice requires.** Stated windows, uncertainties, correlations. [C-006] gives the B^2 form of the anomaly term.

**Assessment.** Gap, decisive. The windows are not given in the text but the dashed curves show them: about 0-14 T (B1-4), 0-3.8 T (B2-14), 0-2.5 T (B3-30). For B << Bc only C_W - gamma C_WAL and sigma0 are determined to leading order. On the B1-4 1.8 K source data (sigma = 1/rho; C_WAL, gamma >= 0; Bc <= 20 T) this review's refit over 0-14 T returns C_W = 670 to 685, close to the quoted 688; shorter windows give about -10 to 4700. Unconstrained fits spread further and are not used. The fit parameters gamma, Bc, sigma0 are not in the main text; Tables S1-S3 were not read.

**Claims affected.** B-04, B-05, B-06, B-07.

**What would close it.** All parameters with covariances, C_W against window, and one window rule for all batches.

## Topic 4: Quantum-limit analysis

**What the paper does.** Quadratic polynomial over 25-43 T; ratio |b|/|a|; |b| compared between samples.

**What standard practice requires.** Signed coefficients; a local-slope test of linearity.

**Assessment.** Gap. Signs are dropped; at 80-290 K b is negative over 25-43 T (Fig. 3B shows a linear stretch at 80 K only from about 37 T).

**Claims affected.** C-05, C-06, C-08, C-09, E-01.

**What would close it.** d sigma/dB against B.

## Topic 5: Exponential fits and the CDW model

**What the paper does.** y = a exp(bx) + c on parts of the positive branch (Figs. 4G-I); mean-field model at E_F = 24 meV; curves in Fig. 4E.

**What standard practice requires.** Stated windows, competing forms, model parameters.

**Assessment.** Gap. Exponential-fit windows are visible in Figs. 4G-I but not justified; U, cut-off and per-curve parameters of the model are not in the main text; Note 2 was not read.

**Claims affected.** D-04, D-05, D-07, D-08.

**What would close it.** Parameters per batch; fits over the full branch.

## Topic 6: Consistency between techniques

**What the paper does.** Hall, SdH and model values of n and E_F.

**Assessment.** Partly sound: B1 Hall and SdH densities agree (2.3e18). Departs: B2 differ by 2.5 (3.1e17, 7.8e17); the model uses E_F = 24 meV against quoted 35, 9, 2.4 meV.

**Claims affected.** A-03, A-04, D-05.

**What would close it.** One band model fitted to Hall and SdH data.

## Topic 7: Data, code and supplement

**What the paper does.** Figure source data on Zenodo (doi:10.5281/zenodo.21881442); raw data on request; no code.

**Assessment.** Sound for source data, which allowed the checks above. No code.

**Claims affected.** none.

**What would close it.** Analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | complies | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 3, 5 |
| P-3 | Uncertainties on fits | departs | B-04, B-07, C-08 |
| P-4 | Control without effect | not enough detail to tell | B-03 (supplement) |
| P-5 | Alternatives measured | departs | B-10, C-07, D-08 |
| P-6 | Window and form robustness | departs | Topics 3-5 |
| P-7 | Tier-3 evidence strength | departs | B-10, C-09, D-08 |
| P-8 | Conclusions match results | departs | B-08, E-01, E-02 |
| P-9 | Values consistent, recompute | departs | A-03, B-05, Topic 6 |
| P-10 | Figures show the text | departs | C-06, D-07 |
| P-11 | Sample numbers | departs | Topic 1 |
| P-12 | Current jetting test | not enough detail to tell | B-02 |
| P-13 | C_W independently determined | departs | Topic 3 |
| P-14 | Enclosed Weyl nodes | departs | B-10, D-04 |
| P-15 | Non-anomaly linear or positive MC | departs | C-07, C-09 |
| P-16 | Densities and E_F agree | departs | Topic 6 |

## Effect on verdicts

No verdict changed in Phase 5. Later changes are logged in 07_verification.md.
