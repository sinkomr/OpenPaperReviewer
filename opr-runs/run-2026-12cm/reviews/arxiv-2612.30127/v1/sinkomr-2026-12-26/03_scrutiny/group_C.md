# Group C: Kinetics and relaxation mechanism

### C-01: A 200 fs relaxation bottleneck

**Claim (verbatim).** "Resonantly probing hot carriers excited in the moiré band reveals a ∼200 fs relaxation bottleneck" (Abstract; p. 8)

**Internal evidence.** Table S1 gives 0.188 ± 0.006 ps (0.33 eV) and 0.19 ± 0.06 ps (0.31 eV) for TBG. The instrument width is 0.16-0.18 ps, so the time is comparable to it. It is not special to the resonance: TBG gives 0.17 ps at 0.55 eV and 0.13 ps at 0.41 eV; MLG gives 0.12 ps at 0.55 eV; 7.5° TBG gives 0.26 ps. MLG near resonance has slower fast parts (0.48-0.56 ps) and needs a rise term, so TBG relaxes earlier than MLG, not later.

**Literature.** Mehew et al. [C-002] report cooling in magic-angle TBG of about 3 ps, a different quantity and angle; it does not show a 200 fs bottleneck. Graham et al. [C-005] also needed a sub-picosecond component (0.36 ps) for monolayer graphene.

**Alternatives.** Hot-carrier redistribution and optical-phonon cooling as in graphene; spectral-weight changes with electron temperature in a resonance; instrument-limited response. None is excluded.

**Standard practice.** Fluence dependence, a measured response function and lifetime against detuning are needed (P-14, P-15).

**Strongest reading.** TBG kinetics at 0.31-0.33 eV contain a fitted component near 0.19 ps carrying about 85% of the amplitude.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. 3d; C-002
- **Would settle it:** Time resolution below 50 fs, several fluences, and the fast time on and off resonance with error bars; a bottleneck would lengthen it on resonance.
- **Summary:** A 0.19 ps component is fitted, but similar or nearby times occur off resonance and at the instrument width, so no resonance-specific bottleneck is shown.

### C-02: Interzone scattering dominates thermalization

**Claim (verbatim).** "with thermalization dominated by interzone scattering." (Abstract)

**Internal evidence.** Support is the Fig. 3c schematic, an argument that the mini zone is small, and a citation. No measurement varies or resolves momentum, phonon type, lattice temperature or angle in a way that separates interzone from intrazone, electron-electron or optical-phonon channels.

**Literature.** Mehew et al. [C-002] infer umklapp-assisted electron-phonon cooling near 1.1-1.24° from picosecond cooling that is nearly independent of lattice temperature from 5 to 300 K. That concerns cooling over a few ps at another angle, not a 0.2 ps interband step at 1.5-1.6°.

**Alternatives.** Electron-electron redistribution; optical-phonon emission from the remote band (drawn in the paper's own Fig. 4b inset); intraband cooling within the probed window. None is excluded.

**Standard practice.** A mechanism claim needs a dependence that differs between candidates, or a quantitative rate calculation (P-5, P-7).

**Strongest reading.** Interzone phonon scattering is a hypothesis suggested by work at the magic angle.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Fig. 4b inset; C-002
- **Would settle it:** Lattice-temperature, fluence and angle dependence of the fast time compared with calculated interzone and intrazone rates.
- **Summary:** No measurement distinguishes interzone scattering from other channels; the cited work concerns picosecond cooling near the magic angle.

### C-03: Fast time of 0.19 ps

**Claim (verbatim).** "the resonantly probed TBG relaxation rates contain a faster initial timescale of τΓ =0.19 ps" (p. 3; Table S1)

**Internal evidence.** Fig. 3d and Table S1 give it. The table caption also says TBG has an initial relaxation of 150 fs or less, below the response threshold. The two uncertainties (0.006 and 0.06 ps) differ tenfold for similar data. The response function is drawn but its definition and measurement are not given.

**Literature.** None needed.

**Alternatives.** A deconvolution artefact if the response width is wrong; a 20 fs error would matter.

**Standard practice.** Response measurement and fit covariance are needed (P-15).

**Strongest reading.** The fit contains a component of about 0.2 ps, comparable to the instrument width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1
- **Would settle it:** Publish the measured response and the fit residuals.
- **Summary:** The fitted value is near the instrument width and its stated precision is unexplained.

### C-04: Monolayer decay is monoexponential

**Claim (verbatim).** "compared to the essentially monoexponential relaxation kinetics of the neighboring MLG with τsc =2.1 ps." (p. 3; p. 5)

**Internal evidence.** Table S1: MLG at 0.31 eV has 0.48 ps (45%) and 2.18 ps (55%); at 0.33 eV, 0.56 ps (41%) and 2.29 ps (58%). Only 0.41 eV is single-exponential. The text also says monoexponential for probes at or below 0.41 eV (p. 5). On the semilog scale of Fig. 4d the 0.31 eV MLG trace is only mildly curved in the first picosecond, much less than TBG, which is the authors' best support for 'nearly'; the table still gives the second component 45% of the amplitude.

**Literature.** Graham et al. [C-005] fit monolayer graphene with a sub-picosecond component plus supercollision cooling.

**Alternatives.** Not applicable.

**Standard practice.** Text and table must agree (P-9).

**Strongest reading.** MLG near the TBG resonance is biexponential with a slow time of 2.2-2.3 ps.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. 4d
- **Would settle it:** Reconcile text and table.
- **Summary:** The SI table gives two comparable components for monolayer at 0.31 and 0.33 eV.

### C-05: TBG biexponential and faster at all energies

**Claim (verbatim).** "At all probe energies, the relaxation kinetics of the 1.6° TBG region are biexponential and faster than those of the neighboring MLG response." (p. 5)

**Internal evidence.** Table S1 lists a single 0.13 ps component (100%) for TBG at 0.41 eV. At 0.55 eV the table's TBG times (0.17 and 1.82 ps) are both longer than MLG's (0.12 and 1.47 ps) with the same weights, yet in Fig. 4d the normalized TBG trace at 0.55 eV lies below the MLG trace over about 0.3-5 ps, so figure and table disagree there. The authors can cite Fig. 4d for 'faster', not for 'biexponential' at 0.41 eV, where the TBG trace drops steeply and turns negative (Fig. 4c).

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Text and table must agree (P-9).

**Strongest reading.** At 0.31, 0.33 and 0.55 eV the TBG fits have two components.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. 4d
- **Would settle it:** Reconcile text, table and Fig. 4d.
- **Summary:** The table has one TBG component at 0.41 eV; at 0.55 eV its TBG times exceed monolayer's, although Fig. 4d shows TBG falling faster.

### C-06: Slow time tracks monolayer with probe energy

**Claim (verbatim).** "This closely matches the corresponding 1.5 to 1.9 ps increase for the θ = 1.6° kinetics, allowing assignment to the same τsc relaxation of thermalized hot carriers near the Fermi energy." (p. 5)

**Internal evidence.** Table S1 TBG slow times are 1.82 ps (0.55 eV), 1.89 (0.33) and 1.81 (0.31): no rise from 1.5 to 1.9 ps. MLG changes from 1.47 to 2.18 ps.

**Literature.** Graham et al. [C-005] support supercollision cooling in graphene with a probe-energy dependent rate.

**Alternatives.** A slow TBG process unrelated to the monolayer one; the table data do not exclude it.

**Standard practice.** Numbers must match (P-10).

**Strongest reading.** TBG and MLG slow times are both of order 2 ps. That magnitude (p. 3; Table S1) still supports calling the TBG slow component supercollision-like, so the correction removes the shared trend, not the assignment.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1
- **Would settle it:** Refit both with the same model and report uncertainties.
- **Summary:** The table shows a TBG slow time independent of probe energy, unlike monolayer, so the stated basis for the shared assignment is absent.

### C-07: Distinct resonant lifetime at 86%

**Claim (verbatim).** "low-angle TBG has a distinct Γres hot-carrier lifetime of τΓ = 0.19 ps that dominates the photonic response at ∼ 86% of the amplitude" (p. 5)

**Internal evidence.** Table S1 gives 85.6% at 0.31 eV. But TBG off resonance has 0.17 ps at 73.7% (0.55 eV) and 0.13 ps at 100% (0.41 eV).

**Literature.** None needed.

**Alternatives.** A generic fast TBG response at all probe energies; not excluded.

**Standard practice.** A detuning series with uncertainties is needed (P-4).

**Strongest reading.** The fast component carries most of the amplitude at 0.31-0.33 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1
- **Would settle it:** Fast time and weight against probe energy with error bars.
- **Summary:** The amplitude fraction is as stated, but the lifetime is not distinct from off-resonance values.

### C-08: Optical phonons cannot cool below 0.4 eV

**Claim (verbatim).** "Since in low-angle TBG Eprobe < 2h̄ωop ∼ = 0.4 eV, optical phonon-mediated cooling cannot efficiently relax hot carriers in the moiré bands" (p. 5)

**Internal evidence.** The argument takes each carrier at half the photon energy. A flat-to-remote transition is not symmetric about neutrality: the remote band edge is near 0.19-0.2 eV (Figs. 4b, 5c), close to the 0.2 eV phonon energy, and the Fig. 4b inset draws an optical-phonon channel from the remote band to K.

**Literature.** Graham et al. [C-005] show suppressed optical-phonon cooling for low-energy carriers in graphene.

**Alternatives.** Optical-phonon emission by the hot thermal tail; possible at unreported fluence.

**Standard practice.** Electron temperature or fluence dependence would decide (P-14).

**Strongest reading.** Optical-phonon cooling is restricted for carriers below about 0.2 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, 5c; C-005
- **Would settle it:** A fluence series.
- **Summary:** The half-photon-energy argument does not fit an asymmetric moiré transition near the 0.2 eV threshold.

### C-09: Interzone acoustic phonons relax the carriers

**Claim (verbatim).** "instead, hot-carrier relaxation in the moiré band proceeds via the longer τΓ interzone acoustic-phonon relaxation processes." (p. 5)

**Internal evidence.** Asserted. Estimate: with a longitudinal acoustic velocity of 2.1×10⁴ m/s (assumed textbook value) and q = 2π/L_M = 2π/8.9 nm = 7.1×10⁸ m⁻¹, ħvq = 6.58×10⁻¹⁶ eV·s × 2.1×10⁴ m/s × 7.1×10⁸ m⁻¹ ≈ 10 meV. Crossing an 80-90 meV gap in one emission needs q about nine times larger.

**Literature.** Mehew et al. [C-002] invoke high-order umklapp with acoustic phonons for cooling, where an interband gap slows cooling when the flat bands are full.

**Alternatives.** Optical phonons, multiphonon emission, electron-electron processes; none excluded.

**Standard practice.** A rate calculation is needed (P-7).

**Strongest reading.** Acoustic umklapp is a possible channel.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-002
- **Would settle it:** Calculated interband phonon-emission rate for the stated band structure.
- **Summary:** No measurement or rate calculation; a low-order moiré-momentum acoustic phonon carries about 10 meV, far less than the gap.

### C-10: Fourfold faster than at 1.5°

**Claim (verbatim).** "the fastest fitted time, τΓ/op ∼ = 0.08 ps for 2.0° TBG, is accelerated ∼4× compared with τΓ of 1.5° TBG." (p. 6)

**Internal evidence.** No τΓ is reported for 1.5°. Against the 1.6° value 0.19/0.08 = 2.4. The Fig. 5e times (<0.08 to 0.13 ps) are all shorter than the room-temperature instrument width (0.16-0.18 ps); the response of the 1.6 K set-up is not given.

**Literature.** None.

**Alternatives.** Different laser system and temperature; not separated.

**Standard practice.** Both values and the response are needed (P-15).

**Strongest reading.** 2.0° TBG at 1.6 K has a very short initial component.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5e, Table S1
- **Would settle it:** Report the 1.5° value and both response functions.
- **Summary:** The comparison value is not reported and the 0.08 ps time is below the resolution shown.

### C-11: 7.5° enhancement

**Check.** Fig. 3e peaks near 4.4 against 1.0 for MLG.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The trace shows about 4.5×.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
