import math
from manim import *
import numpy as np

class Multiplicative_weight(Scene):
    def construct(self):
        # Heading
        heading = Text("Multiplicative Weight", gradient=(BLUE, GREEN)).scale(1.5)
        heading.to_edge(UP)
        heading2 = Text("Stock Market Sensex", font_size=24, color=LIGHT_PINK).next_to(heading, DOWN, buff=0.5)
        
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
        arrow1 = Arrow(
            p1, p1 + DOWN,
            buff=0.1,
            color=WHITE,
            stroke_width=2
        )

        arrow2 = Arrow(p2, p2 + UP*1.5, buff=0.1, color=WHITE, stroke_width=2)
        
        # Labels
        text1 = Text("Stock Price Day 10", font_size=16, color=GREEN)
        text1.next_to(arrow1, DOWN, buff=0.1)

        text2 = Text("Stock Price Day 15", font_size=16, color=BLUE)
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
        
        # Move to left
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
        
        speech2 = Text("CEO OF AN INVESTING COMPANY A", font_size=24)
        speech2.to_edge(UP)
        self.add(speech2) 

        # CHARACTER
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
        
        # Speech
        speech3 = Text("   Invest in\nCOMPANY B", font_size=24)
        speech3.next_to(ceo_charachter, DOWN, buff=1.5)
        arrow_speech = Arrow(
            face.get_bottom(),
            speech3.get_top(),
            buff=0.3,
            stroke_width=10,
            color=YELLOW)
        self.play(GrowArrow(arrow_speech), Write(speech3))
        
        # Group everything
        group_all = VGroup(
            ceo_charachter,
            speech3,
            arrow_speech)
        self.wait(3)
        self.play(
            group_all.animate.scale(0.9).to_edge(LEFT),
            run_time=2
        )
        
        # -------- PLANE --------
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

        x_label = Text("Time / Day", font_size=24).next_to(plane.x_axis, DOWN)
        y_label = Text("Stock Price", font_size=24).next_to(plane.y_axis, LEFT)
        self.play(Create(plane), Write(x_label),Write(y_label))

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
            pX + LEFT,
            pX,
            buff=0.1,
            color=GREEN,
            stroke_width=2
        )

        text_up = Text("The Sensex was Increasing\n so you may decide to buy the stock", font_size=18,color=PURE_CYAN)
        text_up.next_to(arrow_up, UP, buff=0.1)

        self.play(FadeIn(pointX))
        self.play(GrowArrow(arrow_up))
        self.play(Write(text_up))

        self.wait(2)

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

        text_down = Text(f"Price of stock Dropped to ({y_vals[next_cut-1]:.2f})", font_size=18, color=RED)
        text_down.next_to(arrow_left, RIGHT, buff=0.1)

        self.play(FadeIn(pointY))
        self.play(GrowArrow(arrow_left))
        self.play(Write(text_down))

        self.wait(2)
        self.remove(arrow_speech, speech3, ceo_charachter, speech2)
        # Group all elements and shift left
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
        group_all.remove(arrow_up,arrow_left,text_up,text_down)
        # ---------- STEP 3: GLOW GREEN LAST DOT + UPWARD ARROW (BUY DECISION) ----------

        Heading_liquidity=Text("LIQUIDITY OF STOCK SENSEX",font_size=24,weight=BOLD,color=PINK)
        Heading_liquidity.to_edge(UP,buff=0.8)
        self.play(Write(Heading_liquidity,run_time=0.8))
        last_green_point = pointX

        glow_green = Dot(last_green_point.get_center(), color=YELLOW, radius=0.1)
        glow_green.set_stroke(width=0)
        
        self.play(
            FadeIn(glow_green, scale=1.5),
            Flash(last_green_point, color=YELLOW, line_length=0.3, num_lines=12, flash_radius=0.3),
            run_time=0.8
        )
        
        buy_decision_point = last_green_point.get_center() + UP * 1.8 + RIGHT * 1.8
        upward_arrow = CurvedArrow(
            last_green_point.get_center(),
            buy_decision_point,
            angle=-PI/4,  
            color=GREEN,
            stroke_width=4,
            tip_length=0.2
        )
        
        decision_text = Text(" Decides to buy stock at ₹59", font_size=20, color=GREEN, weight=BOLD)
        decision_text.next_to(upward_arrow, UP, buff=0.2)

        self.play(
            Create(upward_arrow, run_time=0.8),
            Write(decision_text, run_time=0.8)
        )
        self.wait(1.5)

        self.play(
            Write(upward_arrow),
            Write(decision_text),
            run_time=0.5
        )
        self.play(FadeOut(glow_green), run_time=0.5)

        # ---------- STEP 4: GLOW RED LAST DOT + ARROW (LOSS VISUALIZATION) ----------
        last_red_point = pointY

        glow_red = Dot(last_red_point.get_center(), color=PURE_RED, radius=0.1)
        glow_red.set_stroke(width=0)
        
        self.play(
            FadeIn(glow_red, scale=1.5),
            Flash(last_red_point, color=RED, line_length=0.3, num_lines=12, flash_radius=0.3),
            run_time=0.8
        )

        # Arrow from red dot showing loss
        loss_point = last_red_point.get_center() + RIGHT * 3.5 + DOWN * 0.3
        red_arrow = CurvedArrow(
            last_red_point.get_center(),
            loss_point,
            angle=-PI/3.5,
            color=RED,
            stroke_width=4,
            tip_length=0.2
        )
        
        loss_text = Text("Price fell to ₹53\nLoss of ₹6 if sold", font_size=18, color=RED, line_spacing=0.5, weight=BOLD)
        loss_text.next_to(red_arrow, RIGHT, buff=0.2)

        self.play(
            Create(red_arrow, run_time=0.8),
            Write(loss_text, run_time=0.8)
        )
        self.wait(1.5)
        
        # Fade out loss visualization
        self.play(
            FadeOut(red_arrow),
            FadeOut(loss_text),
            FadeOut(glow_red),
            FadeOut(upward_arrow),
            FadeOut(decision_text),
            run_time=0.5
        )

        # ---------- STEP 5: REMOVE RED PART ---------
        self.play(
            FadeOut(graph_fall),
            FadeOut(highlight_fall),
            FadeOut(pointY),
            run_time=1
        )
        self.wait(0.5)

        # ---------- STEP 6: EXTEND WITH BLUE INCREASING GRAPH ----------
        new_x_vals = x_vals[cut-1:]
        base_peak = y_vals[cut-1] 
        
        # Create increasing trend
        np.random.seed(42)  
        new_y_vals = [base_peak + 0.45 * i + np.random.normal(0, 0.15) for i in range(len(new_x_vals))]
        # Force last value to be ~73
        new_y_vals[-1] = 63
        new_y_vals = np.array(new_y_vals)

        # Create blue increasing graph
        blue_graph = plane.plot_line_graph(
            x_values=new_x_vals,
            y_values=new_y_vals,
            line_color=BLUE,
            add_vertex_dots=False,
        )

        # Highlight increasing (blue) part with glow effect
        blue_highlight = plane.plot_line_graph(
            x_values=new_x_vals,
            y_values=new_y_vals,
            line_color=BLUE,
            add_vertex_dots=False,
        ).set_stroke(width=6, opacity=0.7, color=BLUE)

        # Animate blue graph appearing
        self.play(
            Create(blue_graph, run_time=1.5),
            FadeIn(blue_highlight, run_time=0.8)
        )

        # Last blue dot with glow
        last_blue_point_coord = plane.c2p(new_x_vals[-1], new_y_vals[-1])
        last_blue_dot = Dot(last_blue_point_coord, color=BLUE, radius=0.08)
        glow_blue = Dot(last_blue_point_coord, color=BLUE, radius=0.2)
        glow_blue.set_stroke(width=0)
        
        self.play(
            FadeIn(last_blue_dot),
            FadeIn(glow_blue, scale=1.5),
            Flash(last_blue_point_coord, color=BLUE, line_length=0.3, num_lines=12, flash_radius=0.3),
            run_time=1
        )

        # Arrow showing profit
        profit_point = last_blue_point_coord + RIGHT * 3.5 + UP * 0.5
        blue_arrow = CurvedArrow(
            last_blue_point_coord,
            profit_point,
            angle=-PI/3.5,
            color=BLUE,
            stroke_width=4,
            tip_length=0.2
        )
        
        profit_text = Text(" Price rose to ₹63\nProfit of ₹5 if sold", font_size=18, color=BLUE, line_spacing=0.5, weight=BOLD)
        profit_text.next_to(blue_arrow, RIGHT, buff=0.2)

        self.play(
            Create(blue_arrow, run_time=0.8),
            Write(profit_text, run_time=0.8)
        )
        self.wait(1.5)
        
        # Fade out profit visualization
        self.play(
            FadeOut(blue_arrow),
            FadeOut(profit_text),
            FadeOut(glow_blue),
            run_time=0.5
        )

        bottom_text = Text(
            " 1. Correct prediction of buy/sell timing is crucial \n\n"
            " 2. Predicting the time series of stock market\n becomes important "
            "    as else it could create Profit or Loss ",
            font_size=17,
            color=WHITE,
            line_spacing=0.7,
        )
        bottom_text.to_edge(RIGHT, buff=0.4)
        
        # Add a background rectangle for better readability
        bg_rect = Rectangle(
            width=bottom_text.width + 1,
            height=bottom_text.height + 0.5,
            fill_color=BLACK,
            fill_opacity=0.7,
            stroke_width=0
        )
        bg_rect.move_to(bottom_text.get_center())
        
        self.play(
            FadeIn(bg_rect, run_time=0.5),
            Write(bottom_text, run_time=2)
        )
        
        self.wait(3)
