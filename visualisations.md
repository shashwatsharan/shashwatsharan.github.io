---
layout: default
title: Teaching Visualisations
permalink: /teaching/visualisations/
---

Animations I use in class to build intuition for the ideas in my courses.

[← Back to Teaching](/teaching/)

## Calculus 2

{% assign v = site.static_files | where: "path", "/assets/visualisations/calculus2/shells.mp4" | first %}
{% if v %}
<div class="vis">
<div class="vis-text" markdown="1">

### Volumes by cylindrical shells

A thin shell at radius $$x$$, flattened out, is a slab of length $$2\pi x$$, height $$f(x)$$ and thickness $$dx$$. Adding up all the shells gives the volume $$V = \int_a^b 2\pi x\, f(x)\,dx$$.

</div>
<video controls muted playsinline preload="none" poster="/assets/visualisations/calculus2/shells-poster.jpg" src="/assets/visualisations/calculus2/shells.mp4"></video>
</div>
{% endif %}

{% assign v = site.static_files | where: "path", "/assets/visualisations/calculus2/gabriels-horn.mp4" | first %}
{% if v %}
<div class="vis">
<div class="vis-text" markdown="1">

### Gabriel's horn

Revolving $$y = 1/x$$ for $$x \ge 1$$ about the $$x$$ axis gives a horn with finite volume, $$\pi \int_1^\infty \frac{dx}{x^2} = \pi$$, but infinite surface area, since $$2\pi \int_1^\infty \frac{1}{x}\sqrt{1 + \frac{1}{x^4}}\,dx \ge 2\pi \int_1^\infty \frac{dx}{x} = \infty$$. It can be filled with paint, yet its inside surface could never be painted.

</div>
<video controls muted playsinline preload="none" poster="/assets/visualisations/calculus2/gabriels-horn-poster.jpg" src="/assets/visualisations/calculus2/gabriels-horn.mp4"></video>
</div>
{% endif %}

<div class="vis">
<div class="vis-text" markdown="1">

### Geometric series without words

On the left, repeatedly halving what is left of a unit square shows $$\tfrac12 + \tfrac14 + \tfrac18 + \cdots = 1$$. On the right, each L shaped piece splits into three equal squares, one of them red, so the red squares make up a third of the whole and $$\tfrac14 + \tfrac1{16} + \tfrac1{64} + \cdots = \tfrac13$$.

</div>
<img src="/assets/visualisations/calculus2/geometric-series.svg" alt="A unit square repeatedly halved, with pieces labelled one half, one quarter, one eighth and so on, beside a unit square whose red squares of area one quarter, one sixteenth and one sixty-fourth make up a third of it">
</div>

{% assign vid = site.static_files | where: "path", "/assets/visualisations/appm1360/harmonic-series/harmonic-series.mp4" | first %}
{% if vid %}
<div class="vis">
<div class="vis-text" markdown="1">

### Why the harmonic series diverges

The terms $$1/n$$ shrink to zero, yet their sum is infinite. Grouping the terms in blocks of $$1, 1, 2, 4, 8, \dots$$ shows that every block adds at least $$\tfrac12$$, so the partial sums grow without bound, though very slowly.

</div>
<video controls muted playsinline preload="none" poster="/assets/visualisations/calculus2/harmonic-series-poster.jpg" src="/assets/visualisations/appm1360/harmonic-series/harmonic-series.mp4"></video>
</div>
{% endif %}

{% assign v = site.static_files | where: "path", "/assets/visualisations/calculus2/taylor.mp4" | first %}
{% if v %}
<div class="vis">
<div class="vis-text" markdown="1">

### Taylor polynomials

Taylor polynomials of $$\sin x$$ (top) follow the curve over a wider and wider interval as terms are added. Those of $$\frac{1}{1+x^2} = 1 - x^2 + x^4 - \cdots$$ (bottom) only ever agree with it for $$\lvert x \rvert < 1$$, even though the function is smooth everywhere. The reason lies in the complex plane, where $$1 + x^2$$ vanishes at $$x = \pm i$$, a distance $$1$$ from the origin.

</div>
<video controls muted playsinline preload="none" poster="/assets/visualisations/calculus2/taylor-poster.jpg" src="/assets/visualisations/calculus2/taylor.mp4"></video>
</div>
{% endif %}

{% assign troch = site.static_files | where: "path", "/assets/visualisations/appm1360/cycloid/trochoids.mp4" | first %}
{% if troch %}{% assign vidsrc = "/assets/visualisations/appm1360/cycloid/trochoids.mp4" %}{% else %}{% assign vidsrc = "/assets/visualisations/appm1360/cycloid/cycloid.mp4" %}{% endif %}
<div class="vis">
<div class="vis-text" markdown="1">

### Cycloids and trochoids

A point fixed to a wheel of radius $$r$$ rolling along a line traces a trochoid, $$x(t) = rt - d\sin t$$ and $$y(t) = r - d\cos t$$, where $$d$$ is the distance of the point from the centre of the wheel. A point inside the rim, $$d < r$$, traces a smooth wave (top). A point on the rim, $$d = r$$, traces the cycloid with its sharp cusps (middle). A point outside the rim, $$d > r$$, traces a curve with loops (bottom).

</div>
<video controls muted playsinline preload="none" poster="/assets/visualisations/calculus2/trochoids-poster.jpg" src="{{ vidsrc }}"></video>
</div>

{% assign v = site.static_files | where: "path", "/assets/visualisations/calculus2/epicycloids.mp4" | first %}
{% if v %}
<div class="vis">
<div class="vis-text" markdown="1">

### Epicycloids and hypocycloids

A circle of radius $$r$$ rolling around the outside of a fixed circle of radius $$R$$ traces an epicycloid, the cardioid when $$R = r$$ and the nephroid when $$R = 2r$$ (top). Rolling around the inside traces a hypocycloid, the deltoid when $$R = 3r$$ and the astroid when $$R = 4r$$ (bottom). The curve closes up after one trip around exactly when $$R/r$$ is a whole number, and then has $$R/r$$ cusps.

</div>
<video controls muted playsinline preload="none" poster="/assets/visualisations/calculus2/epicycloids-poster.jpg" src="/assets/visualisations/calculus2/epicycloids.mp4"></video>
</div>
{% endif %}
