---
layout: default
title: Teaching Visualisations
permalink: /teaching/visualisations/
---

Animations I use in class to build intuition for the ideas in my courses.

[← Back to Teaching](/teaching/)

## APPM 1360: Calculus 2

{% assign vid = site.static_files | where: "path", "/assets/visualisations/appm1360/cycloid/cycloid.mp4" | first %}
<div class="vis">
<div class="vis-text" markdown="1">

### The cycloid

A point on the rim of a rolling wheel traces a cycloid, the standard first example of a curve that is easiest to describe parametrically, by $$x(t) = r\,(t - \sin t)$$ and $$y(t) = r\,(1 - \cos t)$$. One arch is $$2\pi r$$ wide and $$2r$$ tall, has arc length $$8r$$ and encloses area $$3\pi r^2$$.

</div>
{% if vid %}<video controls muted playsinline preload="metadata" src="/assets/visualisations/appm1360/cycloid/cycloid.mp4"></video>{% endif %}
</div>

{% assign vid = site.static_files | where: "path", "/assets/visualisations/appm1360/harmonic-series/harmonic-series.mp4" | first %}
<div class="vis">
<div class="vis-text" markdown="1">

### Why the harmonic series diverges

The terms $$1/n$$ shrink to zero, yet their sum is infinite. Grouping the terms in blocks of $$1, 1, 2, 4, 8, \dots$$ shows that every block adds at least $$\tfrac12$$, so the partial sums grow without bound, though very slowly.

</div>
{% if vid %}<video controls muted playsinline preload="metadata" src="/assets/visualisations/appm1360/harmonic-series/harmonic-series.mp4"></video>{% endif %}
</div>
