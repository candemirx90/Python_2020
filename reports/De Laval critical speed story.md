# De Laval passed critical speed, not in 1880

**The post is right about the achievement and wrong about several details around it.** Gustaf de Laval is widely credited with running a steam turbine above its critical speed, most often dated to 1889. The caption's "1880" is unsupported and precedes even his 1883 turbine patent. His key invention was a deliberately thin, flexible shaft, which the post never mentions. Crossing the critical speed quickly limits the vibration peak, but it is not why the rotor then runs smoothly. The post's explanation of the name "critical speed" has no source, and the earliest credited use of the term (1894) points the other way. **Evidence limit: the network blocked nearly every source page, and only some English Wikipedia articles could be opened. Almost everything below rests on search-engine extracts, so wording is paraphrased and should be checked against the originals before anyone quotes it.**

## Claim by claim, the core survives

| Claim | Verdict | Why |
|---|---|---|
| Caption: "1880" | **Wrong** | The evidence points to 1889; one source says 1895 |
| 1. Vibration grew until "the system couldn't go any faster" | **Misleading** | This resembles an 1869 theoretical prediction. No engineer's report of it from the period was found |
| 2. "Severe instability", hence the name "Critical Speed" | **Wrong term, unsupported origin** | The effect is resonance. No source documents this origin for the name |
| 3. De Laval challenged the belief in the 1880s | **Mostly true** | He is widely credited, but acceptance took decades. The "You can actually pass through..." line has no source |
| 4. Passing quickly means "the system regains stability" | **Half true** | Turbines did run above critical, and quick passage helps. It does not cause the smooth running |
| 5. Critical speed is resonance, and we can design beyond it | **True** | This matches modern theory and practice |

## The "limit" was Rankine's theory, and the name came later

The belief behind claim 1 is real, but its documented form is a calculation. In 1869 Rankine predicted that supercritical speeds could not be reached ([Wikipedia](https://en.wikipedia.org/wiki/Rotordynamics)). A NASA-hosted report says he neglected the Coriolis force and so found motion above the first critical speed unstable ([Gunter & Lewis](https://ntrs.nasa.gov/api/citations/19680001484/downloads/19680001484.pdf)). Later histories say this view discouraged high-speed rotor work for almost 50 years ([Nelson 2003](http://www.sandv.com/downloads/0306Observer.pdf)). These histories appear to draw on one another, so "common belief" is a retrospective judgement.

The naming story in claim 2 is weaker. **Dunkerley is credited with first using "critical speed" for this resonance** ([Wiley-VCH sample chapter](https://application.wiley-vch.de/books/sample/3527409424_c01.pdf)), in a paper dated 1894 ([Phil. Trans.](https://royalsocietypublishing.org/doi/10.1098/rsta.1894.0008)). Extracts of its abstract do link the speed to bending and possible breakage. They also say the shaft runs true again at higher speeds ([ADS](https://ui.adsabs.harvard.edu/abs/1894RSPTA.185..279D/abstract)), so the name did not mean an impassable limit. If that first use is correct, de Laval was not challenging something already called "critical speed" in the 1880s. Earlier uses were not ruled out.

## The dates point to 1889, with a live conflict

**The strongest dated evidence is de Laval's own notebooks, as described in an article by Nilson.** An entry of 17 February 1889 records a successful rattan experiment. One dated the next day describes a flexible or springing shaft for fast-rotating bodies ([Nilson, Daedalus](https://digitalamodeller.cdn.triggerfish.cloud/daedalus/kapitel/Strovtag%20genom%20Gustaf%20de%20Lavals%20skissbocker.pdf)). Nilson says only that he was possibly trying to force his way past the critical speed. A US patent on the flexible shaft was filed in April 1890 and granted that July ([US 431,750](https://patents.google.com/patent/US431750)). The notebooks date the idea and the experiment, not a full turbine run.

For the turbine run itself, the sources disagree:

| Date | Source | Assessment |
|---|---|---|
| 1883 | [NPTEL course notes](https://archive.nptel.ac.in/content/storage2/courses/112103024/module1/lec1/2.html), describing a 42,000 rpm turbine | Probably merges his [1883 turbine patent](https://patents.google.com/patent/US285584) with later machines |
| **1889** | [Nelson 2003](http://www.sandv.com/downloads/0306Observer.pdf), repeated by [Wikipedia](https://en.wikipedia.org/wiki/Rotordynamics) | Best supported, because it fits the notebooks and patent; Wikipedia relies mostly on Nelson |
| 1895 | [Gunter & Lewis](https://ntrs.nasa.gov/api/citations/19680001484/downloads/19680001484.pdf) | Unresolved; possibly confused with Föppl's 1895 theory paper |

No test record from the time was found, so 1889 is the best estimate rather than a settled fact. If 1895 were right, "in the 1880s" would fail too.

De Laval also did not settle the argument. Föppl found a stable supercritical solution in 1895 but was largely ignored, and **Jeffcott's 1919 paper is usually credited with resolving it** ([Wikipedia](https://en.wikipedia.org/wiki/Rotordynamics)). No confirmed earlier supercritical machine turned up, but earlier centrifuges and spindles were not checked, so an absolute "first" is unsafe.

## The flexible shaft did the work, not the quick dash

De Laval's patent describes shafts light enough to bend when the rotating body runs out of true, so that it can settle into steady running without very fine balancing ([US 431,750](https://patents.google.com/patent/US431750)). A De Laval company catalogue says the critical speed falls well below normal running speed, and that the wheel then turns about its true centre of gravity ([catalogue](http://vintagemachinery.org/pubs/11234/20733.pdf)). Secondary sources, citing Stodola, put running speed at **about seven times critical** ([Wiley-VCH](https://application.wiley-vch.de/books/sample/3527409424_c01.pdf)). Stodola's text was not checked.

Quick passage has some period support. One old textbook says a long, thin shaft lowers the critical speed, so the danger point is passed rapidly at start-up ([All About Engines](https://tekniskkulturarv.dk/book/1f27ff65-d9e1-4208-9d2d-9778a4ac55ec?page=187)). Modern work agrees that fast acceleration can keep the peak well below the steady-state prediction ([NASA/TM-2005-213801](https://ntrs.nasa.gov/citations/20050196666)). The smooth running afterwards has a different cause: above critical speed, the rotor tends to turn about its centre of mass ([NPTEL](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/4.html)).

**The researcher's own simulation, not a published source, shows the same split.** In an idealised rotor with 2% damping, switching from a very slow to a fast run-up cut peak whirl from 24.7 to 8.9 times the rotor's mass offset. Final whirl at 2.5 times critical speed was 1.19 times the offset in both cases. The model assumes a linear shaft that survives and a motor with enough torque.

"Regains stability" also has the terms nearly backwards. Critical-speed vibration is a resonance that occurs when shaft speed matches a natural frequency. Self-excited instability is a separate problem that can appear when running well above the first critical speed ([NASA 19710016062](https://ntrs.nasa.gov/api/citations/19710016062/downloads/19710016062.pdf)). If the post means "smooth" by "stable", it is right for a well-damped rotor.

Claim 5 holds. Compressor rotors, for example, are typically designed to run above their first critical speed ([Texas A&M paper](https://oaktrust.library.tamu.edu/server/api/core/bitstreams/79dd2eff-d16a-4d17-9fe5-2f36972e206e/content)).

## Conclusion

The better story is that practice outran theory: on the 1889 dating, a working solution came before the accepted explanation by about 30 years. Before publishing any direct quotation or a firm date, open Nilson, US 431,750, Nelson 2003 and Dunkerley 1894.

**Corrected caption:** "Passing through critical speed: Gustaf de Laval's flexible-shaft turbine, c. 1889."

**Corrected post:**

> In 1869, Rankine's theory suggested that a shaft could not run stably above a certain speed. Around 1889, Gustaf de Laval showed otherwise in practice. He mounted his steam turbine wheel on a deliberately thin, flexible shaft, so its critical speed fell far below its running speed.
>
> At critical speed, small imbalances excite a natural frequency and vibration peaks. That is resonance. Passing through quickly limits the peak. Above it, the wheel tends to spin about its own centre of mass and runs smoothly, given enough damping.
>
> The theory took until about 1919 to be widely accepted. Today engineers predict critical speeds and routinely design machines to run above them.
