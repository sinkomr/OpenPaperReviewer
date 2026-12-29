# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: THz pump, optical polarization-rotation probe; electro-optic sampling; FFT and Lorentzian fitting; power-law fit of a critical exponent. Ad hoc items are written for all but electro-optic sampling.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties and calibrations? | C-UNCERTAINTY | Figs. 2, 3; fluence; field |
| P-3 | Are there controls (above TN, pump-off, probe-polarization, reference sample)? | C-CONTROLS | Figs. 1-3 |
| P-4 | Is processing from Δθ(t) to spectra and fits described and robust? | C-PROCESSING | Figs. 1e, 2, 3 |
| P-5 | Do conclusions match results, with independent support? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values and figures agree with each other and recompute? | C-CONSISTENCY | whole paper |
| P-7 | Is the number of samples and scans stated? | C-STATISTICS | methods |
| P-8 | Is the drive mechanism separated from phonon-mediated excitation, given the pump spectrum against the infrared-active phonons? | ad hoc, benchmark C-003 | Fig. 1e, Discussion |
| P-9 | Is the efficiency compared per absorbed (not only incident) fluence, and between comparable amplitudes? | ad hoc, benchmark C-001 | Results |
| P-10 | Is the field inside the sample used where a field threshold is compared? | ad hoc, benchmark C-005 | Discussion |
| P-11 | Is the critical exponent fitted near TN with stated TN and error, and compared with static measurements? | ad hoc, benchmark C-004 | Fig. 2e |
| P-12 | Is the detected rotation shown to be magnetic Kerr rotation rather than birefringence? | ad hoc, unverified judgement | Methods |

No core card was dropped.

## Part B: Reference triage

Record lookup: `verify_citations.py` on the references with a DOI or arXiv identifier that the reviewer supplied. The paper's list gives no identifiers. The lookups for [8], [9], [14], [16], [17], [22], [24], [33]-[37], [39], [40], [43] match; no notices were reported. The DOI the reviewer guessed for [21] did not resolve; [21] was read as arXiv:2112.08397.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [24] Zhang et al. | comparison amplitude and fluence; 2β form; parametric mechanism | Results, Discussion | matches (arXiv) | high |
| [21] de la Torre et al. | comparison amplitude; magnon frequency | Results | not checked (no DOI resolved) | high |
| [34] Afanasiev et al. | 800/400 nm comparison | Results | matches | medium |
| [37] Oka, [38] Andrei et al. | tunneling threshold | Discussion | [37] matches; [38] not checked (arXiv copy read) | high |
| [8] Mashkovich, [9] Blank et al. | ICM precedent, GHz limit | Introduction, Discussion | match | medium |
| [43] Yang et al. | single-magnon Raman coupling by SOC | Discussion | matches | high |
| [33] J. Kim et al. | magnon dispersion | Results, Discussion | matches | medium |
| [35] Moon et al., [22] Mehio et al. | low THz absorption | Results | match | medium |
| [36] Binder and Landau | β = 0.125 | Results | matches | medium |
| [16] Gim et al. | magnon frequency | Results | matches | medium |

Background, low priority: [1]-[7], [10]-[15], [17]-[20], [23], [25]-[32], [39]-[42], [44]-[52]. Those not listed above as matching were not checked. [23] and [40] are the same work listed twice.

Placeholders: none found.

Relevant work not cited: Pröpper et al. (infrared-active phonons of Sr2IrO4 in the range of the pump) [C-003]; Vale et al. (order-parameter exponent of Sr2IrO4) [C-004].
