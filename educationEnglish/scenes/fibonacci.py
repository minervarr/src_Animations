from manim import *

PHI = (1 + 5 ** 0.5) / 2


class FibonacciSpiral(MovingCameraScene):
    """Parametrized Fibonacci spiral. Subclass and override the class attributes."""

    terms = 10
    palette = [BLUE_D, TEAL_D, GREEN_D, YELLOW_D, ORANGE, RED_D, PURPLE_D]
    spiral_color = GOLD
    square_time = 0.9
    title_text = "The Fibonacci Spiral"
    background = "#0b0f19"

    def construct(self):
        self.camera.background_color = self.background
        title = Text(self.title_text, font_size=44)
        self.play(Write(title), run_time=1.2)
        self.play(FadeOut(title), run_time=0.5)

        fib = [1, 1]
        while len(fib) < self.terms:
            fib.append(fib[-1] + fib[-2])
        boxes = self._layout(fib)

        frame = self.camera.frame
        frame.move_to([0.5, 0.5, 0]).set(width=4)
        for i, (left, bottom, right, top) in enumerate(boxes):
            s = right - left
            sq = Square(s, stroke_color=WHITE, fill_color=self.palette[i % len(self.palette)],
                        fill_opacity=0.35).move_to([(left + right) / 2, (bottom + top) / 2, 0])
            label = Text(str(fib[i]), font_size=48).set_height(0.3 * s).move_to(sq)
            arc = self._arc(i, boxes[i], s)

            x0, y0 = min(b[0] for b in boxes[: i + 1]), min(b[1] for b in boxes[: i + 1])
            x1, y1 = max(b[2] for b in boxes[: i + 1]), max(b[3] for b in boxes[: i + 1])
            width = max(x1 - x0, (y1 - y0) * 16 / 9) * 1.4 + 2
            # stroke scales with the camera frame, so counter-scale it to keep lines constant on screen
            for m, base in ((sq, 2.5), (arc, 6)):
                m.add_updater(lambda mob, b=base: mob.set_stroke(width=b * frame.width / 14))
            self.play(FadeIn(sq, scale=0.8), FadeIn(label),
                      frame.animate.set(width=width).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0]),
                      run_time=self.square_time)
            self.play(Create(arc), run_time=self.square_time * 0.8)

        # make room below the spiral for the ratio readout
        self.play(frame.animate.scale(1.2).shift(DOWN * frame.height * 0.1), run_time=1)
        ratio = MathTex(rf"\frac{{{fib[-1]}}}{{{fib[-2]}}}\approx{fib[-1] / fib[-2]:.5f}"
                        rf"\;\to\;\varphi\approx{PHI:.5f}", color=GOLD)
        ratio.scale(frame.width / 18).next_to(frame.get_bottom(), UP, buff=frame.height * 0.05)
        backing = BackgroundRectangle(ratio, color=self.background, fill_opacity=0.8, buff=0.2 * ratio.height)
        self.play(FadeIn(backing), Write(ratio))
        self.wait(2)

    @staticmethod
    def _layout(fib):
        """Square i is attached to the bounding box, cycling right, up, left, down."""
        x0, y0, x1, y1 = 0.0, 0.0, 1.0, 1.0
        boxes = [(0.0, 0.0, 1.0, 1.0)]
        for i in range(1, len(fib)):
            s = fib[i]
            d = (i - 1) % 4
            if d == 0:
                boxes.append((x1, y0, x1 + s, y0 + s)); x1 += s
            elif d == 1:
                boxes.append((x0, y1, x0 + s, y1 + s)); y1 += s
            elif d == 2:
                boxes.append((x0 - s, y1 - s, x0, y1)); x0 -= s
            else:
                boxes.append((x1 - s, y0 - s, x1, y0)); y0 -= s
        return boxes

    def _arc(self, i, box, s):
        left, bottom, right, top = box
        d = (i - 1) % 4 if i else 3
        c, start = {0: ((left, top), -PI / 2), 1: ((left, bottom), 0),
                    2: ((right, bottom), PI / 2), 3: ((right, top), PI)}[d]
        return Arc(radius=s, start_angle=start, angle=PI / 2,
                   arc_center=[c[0], c[1], 0], color=self.spiral_color)


class FibonacciShort(FibonacciSpiral):
    """Example variant: fewer terms, faster, different look."""
    terms = 8
    square_time = 0.5
    spiral_color = TEAL
    title_text = "Golden Spiral"
