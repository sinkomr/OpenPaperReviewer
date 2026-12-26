# Methods deep-dive

## Topic 1: Identification of superconductivity

**What the paper does.** dV/dI domes, field and temperature dependence for three pockets (Fig. 1e-m); two fridges; lock-in excitation 0.5-5 nA.

**What standard practice requires.** Zero resistance against temperature, stated Tc, Ic, Bc criteria, and discussion of anomalous features; low-temperature saturation separates anomalous metals [C-009].

**Assessment.** Sound for existence. Gaps: no criteria; no Rxx(T); excitation of up to 5 nA is not tied to panels although SC3's critical current is about 8 nA; SC2's modulation in B is not discussed.

**Claims affected.** A-02, A-03, A-04, A-06.

**What would close it.** Rxx(T) traces, stated criteria, excitation per panel.

## Topic 2: Quantum-oscillation fermiology

**What the paper does.** FFT maps of Rxx(1/B) against density at fixed D (Figs. 2f-i, ED 2, 3); fringe orientation at 2 T.

**What standard practice requires.** Quoted frequencies with sum rules, stated FFT window and field range [C-001].

**Assessment.** Sound for the bulk full metal and for the location of regimes; the extensive ED maps at ten D values are a strength. Gap: no frequencies, windows or sum rules; fringe rotation is drawn (Fig. 2b-e) rather than shown in gate coordinates.

**Claims affected.** C-03, C-05, C-06, C-08.

**What would close it.** A frequency table with sum rules at each pocket.

## Topic 3: Proximity spin-orbit coupling

**What the paper does.** Places monolayer WS2 on the top surface and assumes induced Ising coupling; uses 1 meV in the model.

**What standard practice requires.** A determination in the device or a stated basis for transferring a value; calculations find dependence on twist angle [C-008]; an estimate from the device's own data is possible [C-004].

**Assessment.** Gap. No measurement, no twist angle. This is the calibration on which a spin-orbit probe depends.

**Claims affected.** D-02, E-01, E-05, E-06, F-02.

**What would close it.** Low-field Landau-level or weak-localization determination of λ_I, and WS2 twist angle.

## Topic 4: Controls

**What the paper does.** Compares the two signs of D within one device; pristine behaviour is taken from citations.

**What standard practice requires.** A comparison where the effect should be absent, such as a bare or symmetric two-sided device [C-003].

**Assessment.** Gap. The ±D comparison is a useful internal control for properties symmetric under D reversal, but cannot exclude device-specific asymmetry; the cited baseline shows the mirrored pocket only for the main bare state and |D| up to 0.1 V/nm.

**Claims affected.** B-02, E-01, E-02, E-04, E-05.

**What would close it.** Same-process bare R5G over both signs of D, and a second one-sided device.

## Topic 5: Electronic-structure model

**What the paper does.** Self-consistent electrostatics; two-state Hartree-Fock; SOC sweeps on 379 k points (Eqs. 1-12).

**What standard practice requires.** A coupling term that carries the layer selectivity being argued, as in [C-004]; convergence and parameter variation.

**Assessment.** Electrostatic layer assignment is sound and matches the gate-tracking wedge. Gap: Eq. (12) has no layer index; only two candidate states; no convergence or ε sensitivity; Fig. 3b shows flavor polarization only, and its 1 meV map is less D-symmetric than a uniform splitting would give.

**Claims affected.** C-09, D-03, D-06.

**What would close it.** Layer-projected SOC, with layer densities and Fermi surfaces at both D signs.

## Topic 6: Availability and reporting

**What the paper does.** Data on reasonable request; no code statement; D values of Fig. 1e-m not given; Fig. 1 caption letters do not match the figure.

**What standard practice requires.** Data and code in a repository with the conditions of every panel.

**Assessment.** Gap.

**Claims affected.** F-04; reproducibility of A-02 to A-05.

**What would close it.** Deposit data; state (n, D, T, contacts, fridge) per panel.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Scatter against noise | complies | Fig. 1k-m; A-01 |
| P-2 | Data and code available | departs | Topic 6 |
| P-3 | Criteria and uncertainties | departs | A-02, A-03, A-04 |
| P-4 | Internal agreement | departs | F-04, D-06, Topic 6 |
| P-5 | Figures show the text | complies | A-01, B-01, B-03 |
| P-6 | Values follow from plots | departs | A-02, A-03, A-04 |
| P-7 | Hall data shown | departs | C-07, C-08 |
| P-8 | Control without SOC | departs | Topic 4; E-01 |
| P-9 | Zero resistance and anomalies | departs | Topic 1; A-06 |
| P-10 | Frequencies and sum rules | departs | Topic 2; C-06 |
| P-11 | Devices and alternatives | departs | Topic 4; E-05 |
| P-12 | SOC measured | departs | Topic 3; D-02 |
| P-13 | Model carries layer selectivity | departs | Topic 5; D-03 |
| P-14 | Observable separating pairing classes | departs | E-05, E-06 |
| P-15 | Citations support sentences | departs | B-02, F-01 |

## Effect on verdicts

No verdict changed.
