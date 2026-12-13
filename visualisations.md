---
layout: default
title: Teaching Visualisations
permalink: /teaching/visualisations/
---

Animations I use in class to build intuition for the ideas in my courses.

[← Back to Teaching](/teaching/)

## APPM 1360: Calculus 2

{% assign troch = site.static_files | where: "path", "/assets/visualisations/appm1360/cycloid/trochoids.mp4" | first %}
{% if troch %}{% assign vidsrc = "/assets/visualisations/appm1360/cycloid/trochoids.mp4" %}{% else %}{% assign vidsrc = "/assets/visualisations/appm1360/cycloid/cycloid.mp4" %}{% endif %}
<div class="vis">
<div class="vis-text" markdown="1">

### Cycloids and trochoids

A point fixed to a wheel of radius $$r$$ rolling along a line traces a trochoid, $$x(t) = rt - d\sin t$$ and $$y(t) = r - d\cos t$$, where $$d$$ is the distance of the point from the centre of the wheel. A point inside the rim, $$d < r$$, traces a smooth wave (top). A point on the rim, $$d = r$$, traces the cycloid with its sharp cusps (middle). A point outside the rim, $$d > r$$, traces a curve with loops (bottom).

</div>
<video controls muted playsinline preload="metadata" src="{{ vidsrc }}"></video>
</div>

{% assign vid = site.static_files | where: "path", "/assets/visualisations/appm1360/harmonic-series/harmonic-series.mp4" | first %}
<div class="vis">
<div class="vis-text" markdown="1">

### Why the harmonic series diverges

The terms $$1/n$$ shrink to zero, yet their sum is infinite. Grouping the terms in blocks of $$1, 1, 2, 4, 8, \dots$$ shows that every block adds at least $$\tfrac12$$, so the partial sums grow without bound, though very slowly.

</div>
{% if vid %}<video controls muted playsinline preload="metadata" src="/assets/visualisations/appm1360/harmonic-series/harmonic-series.mp4"></video>{% endif %}
</div>
