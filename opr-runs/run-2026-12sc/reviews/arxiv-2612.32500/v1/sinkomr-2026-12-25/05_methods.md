# Methods deep-dive

## Topic 1: SQUID magnetometry

**What the paper does.** M(H) of as-grown 5×5 mm samples; a linear slope taken from the 80 K data is subtracted at all temperatures (p. 2-3, 8; Fig. S4).

**What standard practice requires.** At µemu levels, the substrate, holder and handling signals are measured or excluded [C-009].

**Assessment.** Gap. No bare or growth-annealed substrate. The central kink is present at 2-80 K. Subtracting the 80 K high-field slope forces the 80 K loop to saturate and assumes the substrate's diamagnetism is the only temperature-independent linear term. Showing all eleven loops in Fig. S4 is good practice and is what allows the check.

**Claims affected.** B-04, B-05, B-06, B-08, B-09.

**What would close it.** Substrate annealed through the growth cycle, measured identically and subtracted.

## Topic 2: Anomalous Hall processing

**What the paper does.** Antisymmetrization, linear background removal, offset removal (Fig. S2).

**What standard practice requires.** Both field-sweep branches combined correctly, raw traces shown for the reported samples, conversion to resistivity stated.

**Assessment.** Gap. The steps are shown for one 2.8 nm sample, whose result is one to two orders below its neighbours' ρAHE; the implied Hall angle at 2.2 and 2.48 nm is about 0.5 or more. Showing the pipeline at all is a strength.

**Claims affected.** B-02, B-03, E-04.

**What would close it.** Raw Rxy and Rxx for the 2.2 and 2.48 nm films and the formula used.

## Topic 3: Sample preparation and identity

**What the paper does.** MBE in ozone, RHEED, AFM, XRD of two thick films, XPS stated, XAS.

**What standard practice requires.** Cation and oxygen stoichiometry or Ti valence for LaTiO3, which over-oxidizes easily [C-002].

**Assessment.** Gap: XAS resembles Ti4+ and the 8 nm film spacing is 2.5 % below KTaO3. RHEED oscillations and sub-nanometre roughness are sound.

**Claims affected.** A-01, A-02, A-03, C-04, E-06.

**What would close it.** Capped films, valence fits, reciprocal-space maps.

## Topic 4: Thickness series and statistics

**What the paper does.** One film per thickness; different subsets of thicknesses in different figures.

**What standard practice requires.** Repeats or a stated sample-to-sample spread.

**Assessment.** Gap. No repeats, no Tsc criterion, undefined error bars in Fig. 4c. The six R(T) curves reach zero resistance cleanly.

**Claims affected.** D-02, D-05, E-01, E-02, E-06.

**What would close it.** Repeat growths and a table of every film with its measurements.

## Topic 5: Critical fields

**What the paper does.** Hc2 at 0.9 RN, fitted with H0(1−T/Tc)^α.

**What standard practice requires.** Fit forms and uncertainties stated; extrapolations flagged [C-006].

**Assessment.** In-plane sound; out-of-plane extrapolated more than twofold with an unreported exponent.

**Claims affected.** F-02, F-04, F-05.

**What would close it.** Low-temperature perpendicular data.

## Topic 6: First-principles calculations

**What the paper does.** VASP PBE+U (2.3 eV), SOC, one 8-layer slab.

**What standard practice requires.** Comparison with measured moments and structure.

**Assessment.** Settings are stated, which is sound. Gap: one thickness, stoichiometric only for the interface; calculated Ti moments far exceed the XMCD estimate.

**Claims affected.** C-01 to C-05.

**What would close it.** Thickness dependence and measured tilts.

## Topic 7: Data availability

**Assessment.** Gap: no data or code statement. Claims affected: none directly. Closing it means depositing raw loops and transport data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 7 |
| P-2 | uncertainties and criteria | departs | D-02, F-02 |
| P-3 | substrate control | departs | B-06; Topic 1 |
| P-4 | alternatives tested | departs | B-09, E-01 |
| P-5 | processing described, robust | departs | B-02; Topic 2 |
| P-6 | evidence in proportion | departs | E-01, D-05 |
| P-7 | internal consistency | departs | B-04, C-03, E-02, E-05 |
| P-8 | established limits | departs | B-02, B-06 |
| P-9 | samples per condition | departs | Topic 4 |
| P-10 | µemu artefacts | departs | Topic 1 |
| P-11 | Ti valence | departs | A-03 |
| P-12 | Hall angle | departs | B-02 |
| P-13 | Hc2 extrapolation | departs | F-02 |

## Effect on verdicts

No verdict changed.
