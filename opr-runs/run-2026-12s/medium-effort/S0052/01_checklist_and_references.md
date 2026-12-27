# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: VNA transmission (S21) of a SAW delay line with time gating; SAW-driven FMR (magnetoelastic coupling); conventional broadband microwave FMR with Kittel fit; differential S21 against a reference device; DC sputtering of Co. Ad hoc items were written for SAW-driven FMR with gated S21 (the technique the headline rests on). Conventional FMR and sputtering carry no headline weight and got no ad hoc items beyond P-15.

Core-card items (all cards used). Dropped: none, except C-STATISTICS item 1 is applied to replication of devices, and C-CONTROLS item 2 (blinding) is judged not applicable to an instrument measurement.

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are the data for the main results available, and where? | C-AVAILABILITY 1 | p. 11 |
| P-2 | Is analysis described so it can be repeated (gate, normalization, subtraction)? | C-AVAILABILITY 2 | p. 3, 6 |
| P-3 | Does each reported quantity (4πMeff, resonance fields, ΔS21 peak) carry an uncertainty? | C-UNCERTAINTY 1 | Figs. 2–4 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | p. 5 |
| P-5 | Is calibration (VNA, field) described? | C-UNCERTAINTY 3 | p. 3, 6 |
| P-6 | Same samples and values everywhere (geometry, frequencies, S21 levels)? | C-CONSISTENCY 1 | pp. 3–8 |
| P-7 | Can derived numbers (velocity, delay, Kittel fields, dB conversions) be recomputed? | C-CONSISTENCY 2 | pp. 3–8 |
| P-8 | Do figures show what the text says (axes, units, labels)? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-9 | Are separate measurements really separate data? | C-CONSISTENCY 4 | Figs. 3–4 |
| P-10 | Is there a control in which the effect should be absent, and is it absent? | C-CONTROLS 1 | Fig. 3b |
| P-11 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | pp. 6–8 |
| P-12 | Is the evidence in proportion to a tier-3 claim? | C-EVIDENCE 1 | abstract |
| P-13 | Is there more than one independent line of evidence? | C-EVIDENCE 2 | abstract |
| P-14 | Do conclusions match specific results, stated no more strongly? | C-EVIDENCE 3 | p. 11 |
| P-15 | Any value beyond an established limit (4πMeff, γ, S21 gain)? | C-EVIDENCE 4 | pp. 5–7 |
| P-16 | Is each processing step (gating, dB to linear, subtraction, log display) described? | C-PROCESSING 1 | p. 6 |
| P-17 | Is unprocessed data shown alongside the processed? | C-PROCESSING 2 | Figs. 3–4 |
| P-18 | Does the effect survive reasonable changes in processing (gate, normalization)? | C-PROCESSING 3 | p. 3, 6 |
| P-19 | Number of independent devices and repeats stated? | C-STATISTICS 1 | whole |
| P-20 | Effect sizes with uncertainty, not only a visible peak? | C-STATISTICS 2 | Fig. 4 |
| P-21 | Analysis choices (which traces, windows, harmonics) disclosed? | C-STATISTICS 3 | Fig. 4 |
| P-22 | Scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 3–4 |
| P-23 | ad hoc: Is the SAW-driven FMR identified by its magnetoelastic fingerprint, the dependence on field angle θ (zero for H ∥ k and H ⊥ k)? Benchmark [C-001]. | ad hoc | Figs. 3–4 |
| P-24 | ad hoc: Is the time gate consistent with the acoustic delay (path length / SAW velocity) and does it exclude electromagnetic feedthrough? Benchmark [C-001], [C-002]. | ad hoc | p. 3 |
| P-25 | ad hoc: Does the change in S21 at resonance have the sign and shape reported before (attenuation in [C-001]; dips and peaks in [C-002]) and is the phase arg(S21) shown? Benchmark [C-001], [C-002]. | ad hoc | Figs. 3–4 |
| P-26 | ad hoc: Do harmonic frequencies, IDT period and the SAW velocity for the identified mode agree? Benchmark [C-002]. | ad hoc | Fig. 1b |
| P-27 | ad hoc: Is the width of the SAW-driven resonance in field consistent with the FMR linewidth measured conventionally at the same frequency? Benchmark [C-001]. | ad hoc | Figs. 2a, 4 |

Benchmarks C-001 and C-002 are opened in Phase 4. P-27 is judgement partly from first principles: a driven resonance of a given film has the same intrinsic linewidth, so a difference of a factor of ten needs explaining; [C-001] reports that the attenuation maxima follow FMR but gives no quantitative width test, so P-27 is marked unverified judgement.

## Part B: Reference triage

The record check used the Crossref bibliographic search on the reference text as printed (30 entries; [1], [12] identified through arXiv records, see Phase 4). All records found except where noted. Records for [5], [9], [15], [17], [29] and [30] were not retrieved (rate-limited or book) and are marked not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] Weiler et al., PRL 106, 117601 (2011) | basis of method (SAW-driven FMR in Ni/LiNbO3); theoretical/experimental benchmark | p. 2 "[1–5]", "[1–12]" for P = 10^(dB/10) | matches (arXiv 1009.5798) | none found | high |
| [12] Zhao et al., Phys. Rev. Applied 13, 054032 (2020) | cited for "electrical control ... in paramagnetic/ferromagnetic heterostructures"; actually prior work on the paper's own question | p. 2 | matches (Crossref and arXiv 1910.08148) | none found | high |
| [16] Cunha et al., APL 106, 192403 (2015) | cited for the Kittel equation (p. 5) and for "microscopic" magnon–phonon work (p. 2) | pp. 2, 5 | matches (record is a YIG three-magnon paper) | none found | high (source of the Kittel formula and γ) |
| [27]–[30] | cited for 4πMeff = 6900 G | p. 5 | [27] matches (Pt–Co magnets, Nature 1967); [28] matches (spin Hall angles); [29] duplicate of [23]; [30] not checked | none found | high (source of a key number) |
| [25] Privorotskii et al., J. Appl. Phys. 50, 7732 (1979) | cited (within [23–26]) for interconversion of spin currents and phonons | p. 2 | mismatch: record title "...in thick Ni films", cited as "thin Ni films" | none found | medium |
| [2], [3], [4], [5], [6], [7], [9], [10], [11] | background on SAW/elastic FMR and spin phononics | p. 2 | matches except [2] (Crossref top hit was the 2018 erratum of the paper; the paper itself exists), [5], [9] not checked; [5] entry text garbled ("Ni/LiNbO3R") | [2]: an erratum exists (PRB 98, 099901 (2018)); not read | low |
| [8], [13], [14], [15], [18]–[24], [26] | background | pp. 2 | match except [13] (top hit was a Publisher's Note, article exists); [26] matches but is an alloy-moduli paper | [13]: Publisher's Note exists | low |

Duplicate entries: [16] = [17]; [23] = [29].

Incomplete or placeholder citations: none of the "[ref]" type. "[1–12]" is cited for the identity P = 10^(dB/10), which none of those works is likely to establish (sources [1]–[12] are SAW/spin papers).

Topic mismatches by title (basis: the paper's own reference list): [16]/[17] (YIG three-magnon), [18] (nanowire anisotropy), [19] (magneto-optical), [20] (Rashba-Edelstein MR), [21] (YIG spin Hall MR), [22] (exchange-coupled bilayers), [23]/[29] (a "magnetic interfacial effect"), [24] (thermal control of damping), [26] (CrMnFeCoNi alloy moduli), [27] (Pt–Co permanent magnets) are cited in places where the text names magnon–phonon coupling, the Einstein–de Haas effect, magnetostriction, spin-current/phonon interconversion, or SAW experiments.

Relevant work not cited, named: none beyond those already cited. Ref. [1] (C-001) reports SAW attenuation at FMR, and ref. [12] (C-002) reports both attenuation dips and transmission peaks; the paper discusses neither against its "enhancement".

## Reading list for Phase 4 (fixed in Phase 2)

[1] (C-001) and [12] (C-002) read in full. [16] and [27]–[30] were not opened: Crossref gives titles only, and a verdict on them uses the titles listed in the paper's own reference list, so they are recorded as not opened and no negative verdict rests on them.
