# Phase 5: Methods deep-dive

## Topic 1: Scanning SQUID imaging and vortex counting

**What the paper does.** Images at 4 K after each pulse; counts in a dashed region (Figs. 3, 4, 6, S2, S13).

**What standard practice requires.** A stated counting rule, a rule for excluded features, and counts consistent with field times area over Phi0 [C-002].

**Assessment.** Sound: image series are shown for essentially every point, with raw images for one field series (S15, S16), so counts can be checked. Gap: no counting or exclusion rule; open symbols carry all zeros at 6.32 and 5.42 mA (the image series S8 and S9 show one excluded site); merged moat flux is not quantified; counts at "1.1 µT" do not fit the field.

**Claims affected.** B-04, C-06.

**What would close it.** The counting procedure, a table of counts with exclusions, and integrated flux per region.

## Topic 2: Temperature scale

**What the paper does.** Plots counts against pulse temperature; prints temperatures on image series.

**What standard practice requires.** One calibrated thermometer scale, stated with its uncertainty (unverified judgement).

**Assessment.** Gap: Figs. S5-S9 are labelled 1.2-1.5 K below Figs. 4 and S2 for the same currents. No thermometry is described. NbN Tc appears as ~14 K (Table S2, Methods) and 12.75 K (model).

**Claims affected.** C-05, A-05, E-07.

**What would close it.** Raw readings, the correction applied, and a measured Tc for each sample.

## Topic 3: Controls, replication and selection

**What the paper does.** Order/polarity reversal (Fig. 1b); temperature sweeps with out-of-window points; four unshielded margin series (S18); twelve shielded resets (S19).

**What standard practice requires.** Repeats at fixed settings; all runs reported.

**Assessment.** Sound: reversal is an effective directional control; the sweeps show conditions where clearing fails; S18 and S19 disclose runs that differ from the headline one. Fig. 6b and Fig. S13 hold one drive setting over many cooldowns at different fields. Gap: no repeat at identical field and temperature; no zero-current pulse control at the multilayer pulse temperatures; Fig. 8c shows one series out of four.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** Repeated cycles at one setting, for imaging and for margins.

## Topic 4: Circuit margin testing

**What the paper does.** Margins of I_main, I_out and input amplitude, shielded, unshielded before and after sweeps.

**What standard practice requires.** A reproducible reference and statistics over cooldowns [C-011, C-010].

**Assessment.** Gap: the shielded I_main is bimodal (8 low, 4 high) and the figure's reference is the less frequent state; after identical sweeps I_main differs between series; no margin step size or definition; no temperature during the pulse.

**Claims affected.** E-02, E-03, E-04, E-06, E-07.

**What would close it.** Full run statistics, the defect-free chip's data, thermometry.

## Topic 5: Modelling

**What the paper does.** 2D London-Pearl Gibbs energy; weak-pinning threshold (Fig. 2).

**What standard practice requires.** Stated inputs; fitted or assumed parameters identified [C-003].

**Assessment.** Sound: geometry, boundary condition and length scales are stated; the Pearl length (37.7 µm) and J_GL ratio recompute; the authors state what the quasistatic model does not predict. Gap: pinning strength is assumed (a shaded range), its citation supports it only in part [C-008], Tc input differs from the Methods value, and the model geometry is not tied to a named sample.

**Claims affected.** A-05.

**What would close it.** A measured pinning force and Tc.

## Topic 6: Availability and consistency

**What the paper does.** Data on request; no code.

**Assessment.** Gap: no repository; Fig. 3 geometry conflicts with Fig. S1; several supplement cross-references are wrong.

**Claims affected.** C-02.

**What would close it.** A data deposit and corrected captions.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis described | departs | Topic 1 |
| P-3 | uncertainties stated | departs | Topics 1, 2, 4 |
| P-4 | uncertainty carried through | departs | Topic 2 |
| P-5 | calibrations described | departs | Topic 2; C-06 |
| P-6 | no-effect controls | not enough detail to tell | Topic 3; B-02 |
| P-7 | protection against expectation | departs | Topic 3 |
| P-8 | alternatives tested | departs | E-05, E-08 |
| P-9 | processing described | departs | Topic 1 |
| P-10 | unprocessed images | complies | Figs. S15, S16 |
| P-11 | exclusion robustness | departs | Topic 1; C-03 (note) |
| P-12 | evidence proportionate | departs | F-06, F-07 |
| P-13 | independent lines | complies | imaging and margins, different samples |
| P-14 | conclusions match results | departs | D-05, E-03 |
| P-15 | counts against flux limit | departs | C-06 |
| P-16 | same values everywhere | departs | C-02, C-05, E-06 |
| P-17 | numbers recomputable | departs | D-02, D-03; A-04 complies |
| P-18 | figures show what text says | departs | D-03, C-05 |
| P-19 | separate data for separate panels | complies | Fig. 4a and S2a are the same data, presented as such |
| P-20 | number of runs | departs | Topic 3 |
| P-21 | spread of effects | departs | Topic 3 |
| P-22 | selection disclosed | departs | E-02 |
| P-23 | scatter plausible | complies | Figs. 3b, 6b |
| P-24 | counts against B·A/Phi0 | departs | C-06 |
| P-25 | one temperature scale | departs | C-05 |
| P-26 | current sufficient at pulse T | departs | E-01, E-07 |
| P-27 | margin statistics and reference | departs | E-02, E-06 |

## Effect on verdicts

No verdict changed.
