# DiffGeom Cyclide

A 3D wireframe animation of a Dupin Cyclide, created with Manim.

## Preview

![Dupin Cyclide](images/cyclide.png)

## What is a Dupin Cyclide?

A **Dupin Cyclide** is a geometric surface formed by inverting a standard torus (doughnut shape) with respect to a sphere. The result is a fascinating surface that retains the grid structure of a torus but with distorted, tunnel-like geometry.

## Mathematical Model

The cyclide is generated through **spherical inversion** of an offset torus:

### Step 1: Torus Parametric Equations
$$x = (c + a \cos u) \cos v$$
$$y = (c + a \cos u) \sin v$$
$$z = a \sin u$$

where:
- $c = 2.0$ is the major radius
- $a = 1.0$ is the minor radius (tube thickness)
- $u, v \in [0, 2\pi]$

### Step 2: Offset Translation
$$x' = x - \delta$$

where $\delta = 1.8$ is the offset that creates the asymmetric distortion.

### Step 3: Spherical Inversion
$$P' = \frac{P}{|P|^2}$$

This transforms each point by dividing by its squared distance from the origin, turning the torus "inside out."

## Parameters

| Parameter | Value | Effect |
|-----------|-------|--------|
| c | 2.0 | Major radius of source torus |
| a | 1.0 | Minor radius (tube thickness) |
| delta | 1.8 | Offset determining cyclide shape |
| resolution | 36x64 | Grid density for smooth curves |

## Installation

```bash
pip install -r requirements.txt
```

Requires:
- manim >= 0.17.0
- numpy >= 1.24.0

System dependencies:
- ffmpeg
- cairo

## Rendering

```bash
# Low quality (fast preview)
manim -pql src/cyclide_scene.py CyclideWireframe

# High quality
manim -pqh src/cyclide_scene.py CyclideWireframe
```

## Animation Sequence

1. **Surface Creation** (3s): Wireframe draws in progressively
2. **Full Rotation** (10s): 360° rotation around vertical axis to reveal the tunnel geometry

## Output

Videos are generated in `media/videos/cyclide_scene/`.
