# The center of gravity moves, not the whirl center

**The center of whirling is a fixed point in space: the bearing line, which the bent shaft circles around. The center of gravity is a point of the wheel, slightly off its geometric center because of unbalance.** At low speed the center of gravity circles just outside the wheel's geometric center. At critical speed it is off to the side and swinging far out. At high speed it moves inside and settles almost on the bearing line. So the whirl center does not move to the center of gravity; the center of gravity moves to the whirl center.

| Speed | Center of whirling | Wheel's geometric center | Center of gravity |
|---|---|---|---|
| **Low** (well below critical) | Bearing line | Almost on the bearing line | **Outside** it, about one offset from the line |
| **Critical** | Bearing line | Far out, limited only by damping | **To the side**, 90° ahead, about as far out |
| **High** (well above critical) | Bearing line | Circles at about one offset | **Inside**, almost on the bearing line |

*"Offset" is the distance between the wheel's geometric center and its center of gravity. The three positions match the diagrams in [Gunter](https://dyrobes.com/wp-content/uploads/2016/04/Fundamentals-of-Rotor-Bearing-Dynamics-Using-Dyrobes-The-Jeffcott-Rotor-E.-J.-Gunter_linked.pdf) and [San Andres, Texas A&M](https://rotorlab.tamu.edu/me459/NOTES%207%20Rig%20Rotor%20imbalance%20response.pdf). All quotes below come from pages that were opened.*

## What the sources say at each speed

- **Whirl center:** "the shaft whirls about the bearing axis" ([NPTEL](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/1.html)).
- **Low and high speed:** the wheel whirls "with the heavy side […] flying out" below critical and "with the heavy side flying in" above it ([NPTEL, on Föppl's 1895 model](https://archive.nptel.ac.in/content/storage2/courses/112103024/module1/lec1/3.html)).
- **Critical speed:** the shaft's bend is "lagging the unbalance vector CM by 90°" ([Gunter, p. 22](https://dyrobes.com/wp-content/uploads/2016/04/Fundamentals-of-Rotor-Bearing-Dynamics-Using-Dyrobes-The-Jeffcott-Rotor-E.-J.-Gunter_linked.pdf)), and "the amplitude is restrained by damping only" ([NPTEL](https://archive.nptel.ac.in/content/storage2/courses/112103111/modules/module-4/lecture-3/topic-1/last.htm)).
- **High speed:** "the center of mass G tends to approach the fixed point O and the shaft center S rotates about it" ([NPTEL](https://archive.nptel.ac.in/content/storage2/courses/112103111/modules/module-4/lecture-3/topic-1/last.htm)). MIT agrees: "the center of mass tends to remain stationary, with the shaft rotating about it" ([MIT 16.50](https://ocw.mit.edu/courses/16-50-introduction-to-propulsion-systems-spring-2012/b5b3a7041c460236f0f1ff828a92303b_MIT16_50S12_lec33.pdf)).

## How far each point is from the bearing line

**These numbers are our own calculation**, from the equation in [NPTEL](https://archive.nptel.ac.in/content/storage2/courses/112103111/modules/module-4/lecture-3/topic-1/last.htm) and [San Andres](https://rotorlab.tamu.edu/me459/NOTES%207%20Rig%20Rotor%20imbalance%20response.pdf). They assume 5% damping, chosen for illustration; it is not a De Laval figure.

| Speed ÷ critical | Geometric center | Center of gravity |
|---|---|---|
| 0.3 | 0.10 offsets | 1.10 offsets |
| 1 | 10.00 | 10.05 |
| 1.5 | 1.79 | 0.80 |
| 3 | 1.12 | 0.13 |
| 7 | 1.02 | 0.03 |

## What this means for the video

**The line "Past it, the wheel spins around its own center of mass, and runs smoothly" still holds as a simplification.** "Well past it" is more exact.

- **Just past critical, both points still swing widely.** The center of gravity then closes in steadily, but never quite reaches the bearing line at any finite speed.
- **Heavy mark in the animation:** in steady running, keep it at a fixed angle to the line from the bearing line to the wheel's center. The wheel turns once per trip around, so the mark must not wander.
- **On-screen wording:** we did not find "center of whirling" as a term in the lecture texts we opened. "Center of the whirl" or "bearing line" is clearer. Avoid "center of rotation", because one NPTEL course uses it for the wheel's geometric center.
- **Horizontal shaft:** the wheel's weight makes the shaft sag a little, so the true whirl center is the sagged rest position. The bearing line is a fair approximation for small sag ([NPTEL](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/1.html)).

This all describes an ideal single wheel at mid-shaft, passing its first critical speed.

## What we could not open

De Laval's patent US 431,750, the De Laval company booklet, Jeffcott's 1919 paper, the Hong Kong PolyU page and the NASA reports. Do not quote these on screen.
