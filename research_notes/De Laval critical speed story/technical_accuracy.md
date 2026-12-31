# Technical accuracy of the critical-speed statements

**VERIFICATION LEVEL - read first.** No source page could be opened: this session's network settings refused ntrs.nasa.gov, apps.dtic.mil, oaktrust.library.tamu.edu, dyrobes.com and barber-nichols.com. Every citation below rests on web-search output (machine-written summaries with embedded excerpts), not on a document read by the researcher. Tags:
- **[EXCERPT]** = wording the search tool presented as coming from that specific source. Do not print it as a checked verbatim quotation until the page is opened.
- **[PARAPHRASE]** = the search tool's summary of the source.
- **[ATTRIBUTION UNCERTAIN]** = the search tool did not tie the wording to one URL; the link is the likeliest candidate.
- **[CALC]** = the researcher's own numerical check, not a published source.

Suggested verdicts (researcher's judgement):

| Claim | Verdict |
|---|---|
| (a) "severe instability" at critical speed | Loose or wrong terminology. Severe *vibration* is right; the mechanism is resonance, not instability |
| (b) passing quickly, "the system regains stability" | Half right. Fast transit limits the peak; it is not what makes the rotor run smoothly afterwards. "Regains stability" is misleading, because true instability is a risk *above* critical speed |
| (c) "resonance with natural frequencies" | Correct in substance |
| (d) predict, control, design to run beyond it | Correct |

## Is critical speed a resonance rather than an instability?

### Takeaway
Yes. Critical-speed vibration is a forced, synchronous response (typically to unbalance) at a natural frequency. Rotor instability is a separate, self-excited and usually non-synchronous phenomenon. Claim (c) is right, and it contradicts the literal wording of claim (a).

### Cited Findings
- NASA report 19710016062: "Large amplitudes of motion may occur when the rotor angular speed coincides with that system 'critical speed(s).'" This is "known as synchronous whirl because the frequency coincides with the shaft angular speed." By contrast: "When the rotor is operated substantially above the first system critical speed, a self-excited nonsynchronous precession (fractional frequency whirl) may occur." [EXCERPT] - [NASA NTRS 19710016062](https://ntrs.nasa.gov/api/citations/19710016062/downloads/19710016062.pdf)
- NASA paper on control of rotordynamic instability (1985): in the unstable case the rotor whirls "at a frequency approximately equal to that of a critical speed even though the shaft rotational speed is supercritical", and this is a self-induced vibration, unlike a critical-speed resonance. [EXCERPT for the quoted part, PARAPHRASE for the rest] - [NASA NTRS 19850005811](https://ntrs.nasa.gov/api/citations/19850005811/downloads/19850005811.pdf)
- "Critical speeds are a sort of resonance between a natural frequency and a forcing function acting on the rotor." [EXCERPT, ATTRIBUTION UNCERTAIN] - likely [Univ. of Pisa thesis, ch. 1](http://eotvos.dm.unipi.it/comandi_thesis/Chapters/Chapter_1.pdf)
- API 617 is quoted as defining critical speed as the shaft speed at which the rotor-bearing system is in resonance. [PARAPHRASE via a weak secondary source, a LinkedIn page] - [LinkedIn](https://www.linkedin.com/in/naser-gharaibeh-225133233/)
- Unbalance drives critical-speed response, but refining the balance does not cure self-excited whirl: onset speed and whirl amplitude were "unaffected by refinement in rotor balance". [EXCERPT] - [Gunter, NASA NTRS 19670002613](https://ntrs.nasa.gov/api/citations/19670002613/downloads/19670002613.pdf)
- Swanson, Powell and Weissman, "A practical review of rotating machinery critical speeds and modes", *Sound and Vibration* 39(5), 2005, pp. 10-17, explains how critical speeds relate to resonances and natural frequencies. Existence and scope confirmed only; no passage retrieved. - [Barber-Nichols listing](https://barber-nichols.com/a-practical-review-of-rotating-machinery-critical-speeds-and-modes/)

### Inferences
- "Severe vibration" or "resonance" would be the accurate wording. In everyday language "instability" may just mean violent shaking, so (a) is best called a terminology error, not a false description of what an observer sees.
- (c) is slightly loose. The match is between rotational speed (the unbalance excitation) and a natural frequency *of the rotor-bearing-support system*.

### Gaps
- Definitions by Ehrich, Childs, Vance and Genta were not retrieved. Do not attribute the distinction to them.

## Why does a rotor run smoothly above critical speed, and what do acceleration and damping do?

### Takeaway
Above resonance the response shifts towards 180 degrees out of phase and the rotor turns about its mass centre, with whirl amplitude tending to the eccentricity. That follows from the running speed, not from how fast the critical was crossed. Rapid acceleration and damping limit the transient peak.

### Cited Findings
- Gunter / Dyrobes: phase "approaches 180" as speed greatly exceeds critical, and the rotor "has self balanced and is rotating about the mass center". [EXCERPT] - likely [Gunter, Fundamentals of Rotor-Bearing Dynamics: The Jeffcott Rotor](https://dyrobes.com/wp-content/uploads/2016/04/Fundamentals-of-Rotor-Bearing-Dynamics-Using-Dyrobes-The-Jeffcott-Rotor-E.-J.-Gunter_linked.pdf) [exact Dyrobes document uncertain]
- NPTEL (Indian Institutes of Technology course): "As the spin speed crosses the critical speed, the center of gravity of the disc comes inside of the whirl orbit and the rotor tries to rotate about the center of gravity (since the phase changes from 0° to 180° for undamped case)." [EXCERPT] - [NPTEL](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/4.html)
- NPTEL (second course): at very high speed "the center of mass G tends to approach the fixed point O and the shaft center S rotates about it in a circle of radius e." [EXCERPT] - [NPTEL](https://archive.nptel.ac.in/content/storage2/courses/112103111/modules/module-4/lecture-3/topic-1/last.htm)
- Phase at the critical speed is 90 degrees irrespective of damping. [PARAPHRASE, ATTRIBUTION UNCERTAIN] - likely [NPTEL](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/4.html)
- Fleming (NASA Glenn) and Sawicki (Cleveland State), NASA/TM-2005-213801: "for rapid acceleration rates the maximum response amplitude may be considerably less than predicted by steady-state analysis." The memo also says ball bearings provide little inherent damping and that a moderate added amount would noticeably reduce vibration. [EXCERPT; second sentence PARAPHRASE] - [NASA NTRS 20050196666](https://ntrs.nasa.gov/citations/20050196666)
- Hong Kong PolyU teaching model: "A quick pass leaves less time to build up. The transient peak need not sit at the critical speed or match the steady curve." [EXCERPT] - [PolyU](https://www.polyu.edu.hk/aae/AAEVirtualLab/modules/rotor-dynamics/model.html)
- Lingering is a real hazard. With insufficient drive torque a rotor can stick near resonance (Sommerfeld effect): speed "may get stuck in resonance at the critical speed, or jump through the critical speed to a much higher speed with lower transverse and rotational vibration levels". [EXCERPT, ATTRIBUTION UNCERTAIN among the Sommerfeld results] - e.g. [Three Kinds of Sommerfeld Effect in Rotor Dynamics](https://www.researchgate.net/publication/360027534_Three_Kinds_of_Sommerfeld_Effect_in_Rotor_Dynamics)

### Inferences
- [CALC] Fourth-order Runge-Kutta integration of a Jeffcott rotor (natural frequency 1, eccentricity e = 1, run-up from 0.3 to 2.5 times critical). Acceleration is in units of critical speed squared.

| Damping ratio | Acceleration | Peak whirl / e | Final whirl / e at 2.5x critical |
|---|---|---|---|
| 0.02 | steady-state resonance | 25.0 | 1.19 |
| 0.02 | 0.0001 (very slow) | 24.7 | 1.19 |
| 0.02 | 0.001 | 20.3 | 1.19 |
| 0.02 | 0.005 | 14.0 | 1.19 |
| 0.02 | 0.02 (fast) | 8.9 | 1.19 |
| 0.05 | steady-state resonance | 10.0 | 1.19 |
| 0.05 | 0.02 (fast) | 6.7 | 1.19 |

- In this ideal model the acceleration rate changes the peak and has no effect on the final running amplitude. So the post's causal link ("if the shaft quickly passes... the system regains stability") is wrong as mechanism but right as operating advice. The model assumes the shaft survives, stays linear and has enough drive torque; in a real machine, slow transit can damage it or stall it at resonance.

### Gaps
- No Bently Nevada *Orbit* or Genta passage was retrieved. Quantitative results in the Fleming/Sawicki memo were not read.

## Can rotors become unstable above critical speed? Is "regains stability" misleading?

### Takeaway
Yes. Genuine rotor instability is mainly a super-critical-speed problem, documented since Newkirk and Kimball in the 1920s. The post therefore has the terms nearly reversed: at critical speed there is resonance; above it, true instability becomes possible.

### Cited Findings
- Rotor instability "never occurs below the first critical speed", only in the post- or super-critical region. [EXCERPT; exact Gunter document uncertain] - likely [Gunter, Rotor-Bearing Stability, Texas A&M](https://oaktrust.library.tamu.edu/server/api/core/bitstreams/b01e8f75-b339-4e4f-9940-95faaf7aa615/content). Gunter's NASA report likewise says observed whirling always occurred above the first critical speed. [PARAPHRASE] - [NASA NTRS 19670002613](https://ntrs.nasa.gov/api/citations/19670002613/downloads/19670002613.pdf)
  - Treat "never" cautiously: this concerns internal-friction-type whirl, and the search tool itself warned it is not a universal rule.
- A 2024 study finds internal friction destabilises whirl above the first critical speed but stabilises motion below it. [PARAPHRASE] - [ScienceDirect, S0022460X24003912](https://www.sciencedirect.com/science/article/abs/pii/S0022460X24003912)
- "Newkirk (1924) and Kimball (1924) first recognized that internal friction of shaft materials could cause an unstable whirling motion." [EXCERPT] - [Wiley-VCH sample chapter](https://application.wiley-vch.de/books/sample/3527409424_c01.pdf). **Date conflict:** a NASA paper dates the literature to Kimball's 1923 work. [PARAPHRASE] - [NASA NTRS 19850005811](https://ntrs.nasa.gov/api/citations/19850005811/downloads/19850005811.pdf)
- Newkirk and Taylor (General Electric Research Laboratory), "Shaft Whipping Due to Oil Action in Journal Bearings", 1925: whipping is a whirl that develops in shafts running above their critical speeds, and it did not appear below roughly twice the critical speed. [PARAPHRASE] - [Dyrobes abstract](https://dyrobes.com/paper/shaft-whipping-action-due-to-oil-action-in-journal-bearings/)
- Stability improves when internal friction is reduced or external damping is added. [PARAPHRASE] - [NASA NTRS 19850005811](https://ntrs.nasa.gov/api/citations/19850005811/downloads/19850005811.pdf)
- Historical counterpoint: Rankine (1869) used an inadequate model and "predicted that supercritical speeds could not be attained"; Jeffcott's 1919 paper, commissioned by the Royal Society to resolve the conflict with experiment, established that a stable supercritical solution exists. [EXCERPT/PARAPHRASE, ATTRIBUTION UNCERTAIN] - likely [Univ. of Tennessee thesis](https://trace.tennessee.edu/server/api/core/bitstreams/2e72da57-f3f1-4b64-8aec-133a04b2da31/content); see also [Wikipedia, Rotordynamics](https://en.wikipedia.org/wiki/Rotordynamics)

### Inferences
- [CALC] Adding internal (rotating) damping equal to external damping (ratio 0.02 each) to the same model gives a theoretical stability limit of 2.0 times critical speed. Simulated whirl settled at 1.5x and 1.9x, was still growing at 2.1x (41 e) and diverged without bound at 2.5x. A rotor can thus be past its critical speed and unstable.
- Supercritical running is normally stable and smooth when damping is adequate. The fair criticism is that stability is not automatic, not that supercritical running is generally unstable.
- Defence of the post: "stable" may be meant colloquially as "smooth", which is accurate for a normal well-damped rotor.

### Gaps
- Newkirk's and Kimball's original 1924 papers were not opened; the 1923/1924 conflict for Kimball is unresolved.
- No opened source confirms a General Electric blast-furnace-compressor anecdote.

## What do modern standards and practice say on supercritical operation?

### Takeaway
Claim (d) is sound. API rotordynamic requirements assess unbalance response (amplification factor, separation margin) and stability (log decrement) separately, and many compressors and some helicopter shafts are designed to run above a critical speed.

### Cited Findings
- API TR 684-1 is titled "API Standard Paragraphs Rotordynamic Tutorial: Lateral Critical Speeds, Unbalance Response, Stability, Train Torsionals, and Rotor Balancing", which itself lists critical speeds and stability as separate topics. [EXCERPT] - [GlobalSpec listing](https://standards.globalspec.com/std/14225369/api-tr-684-1)
- API 617 is quoted as treating a mode as a critical speed when the amplification factor at the shaft probes is 2.5 or more. [PARAPHRASE of an unofficial copy] - [pdfcoffee copy of API 617](https://pdfcoffee.com/api-617-2-pdf-free.html)
- Separation margin given as 17 x [1 - 1/(AF - 1.5)] % when the critical lies below the running range, and 10 percentage points more when it lies above; none required for an amplification factor below 2.5. The source attributes it to ISO 10439-1:2015. [PARAPHRASE, secondary; not checked against the standard; edition-dependent] - [Vibromera glossary](https://vibromera.eu/glossary/campbell-diagram/)
- A critical *below* the running range is thus explicitly provided for, i.e. supercritical operation is contemplated. (Follows from the formula above.) - [Vibromera glossary](https://vibromera.eu/glossary/campbell-diagram/)
- Stability analysis is "Recommended in API 684 and is a Requirement for API 617". [EXCERPT, ATTRIBUTION UNCERTAIN] - likely [SoftInWay](https://www.softinway.com/introduction-to-performing-lateral-rotor-dynamics-analysis/)
- Compressors: a flexible shaft passes its first critical at roughly 40-60% of operating speed. [PARAPHRASE] - [ScienceDirect Topics](https://www.sciencedirect.com/topics/engineering/centrifugal-compressor). Compressor rotors are typically designed to run above the first critical, though some rigid rotors remain in service. [PARAPHRASE] - [Schneider, Texas A&M](https://oaktrust.library.tamu.edu/server/api/core/bitstreams/79dd2eff-d16a-4d17-9fe5-2f36972e206e/content)
- Helicopter shafts: Boeing-Vertol's 1966 US Army report concluded the supercritical shaft is feasible for helicopter operation. [PARAPHRASE] - [DTIC AD0637214](https://apps.dtic.mil/sti/pdfs/AD0637214.pdf). A 1970 follow-up covered a full-size supercritical shaft for the CH-47 and needed a new balancing technique. [PARAPHRASE] - [DTIC AD0878050](https://apps.dtic.mil/sti/pdfs/AD0878050.pdf). These are development tests, not evidence of production service.
- Work continues, e.g. a 2026 Vertical Flight Society paper on single-piece composite supercritical tail shafts. [PARAPHRASE] - [SAE Mobilus](https://saemobilus.sae.org/papers/supercritical-behavior-parameter-analysis-single-piece-composite-drive-shaft-tail-drive-line-application-f-0082-2026-0070)

### Inferences
- "Today we can... design systems to operate beyond it" is true, but "today" undersells the history: de Laval's own turbine ran supercritically in the 1880s (sources in the search results differ, 1883 or 1889). Better: theory has explained it since about 1919 and modern tools predict it routinely.

### Gaps
- API 617/684 are paywalled and no official text was seen. Do not quote clause wording or present the margin formula as checked.
- No source retrieved for steam-turbine rules (API 612), nor for a named production aircraft with a supercritical shaft.

## Session summary for the writer

### Takeaway
Suggested corrected wording: "At critical speed, unbalance excites a natural frequency of the rotor system and vibration peaks (resonance). Passing through quickly, with enough damping and torque, limits that peak. Above it the rotor tends to spin about its mass centre and runs smoothly, provided damping is sufficient to prevent self-excited instability."

### Cited Findings
- See the sections above; no additional facts here.

### Inferences
- The conclusions agree across several independent sources and with a direct calculation, so confidence in the *physics* is high. Confidence in *exact quoted wording* is low until the pages are opened.

### Gaps
- To check quotations, allow these hosts in the environment's network settings: ntrs.nasa.gov, oaktrust.library.tamu.edu, dyrobes.com, apps.dtic.mil, barber-nichols.com.
