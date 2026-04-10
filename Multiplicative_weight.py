import math

from manim import *
import numpy as np

class Multiplicative_weight(Scene):
    def construct(self):
        # Heading
        heading = Text("Multiplicative Weight", gradient=(BLUE, GREEN)).scale(1.5)
        heading.to_edge(UP)
        heading2 = Text("Stock Market Sensex", font_size=24,color=LIGHT_PINK).next_to(heading, DOWN, buff=0.5)
        # Plane
        plane = NumberPlane(
            x_range=[0, 20, 2],
            y_range=[50, 65, 2],
            x_length=6,
            y_length=4,
            background_line_style={
                "stroke_color": BLUE_D,
                "stroke_width": 1,
                "stroke_opacity": 0.5,
            },
            axis_config={"include_numbers": True},
        )
        plane.next_to(heading2, DOWN, buff=0.8)

        # Data
        x_vals = np.arange(20)
        y_vals = np.cumsum(np.random.normal(0.1, 0.3, 20)) + 55

        # Graph
        graph = plane.plot_line_graph(
            x_values=x_vals,
            y_values=y_vals,
            line_color=YELLOW,
            add_vertex_dots=False,
        )

        # Points
        i1, i2 = 10, 15

        p1 = plane.c2p(x_vals[i1], y_vals[i1])
        p2 = plane.c2p(x_vals[i2], y_vals[i2])

        point1 = Dot(p1, color=GREEN)
        point2 = Dot(p2, color=BLUE)

        point1Text = Text(
            f"P1({x_vals[i1]}, {y_vals[i1]:.2f})", font_size=15
        ).next_to(point1, UP)

        point2Text = Text(
            f"P2({x_vals[i2]}, {y_vals[i2]:.2f})", font_size=15
        ).next_to(point2, DOWN)

        # Arrows
        # Thin arrows + spacing
        arrow1 = Arrow(
        p1, p1 + DOWN,
        buff=0.1,
        color=WHITE,
        stroke_width=2
        )

        arrow2 = Arrow(p2, p2 + UP*1.5,buff=0.1,color=WHITE,stroke_width=2)
        # Labels (smaller + spaced)
        text1 = Text("Stock Price Day 10", font_size=16,color=GREEN)
        text1.next_to(arrow1, DOWN, buff=0.1)

        text2 = Text("Stock Price Day 15", font_size=16,color=BLUE)
        text2.next_to(arrow2, UP, buff=0.1)
        
        # Axis Labels
        x_label = Text("Time", font_size=24).next_to(plane.x_axis, DOWN)
        y_label = Text("Price", font_size=24).next_to(plane.y_axis, LEFT)

        # Animation

        self.play(Write(heading))
        self.wait(3)
        self.play(Write(heading2))
        self.play(Create(plane), Create(graph))
        self.play(Write(x_label), Write(y_label))
        self.play(FadeIn(point1), FadeIn(point2))
        self.play(Write(point1Text), Write(point2Text))
        self.play(GrowArrow(arrow1), GrowArrow(arrow2))
        self.play(Write(text1), Write(text2))

        self.wait()
        graph_group = VGroup(
        plane, graph,
        point1, point2,
        point1Text, point2Text,
        arrow1, arrow2,
        text1, text2,
        x_label, y_label
        )
        #  Move to left
        self.play(
        graph_group.animate.scale(0.9).to_edge(LEFT),
        run_time=2
        )
        explanation = Text(
        "In Stock Market Sensex,\n"
        "we predict next day's price.\n\n"
        "If you buy at day 10:\n"
        "• Sensex falls → Loss\n"
        "• Sensex rises → Profit",
        font_size=20,
        line_spacing=1.2
        )
        explanation.to_edge(RIGHT).shift(LEFT * 0.5)
        self.add(explanation)
        self.wait(3)  
        self.clear()
        speech2=Text("CEO OF AN INVESTING COMPANY A", font_size=24)
        speech2.to_edge(UP)
        self.add(speech2) 

        #CHARACHTER
        face = Circle(radius=1, color=BLUE, fill_opacity=1)
        left_eye = Circle(radius=0.2, color=WHITE, fill_opacity=1)
        right_eye = Circle(radius=0.2, color=WHITE, fill_opacity=1)
        left_eye.move_to(face.get_center() + LEFT*0.4 + UP*0.2)
        right_eye.move_to(face.get_center() + RIGHT*0.4 + UP*0.2)
        left_pupil = Circle(radius=0.08, color=BLACK, fill_opacity=1)
        right_pupil = Circle(radius=0.08, color=BLACK, fill_opacity=1)
        left_pupil.move_to(left_eye.get_center())
        right_pupil.move_to(right_eye.get_center())
        mouth = Arc(
        radius=0.3,
        start_angle=PI,
        angle=PI,
        color=BLACK,
        stroke_width=3)
        mouth.move_to(face.get_center() + DOWN*0.3)
        ceo_charachter = VGroup(
        face,
        left_eye, right_eye,
        left_pupil, right_pupil,
        mouth)
        ceo_charachter.next_to(speech2, DOWN, buff=0.5)
        self.play(FadeIn(ceo_charachter))
        # -------- Speech --------
        speech3 = Text("   Invest in\nCOMPANY B", font_size=24)
        speech3.next_to(ceo_charachter, DOWN, buff=1.5)
        arrow_speech = Arrow(
         face.get_bottom(),
        speech3.get_top(),
        buff=0.3,
        stroke_width=10,
        color=YELLOW)
        self.play(GrowArrow(arrow_speech), Write(speech3))
        # -------- Group everything --------
        group_all = VGroup(
        ceo_charachter,
        speech3,
         arrow_speech)
        self.wait(3)
        self.play(
        group_all.animate.scale(0.9).to_edge(LEFT),
        run_time=2
        )

        # Plane
        plane = NumberPlane(
        x_range=[0, 20, 2],
        y_range=[50, 65, 2],
        x_length=7,
        y_length=4,
        background_line_style={
        "stroke_color": BLUE_D,
        "stroke_width": 1,
        "stroke_opacity": 0.5,
        },
        axis_config={"include_numbers": True},
        )

        self.play(Create(plane))

        # -------- DATA --------
        x_vals = np.arange(20)
        y_vals = np.cumsum(np.random.normal(0.1, 0.3, 20)) + 55

        # Force clear peak and sharp drop
        y_vals[9] = 58    
        y_vals[11] = 53 

        # -------- STEP 1: RISING GRAPH --------
        cut = 10

        graph_rise = plane.plot_line_graph(
        x_values=x_vals[:cut],
        y_values=y_vals[:cut],
        line_color=YELLOW,
        add_vertex_dots=False,
        )

        self.play(Create(graph_rise))

        # Highlight rising segment
        highlight_rise = plane.plot_line_graph(
        x_values=x_vals[:cut],
        y_values=y_vals[:cut],
        line_color=PURE_GREEN,
        add_vertex_dots=False,
        ).set_stroke(width=6, opacity=0.7)

        self.play(FadeIn(highlight_rise))

        # Peak point
        pX = plane.c2p(x_vals[cut-1], y_vals[cut-1])
        pointX = Dot(pX, color=PURE_GREEN)

        arrow_up = Arrow(
        pX + DOWN,
        pX,
        buff=0.1,
        color=GREEN,
        stroke_width=2
        )

        text_up = Text("Price Increased", font_size=18, color=PURE_GREEN)
        text_up.next_to(arrow_up, DOWN, buff=0.1)

        self.play(FadeIn(pointX))
        self.play(GrowArrow(arrow_up))
        self.play(Write(text_up))

        self.wait(3)

        # -------- STEP 2: FALLING GRAPH --------
        next_cut = 12  

        graph_fall = plane.plot_line_graph(
        x_values=x_vals[cut-1:next_cut],
        y_values=y_vals[cut-1:next_cut],
        line_color=YELLOW,
        add_vertex_dots=False,
        )

        self.play(Create(graph_fall))

        # Highlight falling segment
        highlight_fall = plane.plot_line_graph(
        x_values=x_vals[cut-1:next_cut],
        y_values=y_vals[cut-1:next_cut],
        line_color=RED,
        add_vertex_dots=False,
        ).set_stroke(width=6, opacity=0.7)

        self.play(FadeIn(highlight_fall))

        # Falling point
        pY = plane.c2p(x_vals[next_cut-1], y_vals[next_cut-1])
        pointY = Dot(pY, color=RED_D)

        arrow_left = Arrow(
        pY + RIGHT,
        pY,
        buff=0.1,
        color=RED,
        stroke_width=2
        )

        text_down = Text(f"Price Dropped ({y_vals[next_cut-1]:.2f})", font_size=18, color=RED)
        text_down.next_to(arrow_left, RIGHT, buff=0.1)

        self.play(FadeIn(pointY))
        self.play(GrowArrow(arrow_left))
        self.play(Write(text_down))

        self.wait(2)
        self.remove(group_all,speech2)
        self.wait()
        group_all = VGroup(
        plane,
        graph_rise, highlight_rise,
        graph_fall, highlight_fall,
        pointX, pointY,
        arrow_up, arrow_left,
        text_up, text_down
        )
        self.play(
        group_all.animate.scale(0.8).shift(LEFT * 3),
        run_time=2
        )
        buy_text = Text("Stock bought at 65", font_size=18, color=YELLOW)
        buy_text.next_to(pointX, RIGHT, buff=2)  
        buy_arrow = CurvedArrow(
        start_point=pX,
        end_point=buy_text.get_left(),
        angle=PI/3,         
        color=YELLOW,
        stroke_width=2
        )

        self.play(GrowFromPoint(pX, buy_arrow))
        self.play(Write(buy_text))