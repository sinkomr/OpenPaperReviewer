# 01 Checklist and reference triage

## Part A: Checklist

Techniques: XRD (Le Bail), SEM-EDS, magnetization (Tc, Jc, Hc1, Hc2), transport and Hall, heat capacity, TF-µSR, ZF-µSR, derived free-electron parameters. Ad hoc items were written for TF-µSR, ZF-µSR, critical-field analysis and heat capacity.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data or an archive identifier given (including the ISIS beamtime data)? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (fits, ranges, criteria) described well enough to repeat? | C-AVAILABILITY | §III |
| P-3 | Do values, units, temperatures and panel references agree across text, figures, captions and Table I? | C-CONSISTENCY | whole paper |
| P-4 | Can derived numbers be recomputed from the quoted inputs? | C-CONSISTENCY | Eqs. 4-23, Table I |
| P-5 | Do the figures show what the text says? | C-CONSISTENCY | Figs. 1-6 |
| P-6 | Is there a comparison in which a Cr effect should be absent? | C-CONTROLS | Cr claims |
| P-7 | Is each headline interpretation tested against ordinary alternatives? | C-CONTROLS | gap symmetry, Tc suppression, λ discrepancy |
| P-8 | Is there independent evidence for each headline claim? | C-EVIDENCE | headline claims |
| P-9 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, §IV |
| P-10 | Does any value exceed an established limit without comment? | C-EVIDENCE | Hc2 vs orbital and Pauli limits |
| P-11 | Are fitting and background steps described and robust? | C-PROCESSING | σ_N subtraction, Hc1 criterion, Hc2 criterion |
| P-12 | Is it said which pieces were measured and how many? | C-STATISTICS | §II |
| P-13 | Are uncertainties stated, realistic and propagated? | C-UNCERTAINTY | Table I |
| P-14 | Is instrument calibration or field zeroing described? | C-UNCERTAINTY | ZF-µSR, magnetometry |
| P-15 | Is σ_FLL obtained in a regime where the σ-λ relation holds, with a justified nuclear subtraction and a comparison of gap models? | ad hoc (benchmark: Sonier et al., Rev. Mod. Phys. 72, 769, doi:10.1103/RevModPhys.72.769; full text not opened, so unverified judgement) | Fig. 4 |
| P-16 | Is the ZF null result quoted with a field sensitivity and enough temperatures? | ad hoc (benchmark: Ghosh et al. review, arXiv:2003.04357) | Fig. 5 |
| P-17 | Do the Hc2 data span enough of t to extrapolate, and is the WHH slope that of the plotted data? | ad hoc (unverified judgement) | Fig. 2(d) |
| P-18 | Is the specific-heat jump resolved and compared with γ_n T_c? | ad hoc (benchmark: the BCS value ΔC/γT_c = 1.43, textbook; unverified judgement) | Fig. 3 |

No core card was dropped. Items on blinding and randomization do not apply to this materials study.

## Part B: Reference triage

Record checks were run with `verify_citations.py` (Crossref, arXiv).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [28] Liu 2021 | support for Cr pair breaking | §I, §III.b | matches | none found | medium |
| [34] Xiao 2023 | support for Cr pair breaking | §III.b | matches | none found | high |
| [35] Sarkar 2022 | cited for Cr suppression (a Cr-free alloy by its title) | §III.b | matches | none found | medium |
| [40] Bianchi 2001 | support for filamentary explanation | §III.b | matches | none found | medium |
| [42] Kim 2020 | J_c comparison | §III.b | matches | none found | medium |
| [16] Jung 2022 | source of 10^5 A/cm² threshold | §III.b | matches | none found | medium |
| [36] Motla 2021 | Uemura comparison, mean free path | §III.d | matches | none found | medium |
| [23] Rosa 2014 | background on pair breaking | §I | matches | none found | low |
| [44] Klimczuk 2007 | Eq. 5 and H_c relation | §III.b | matches | none found | low |
| [17] Leung 2022 | HEA s-wave, background | §I | matches | none found | low |

Background, low priority: [1], [25], [38], [39], [45], [52], [56], [57], [59], [60], [62]-[64] record matches. [2]-[15], [18]-[22], [24], [26], [27], [29]-[33], [37], [41], [43], [46]-[51], [53]-[55], [58], [61], [65] not checked (no identifier given in the paper).

**Incomplete citations:** none found. The reference list gives no DOIs.

**Relevant work not cited**
- Sharma, Chakraborty, Marik, "Magnetic pair breaking and local lattice distortion in Cr-containing high-entropy alloy superconductors", Phys. Rev. Materials 10, 064803 (June 2026), doi:10.1103/ngx6-vxlq. It studies (TiVTa)0.6Nb0.4-xCrx; the x = 0.20 formula of that family is the alloy reviewed here. A reader would expect it.
- Li et al., "Superconductivity in the Medium-Entropy Alloy TiVNbTa with a Body-Centered Cubic Structure", J. Phys. Chem. C (2023), doi:10.1021/acs.jpcc.3c04125 (arXiv:2308.15869). The Cr-free parent, T_c ≈ 4.65 K.
