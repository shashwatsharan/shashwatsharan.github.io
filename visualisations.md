---
layout: default
title: Teaching Visualisations
permalink: /teaching/visualisations/
---

Animations and figures I use in class to build intuition for the ideas in my courses. The code behind each one is linked underneath it, so you can run it and change it yourself.

[← Back to Teaching](/teaching/)

## APPM 1360: Calculus 2

### The cycloid

A point on the rim of a rolling wheel traces a cycloid. It is the standard first example of a curve that is easiest to describe parametrically, by $$x(t) = r\,(t - \sin t)$$ and $$y(t) = r\,(1 - \cos t)$$. One arch is $$2\pi r$$ wide and $$2r$$ tall, has arc length $$8r$$ and encloses area $$3\pi r^2$$.

{% assign vid = site.static_files | where: "path", "/assets/visualisations/appm1360/cycloid/cycloid.mp4" | first %}
{% if vid %}
<figure>
  <video controls muted playsinline preload="metadata" src="/assets/visualisations/appm1360/cycloid/cycloid.mp4"></video>
  <figcaption>A circle of radius $$r$$ rolling along a line, with a point on its rim tracing the cycloid.</figcaption>
</figure>
{% endif %}

Source code · [cycloid.py](/assets/visualisations/appm1360/cycloid/cycloid.py) (Manim)
{: .muted}

### Why the harmonic series diverges

The terms $$1/n$$ shrink to zero, yet their sum is infinite. Grouping the terms in blocks of $$1, 1, 2, 4, 8, \dots$$ shows that every block adds at least $$\tfrac12$$, so the partial sums grow without bound, though very slowly.

{% assign vid = site.static_files | where: "path", "/assets/visualisations/appm1360/harmonic-series/harmonic-series.mp4" | first %}
{% if vid %}
<figure>
  <video controls muted playsinline preload="metadata" src="/assets/visualisations/appm1360/harmonic-series/harmonic-series.mp4"></video>
  <figcaption>Oresme's grouping argument for $$\sum 1/n = \infty$$.</figcaption>
</figure>
{% endif %}

Source code · [harmonic.py](/assets/visualisations/appm1360/harmonic-series/harmonic.py) (Manim)
{: .muted}

<!--
To add a visualisation
1. Make a folder assets/visualisations/<course>/<topic>/ holding the code and its output (.svg/.png image or .mp4 video).
2. Copy one of the entries above and change the paths, title and text.
See assets/visualisations/README.md for details.
-->
