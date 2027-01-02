### D-01: ΓK selection rules

**Check.** Fig. 3b camera image: H6, H8 perpendicular, H7, H9 parallel; mirror symmetry and Fig. S6 agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown and symmetry-required.

### D-02: perpendicular modulation is surface only

**Claim (verbatim).** see registry (p. 9).

**Internal evidence.** Bulk Bi2Se3 (D3d) has two-fold axes along ΓK, so fields along ΓK cannot drive perpendicular current from the bulk, with or without THz. This is a stronger argument than the one given (Ω = 0). The 50 nm film does show weak perpendicular H5 and H6 (Fig. 6b), as its surfaces would.

**Literature.** Surface perpendicular even orders from Bi2Se3 agree with earlier observation [C-007].

**Alternatives.** Interface or trivial surface states share the C3v symmetry; crystal misalignment would leak parallel light, but the absence of odd orders without THz limits it.

**Standard practice.** Sound as a symmetry test (P-7).

**Strongest reading.** Perpendicular emission comes from where the bulk symmetry is broken: surfaces or interfaces.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6; p. 9; C-007
- **Would settle it:** A trivial film.
- **Summary:** Surface or interface origin is secure; topological surface states specifically are not.

### D-03: THz suppresses even, creates odd

**Check.** Fig. 6a: H6 1.0 to 0.2, H8 0.16 to 0.037, and H5, H7, H9 appear from the noise; the inset delay scan follows the THz cycle.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Clear in the spectra and delay scan.

### D-04: simulation captures modulations accurately

**Claim (verbatim).** see registry (p. 9).

**Internal evidence.** Fig. S8b reproduces two qualitative features: odd orders appear and even orders H4, H6 fall. It does not reproduce sizes: experiment has H6/H8 about 6, the simulated peaks fall by orders of magnitude per step, and H8–H10, measured clearly, are at the numerical floor.

**Literature.** No outside source.

**Alternatives.** Any C3v model would give the same qualitative pattern by symmetry.

**Standard practice.** No quantitative comparison is offered (P-4).

**Strongest reading.** Qualitative, symmetry-level agreement at low orders.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S8b; Fig. 6a
- **Would settle it:** Overlay measured and simulated yields per order.
- **Summary:** Pattern agrees; yields do not, and high orders are absent from the model.

### D-05: shift vector and Berry curvature revealed

**Claim (verbatim).** "reveal the significant impact of the surface states’ shift vector and Berry curvature on HHG" (abstract)

**Internal evidence.** The experiment measures THz-induced changes in geometries where symmetry assigns the broken inversion to R (ΓM) or Ω (ΓK). It has no handle that changes R or Ω, and any C3v source obeys the same rules. Only the simulation switches R off (Fig. S5); for Ω, Fig. S6b shows the anomalous current about two orders below the total perpendicular signal at H4, about one below at H6 and above it at H8, where cancellation occurs. SI §4.1 states the interference is complex and parameter dependent.

**Literature.** Even orders from Berry curvature and shift vector in this surface are described in theory the paper cites; no source isolates them for these films.

**Alternatives.** Dipole phases or interference of intraband and interband currents, and non-topological interface states, give the same symmetry behaviour.

**Standard practice.** Attribution to a named quantity normally needs a quantitative model fit or a sample where it differs (P-8, P-17).

**Strongest reading.** THz modulation of harmonics whose even orders symmetry allows only through inversion breaking, which in a TSS model can be written through R and Ω.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5; Fig. S6b; SI §4.1; Fig. 6
- **Would settle it:** A quantitative simulation-to-data fit with R and Ω separately varied, or films where they differ.
- **Summary:** The data show symmetry breaking; the separate impact of R and Ω rests on a qualitative model.

### D-06: no even orders without R

**Check.** Fig. S5a: the curve without R has no H2, H4, H6 peaks. Code is not public.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown in Fig. S5a.

### D-07: anomalous contribution present

**Check.** Fig. S6b plots a non-zero anomalous perpendicular current; it is a minor part of the total at H4 and H6.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown in Fig. S6b.

### D-08: transition dipole prefactor

**Claim (verbatim).** see registry (Methods, p. 12).

**Internal evidence.** From Eq. (2), with u+ = (cos θ/2, e^{iφ} sin θ/2) and u- = (e^{-iφ} sin θ/2, −cos θ/2): <u+|∂u-> = (e^{-iφ}/2)(∂θ − i ∂φ sin θ), so |d| = (1/2) sqrt((∂θ)² + (∂φ)² sin²θ). Eq. (4a) prints 1/4, a factor of 2 smaller. If the code uses 1/4, the Rabi coupling in Eqs. (5) is halved.

**Literature.** Textbook two-level result; derivation above.

**Alternatives.** Could be a typographical error only; the code is not public.

**Standard practice.** Check by releasing code (P-2).

**Strongest reading.** The formula as printed is wrong by a factor 2; effect on the simulations unknown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (2), (4a)
- **Would settle it:** State which prefactor the code uses and rerun if 1/4.
- **Summary:** Eq. (2) gives 1/2, not 1/4.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: splits or merges, or none: none
