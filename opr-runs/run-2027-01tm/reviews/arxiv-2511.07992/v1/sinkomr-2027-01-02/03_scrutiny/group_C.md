# Phase 3: Group C: Carrier species and their origin

### C-01: Two surface-related carrier species

**Claim (verbatim).** "A fingerprint of the high-mobility carriers, i.e a steep low-field magnetoresistance along with a strong Hall effect nonlinearity below 1 T, signifies the presence of at least two surface-related carrier species, even when bulk states are frozen out." (Abstract)

**Internal evidence.** A single constant-mobility carrier gives no magnetoresistance and a constant Hall coefficient, so the data require more than that. The low-mobility density is 3e12 to 1.3e13 cm^-2.

**Literature.** Kushwaha et al. measure a surface-state density of 8.9e11 cm^-2 with the Fermi level 120 to 134 meV above the Dirac point and the conduction band 230 meV above it [C-001].

Estimate (one non-degenerate cone per face, linear dispersion, hbar v_F = 4 eV A, E = hbar v_F sqrt(4 pi n)): the four-parameter n2 of about 8e12 cm^-2, split over two faces, gives E about 280 meV, above the 230 meV conduction-band edge. The five-parameter n2 (3.5e12) gives about 190 meV, inside the gap. So the estimate is model-dependent, and states above the edge would fit the paper's own quantum-well reading.

**Alternatives.** Near-surface bulk subbands (the paper's own suggestion), residual bulk or impurity band, damage-induced doping of the flake, or spatial inhomogeneity. The first is surface-localized, the others are not; none is excluded by measurement.

**Standard practice.** Quantum oscillations or gating to count and place the carriers (P-3, P-10).

**Strongest reading.** Two or more parallel channels with very different mobilities persist where activated bulk conduction is frozen out.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: Fig. 3c; C-001
- **Would settle it:** Gate-dependent or angle-dependent transport separating the channels.
- **Summary:** At least two conduction channels are shown; a surface origin for both is not.

### C-02: Top and bottom surfaces ruled out

**Claim (verbatim).** "We rule out a difference between the top and bottom surfaces because the effects are observed in bulk crystals, where these surfaces are certainly equivalent." (p.2)

**Internal evidence.** One face of a crystal is mounted and one is contacted and exposed; side faces and internal steps also conduct. The paper itself attributes sample-to-sample differences to different parts of the parent crystal. On p.4 it again offers top and bottom surfaces as a possible reading before rejecting it on the same ground.

**Alternatives.** Inequivalent faces; laterally inhomogeneous surfaces.

**Standard practice.** Separate contact to each face, or gating one face.

**Strongest reading.** Similar effects occur in thick and thin samples.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5; paper: p.2
- **Would settle it:** Measure with one face passivated or gated.
- **Summary:** Equivalence of the two faces of a contacted, mounted crystal is asserted, not shown.

### C-03: Quantum-well states

**Claim (verbatim).** "We attribute them to states of the bulk conduction band localized in the self-consistent potential due to near-surface band bending." (p.4)

**Internal evidence.** The large density and low mobility are compatible with band-bending subbands, but no ARPES, oscillation or gating data are shown.

**Alternatives.** Impurity band, residual bulk, processing damage.

**Standard practice.** Oscillation frequencies or ARPES on the same material surface.

**Strongest reading.** A plausible candidate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4
- **Would settle it:** Shubnikov-de Haas or ARPES identification.
- **Summary:** No measurement identifies the second channel as quantum-well states; the paper also calls this speculation on p.2.

### C-04: High-mobility carriers are topological surface states

**Claim (verbatim).** "We believe they are topological surface states." (p.3)

**Internal evidence.** n1 at 60 K is 3.9e10 to 3.4e11 cm^-2 depending on the window, and changes by about 10 times between 2 and 60 K, which the paper calls unphysical. In a three-carrier description (C-06) the highest-mobility group has about 1e10 to 5e10 cm^-2, a small part of the conductance.

Estimate: 4e10 cm^-2 in one cone puts E_F about 30 meV above the Dirac point, against 120 meV reported for this material [C-001].

**Alternatives.** A small puddle or inhomogeneity-related component, or an artefact of fitting few components to a broad mobility distribution.

**Standard practice.** Independent surface-state density from oscillations or ARPES.

**Strongest reading.** Some channel of high apparent mobility exists in the fits.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; paper: Fig. 3b
- **Would settle it:** Gate dependence or quantum oscillations tied to this component.
- **Summary:** The high-mobility group is a fit component whose density changes tenfold with temperature and with fit window; nothing identifies it as the Dirac states.

### C-05: Weak antilocalization ruled out

**Claim (verbatim).** "the high temperature rules out a weak antilocalization (WAL) contribution" (p.3)

**Internal evidence.** Fig. 2d and the 100 K curve of Fig. 2a show a narrow dip at B = 0 of tens of ohms. Estimate: 30 Ohm on 1.6 kOhm is a conductance change of about 1e-5 S, about 0.3 e^2/h. It cannot produce the broad Hall nonlinearity.

**Strongest reading.** WAL cannot account for the Hall nonlinearity or for the magnetoresistance out to 1 T and beyond.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; paper: Fig. 2d
- **Would settle it:** Fit the cusp with the Hikami-Larkin-Nagaoka form at 60 K.
- **Summary:** A small zero-field cusp is visible at 60 and 100 K, of the size a WAL correction could give.

### C-06: Three carriers cannot describe the data

**Claim (verbatim).** "Using a three-liquid fit does not allow us to describe the magnetoresistivity tensor over the whole range of fields." (p.3)

**Internal evidence.** No three-carrier fit is shown. Phase 7 digitized the 60 K data of Fig. 2d,f (0 to 4.9 T, about ±7 Ohm and ±5 Ohm/T) and fitted Eq. (1). rms residuals (rho_xx in Ohm; rho_xy/B in Ohm/T):

| Model | 0-4.9 T | 0.4-4.9 T |
|---|---|---|
| paper 5-parameter, Fig. 4 | 64; 35 | 69; 13 |
| 3 carriers, fitted over 0-4.9 T | 31; 22 | 19; 21 |
| 3 carriers, fitted over 0.4-4.9 T | 41; 57 | 14; 18 |

The full-range set is (n in cm^-2, mu in cm^2/Vs) (1.3e10, 29250), (2.1e11, 5050), (8.0e12, 294); the other is (4.1e10, 14250), (2.3e11, 3600), (7.8e12, 290). The five-parameter form refitted with the same weights as the full-range set gives 38; 33. Three carriers are not exact: below 0.4 T they miss rho_xx by up to 80 Ohm, where the five-parameter fit does better, and at 5 T rho_xy/B by 40 Ohm/T.

![60 K data with the paper's fits and a three-carrier fit](../figures/refit_60K.png)

*Data digitized from Fig. 2d,f of Pugachev et al., arXiv:2511.07992v1 (CC0); curves computed by this review; the full-range three-carrier set is drawn.*

**Alternatives.** A continuous mobility distribution would fit at least as well.

**Standard practice.** Show the compared models with residuals (P-8).

**Strongest reading.** A three-carrier fit is not exact either.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d-f
- **Would settle it:** Fit the raw data with two, three and five parameters and report residuals.
- **Summary:** Refits of the digitized 60 K data with three constant-mobility carriers describe 0 to 5 T better overall than the paper's five-parameter curve, though not exactly.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06
- Registry changes made in this phase: none
