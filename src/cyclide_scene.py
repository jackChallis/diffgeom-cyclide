from manim import *
import numpy as np


class CyclideWireframe(ThreeDScene):
    def construct(self):
        # 1. Camera & Background
        # Matching the shirt's deep purple color for context
        self.camera.background_color = "#331a55"

        # Position camera to look "into" the tunnel slightly
        self.set_camera_orientation(phi=75 * DEGREES, theta=15 * DEGREES, zoom=1.2)

        # 2. Geometry Parameters
        c = 2.0       # Major radius of the torus
        a = 1.0       # Minor radius (tube thickness)
        delta = 1.8   # Offset (Crucial: determines the cyclide shape)

        # 3. The Math Function
        def get_cyclide_point(u, v):
            # Step A: Generate standard Torus point
            # u: angle around the tube (0 to 2pi)
            # v: angle around the central axis (0 to 2pi)

            # Torus parametric equations
            x = (c + a * np.cos(u)) * np.cos(v)
            y = (c + a * np.cos(u)) * np.sin(v)
            z = a * np.sin(u)

            # Step B: Shift the torus on the X-axis
            # This makes the inversion asymmetric
            x = x - delta

            # Step C: Spherical Inversion
            # P_new = P_old / (distance_squared)
            dist_sq = x**2 + y**2 + z**2

            # We add a tiny epsilon to avoid division by zero
            scale = 5.0 / (dist_sq + 0.0001)

            return np.array([x * scale, y * scale, z * scale])

        # 4. Create the Surface
        surface = Surface(
            get_cyclide_point,
            u_range=[0, TAU],
            v_range=[0, TAU],
            resolution=(36, 64),  # Higher resolution for smooth curves
        )

        # 5. Styling (Wireframe Look)
        surface.set_style(
            fill_opacity=0,           # Transparent
            stroke_color=WHITE,       # White lines
            stroke_width=1.0,         # Thin, elegant lines
            stroke_opacity=1.0
        )

        # 6. Animation Sequence
        self.add(surface)

        # Animation A: Create the shape
        self.play(Create(surface), run_time=3)

        # Animation B: Rotate to show the "tunnel" effect
        # We rotate the object itself to show the changing perspective
        self.play(
            Rotate(surface, angle=2 * PI, axis=UP),
            run_time=10,
            rate_func=linear
        )
