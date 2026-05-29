import math
from manim import *
import numpy as np

# ─────────────────────────────────────────────
#  HELPERS (shared across scenes)
# ─────────────────────────────────────────────
def make_face(color=BLUE):
    face        = Circle(radius=0.55, color=color, fill_opacity=1)
    left_eye    = Circle(radius=0.10, color=WHITE, fill_opacity=1).move_to(face.get_center() + LEFT*0.20 + UP*0.12)
    right_eye   = Circle(radius=0.10, color=WHITE, fill_opacity=1).move_to(face.get_center() + RIGHT*0.20 + UP*0.12)
    left_pupil  = Circle(radius=0.04, color=BLACK, fill_opacity=1).move_to(left_eye.get_center())
    right_pupil = Circle(radius=0.04, color=BLACK, fill_opacity=1).move_to(right_eye.get_center())
    mouth = Arc(radius=0.17, start_angle=PI, angle=PI, color=BLACK, stroke_width=2)
    mouth.move_to(face.get_center() + DOWN*0.18)
    return VGroup(face, left_eye, right_eye, left_pupil, right_pupil, mouth)


def make_belief_bar(width=1.2, fill_pct=0.0, fill_color=YELLOW):
    """Bar with white border; fill grows INSIDE the border."""
    bg   = Rectangle(width=width, height=0.22,
                     stroke_color=WHITE, stroke_width=1.8, fill_opacity=0)
    fill = Rectangle(width=max(0.001, (width - 0.04) * fill_pct), height=0.14,
                     fill_color=fill_color, fill_opacity=1, stroke_width=0)
    fill.align_to(bg, LEFT).shift(RIGHT * 0.02)
    return VGroup(bg, fill)


# ═══════════════════════════════════════════════════════════
#  COMBINED FINAL VIDEO - WITH EMBEDDED AUDIO
# ═══════════════════════════════════════════════════════════
class MultiplicativeWeightsFullVideo(Scene):
    def construct(self):
        
        # ═══════════════════════════════════════════════════════
        #  PART 1: STOCK MARKET INTRODUCTION
        #  Voiceover: 0:00 - 3:31
        # ═══════════════════════════════════════════════════════
        self.add_sound("voiceover.mp3")
        # 0:00 - 0:02 "Multiplicative vect... At its core, it's a machine learning algorithm"
        heading = Text("Multiplicative Weight", gradient=(BLUE, GREEN)).scale(1.5)
        heading.to_edge(UP)
        self.play(Write(heading), run_time=3)
        self.wait(11.5)

        # 0:05 - 0:10 "Back in the days... understand it through example of stock market"
        heading2 = Text("Stock Market Sensex", font_size=24, color=LIGHT_PINK,weight=BOLD).next_to(heading, DOWN, buff=0.5)
        self.play(Write(heading2), run_time=0.5)

        # 0:15 - 0:16 "Take a look at this graph"
        plane = NumberPlane(
            x_range=[0, 20, 2],
            y_range=[50, 65, 2],
            x_length=6,
            y_length=4,
            background_line_style={
                "stroke_color": BLUE_D,
                "stroke_width": 1,
                "stroke_opacity": 0.7,
            },
            axis_config={"include_numbers": True},
        )
        plane.next_to(heading2, DOWN, buff=0.8)
        
        x_label = Text("Time (Days)", font_size=24,weight=BOLD).next_to(plane.x_axis, DOWN)
        y_label = Text("Price\nOf Stocks", font_size=24,weight=BOLD).next_to(plane.y_axis, LEFT).shift(LEFT * 0.3)

        # Generate stock data
        np.random.seed(42)
        base_trend = np.linspace(0, 1.5, 20)
        noise = np.array([0, 0.1, -0.05, 0.15, 0.2, 0.1, -0.1, -0.05, 0.08, 0.25,
                          0, -0.3, -0.5, -0.2, -0.05, 0.4, 0.6, 0.8, 0.7, 0.5])
        y_vals = 55 + base_trend + np.cumsum(noise) * 0.3

        i1, i2, i3, i4, i5, i6 = 10, 11, 12, 13, 15, 14
        y_vals[i1] = 56.46
        y_vals[i2] = 56.20
        y_vals[i3] = 56.00
        y_vals[i4] = 55.89
        y_vals[i6] = 56.30
        y_vals[i5] = 56.92
        x_vals = np.arange(20)

        # Graph segments
        graph_green = plane.plot_line_graph(
            x_values=x_vals[:11], y_values=y_vals[:11],
            line_color=PURE_GREEN, add_vertex_dots=False, stroke_width=4,
        )
        graph_red1 = plane.plot_line_graph(
            x_values=x_vals[10:12], y_values=y_vals[10:12],
            line_color=PURE_RED, add_vertex_dots=False, stroke_width=4,
        )
        graph_red2 = plane.plot_line_graph(
            x_values=x_vals[11:13], y_values=y_vals[11:13],
            line_color=PURE_RED, add_vertex_dots=False, stroke_width=4,
        )
        graph_red3 = plane.plot_line_graph(
            x_values=x_vals[12:14], y_values=y_vals[12:14],
            line_color=PURE_RED, add_vertex_dots=False, stroke_width=4,
        )
        graph_blue = plane.plot_line_graph(
            x_values=x_vals[13:16], y_values=y_vals[13:16],
            line_color=PURE_BLUE, add_vertex_dots=False, stroke_width=4,
        )
        graph_gray = plane.plot_line_graph(
            x_values=x_vals[15:], y_values=y_vals[15:],
            line_color=GRAY, add_vertex_dots=False, stroke_width=2.8, stroke_opacity=0.5,
        )

        # Key points
        p1 = plane.c2p(x_vals[i1], y_vals[i1])
        p2 = plane.c2p(x_vals[i5], y_vals[i5])
        p_day11 = plane.c2p(x_vals[i2], y_vals[i2])
        p_day12 = plane.c2p(x_vals[i3], y_vals[i3])

        point1 = Dot(p1, color=PURE_GREEN)
        point1_glow = point1.copy().scale(1.5).set_opacity(0.3)
        point_day11 = Dot(p_day11, color=PURE_RED)
        point_day12 = Dot(p_day12, color=PURE_RED)
        point2 = Dot(p2, color=PURE_BLUE)

        # Labels
        point1Text = Text(f"Day 10: {y_vals[i1]:.2f}", font_size=15, color=PURE_GREEN, weight=BOLD).next_to(point1, UP, buff=0.8)
        day11Text = Text(f"Day 11: {y_vals[i2]:.2f}", font_size=15, color=PURE_RED, weight=BOLD).next_to(point_day11, DOWN, buff=0.7)
        day12Text = Text(f"Day 12: {y_vals[i3]:.2f}", font_size=15, color=PURE_RED, weight=BOLD).next_to(point_day12, DOWN, buff=0.7)
        point2Text = Text(f"Day 15: {y_vals[i5]:.2f}", font_size=15, color=PURE_CYAN, weight=BOLD).next_to(point2, DOWN, buff=0.7)

        # Arrows
        arrow_up = Arrow(p1, point1Text.get_bottom(), buff=0.1, color=PURE_GREEN, stroke_width=5)
        arrow_down1 = Arrow(p_day11, day11Text.get_top(), buff=0.1, color=PURE_RED, stroke_width=5)
        arrow_down2 = Arrow(p_day12, day12Text.get_top(), buff=0.1, color=PURE_RED, stroke_width=5)
        arrow_up2 = Arrow(p2, point2Text.get_top(), buff=0.1, color=PURE_BLUE, stroke_width=5)

        # Buy/Sell labels
        buy_label = Text("You decide to\nBUY at Day 10", font_size=12, color=YELLOW, weight=BOLD).next_to(point1Text, UP, buff=0.1)
        sell_loss_label1 = Text("Stock price fell!", font_size=14, color=RED, weight=BOLD).next_to(day11Text, DOWN, buff=0.1)
        sell_loss_label2 = Text("Fell again!\nSelling Now = LOSS", font_size=14, color=RED, weight=BOLD).next_to(day12Text, DOWN, buff=0.1)
        profit_label = Text("Sell at Day 15\nMAKES PROFIT!", font_size=12, color=PURE_CYAN, weight=BOLD).next_to(point2Text, DOWN, buff=0.1)

        # ── ANIMATION: Graph reveals ────────────────────────

        # Dark premium background panel behind the graph
        graph_bg = RoundedRectangle(
            corner_radius=0.18,
            width=7.2, height=5.2,
            fill_color="#010203",
            fill_opacity=1.0,
            stroke_color="#000000",
            stroke_width=0.05,
        )

        # Subtle grid glow panel (inner)
        graph_inner_glow = RoundedRectangle(
            corner_radius=0.14,
            width=7.0, height=5.0,
            fill_color="#000000",
            fill_opacity=0.95,
            stroke_color="#05141F",
            stroke_width=0.05,
        )

        plane1 = NumberPlane(
            x_range=[0, 20, 2],
            y_range=[50, 65, 2],
            x_length=5.8,
            y_length=3.6,
            background_line_style={
                "stroke_color":BLUE_D,
                "stroke_width": 1.5,
                "stroke_opacity": 0.4,
            },
            axis_config={
                "include_numbers": True,
                "color": "#FCFCFC",
                "font_size": 16,
                "decimal_number_config": {
                    "color": "#B8DEF5",
                },
            },
            tips=False,
        )
        plane1.next_to(heading2, DOWN, buff=0.8)

        # Position bg panels behind the plane
        graph_bg.move_to(plane1.get_center())
        graph_inner_glow.move_to(plane1.get_center())

        # Ticker label top-left of graph
        ticker_label = Text("NASDAQ: DEMO", font_size=13, color="#00D4FF", weight=BOLD)
        ticker_label.move_to(graph_bg.get_corner(UL) + RIGHT * 1.1 + DOWN * 0.28)

        live_dot = Dot(radius=0.07, color="#FF0000")
        live_dot.next_to(ticker_label, LEFT, buff=0.12)

        live_text = Text("LIVE", font_size=11, color="#FF0000", weight=BOLD)
        live_text.next_to(live_dot, LEFT, buff=0.08)

        # Price display top-right
        price_display = Text("$57.84", font_size=18, color="#FFFFFF", weight=BOLD)
        price_display.move_to(graph_bg.get_corner(UR) + LEFT * 0.9 + DOWN * 0.28)

        price_change = Text("▲ +2.34%", font_size=13, color="#00FF15", weight=BOLD)
        price_change.next_to(price_display, DOWN, buff=0.06)

        # Axis labels — cleaner, premium styled
        x_label1 = Text("TIME (DAYS)", font_size=13, color="#F9F9F9", weight=BOLD)
        x_label1.next_to(plane1.x_axis, DOWN, buff=0.32)

        y_label1 = Text("PRICE ($)", font_size=13, color="#F2F2F3", weight=BOLD)
        y_label1.next_to(plane1.y_axis, LEFT, buff=0.28)
        y_label1.rotate(PI / 2)

        # Generate stock data
        np.random.seed(42)
        base_trend1 = np.linspace(0, 1.5, 20)
        noise1 = np.array([0, 0.1, -0.05, -0.15, 0.2, 0.1, -0.1, -0.05, 0.08, 0.25,
                           0, -0.3, -0.5, -0.2, -0.05, 0.4, -0.2, -0.8, -0.2, 0.1])
        y_vals1 = 55 + base_trend1 + np.cumsum(noise1) * 0.3
        x_vals1 = np.arange(20)

        # Shadow/glow line (slightly thicker, darker — rendered first)
        graph_glow1 = plane1.plot_line_graph(
            x_values=x_vals1, y_values=y_vals1,
            line_color="#004422",
            add_vertex_dots=False,
            stroke_width=10,
        )
        graph_glow1.set_stroke(opacity=0.45)

        # Main line — bright cyan-green gradient feel
        graph_green1 = plane1.plot_line_graph(
            x_values=x_vals1, y_values=y_vals1,
            line_color=PURE_GREEN,
            add_vertex_dots=False,
            stroke_width=3.5,
        )

        # Accent dots at key turning points (peaks/troughs) for that Bloomberg look
        key_indices = [4, 9, 12, 15, 17, 19]
        accent_dots = VGroup(*[
            Dot(
                plane1.coords_to_point(x_vals1[i], y_vals1[i]),
                radius=0.07,
                color="#06AFD1",
            ).set_stroke(color="#12D0F1", width=0.5)
            for i in key_indices
        ])

        # Horizontal dashed reference line at mean price
        mean_price = float(np.mean(y_vals1))
        ref_line = DashedLine(
            plane1.coords_to_point(0, mean_price),
            plane1.coords_to_point(19, mean_price),
            color="#FFD700",
            stroke_width=2.9,
            stroke_opacity=0.8,
            dash_length=0.12,
        )
        ref_label = Text("AVG", font_size=12, color="#FFD700",weight=BOLD)
        ref_label.next_to(plane1.coords_to_point(19, mean_price), RIGHT, buff=0.1)

        # Bottom thin volume bars (decorative, adds professional feel)
        vol_heights = [0.05, 0.12, 0.08, 0.15, 0.18, 0.10, 0.07, 0.13,
                       0.09, 0.20, 0.11, 0.16, 0.14, 0.08, 0.06, 0.19,
                       0.12, 0.22, 0.10, 0.08]
        vol_bars = VGroup()
        for i, h in enumerate(vol_heights):
            bar = Rectangle(
                width=0.22, height=h * 1.2,
                fill_color="#103F5F",
                fill_opacity=0.8,
                stroke_width=0,
            )
            bar.move_to(
                plane1.coords_to_point(x_vals1[i], 50) + UP * (h * 0.6 * 0.5)
            )
            vol_bars.add(bar)

        # ── ANIMATIONS (timings unchanged) ──────────────────
        self.play(
            FadeIn(graph_bg),
            FadeIn(graph_inner_glow),
            Create(plane1),
            Write(x_label1),
            Write(y_label1),
            run_time=3,
        )  # 18s

        self.play(
            FadeIn(ticker_label),
            FadeIn(live_dot),
            FadeIn(live_text),
            FadeIn(price_display),
            FadeIn(price_change),
            FadeIn(vol_bars),
            Create(ref_line),
            FadeIn(ref_label),
            run_time=0.8,
        )

        self.play(
            Create(graph_glow1),
            Create(graph_green1),
            run_time=2.2,
        )

        self.play(
            FadeIn(accent_dots, lag_ratio=0.3),
            run_time=0.8,  # total still sums to 3 for graph reveal block
        )
        self.wait(13.2)  # 35s

        graph_group_initial = Group(
            graph_bg, graph_inner_glow,
            plane1, graph_glow1, graph_green1,
            x_label1, y_label1,
            ticker_label, live_dot, live_text,
            price_display, price_change,
            accent_dots, ref_line, ref_label,
            vol_bars,
        )
        self.play(
            graph_group_initial.animate.scale(0.95).to_edge(LEFT, buff=0.5),
            run_time=1,
        )  # 36s

        # 0:36 - 0:43 "when you buy stocks, you are purchasing partial ownership... shares"
        stock_explanation = Paragraph(
            "Buying Stocks","= Buying Partial Ownership","of A  Company AS SHARES",
            font_size=20, color=YELLOW, weight=BOLD, line_spacing=1.0
        )
        stock_explanation2 = Paragraph(
            "You Are Buying a small piece","of that Business",
            font_size=20, color=PURE_CYAN, weight=BOLD, line_spacing=1.0
        )
        stock_explanation.to_edge(RIGHT, buff=0.5)
        stock_explanation2.next_to(stock_explanation, DOWN, buff=0.5)
        self.play(Write(stock_explanation),Write(stock_explanation2), run_time=3)
        self.wait(10)#49s

        # 0:47 - 0:58 "These stock prices rise and fall... depends on expectations"
        self.play(FadeOut(stock_explanation), FadeOut(stock_explanation2),run_time=1)
        self.wait(1)#51s
        tricky=Text("The Mosty Tricky Part is:",font_size=20,color=ORANGE, weight=BOLD)
        tricky.to_edge(RIGHT,buff=0.5)
        self.play(Write(tricky),run_time=2)#53s
        expectation_text = Text(
            "Stock Price depends\nHeavily on\nEXPECTATIONS ",
            font_size=20, color=LIGHT_PINK, weight=BOLD, line_spacing=0.6,
        )
        expectation_subtext = Text(
            "Stock Price Depends Not on \nwhether a company is\nprofitable or not",
            font_size=18, color=WHITE, line_spacing=0.6,weight=BOLD
        )
        expectation_subtext.next_to(tricky, DOWN, buff=0.5)
        expectation_text.next_to(expectation_subtext, DOWN, buff=0.5)
        self.play(Write(expectation_subtext), run_time=2)
        self.wait(1)
        self.play(Write(expectation_text), run_time=1.5)
        self.wait(2.7)#59.7

        # 1:00 - 1:08 "A company could be posting losses... stock price climbs"
        example1 = Text(
            "Company reports a LOSS\nbut loss was SMALLER than expected\n→ Stock Price CLIMBS",
            font_size=18, weight=BOLD, line_spacing=1,
            t2c={
                "LOSS": RED,
                "SMALLER than expected": YELLOW,
                "Stock Price CLIMBS": PURE_GREEN,
            }
        )
        example1.to_edge(RIGHT,buff=0.5)
        self.play(
            FadeOut(expectation_text), 
            FadeOut(expectation_subtext), 
            FadeOut(tricky), 
            run_time=0.3
        )#1s
        self.play(Write(example1), run_time=2)#1:2
        self.wait(5)#1:8

        # 1:08 - 1:15 "Or a company could be thriving... could not meet its expectations"
        example2 = Text(
            "Company posts PROFITS\nbut profits LOWER than expected\n→ Stock Price DROPS",
            font_size=18, weight=BOLD, line_spacing=1,
            t2c={
                "PROFITS": PURE_GREEN,
                "LOWER than expected": YELLOW,
                "Stock Price DROPS": RED,
            }
        )
        example2.next_to(example1, DOWN, buff=0.5)
        self.play(Write(example2), run_time=1)#1:9
        self.wait(6)#1:15s

        # 1:15 - 1:22 "That's what makes the stock price... unpredictable"
        unpredictable_text = Text(
            "This makes the  Stock Market\nINHERENTLY  RISKY  &\nUNPREDICTABLE",
            font_size=18, color=YELLOW, weight=BOLD, line_spacing=0.6,
        )
        unpredictable_text.to_edge(RIGHT,buff=0.5)
        self.play(FadeOut(example1),FadeOut(example2), run_time=0.2)#1:15.2s    
        self.play(Write(unpredictable_text), run_time=0.8)#1:16
        self.wait(6)#1:22s

        # 1:22 - 1:25 "It's often called a risk market for exactly this reason"
        risk_text = Text("Thus Often  Called a\n   RISK MARKET", font_size=18, color=PINK, weight=BOLD)
        risk_text.next_to(unpredictable_text, DOWN, buff=0.5)
        self.play(Write(risk_text), run_time=1)#1:23
        self.wait(2)#1:25s

        # 1:27 - 1:32 "Let me show what this looks like with the census graph"
        # FADE OUT first graph and all text, BRING IN second graph
        self.play(
            FadeOut(graph_group_initial),
            FadeOut(unpredictable_text), 
            FadeOut(risk_text),
            run_time=1
        )#1:26.5s

        # Bring back the graph
        self.play(Create(plane), Write(x_label), Write(y_label), run_time=0.5)
        self.play(Create(graph_green), run_time=2)#1:29.5s

        # 1:32 - 1:39 "At day 10, the stock price... was 56.46"
        self.play(FadeIn(point1), FadeIn(point1_glow), run_time=1)
        self.play(GrowArrow(arrow_up), run_time=1.5)
        self.play(Write(point1Text), run_time=1.5)
        self.wait(3.5)#1:37s

        # 1:39 - 1:46 "Let's say you decide to buy one stock at this price"
        self.play(Write(buy_label), run_time=1.5)
        self.wait(7.41)#1:45.91

        # 1:46 - 1:49 "Now day 11 arrives and the price drops"
        self.play(FadeOut(point1_glow),Create(graph_red1), run_time=0.5)#1:46.41
        self.play(FadeIn(point_day11), GrowArrow(arrow_down1), run_time=0.5)
        self.play(Write(day11Text), run_time=0.5)
        self.play(Write(sell_loss_label1), run_time=0.5)
        self.wait(1.09)#1:49s

        # 1:49 - 1:54s "Day 12 comes around, you check again, it dropped further"
        self.play(FadeOut(sell_loss_label1), FadeOut(day11Text), FadeOut(arrow_down1), run_time=0.49)#1:49.49s
        self.play(Create(graph_red2), run_time=1)
        self.play(FadeIn(point_day12), GrowArrow(arrow_down2), run_time=0.5)
        self.play(Write(day12Text), run_time=0.5)
        self.play(Write(sell_loss_label2), run_time=1)
        self.wait(1.51)#1:54s

        # 1:54 - 2:02 "At this point you are on the verge... you haven't actually lost anything yet"
        self.play(Create(graph_red3), run_time=1)
        self.wait(9.6)#2:2.6s
        no_loss_text = Text(
            "Loss / Profit is REAL\nWhen you SELL your stock!",
            font_size=18, color=YELLOW, weight=BOLD, line_spacing=0.6
        )
        no_loss_text.to_edge(RIGHT,buff=0.5)
        self.play(Write(no_loss_text), run_time=2)
        self.wait(3.1)#2:7.7s

        # 2:07 - 2:17 "Now imagine the fear... I might lose even more"
        fear_text = Text(
            "BUT THE FEAR: Price falling\nfor 2 straight days...\n SHOULD I SELL MY STOCKS?",
            font_size=18, color=RED, weight=BOLD, line_spacing=0.6
        )
        fear_text.next_to(no_loss_text, DOWN, buff=0.5)
        self.play(Write(fear_text), run_time=2)#2:07
        self.wait(11)#2:2

        # 2:17 - 2:29 "So you decide to sell... that gap is actually the realized loss"
        self.play(FadeOut(no_loss_text), FadeOut(fear_text), run_time=1)#2:21.7
        realized_loss = Text(
            "Now as You are SELLING at \nlower price = REALIZED  LOSS",
            font_size=18, color=RED, weight=BOLD, line_spacing=0.6
        )
        realized_loss.to_edge(RIGHT, buff=0.3)
        self.play(Write(realized_loss), run_time=2)
        self.wait(6.3)#2:30s

        # 2:30 - 2:38 "Now let's read the scenario... hold on with his stocks"
        self.play(FadeOut(realized_loss), run_time=0.5)#2:30.5s
        self.play(
            FadeOut(point_day11), FadeOut(point_day12),
            FadeOut(arrow_down2), FadeOut(day12Text),
            FadeOut(sell_loss_label2), run_time=1.5
        )#2:32s
        self.wait(6.5)#2:38.5s
        # 2:38 - 2:49 "And at day 15, the price climbs to 56.92... verge of profit"
        self.play(Create(graph_blue), run_time=2)#2:40.5s
        self.wait(1)
        self.play(FadeIn(point2), GrowArrow(arrow_up2), run_time=1)
        self.play(Write(point2Text), run_time=1)
        self.wait(2)
        self.play(Write(profit_label), run_time=1.5)
        self.wait(2.5)#2:49.5s

        # 2:49 - 3:02 "But even here... his profit might increase"
        decision_text = Text(
            "Now Also This Investor has to Make a \n TOUGH DECISION:\nSell his stock now & lock profit?\nOR\nHold for more gain?",
            font_size=14, color=YELLOW, weight=BOLD, line_spacing=0.6,
        )
        decision_text.to_edge(RIGHT, buff=0.3)
        self.play(Write(decision_text), run_time=2)#2:51.5s
        self.wait(10.5)#3:2s

        # 3:03 - 3:10 "So if he sells at day 15... he walks away with the profit"
        self.play(FadeOut(decision_text), run_time=0.5)
        profit_final = Text(
            "Still If he  SELLS  at Day 15\n= WALKS AWAY WITH \nPROFIT",
            font_size=18, color=PURE_GREEN, weight=BOLD, line_spacing=0.6,
        )
        profit_final.to_edge(RIGHT, buff=0.5)
        self.play(Write(profit_final), run_time=3)
        self.wait(5)#3:10.5s

        # 3:10 - 3:26 "Now I know what you might be thinking... thousands of shares, sometimes millions"
        self.play(FadeOut(profit_final), run_time=0.5)#3:11
        bulk_text = Text(
            "The Profit Here = 0.46\n Less Than a Unit",
            font_size=18, color=YELLOW, weight=BOLD, line_spacing=0.6,
        )
        bulk_text.to_edge(RIGHT,buff=0.4)
        bulk_text2 = Text(
            "Does it even Matter!!",
            font_size=16, color=PURE_CYAN, weight=BOLD, line_spacing=0.6,
        )
        bulk_text2.next_to(bulk_text,DOWN,buff=0.5)
        self.play(Write(bulk_text), run_time=2)
        self.play(Write(bulk_text2), run_time=2)
        self.wait(2)#3:17

        # 3:26 - 3:31 "So price difference that looks tiny... enormous profit or loss"
        self.play(FadeOut(bulk_text),FadeOut(bulk_text2), run_time=0.5)#3:17.5
        
        stakes_text = Text(
            "These Investors Buys:\n ( THOUSANDS / MILLIONS )\n of Stocks",
            font_size=18, color=ORANGE, weight=BOLD, line_spacing=0.6,
        )
        stakes_text.to_edge(RIGHT, buff=0.4)
        Total_text = Text(
            "Total = 0.46 Millions",
            font_size=18, color=PINK, weight=BOLD, line_spacing=0.6,
        )
        Total_text.next_to(stakes_text,DOWN,buff=0.5)
        Total_text2 = Text(
            "Thus it changes to \na Very High Stakes",
            font_size=18, color=PURE_GREEN, weight=BOLD, line_spacing=0.6,
        )
        Total_text2.next_to(Total_text,DOWN,buff=0.5)
        self.play(Write(stakes_text),Write(Total_text), run_time=2)#3:19.5s
        self.wait(12)#3:31.5
        self.play(Write(Total_text2),run_time=2)
        self.wait(5.5)#3:39

        # 3:31 - 3:49 "And as I said... navigate this uncertainty and make profit"
        self.play(FadeOut(stakes_text),FadeOut(Total_text),FadeOut(Total_text2), run_time=0.5)#3:39.5
        
        # Move graph to left
        graph_group = VGroup(
            plane, graph_green, graph_red1, graph_red2, graph_red3, graph_blue, graph_gray,
            point1, point2, point1Text, point2Text,
            arrow_up, arrow_up2, buy_label, profit_label, x_label, y_label
        )
        self.play(graph_group.animate.scale(0.9).to_edge(LEFT), run_time=0.5)#3:40
        
        org_text = Text(
            "Many Organisation's  Business  Is:",
            font_size=16, color=PURE_CYAN, weight=BOLD, line_spacing=1.2
        )
        org_text2 = Text(
            "Investing  In  Stock Market\nExplore the Uncertainty of Stock Market.",
            font_size=16, color=WHITE, weight=BOLD, line_spacing=1.2
        )
        org_text.to_edge(RIGHT, buff=0.5)
        org_text2.next_to(org_text,DOWN,buff=0.5)
        self.play(Write(org_text),Write(org_text2), run_time=2)#3:42
        self.wait(6.5)#3:48.5

        # Clear for CEO scene
        self.clear()#3:48.5

        # ═══════════════════════════════════════════════════════
        #  PART 2: CEO & EXPERTS
        #  Voiceover: 3:49 - 5:06
        # ═══════════════════════════════════════════════════════

        # 4:02 - 4:09 "Now, because his entire business revolves around this risk..."
        heading = Text("Multiplicative Weight", gradient=(BLUE, GREEN),font_size=40,weight=BOLD)
        heading.to_edge(UP)
        self.play(Write(heading), run_time=1)
        self.wait(0.5)#3:49
        ceo_heading = Text("CEO OF INVESTING COMPANY A", font_size=22, weight=BOLD)
        ceo_heading.next_to(heading,DOWN,buff=0.5)
        self.play(Write(ceo_heading),run_time=2)#3:51

        # CEO face
        face = Circle(radius=1, color=BLUE, fill_opacity=1)
        left_eye = Circle(radius=0.1, color=WHITE, fill_opacity=1)
        right_eye = Circle(radius=0.1, color=WHITE, fill_opacity=1)
        left_eye.move_to(face.get_center() + LEFT * 0.4 + UP * 0.2)
        right_eye.move_to(face.get_center() + RIGHT * 0.4 + UP * 0.2)
        left_pupil = Circle(radius=0.06, color=BLACK, fill_opacity=1)
        right_pupil = Circle(radius=0.06, color=BLACK, fill_opacity=1)
        left_pupil.move_to(left_eye.get_center())
        right_pupil.move_to(right_eye.get_center())
        mouth = Arc(radius=0.2, start_angle=PI, angle=PI, color=BLACK, stroke_width=3)
        mouth.move_to(face.get_center() + DOWN * 0.3)

        ceo_character = VGroup(face, left_eye, right_eye, left_pupil, right_pupil, mouth)
        ceo_character.next_to(ceo_heading, DOWN, buff=0.5)
        self.play(FadeIn(ceo_character), run_time=1.5)
        self.wait(2.5)#3:55s

        wrong_decision = Paragraph("His Entire Business is on ","Predicting Stock Market Well", font_size=20, color=ORANGE, weight=BOLD,alignment="center")
        wrong_decision.next_to(ceo_character, DOWN, buff=0.8)
        self.play(Write(wrong_decision), run_time=1.5)
        self.wait(6)

        # 4:09 - 4:14 "And to minimize that risk, he hires five experts"
        self.play(FadeOut(wrong_decision), run_time=0.5)#4:3s
        hire_text = Paragraph("For Him:","Wrong Decision Is Extremely Costly", font_size=20, color=ORANGE, weight=BOLD,alignment="center")
        hire_text.next_to(ceo_character, DOWN, buff=0.5)
        hire_text2 = Text("So Hires 5 Experts", font_size=20, color=PURE_GREEN, weight=BOLD)
        hire_text2.next_to(hire_text, DOWN, buff=0.5)
        self.play(Write(hire_text), run_time=2)
        self.wait(4)#4:9s
        self.play(Write(hire_text2), run_time=1)
        # Move CEO to left
        ceo_group = VGroup(ceo_character, ceo_heading,hire_text,hire_text2)
        self.play(
            ceo_group.animate.scale(0.8).to_edge(LEFT, buff=0.5),
            run_time=1.5
        )#4:11.5s

        # 4:20 - 4:29 Create 5 experts
        expert_colors = [BLUE, TEAL, PURE_GREEN, ORANGE, PINK]
        experts = VGroup()
        expert_labels = VGroup()

        for i in range(5):
            exp_face = Circle(radius=0.55, color=expert_colors[i], fill_opacity=1)
            exp_left_eye = Circle(radius=0.07, color=WHITE, fill_opacity=1)
            exp_right_eye = Circle(radius=0.07, color=WHITE, fill_opacity=1)
            exp_left_eye.move_to(exp_face.get_center() + LEFT * 0.18 + UP * 0.10)
            exp_right_eye.move_to(exp_face.get_center() + RIGHT * 0.18 + UP * 0.10)
            exp_left_pupil = Circle(radius=0.04, color=BLACK, fill_opacity=1)
            exp_right_pupil = Circle(radius=0.04, color=BLACK, fill_opacity=1)
            exp_left_pupil.move_to(exp_left_eye.get_center())
            exp_right_pupil.move_to(exp_right_eye.get_center())
            exp_mouth = Arc(radius=0.12, start_angle=PI, angle=PI, color=BLACK, stroke_width=1.5)
            exp_mouth.move_to(exp_face.get_center() + DOWN * 0.15)

            expert = VGroup(exp_face, exp_left_eye, exp_right_eye, exp_left_pupil, exp_right_pupil, exp_mouth)
            experts.add(expert)
            label = Text(f"Expert {i + 1}", font_size=13, color=WHITE,weight=BOLD)
            expert_labels.add(label)

        experts.arrange(RIGHT, buff=0.5)
        experts.next_to(ceo_group, RIGHT, buff=1.5)
        experts.set_y(2)

        for i in range(5):
            expert_labels[i].next_to(experts[i], DOWN, buff=0.12)

        for i in range(5):#2.5s
            self.play(FadeIn(experts[i]), Write(expert_labels[i]), run_time=0.4)
            self.wait(0.1)#4:14s
        self.wait(1)#4.15s
        # 4:14 - 4:20 "But there's a problem. He does not know which experts are actually good"
        problem_text = Text(
            "PROBLEM: Don't know\nwhich experts are RELIABLE",
            font_size=16, color=RED, weight=BOLD, line_spacing=0.6,
        )
        problem_text.next_to(experts, DOWN, buff=0.8)
        self.play(Write(problem_text), run_time=2)
        self.wait(2.5)#4:19.5s
        self.play(FadeOut(problem_text), run_time=0.5)#4:20s
        # Algorithm description
        algo_need = Text(
            "Needs an Algorithm that:",
            font_size=18, color=YELLOW, weight=BOLD, line_spacing=0.6,
        )
        algo_need.next_to(experts, DOWN, buff=0.8)
        algo_need2 = Text(
            "Gives MORE weight to  RELIABLE  experts",
            font_size=14, color=PURE_CYAN, weight=BOLD, line_spacing=1,
        )
        algo_need2.next_to(algo_need, DOWN, buff=0.5)
        algo_need3 = Text(
            "LESS weight to those who keep getting it  WRONG",
            font_size=14, color=PINK, weight=BOLD, line_spacing=0.6,
        )
        algo_need3.next_to(algo_need2, DOWN, buff=0.5)
        self.play(Write(algo_need),run_time=1)
        self.play(Write(algo_need2),run_time=1)
        self.play(Write(algo_need3),run_time=1)#4:23s
        self.wait(6)#4:29s

        # 4:29 - 4:41 "Think about it like this..."
        self.play(FadeOut(algo_need),FadeOut(algo_need2),FadeOut(algo_need3), run_time=0.5)#4:29.5
        analogy_text = Text(
            "Whose Advide You Will Trust More?\n→ Brilliant Adviser \nOr Unreliable One ?",
            font_size=16, color=YELLOW, weight=BOLD, line_spacing=0.9,
        )
        analogy_text.next_to(experts, DOWN, buff=0.8)
        analogy_text2 = Text(
            "Your Brain Will Trust the One\n Who previously Gave More no of Correct Advice",
            font_size=16, color=PINK, weight=BOLD, line_spacing=0.9,
        )
        analogy_text2.next_to(analogy_text, DOWN, buff=0.5)
        self.play(Write(analogy_text), run_time=1)
        self.play(Write(analogy_text2), run_time=1)#4:31.5
        self.wait(9.5)#4:41s

        # 4:41 - 4:47 "It's basically human psychology..."
        psychology_text = Text("Its Human Psychology And we Applied it in this \nAlgorithm Design", font_size=16, color=PURE_GREEN, weight=BOLD)
        psychology_text.next_to(analogy_text2, DOWN, buff=0.5)
        self.play(Write(psychology_text), run_time=2)#4:43s
        self.wait(3.5)#4:46.5s

        # 4:47 - 4:55 "The algorithm needs to prioritize..."
        self.play(FadeOut(psychology_text),FadeOut(analogy_text),FadeOut(analogy_text2), run_time=0.5)#4:47s
        priority_text = Text(
            "Algorithm: Prioritize STRONG experts\nDownplay MISTAKE-PRONE experts",
            font_size=16, color=YELLOW, weight=BOLD, line_spacing=0.6,
        )
        priority_text.next_to(experts, DOWN, buff=0.7)
        self.play(Write(priority_text), run_time=2)#4:49s
        self.wait(10)#4:59s

        # 4:55 - 4:59 "That's exactly where the multiplicative algorithm comes in"
        self.play(FadeOut(priority_text), run_time=0.5)#4:59.5s
        self.wait(1.5)#5.1s
        weight_factor = Text("Weight = Deciding Factor", font_size=20, color=YELLOW, weight=BOLD)
        weight_factor.next_to(experts, DOWN, buff=0.9)
        weight_box = SurroundingRectangle(weight_factor, color=YELLOW, buff=0.3, corner_radius=0.1)
        self.play(Write(weight_factor), Create(weight_box), run_time=2)#5.3s
        self.play(
            weight_factor.animate.scale(1.1),
            weight_box.animate.scale(1.1),
            rate_func=there_and_back, run_time=1
        )
        self.wait(7)#5:11s
        weight_means = Text("Weight = Belief / Confidence The CEO Places On that\n Expert", font_size=18, color=PINK, weight=BOLD)
        weight_means.next_to(weight_box, DOWN, buff=0.5)
        self.play(Write(weight_means), run_time=2)#5:13s
        self.wait(4.5)#5:17.5s
        weight_reduce = Text("Everytime an Expert makes a Mistake:", font_size=18, color=WHITE, weight=BOLD)
        weight_reduce.next_to(weight_means, DOWN, buff=0.5)
        weight_reduce2 = Paragraph("The Algorithm Reduces Their Weight:","Next time Their Opnion has less influence", font_size=16, color=ORANGE, weight=BOLD,alignment="center", line_spacing=0.5)
        weight_reduce2.next_to(weight_reduce, DOWN, buff=0.5)
        self.play(Write(weight_reduce), run_time=2)#5:19s
        self.play(Write(weight_reduce2), run_time=2)#5:21.5s
        self.wait(8)#5:29.5s
        # Clear for Teacher scene
        self.clear()
        S_COLORS = [BLUE, TEAL, PURE_GREEN, ORANGE, PINK]
        S_NAMES = ["S1", "S2", "S3", "S4", "S5"]
        BAR_W = 0.45
        BAR_MAX_H = 1.4
        BOX_H = 1.5
        SPACING = 1.6

        ROUNDS = [
            [1, 0, 1, 0, 1],
            [0, 1, 1, 1, 0],
            [1, 1, 1, 0, 0],
        ]
        TEACHER_ANS = [1, 1, 1]

        heading = Text("Who is the TEACHER'S FAVOURITE?", font_size=28, weight=BOLD)
        heading.set_color_by_gradient(BLUE, GREEN)
        heading.to_edge(UP, buff=0.28)
        self.play(Write(heading),run_time=0.5)#5:30s

        teacher = make_face(RED)
        teacher.scale(1.0)
        teacher.move_to(LEFT * 5.8 + UP * 1.2)
        t_lbl = Text("TEACHER", font_size=13, color=WHITE, weight=BOLD)
        t_lbl.next_to(teacher, DOWN, buff=0.1)
        self.play(FadeIn(teacher), Write(t_lbl), run_time=0.5)  # was 1  → 5:30.5

        # Students
        start_x = -1.8
        col_xs = [start_x + i * SPACING for i in range(5)]
        face_y = 2.2

        faces = VGroup()
        name_mobs = VGroup()
        for i in range(5):
            f = make_face(S_COLORS[i])
            f.scale(0.52)
            f.move_to([col_xs[i], face_y, 0])
            faces.add(f)
            n = Text(S_NAMES[i], font_size=13, color=WHITE, weight=BOLD)
            n.move_to([col_xs[i], face_y - 0.68, 0])
            name_mobs.add(n)

        self.play(
            FadeIn(faces, lag_ratio=0.12),
            FadeIn(name_mobs, lag_ratio=0.12),
            run_time=0.7                        # was 1.5  → 5:31.2
        )
        # removed wait(0.5)

        # Belief bars
        bar_top_y    = face_y - 1.05
        bar_centre_y = bar_top_y - BOX_H / 2

        border_mobs = []
        fill_mobs   = []
        pct_mobs    = []

        for i in range(5):
            border = RoundedRectangle(
                corner_radius=0.08, width=BAR_W, height=BOX_H,
                stroke_color=WHITE, stroke_width=1.8, fill_opacity=0
            )
            border.move_to([col_xs[i], bar_centre_y, 0])
            border_mobs.append(border)

            fill = Rectangle(
                width=BAR_W - 0.10, height=0.001,
                fill_color=S_COLORS[i], fill_opacity=1, stroke_width=0
            )
            fill.align_to(border, DOWN)
            fill.shift(UP * 0.05)
            fill.set_x(col_xs[i])
            fill_mobs.append(fill)

            pct = Text("0%", font_size=11, color=WHITE, weight=BOLD)
            pct.move_to([col_xs[i], bar_centre_y - BOX_H / 2 - 0.22, 0])
            pct_mobs.append(pct)

        self.play(FadeIn(VGroup(*border_mobs)), run_time=0.4)   # was default 1.0  → 5:31.6
        self.play(
            FadeIn(VGroup(*fill_mobs)),
            FadeIn(VGroup(*pct_mobs)),
            run_time=0.5                        # was 2.0  → 5:32.1
        )
        # removed wait(0.5)

        # Answer row
        Y_ANS_ROW = bar_centre_y - BOX_H / 2 - 0.60
        ROW_LBL_X = col_xs[0] - 0.85

        ans_row_lbl = Text("Answers:", font_size=12, color=WHITE, weight=BOLD)
        ans_row_lbl.move_to([ROW_LBL_X, Y_ANS_ROW, 0])
        self.play(Write(ans_row_lbl), run_time=0.3)            
        # removed wait(0.5)

        # ── Rounds iteration ─────────────────────────────────
        # Budget remaining: 5:43.84 - 5:32.4 - 0.84 (badge) = 10.6s for 5 rounds = 2.12s each
        correct_counts = [0] * 5
        total_rounds   = len(ROUNDS)
        round_lbl_mob  = None
        ans_cell_mobs  = [None] * 5

        for r_idx, answers in enumerate(ROUNDS):
            new_rl = Text(
                f"Round  {r_idx + 1}  /  {total_rounds}",
                font_size=15, color=YELLOW, weight=BOLD
            )
            new_rl.to_edge(UP, buff=0.28).shift(DOWN * 0.5)
            new_rl.set_x(1.2)

            if round_lbl_mob is None:
                self.play(Write(new_rl), run_time=0.3)          # was 0.5
            else:
                self.play(ReplacementTransform(round_lbl_mob, new_rl), run_time=0.3)  # was 0.5
            round_lbl_mob = new_rl
            # removed wait(0.5)

            new_ans_cells = []
            for i in range(5):
                is_correct = (answers[i] == TEACHER_ANS[r_idx])
                bg_color   = PURE_GREEN if is_correct else RED
                num_str    = str(answers[i])

                cell_bg = RoundedRectangle(
                    corner_radius=0.09, width=0.36, height=0.28,
                    fill_color=bg_color, fill_opacity=1, stroke_width=0
                )
                cell_bg.move_to([col_xs[i], Y_ANS_ROW, 0])
                cell_txt = Text(num_str, font_size=14, color=WHITE, weight=BOLD)
                cell_txt.move_to(cell_bg.get_center())
                new_ans_cells.append(VGroup(cell_bg, cell_txt))

            if ans_cell_mobs[0] is None:
                self.play(
                    *[FadeIn(new_ans_cells[i]) for i in range(5)],
                    lag_ratio=0.12, run_time=0.3               # was 0.5
                )
            else:
                self.play(
                    *[ReplacementTransform(ans_cell_mobs[i], new_ans_cells[i]) for i in range(5)],
                    run_time=0.3                               # was 0.5
                )
            ans_cell_mobs = new_ans_cells

            correct_flashes = []
            wrong_flashes   = []
            for i in range(5):
                is_correct = (answers[i] == TEACHER_ANS[r_idx])
                if is_correct:
                    correct_flashes.append(
                        Flash(ans_cell_mobs[i], color=PURE_GREEN, flash_radius=0.22,
                              line_length=0.09, num_lines=8, run_time=0.40)
                    )
                else:
                    wrong_flashes.append(
                        Flash(ans_cell_mobs[i], color=RED, flash_radius=0.22,
                              line_length=0.09, num_lines=8, run_time=0.40)
                    )

            if correct_flashes or wrong_flashes:
                self.play(*(correct_flashes + wrong_flashes), run_time=0.5)  # was 2.0
            # removed wait(0.5)

            for i in range(5):
                if answers[i] == TEACHER_ANS[r_idx]:
                    correct_counts[i] += 1

            bar_anims = []
            pct_anims = []
            for i in range(5):
                new_pct = correct_counts[i] / total_rounds
                new_h   = max(0.001, BAR_MAX_H * new_pct)

                new_fill = Rectangle(
                    width=BAR_W - 0.10, height=new_h,
                    fill_color=S_COLORS[i], fill_opacity=1, stroke_width=0
                )
                new_fill.align_to(border_mobs[i], DOWN)
                new_fill.shift(UP * 0.05)
                new_fill.set_x(col_xs[i])
                bar_anims.append(Transform(fill_mobs[i], new_fill))

                pct_str = f"{int(round(new_pct * 100))}%"
                new_pct_mob = Text(pct_str, font_size=11, color=WHITE, weight=BOLD)
                new_pct_mob.move_to([col_xs[i], bar_centre_y - BOX_H / 2 - 0.22, 0])
                pct_anims.append(Transform(pct_mobs[i], new_pct_mob))

            self.play(*bar_anims, *pct_anims, run_time=0.7)     # was 2.0
            # removed wait(0.8) that was between rounds

        # Favourite badge — run_time=0.84 unchanged, exits at ≈ 5:43.84
        fav_txt = Text("TEACHER'S \nFAVOURITE!", font_size=14, color=YELLOW, weight=BOLD)
        fav_bg  = RoundedRectangle(
            corner_radius=0.12,
            width=fav_txt.width + 0.4, height=fav_txt.height + 0.25,
            fill_color="#11111E", fill_opacity=1,
            stroke_color=YELLOW, stroke_width=2
        )
        fav_bg.move_to([col_xs[4] + BAR_W / 2 + fav_bg.width / 2 + 0.35, bar_centre_y, 0])
        fav_txt.move_to(fav_bg.get_center())
        arr = Arrow(
            fav_bg.get_left(), [col_xs[2] + BAR_W / 2, bar_centre_y, 0],
            color=YELLOW, buff=0.05, stroke_width=2,
            max_tip_length_to_length_ratio=0.18
        )
        self.play(FadeIn(fav_bg), Write(fav_txt), Create(arr), run_time=0.84)  # 5:39.5
        self.wait(4.3) #5:43.8
        self.wait(1)
        caption = Text(
            "More correct answers  →  higher belief →  So the Answer By that Student is Considered The Best",
            font_size=18, color=GOLD_A, weight=BOLD
        )
        caption.to_edge(DOWN, buff=2.3)
        self.play(Write(caption),run_time=2)#5:45.84
        self.wait(4.16)#5:50

        belief_note = Text(
            "But in Algorithm: We REDUCE weight for MISTAKES\n(Not increase for correct)",
            font_size=18, color=RED, weight=BOLD, line_spacing=1.1
        )
        belief_note.next_to(caption, DOWN, buff=0.6)
        self.play(Write(belief_note),run_time=2)#5:52
        self.wait(11)#6:03

        # ═══════════════════════════════════════════════════════
        #  PART 4: TERMINOLOGIES
        #  Voiceover: 6:03 - 8:41
        # ═══════════════════════════════════════════════════════
        self.clear()

        term_heading = Text("Terminologies used in the Algorithm", font_size=28, weight=BOLD)
        term_heading.set_color_by_gradient(BLUE, GREEN)
        term_heading.to_edge(UP, buff=0.3)
        self.play(Write(term_heading),run_time=3)
        self.wait(4)#6:10

        # Prediction
        pred_label = Text("1. Prediction (", font_size=22, color=PINK, weight=BOLD)
        pred_symbol = MathTex(r"\boldsymbol{q_i^{(t)}}", font_size=30, color=YELLOW)
        pred_close = Paragraph(") : Prediction by Individual Experts (i)","during the (t)th iteration.",
                          font_size=16, color=WHITE, weight=BOLD,alignment="center", line_spacing=0.5)
        pred_label_group = VGroup(pred_label, pred_symbol, pred_close).arrange(RIGHT, buff=0.1)
        pred_label_group.next_to(term_heading, DOWN, buff=0.4).align_to(term_heading, LEFT).shift(LEFT * 0.2)
        self.play(Write(pred_label_group), run_time=0.5)
        self.wait(1.5)

        step_arrow_pred = Arrow(
            pred_symbol.get_bottom(), pred_symbol.get_bottom() + DOWN * 0.6,
            color=WHITE, buff=0.1, stroke_width=2
        )
        h_line_pred = Line(
            step_arrow_pred.get_end() + LEFT * 3.0, step_arrow_pred.get_end() + RIGHT * 3.0,
            color=WHITE, stroke_width=1
        )
        branch_left = Text("if q_i = 0 : Don't buy  stock today", font_size=18, color=RED, weight=BOLD)
        branch_right = Text("if q_i = 1 : Buy the stock today", font_size=18, color=PURE_GREEN, weight=BOLD)
        branch_left.next_to(step_arrow_pred.get_end(), DOWN, buff=0.3).shift(LEFT * 1.5)
        branch_right.next_to(step_arrow_pred.get_end(), DOWN, buff=0.3).shift(RIGHT * 3)
        self.play(GrowArrow(step_arrow_pred), Create(h_line_pred), run_time=1)
        self.play(Write(branch_left), Write(branch_right), run_time=0.5)
        self.wait(23.5) #6:38

        # Outcome
        outcome_label = Text("2. Outcome (", font_size=22, color=PINK, weight=BOLD)
        outcome_symbol = MathTex(r"\boldsymbol{O^{(t)}}", font_size=30, color=YELLOW)
        outcome_close = Text(") : Result / Sensex Status the Next day.", font_size=16, color=WHITE, weight=BOLD)
        outcome_label_group = VGroup(outcome_label, outcome_symbol, outcome_close).arrange(RIGHT, buff=0.1)
        outcome_label_group.next_to(branch_left, DOWN, buff=0.5).align_to(pred_label_group, LEFT)
        self.play(Write(outcome_label_group), run_time=0.5)

        step_arrow_outcome = Arrow(
            outcome_symbol.get_bottom(), outcome_symbol.get_bottom() + DOWN * 0.6,
            color=WHITE, buff=0.1, stroke_width=2
        )
        h_line_outcome = Line(
            step_arrow_outcome.get_end() + LEFT * 3.5, step_arrow_outcome.get_end() + RIGHT * 3.5,
            color=WHITE, stroke_width=1
        )
        
      # ── LEFT BRANCH: O = 1, Sensex Rose ────────────────
        branch_o_left = Text("if O = 1 : The Sensex Rose", font_size=18, color=PURE_GREEN, weight=BOLD)
        branch_o_left.next_to(step_arrow_outcome.get_end(), DOWN, buff=0.3).shift(LEFT * 1.5)

        # ── RIGHT BRANCH: O = 0, Sensex Fell ───────────────
        branch_o_right = Text("if O = 0 : The Sensex Fell", font_size=18, color=RED, weight=BOLD)
        branch_o_right.next_to(step_arrow_outcome.get_end(), DOWN, buff=0.3).shift(RIGHT * 3)

        # ── SAME BASE STOCK GRAPH for both branches ──────────
        # Realistic zigzag yellow line — identical on both sides
        bx = np.array([0, 1, 2, 3, 4, 5, 6])
        by = np.array([53, 55.5, 54.0, 56.0, 54.5, 55.5, 55.0])
        # Blue dot appears at the LAST point (x=6, y=55) — the "current day"

        # Left graph
        left_graph = NumberPlane(
            x_range=[0, 10, 2], y_range=[48, 62, 2],
            x_length=2.8, y_length=2.0,
            background_line_style={"stroke_color": BLUE_D, "stroke_width": 0.8, "stroke_opacity": 0.5},
            axis_config={"include_numbers": False, "stroke_width": 0.8, "stroke_color": BLUE_D},
        )
        left_graph.next_to(branch_o_left, DOWN, buff=0.4)
        left_x_lbl  = Text("Day",   font_size=10, color=WHITE).next_to(left_graph.x_axis, DOWN, buff=0.05)
        left_y_lbl  = Text("Price", font_size=10, color=WHITE).rotate(PI/2).next_to(left_graph.y_axis, LEFT, buff=0.05)

        # Right graph (same plane settings)
        right_graph = NumberPlane(
            x_range=[0, 10, 2], y_range=[48, 62, 2],
            x_length=2.8, y_length=2.0,
            background_line_style={"stroke_color": BLUE_D, "stroke_width": 0.8, "stroke_opacity": 0.5},
            axis_config={"include_numbers": False, "stroke_width": 0.8, "stroke_color": BLUE_D},
        )
        right_graph.next_to(branch_o_right, DOWN, buff=0.4)
        right_x_lbl = Text("Day",   font_size=10, color=WHITE).next_to(right_graph.x_axis, DOWN, buff=0.05)
        right_y_lbl = Text("Price", font_size=10, color=WHITE).rotate(PI/2).next_to(right_graph.y_axis, LEFT, buff=0.05)

        # ── Base yellow stock lines (same data, both graphs) ──
        yellow_left = left_graph.plot_line_graph(
            x_values=bx, y_values=by,
            line_color=YELLOW, stroke_width=3, add_vertex_dots=False
        )
        yellow_right = right_graph.plot_line_graph(
            x_values=bx, y_values=by,
            line_color=YELLOW, stroke_width=3, add_vertex_dots=False
        )

        # ── Glowing blue dots at current price (x=6, y=55) ───
        l_dot_pt = left_graph.c2p(6, 55.0)
        l_dot      = Dot(l_dot_pt, color=BLUE, radius=0.09)
        l_dot_glow = l_dot.copy().scale(2.2).set_opacity(0.30).set_color(BLUE)

        r_dot_pt = right_graph.c2p(6, 55.0)
        r_dot      = Dot(r_dot_pt, color=BLUE, radius=0.09)
        r_dot_glow = r_dot.copy().scale(2.2).set_opacity(0.30).set_color(BLUE)

        # ── GREEN 3-step rising segments (left graph) ─────────
        # Each segment is one "next day" iteration drawn one at a time
        g_xs = [6.0, 7.0, 8.0, 9.0]
        g_ys = [55.0, 56.8, 58.4, 60.0]
        green_segs = [
            left_graph.plot_line_graph(
                x_values=np.array(g_xs[k:k+2]),
                y_values=np.array(g_ys[k:k+2]),
                line_color=PURE_GREEN, stroke_width=3.5, add_vertex_dots=False
            )
            for k in range(3)
        ]
        green_dots = [
            Dot(left_graph.c2p(g_xs[k+1], g_ys[k+1]),
                color=PURE_GREEN, radius=0.07)
            for k in range(3)
        ]

        ros_label = Text("Next Day:\nSensex ROSE", font_size=10, color=PURE_GREEN, weight=BOLD)
        ros_label.next_to(l_dot, DOWN, buff=0.15)

        # ── RED 3-step falling segments (right graph) ─────────
        r_xs = [6.0, 7.0, 8.0, 9.0]
        r_ys = [55.0, 53.2, 51.5, 49.8]
        red_segs = [
            right_graph.plot_line_graph(
                x_values=np.array(r_xs[k:k+2]),
                y_values=np.array(r_ys[k:k+2]),
                line_color=PURE_RED, stroke_width=3.5, add_vertex_dots=False
            )
            for k in range(3)
        ]
        red_dots = [
            Dot(right_graph.c2p(r_xs[k+1], r_ys[k+1]),
                color=PURE_RED, radius=0.07)
            for k in range(3)
        ]

        fell_label = Text("Next Day:\nSensex FELL", font_size=10, color=RED, weight=BOLD)
        fell_label.next_to(r_dot, DOWN, buff=0.55)

        # ══════════════════════════════════════════════════
        #  ANIMATIONS  — total runtime matches original
        # ══════════════════════════════════════════════════

        # Branch structure arrows + labels  (1 + 1.5 + 0.5 = 3s)
        self.play(GrowArrow(step_arrow_outcome), Create(h_line_outcome), run_time=1)
        self.play(Write(branch_o_left), Write(branch_o_right), run_time=1.5)
        self.wait(0.5)

        # ── LEFT GRAPH ──────────────────────────────────────
        # 1. Show base yellow stock graph  (1.5s)
        self.play(
            Create(left_graph), Write(left_x_lbl), Write(left_y_lbl),
            Create(yellow_left),
            run_time=1.5
        )
        # 2. Blue glowing dot at current price  (0.5s)
        self.play(FadeIn(l_dot), FadeIn(l_dot_glow), run_time=0.5)

        # 3. Three green rising iterations one by one  (3 × 0.4s = 1.2s)
        for seg, dot in zip(green_segs, green_dots):
            self.play(Create(seg), FadeIn(dot), run_time=0.4)

        # 4. Label  (0.4s)
        self.play(Write(ros_label), run_time=0.4)
        self.wait(1)

        # ── RIGHT GRAPH ─────────────────────────────────────
        # 1. Show base yellow stock graph  (1.5s)
        self.play(
            Create(right_graph), Write(right_x_lbl), Write(right_y_lbl),
            Create(yellow_right),
            run_time=1.5
        )
        # 2. Blue glowing dot at current price  (0.5s)
        self.play(FadeIn(r_dot), FadeIn(r_dot_glow), run_time=0.5)

        # 3. Three red falling iterations one by one  (3 × 0.4s = 1.2s)
        for seg, dot in zip(red_segs, red_dots):
            self.play(Create(seg), FadeIn(dot), run_time=0.4)

        # 4. Label  (0.4s)
        self.play(Write(fell_label), run_time=0.4)
        self.wait(17.5)  # 7:8
        # Mistake question
        mistake_question = Text(
            "Now what case will be considered as a Mistake by the Quant?",
            font_size=20, color=YELLOW, weight=BOLD
        )
        mistake_question.next_to(left_graph, DOWN, buff=0.3).shift(RIGHT * 3)
        self.play(Write(mistake_question), run_time=0.5)
        self.wait(13.5)#7:24.5

        # ═══════════════════════════════════════════════════════
        #  PART 5: MISTAKE SCREEN
        #  Voiceover: 7:21 - 8:41
        # ═══════════════════════════════════════════════════════
        self.clear()

        mistake_heading = Text("MISTAKE", font_size=34, gradient=(BLUE, GREEN), weight=BOLD)
        mistake_heading.to_edge(UP, buff=0.3)
        self.play(Write(mistake_heading),run_time=1.5)
        self.wait(0.5)

        branch_start = mistake_heading.get_bottom() + DOWN * 0.4
        main_vert = Line(branch_start, branch_start + DOWN * 0.5, color=WHITE, stroke_width=2)
        h_width = 3.2
        h_line = Line(
            branch_start + DOWN * 0.5 + LEFT * h_width,
            branch_start + DOWN * 0.5 + RIGHT * h_width,
            color=WHITE, stroke_width=2
        )
        left_end = branch_start + DOWN * 1.0 + LEFT * h_width
        left_vert = Arrow(
            branch_start + DOWN * 0.5 + LEFT * h_width, left_end,
            color=WHITE, stroke_width=2, buff=0, tip_length=0.15, max_tip_length_to_length_ratio=0.3
        )
        right_end = branch_start + DOWN * 1.0 + RIGHT * h_width
        right_vert = Arrow(
            branch_start + DOWN * 0.5 + RIGHT * h_width, right_end,
            color=WHITE, stroke_width=2, buff=0, tip_length=0.15, max_tip_length_to_length_ratio=0.3
        )

        branch_structure = VGroup(main_vert, h_line, left_vert, right_vert)
        self.play(Create(branch_structure), run_time=1.5)
        self.wait(1)#7:29

        # Case 1
        case1_num = Text("Case 1:", font_size=18, color=WHITE, weight=BOLD)
        case1_title = Text("Suggested to Buy the stock\nand Next day Sensex Fell",
                           font_size=15, color=ORANGE, weight=BOLD)
        case1_num.move_to(left_end + DOWN * 0.4)
        case1_title.next_to(case1_num, DOWN, buff=0.15)

        left_plane = NumberPlane(
            x_range=[0, 14, 2], y_range=[48, 62, 2], x_length=3.5, y_length=2.2,
            background_line_style={"stroke_color": BLUE_D, "stroke_width": 0.9, "stroke_opacity": 0.5},
            axis_config={"include_numbers": False, "stroke_width": 0.95},
        )
        left_plane.next_to(case1_title, DOWN, buff=0.4).shift(LEFT * 0.2)
        left_x_lbl = Text("Day", font_size=11, color=WHITE).next_to(left_plane.x_axis, DOWN, buff=0.1)
        left_y_lbl = Text("Price", font_size=11, color=WHITE).rotate(PI/2).next_to(left_plane.y_axis, LEFT, buff=0.1)

        lx1 = np.array([0, 2, 4, 6])
        ly1 = np.array([53, 54.5, 56, 57.5])
        lx2 = np.array([6, 8, 10, 12])
        ly2 = np.array([57.5, 55.5, 53.5, 51.5])

        green_line_left = left_plane.plot_line_graph(
            x_values=lx1, y_values=ly1, line_color=PURE_GREEN, stroke_width=3, add_vertex_dots=False)
        red_line_left = left_plane.plot_line_graph(
            x_values=lx2, y_values=ly2, line_color=RED, stroke_width=3, add_vertex_dots=False)
        green_highlight = left_plane.plot_line_graph(
            x_values=lx1, y_values=ly1, line_color=GREEN, stroke_width=5, stroke_opacity=0.3, add_vertex_dots=False)

        buy_pt = left_plane.c2p(6, 57.5)
        buy_dot = Dot(buy_pt, color=GREEN, radius=0.07)
        buy_lbl = Text("Buy Stock", font_size=10, color=GREEN, weight=BOLD).next_to(buy_dot, UP, buff=0.1)
        loss_arrow = CurvedArrow(
            left_plane.c2p(6, 57.5), left_plane.c2p(12, 51.5),
            angle=-PI/3.5, color=PURE_RED, stroke_width=2.5, tip_length=0.15)
        loss_txt = Text("LOSS", font_size=12, color=PINK, weight=BOLD).next_to(loss_arrow, RIGHT, buff=0.15)
        loss_formula = MathTex(r"\boldsymbol{q_i^{(t)} = 1 \text{ and } O^{(t)} = 0}",
                               font_size=30, color=YELLOW).next_to(left_plane, DOWN, buff=0.35)
        loss_desc = Text("Actual Monetary Loss\nthat one might incur if he sell his stock",
                         font_size=18, color=PURE_GREEN, weight=BOLD).next_to(loss_formula, DOWN, buff=0.1)

        self.play(Write(case1_num), Write(case1_title), run_time=1.5)
        self.play(Create(left_plane), Write(left_x_lbl), Write(left_y_lbl), run_time=0.5)
        self.play(Create(green_line_left), FadeIn(green_highlight), run_time=0.5)
        self.play(FadeIn(buy_dot), Write(buy_lbl), run_time=1.5)#7:33
        self.play(Create(red_line_left), run_time=1)
        self.play(Create(loss_arrow), Write(loss_txt), run_time=1)#7:35
        self.play(Write(loss_formula), Write(loss_desc), run_time=1)
        self.wait(14)#7:50

        # Case 2
        case2_num = Text("Case 2:", font_size=18, color=WHITE, weight=BOLD)
        case2_title = Text("Suggested Don't Buy stock\nand Sensex Rose next day",
                           font_size=15, color=ORANGE, weight=BOLD)
        case2_num.move_to(right_end + DOWN * 0.4)
        case2_title.next_to(case2_num, DOWN, buff=0.15)

        right_plane = NumberPlane(
            x_range=[0, 14, 2], y_range=[48, 62, 2], x_length=3.5, y_length=2.2,
            background_line_style={"stroke_color": BLUE_D, "stroke_width": 0.95, "stroke_opacity": 0.5},
            axis_config={"include_numbers": False, "stroke_width": 0.95},
        )
        right_plane.next_to(case2_title, DOWN, buff=0.4).shift(RIGHT * 0.2)
        right_x_lbl = Text("Day", font_size=11, color=WHITE).next_to(right_plane.x_axis, DOWN, buff=0.1)
        right_y_lbl = Text("Price", font_size=11, color=WHITE).rotate(PI/2).next_to(right_plane.y_axis, LEFT, buff=0.1)

        rx1 = np.array([0, 2, 4, 6])
        ry1 = np.array([56.5, 55.8, 55, 54.2])
        rx2 = np.array([6, 8, 10, 12])
        ry2 = np.array([54.2, 56, 58, 60])

        green_line_right = right_plane.plot_line_graph(
            x_values=rx1, y_values=ry1, line_color=PURE_GREEN, stroke_width=3, add_vertex_dots=False)
        blue_line_right = right_plane.plot_line_graph(
            x_values=rx2, y_values=ry2, line_color=BLUE, stroke_width=3, add_vertex_dots=False)

        dont_pt = right_plane.c2p(6, 54.2)
        dont_dot = Dot(dont_pt, color=GREEN, radius=0.07)
        dont_lbl = Text("Don't Buy", font_size=10, color=GREEN, weight=BOLD).next_to(dont_dot, DOWN, buff=0.15)
        profit_arrow = CurvedArrow(
            right_plane.c2p(12, 60), right_plane.c2p(6, 54.2),
            angle=-PI/2.8, color=PURE_RED, stroke_width=2, tip_length=0.15)
        profit_txt = Text("PROFIT\nMISSED", font_size=10, color=PINK, weight=BOLD).next_to(profit_arrow, RIGHT, buff=0.18)
        loss_equiv = MathTex(r"\boldsymbol{\approx LOSS}", font_size=16, color=PINK).next_to(profit_txt, DOWN, buff=0.15)
        missed_formula = MathTex(r"\boldsymbol{q_i^{(t)} = 0 \text{ and } O^{(t)} = 1}",
                                 font_size=30, color=YELLOW).next_to(right_plane, DOWN, buff=0.35)
        missed_desc = Text("Profit one could have earned\nbut missed entirely.",
                           font_size=18, color=PURE_GREEN, weight=BOLD).next_to(missed_formula, DOWN, buff=0.1)

        self.play(Write(case2_num), Write(case2_title), run_time=1)
        self.play(Create(right_plane), Write(right_x_lbl), Write(right_y_lbl), run_time=0.5)
        self.play(Create(green_line_right), run_time=1)
        self.play(FadeIn(dont_dot), Write(dont_lbl), run_time=1.25)#7:53.25
        self.play(Create(blue_line_right), run_time=1.25)
        self.play(Create(profit_arrow), Write(profit_txt), run_time=1)#7:55
        self.play(Write(loss_equiv), run_time=0.5)
        self.play(Write(missed_formula), Write(missed_desc), run_time=1)
        self.wait(17.3)#8:13.8

        # Generalized Rule
        self.play(
            FadeOut(case1_num), FadeOut(case1_title),
            FadeOut(left_plane), FadeOut(left_x_lbl), FadeOut(left_y_lbl),
            FadeOut(green_line_left), FadeOut(red_line_left),
            FadeOut(green_highlight), FadeOut(buy_dot), FadeOut(buy_lbl),
            FadeOut(loss_arrow), FadeOut(loss_txt),
            FadeOut(loss_formula), FadeOut(loss_desc),
            FadeOut(case2_num), FadeOut(case2_title),
            FadeOut(right_plane), FadeOut(right_x_lbl), FadeOut(right_y_lbl),
            FadeOut(green_line_right), FadeOut(blue_line_right),
            FadeOut(dont_dot), FadeOut(dont_lbl),
            FadeOut(profit_arrow), FadeOut(profit_txt),
            FadeOut(loss_equiv), FadeOut(missed_formula), FadeOut(missed_desc),
            FadeOut(branch_structure),
            run_time=0.84
        )#8:14.64
        rule_box = RoundedRectangle(
            corner_radius=0.18, width=8.5, height=3.5,
            fill_color="#1A0A2E", fill_opacity=0.95,
            stroke_color=YELLOW, stroke_width=3
        )
        rule_box.move_to(ORIGIN)

        rule_heading = Text("GENERALIZED RULE", font_size=22, color=YELLOW, weight=BOLD)
        rule_heading.next_to(rule_box, UP, buff=0.2)

        rule_latex = MathTex(
            r"\boxed{\boldsymbol{\text{MISTAKE by Expert } i \text{ at round } t: \quad q_i^{(t)} \neq O^{(t)}}}",
            font_size=30, color=WHITE
        )
        rule_latex.move_to(rule_box.get_center())

        rule_explanation = Text(
            "Expert makes a mistake whenever their\nprediction does NOT match the outcome",
            font_size=15, color=PINK, weight=BOLD, line_spacing=1.2
        )
        rule_explanation.next_to(rule_latex, DOWN, buff=0.4)

        self.play(Create(rule_box), Write(rule_heading), run_time=1)
        self.wait(1.86)#8:17.5
        self.play(Write(rule_latex), run_time=1.5)
        self.play(Write(rule_explanation), run_time=1.5)
        self.wait(21)#8:41.5

        # ═══════════════════════════════════════════════════════
        #  PART 6: ALGORITHM WALKTHROUGH
        #  Voiceover: 8:41 - 13:57
        # ═══════════════════════════════════════════════════════
        self.clear()

        heading = Text("ALGORITHM WALKTHROUGH", font_size=30, weight=BOLD)
        heading.set_color_by_gradient(BLUE, GREEN)
        heading.to_corner(UP + RIGHT, buff=0.5)
        self.play(Write(heading), run_time=1)

        algo_lines_text = [
            r"\textbf{Weighted-Majority}(E, T, n, \gamma)",
            r"\textbf{L1.}\quad \textbf{for}\ i = 1\ \text{to}\ n\ \textbf{do}",
            r"\textbf{L2.}\qquad w_i^{(1)} = 1",
            r"\textbf{L3.}\quad \textbf{for}\ t = 1\ \text{to}\ T\ \textbf{do}",
            r"\textbf{L4.}\qquad \text{each}\ E_i \in E\ \text{predicts}\ q_i^{(t)}",
            r"\textbf{L5.}\qquad U = \{E_i : q_i^{(t)} = 1\}",
            r"\textbf{L6.}\qquad \text{upweight}^{(t)} = \sum_{i:\,E_i \in U} w_i^{(t)}",
            r"\textbf{L7.}\qquad D = \{E_i : q_i^{(t)} = 0\}",
            r"\textbf{L8.}\qquad \text{downweight}^{(t)} = \sum_{i:\,E_i \in D} w_i^{(t)}",
            r"\textbf{L9.}\qquad \textbf{if}\ \text{upweight}^{(t)} \geq \text{downweight}^{(t)}\ \textbf{then}",
            r"\textbf{L10.}\qquad\quad p^{(t)} = 1",
            r"\textbf{L11.}\qquad \textbf{else}\quad p^{(t)} = 0",
            r"\textbf{L12.}\qquad \text{outcome}\ o^{(t)}\ \text{is revealed}",
            r"\textbf{L13.}\qquad \textbf{for}\ i = 1\ \text{to}\ n\ \textbf{do}",
            r"\textbf{L14.}\qquad\quad \textbf{if}\ q_i^{(t)} \neq o^{(t)}\ \textbf{then}",
            r"\textbf{L15.}\qquad\qquad w_i^{(t+1)} = (1 - \gamma)\,w_i^{(t)}",
            r"\textbf{L16.}\qquad\quad \textbf{else}",
            r"\textbf{L17.}\qquad\qquad w_i^{(t+1)} = w_i^{(t)}",
            r"\textbf{L18.}\quad \textbf{return}\ p^{(t)}",
        ]

        algo_mobs = VGroup()
        for line in algo_lines_text:
            mob = MathTex(line, font_size=17, color=WHITE)
            algo_mobs.add(mob)

        algo_mobs.arrange(DOWN, buff=0.15, aligned_edge=LEFT)

        algo_box = RoundedRectangle(
            corner_radius=0.15,
            width=algo_mobs.width + 0.7,
            height=algo_mobs.height + 0.6,
            color=BLUE_D,
            stroke_width=1.5
        ).set_fill("#060F2A", opacity=0.95)

        algo_group = VGroup(algo_box, algo_mobs)
        algo_mobs.move_to(algo_box.get_center())
        algo_group.to_edge(LEFT, buff=0.3)
        algo_group.shift(UP * 0.2)

        self.play(FadeIn(algo_box), Write(algo_mobs), run_time=1)#8:43.5

        # ═══════════════════════════════════════════════════════
        #  STEP 1: L1-L2 - Initialization
        #  Voiceover: 8:44 - 8:56
        # ═══════════════════════════════════════════════════════
        
        # Highlight lines 1 and 2
        h1 = SurroundingRectangle(algo_mobs[1], color=YELLOW, buff=0.06, corner_radius=0.06, stroke_width=2.5)
        h2 = SurroundingRectangle(algo_mobs[2], color=YELLOW, buff=0.06, corner_radius=0.06, stroke_width=2.5)
        
        right_yellow = Text("Initialization Of Weights", font_size=24, color=YELLOW, weight=BOLD)
        right_pink = Paragraph(
    "Initialize weights of all",
    "(n) experts to 1 at t=1",
    "",
    "It means: At the beginning",
    "the CEO has EQUAL BELIEF",
    "on ALL Experts.",
    "",
    "So everyone starts on a",
    "LEVEL PLAYING FIELD.",
    font_size=18,
    color=PINK,
    weight=BOLD,
    line_spacing=0.8,
    alignment="center",
    t2c={
        "Initialize weights of all": PINK,
        "(n) experts to 1 at t=1":WHITE,
        "It means:": PINK,
        "EQUAL BELIEF": PURE_GREEN,
        "ALL Experts.": PURE_GREEN,
        "LEVEL PLAYING FIELD.": PURE_CYAN,
    }
)
        right_group = VGroup(right_yellow, right_pink)
        right_group.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        right_group.next_to(algo_box, RIGHT, buff=1.5)
        
        arrow_start = algo_box.get_right() + RIGHT * 0.05
        arrow_end = right_group.get_left() + LEFT * 0.05
        exp_arrow = Arrow(arrow_start, arrow_end, color=WHITE, stroke_width=1.5, buff=0.05, tip_length=0.1, max_tip_length_to_length_ratio=0.4)
        
        self.play(Create(h1), Create(h2), GrowArrow(exp_arrow), Write(right_yellow), Write(right_pink), run_time=1.0)#8:44.5
        self.wait(22.63)#9:7.13 
        self.play(FadeOut(h1), FadeOut(h2), FadeOut(exp_arrow), FadeOut(right_yellow), FadeOut(right_pink), run_time=0.48)#9:7.61

        # ═══════════════════════════════════════════════════════
        #  STEP 2: L3 - Outer Loop
        #  Voiceover: 9:07 - 9:24
        # ═══════════════════════════════════════════════════════
        
        h3 = SurroundingRectangle(algo_mobs[3], color=YELLOW, buff=0.06, corner_radius=0.06, stroke_width=2.5)
        
        right_yellow2 = Text("Outer Loop (T rounds)", font_size=23, color=YELLOW, weight=BOLD)
        right_pink2 = Paragraph(
        "Algorithm runs for T rounds",
        "(For T trading days in",
        "Sensex example)",
        "",
        "The Machine Learning Model",
        "is being TRAINED for",
        "T number of ROUNDS.",
        font_size=18,
        weight=BOLD,
        color=PINK,
        line_spacing=0.8,
        alignment="center",
        t2c={
        "Algorithm runs for T rounds": PINK,
        "(For T trading days in": WHITE,
        "Sensex example)": WHITE,
        "TRAINED": PURE_GREEN,
        "T number of ROUNDS.": PURE_CYAN,
        }
        )
        right_group2 = VGroup(right_yellow2, right_pink2)
        right_group2.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        right_group2.next_to(algo_box, RIGHT, buff=1.5)
        
        exp_arrow2 = Arrow(arrow_start, right_group2.get_left() + LEFT * 0.05, color=WHITE, stroke_width=1.5, buff=0.05, tip_length=0.1, max_tip_length_to_length_ratio=0.4)
        
        self.play(Create(h3), GrowArrow(exp_arrow2), Write(right_yellow2), Write(right_pink2), run_time=1.0)#9:8.61
        self.wait(15.04)#9:23.65
        self.wait(1.5)#buffer added for correction in voiceover timing
        self.play(FadeOut(h3), FadeOut(exp_arrow2), FadeOut(right_yellow2), FadeOut(right_pink2), run_time=0.43)#9:24.08

        # ═══════════════════════════════════════════════════════
        #  STEP 3: L4-L5 - Expert Predictions
        #  Voiceover: 9:24 - 10:18
        # ═══════════════════════════════════════════════════════

        h4 = SurroundingRectangle(algo_mobs[4], color=YELLOW, buff=0.06, corner_radius=0.06, stroke_width=2.5)
        h5 = SurroundingRectangle(algo_mobs[5], color=YELLOW, buff=0.06, corner_radius=0.06, stroke_width=2.5)

        # --- Build right panel top-down, all anchored manually ---

        right_yellow3 = Text("Expert Predictions", font_size=18, color=YELLOW, weight=BOLD)

        predict_text  = Text("Each Expert predicts (0=Don't Buy or 1=Buy):", font_size=15, color=WHITE, weight=BOLD)
        predict_latex = MathTex(r"\boldsymbol{q_i^{(t)}}", font_size=30, color=YELLOW)
        predict_group = VGroup(predict_text, predict_latex).arrange(RIGHT, buff=0.15)

        # Place header then predict_group below it
        right_yellow3.next_to(algo_box, RIGHT, buff=1.5).shift(UP * 2.2)
        predict_group.next_to(right_yellow3, DOWN, buff=0.25, aligned_edge=LEFT)

        # Branching tree — built from a fixed anchor below predict_group
        tree_anchor = predict_group.get_bottom() + DOWN * 0.35

        vert_line = Line(tree_anchor, tree_anchor + DOWN * 0.7,
                         color=WHITE, stroke_width=1.5)

        split_y    = tree_anchor + DOWN * 0.7
        h_split    = Line(split_y + LEFT * 1.8, split_y + RIGHT * 1.8,
                          color=WHITE, stroke_width=1.5)

        left_start  = split_y + LEFT  * 1.8
        right_start = split_y + RIGHT * 1.8
        left_end    = left_start  + DOWN * 0.65
        right_end   = right_start + DOWN * 0.65

        left_arrow  = Arrow(left_start,  left_end,  color=PURE_GREEN, stroke_width=2,
                            buff=0, tip_length=0.12, max_tip_length_to_length_ratio=0.3)
        right_arrow = Arrow(right_start, right_end, color=RED,        stroke_width=2,
                            buff=0, tip_length=0.12, max_tip_length_to_length_ratio=0.3)

        set_u = Text("SET = U (UP)",   font_size=14, color=PURE_GREEN, weight=BOLD)
        set_d = Text("SET = D (DOWN)", font_size=14, color=RED,        weight=BOLD)
        set_u.move_to(left_end  + DOWN * 0.18)
        set_d.move_to(right_end + DOWN * 0.18)

        set_u_desc = VGroup(
            Paragraph("All Experts Who said", "BUY The Stock",
                      font_size=11, color=WHITE, weight=BOLD,
                      line_spacing=0.6, alignment="center"),
            MathTex(r"\boldsymbol{q_i^{(t)} = 1}", font_size=30, color=YELLOW),
            Text("→ Put them in SET U", font_size=11, color=PURE_GREEN, weight=BOLD),
        ).arrange(DOWN, buff=0.10)
        set_u_desc.move_to(set_u.get_bottom() + DOWN * 0.55)

        set_d_desc = VGroup(
            Paragraph("All Experts Who said", "DON'T BUY The Stock",
                      font_size=11, color=WHITE, weight=BOLD,
                      line_spacing=0.6, alignment="center"),
            MathTex(r"\boldsymbol{q_i^{(t)} = 0}", font_size=30, color=YELLOW),
            Text("→ Put them in SET D", font_size=11, color=RED, weight=BOLD),
        ).arrange(DOWN, buff=0.10)
        set_d_desc.move_to(set_d.get_bottom() + DOWN * 0.55)

        # Collect everything for fade-out
        right_group3 = VGroup(
            right_yellow3, predict_group,
            vert_line, h_split, left_arrow, right_arrow,
            set_u, set_u_desc, set_d, set_d_desc,
        )

        exp_arrow3 = Arrow(
            arrow_start, right_yellow3.get_left() + LEFT * 0.05,
            color=WHITE, stroke_width=2.5, buff=0.05,
            tip_length=0.15, max_tip_length_to_length_ratio=0.4,
        )

        # Animate
        self.play(Create(h4), Create(h5),  run_time=0.5)
        self.play(Write(right_yellow3), Write(predict_group), run_time=1.0)
        self.wait(0.5)

        self.play(
            Create(vert_line), Create(h_split),
            GrowArrow(left_arrow), GrowArrow(right_arrow),
            run_time=1.0,
        )
        self.play(Write(set_u), Write(set_d), run_time=0.8)
        self.wait(0.3)
        self.play(Write(set_u_desc), Write(set_d_desc), run_time=1.5)
        self.wait(49.12)  # 10:18.8

        self.play(
            FadeOut(h4), FadeOut(h5),
            FadeOut(right_group3),
            run_time=0.16,
        )  # 10:18.96


        # ═══════════════════════════════════════════════════════
        #  STEP 4: L6 - Upweight Sum
        #  Voiceover: 10:18 - 10:28
        # ═══════════════════════════════════════════════════════
        h6 = SurroundingRectangle(algo_mobs[6], color=YELLOW, buff=0.06, corner_radius=0.06, stroke_width=2.5)

        right_yellow4 = Text("Upweight Sum", font_size=18, color=YELLOW, weight=BOLD)

        right_pink4 = VGroup(
            Text("Sum of weights of all experts", font_size=14, color=WHITE, weight=BOLD),
            Text("who are in SET: U (predicted BUY)", font_size=14, color=PURE_GREEN, weight=BOLD),
            MathTex(
                r"\textbf{Upweight}^{(t)} = \sum_{i:\,E_i \in U} \boldsymbol{w_i^{(t)}}",
                font_size=28, color=YELLOW,
            ),
            VGroup(
                Text("Sum of weights of Experts ", font_size=13, color=WHITE, weight=BOLD),
                MathTex(r"\boldsymbol{w_i^{(t)}}", font_size=26, color=PINK),
                Text(" if They are in U", font_size=13, color=PURE_GREEN, weight=BOLD),
            ).arrange(RIGHT, buff=0.08),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT)

        right_group4 = VGroup(right_yellow4, right_pink4).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        right_group4.next_to(algo_box, RIGHT, buff=1.5)

        exp_arrow4 = Arrow(
            arrow_start, right_group4.get_left() + LEFT * 0.05,
            color=WHITE, stroke_width=1.5, buff=0.05,
            tip_length=0.1, max_tip_length_to_length_ratio=0.4,
        )

        self.play(Create(h6), GrowArrow(exp_arrow4), Write(right_yellow4), Write(right_pink4), run_time=1.0)
        self.wait(8.98)  # 10:28.62
        self.play(FadeOut(h6), FadeOut(exp_arrow4), FadeOut(right_yellow4), FadeOut(right_pink4), run_time=0.6)  # 10:29.22


        # ═══════════════════════════════════════════════════════
        #  STEP 5: L7-L8 - Downweight Sum
        #  Voiceover: 10:28 - 10:42
        # ═══════════════════════════════════════════════════════
        h7 = SurroundingRectangle(algo_mobs[7], color=YELLOW, buff=0.06, corner_radius=0.06, stroke_width=2.5)
        h8 = SurroundingRectangle(algo_mobs[8], color=YELLOW, buff=0.06, corner_radius=0.06, stroke_width=2.5)

        right_yellow5 = Text("Downweight Sum", font_size=18, color=YELLOW, weight=BOLD)

        right_pink5 = VGroup(
            Text("Sum of weights of all experts", font_size=14, color=WHITE, weight=BOLD),
            Text("who are in SET: D (predicted DON'T BUY)", font_size=14, color=RED, weight=BOLD),
            MathTex(
                r"\textbf{Downweight}^{(t)} = \sum_{i:\,E_i \in D} \boldsymbol{w_i^{(t)}}",
                font_size=28, color=YELLOW,
            ),
            VGroup(
                Text("Sum of weights of Experts ", font_size=13, color=WHITE, weight=BOLD),
                MathTex(r"\boldsymbol{w_i^{(t)}}", font_size=26, color=PINK),
                Text(" if They are in D", font_size=13, color=RED, weight=BOLD),
            ).arrange(RIGHT, buff=0.08),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT)

        right_group5 = VGroup(right_yellow5, right_pink5).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        right_group5.next_to(algo_box, RIGHT, buff=1.5)

        exp_arrow5 = Arrow(
            arrow_start, right_group5.get_left() + LEFT * 0.05,
            color=WHITE, stroke_width=1.5, buff=0.05,
            tip_length=0.1, max_tip_length_to_length_ratio=0.4,
        )

        self.play(Create(h7), Create(h8), GrowArrow(exp_arrow5), Write(right_yellow5), Write(right_pink5), run_time=1.0)
        self.wait(11.28)  # 10:41.50
        self.play(FadeOut(h7), FadeOut(h8), FadeOut(exp_arrow5), FadeOut(right_yellow5), FadeOut(right_pink5), run_time=0.51)  # 10:42.01


        # ═══════════════════════════════════════════════════════
        #  STEP 6: L9-L11 - Algorithm's Final Prediction
        #  Voiceover: 10:42 - 11:07
        # ═══════════════════════════════════════════════════════
        h9  = SurroundingRectangle(algo_mobs[9],  color=YELLOW, buff=0.06, corner_radius=0.06, stroke_width=2.5)
        h10 = SurroundingRectangle(algo_mobs[10], color=YELLOW, buff=0.06, corner_radius=0.06, stroke_width=2.5)
        h11 = SurroundingRectangle(algo_mobs[11], color=YELLOW, buff=0.06, corner_radius=0.06, stroke_width=2.5)

        right_yellow6 = Text("Algorithm's Final Prediction", font_size=18, color=YELLOW, weight=BOLD)

        # Build the body content (no RoundedRectangle inside a VGroup)
        body_top = VGroup(
            Paragraph(
                "After all Experts gave their",
                "individual prediction,",
                "We Have Two Groups:",
                font_size=13, color=WHITE, weight=BOLD,
                line_spacing=0.8, alignment="center",
            ),
            VGroup(
                Text("UPWEIGHT",   font_size=15, color=PURE_GREEN, weight=BOLD),
                Text("  vs  ",     font_size=13, color=WHITE),
                Text("DOWNWEIGHT", font_size=15, color=RED,        weight=BOLD),
            ).arrange(RIGHT, buff=0.1),
            Paragraph(
                "Then Algorithm Gives its",
                "Final Prediction:",
                font_size=13, color=WHITE, weight=BOLD,
                line_spacing=0.8, alignment="center",
            ),
            MathTex(r"\boldsymbol{p^{(t)}}", font_size=28, color=YELLOW),
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)

        # Decision rule box — build text first, then size the rect around it
        decision_inner = VGroup(
            Text("Algorithm Predicts based on:", font_size=12, color=WHITE, weight=BOLD),
            VGroup(
                Text("IF  ",        font_size=13, color=WHITE,      weight=BOLD),
                Text("Upweight",    font_size=13, color=PURE_GREEN, weight=BOLD),
                MathTex(r"\boldsymbol{\geq}", font_size=26, color=WHITE),
                Text("Downweight",  font_size=13, color=RED,        weight=BOLD),
                Text("  →  ",       font_size=13, color=WHITE),
                MathTex(r"\boldsymbol{p^{(t)} = 1}", font_size=26, color=PURE_GREEN),
            ).arrange(RIGHT, buff=0.07),
            VGroup(
                Text("ELSE",  font_size=13, color=ORANGE, weight=BOLD),
                Text("  →  ", font_size=13, color=WHITE),
                MathTex(r"\boldsymbol{p^{(t)} = 0}", font_size=26, color=RED),
            ).arrange(RIGHT, buff=0.07),
        ).arrange(DOWN, buff=0.14, aligned_edge=LEFT)

        # Size the box to fit the text with padding
        box_padding = 0.22
        decision_box = RoundedRectangle(
            corner_radius=0.12,
            width=decision_inner.width  + box_padding * 2,
            height=decision_inner.height + box_padding * 2,
            fill_color="#1A0A2E",
            fill_opacity=0.9,
            stroke_color=YELLOW,
            stroke_width=2,
        )

        # Stack box behind text using a Group (not VGroup so no re-arrangement)
        decision_section = Group(decision_box, decision_inner)
        decision_inner.move_to(decision_box.get_center())

        # Full right panel
        right_pink6 = Group(body_top, decision_section)
        right_pink6.arrange(DOWN, buff=0.22, aligned_edge=LEFT)

        right_group6 = Group(right_yellow6, right_pink6)
        right_group6.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        right_group6.next_to(algo_box, RIGHT, buff=1.5)

        exp_arrow6 = Arrow(
            arrow_start, right_group6.get_left() + LEFT * 0.05,
            color=WHITE, stroke_width=1.5, buff=0.05,
            tip_length=0.1, max_tip_length_to_length_ratio=0.4,
        )

        self.play(Create(h9), Create(h10), Create(h11), GrowArrow(exp_arrow6), Write(right_yellow6), run_time=1.0)
        self.play(FadeIn(right_pink6), run_time=0.5)
        self.wait(65.43)  # 11:48.94
        self.play(FadeOut(h9), FadeOut(h10), FadeOut(h11), FadeOut(exp_arrow6), FadeOut(right_yellow6), FadeOut(right_pink6), run_time=0.31)  # 11:49.25
        # ═══════════════════════════════════════════════════════
        #  STEP 7: L12 - Outcome Revealed + Weight Update Rule
        #  Voiceover: 11:53 - 12:45
        # ═══════════════════════════════════════════════════════
        
        h12 = SurroundingRectangle(algo_mobs[12], color=YELLOW, buff=0.06, corner_radius=0.06, stroke_width=2.5)
        
        right_yellow7 = Text("Outcome Revealed", font_size=23, color=YELLOW, weight=BOLD)
        right_pink7 = Text("The actual outcome o^(t) is revealed\n(1 = Sensex Rose, 0 = Sensex Fell)", font_size=22, color=PINK, line_spacing=1, weight=BOLD)
        right_group7 = VGroup(right_yellow7, right_pink7)
        right_group7.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        right_group7.next_to(algo_box, RIGHT, buff=1.5)
        
        exp_arrow7 = Arrow(arrow_start, right_group7.get_left() + LEFT * 0.05, color=WHITE, stroke_width=2.5, buff=0.05, tip_length=0.15, max_tip_length_to_length_ratio=0.4)
        
        self.play(Create(h12), GrowArrow(exp_arrow7), Write(right_yellow7), Write(right_pink7), run_time=1.0)
        self.wait(17.18)
        self.play(FadeOut(h12), FadeOut(exp_arrow7), FadeOut(right_yellow7), FadeOut(right_pink7), run_time=0.52)#12:7.96

        # ── CRUCIAL NOTE: Weight reduction is INDEPENDENT of Algorithm's success ──
        
        crucial_note = VGroup(
            Text("CRUCIAL NOTE:", font_size=18, color=YELLOW, weight=BOLD),
            Text(
                "The weights of the Experts are reduced\n"
                "INDEPENDENT of whether the Algorithm\n"
                "itself makes a mistake or not!",
                font_size=15, color=WHITE, weight=BOLD, line_spacing=1.2
            ),
            Text(
                "So even if P(t) = O(t)  (Algorithm was CORRECT),\n"
                "STILL if for that iteration q_i^(t) ≠ O(t)\n"
                "→ REDUCE that Expert's Weight!",
                font_size=14, color=PINK, weight=BOLD, line_spacing=1.2
            )
        )
        crucial_note.arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        crucial_note.next_to(algo_box, RIGHT, buff=0.8)
        
        crucial_arrow = Arrow(
            arrow_start, 
            crucial_note.get_left() + LEFT * 0.05,
            color=YELLOW, stroke_width=2.5, buff=0.05, 
            tip_length=0.15, max_tip_length_to_length_ratio=0.4
        )
        
        # Highlight lines 13-17 again to show connection
        h13_17 = VGroup()
        for idx in [13, 14, 15]:
            h = SurroundingRectangle(algo_mobs[idx], color=YELLOW, buff=0.06, corner_radius=0.06, stroke_width=2.5)
            h13_17.add(h)
        
        self.play(Create(h13_17), GrowArrow(crucial_arrow), Write(crucial_note), run_time=2.0)
        self.wait(26.67)#12:36.63
        self.play(FadeOut(h13_17), FadeOut(crucial_arrow), FadeOut(crucial_note), run_time=0.47)#12:37.10

        # ── THOUGHT-PROVOKING QUESTION BOX ──
        
        question_box = RoundedRectangle(
            corner_radius=0.15,
            width=7.5,
            height=3.2,
            fill_color="#1A0A2E",
            fill_opacity=0.95,
            stroke_color=PURE_CYAN,
            stroke_width=3
        )
        question_box.next_to(algo_box, RIGHT, buff=0.6)
        
        question_text = VGroup(
            Text(" Comment It: If you Know!!", font_size=20, color=PURE_CYAN, weight=BOLD),
            Paragraph(
                "What would have happened if",
                "the weights of Experts were being reduced",
                "ONLY when the Algorithm ",
                "makes a Mistake?",
                font_size=15, color=WHITE, weight=BOLD, line_spacing=1.2,
                alignment="center"
            )
        )
        question_text.arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        question_text.move_to(question_box.get_center())
        
        question_arrow = Arrow(
            arrow_start,
            question_box.get_left() + LEFT * 0.05,
            color=PURE_CYAN, stroke_width=2.5, buff=0.05,
            tip_length=0.15, max_tip_length_to_length_ratio=0.4
        )
        
        self.play(
            Create(question_box),
            GrowArrow(question_arrow),
            Write(question_text),
            run_time=2.0
        )
        self.wait(7)#12:46.10
        self.play(
            FadeOut(question_box),
            FadeOut(question_arrow),
            FadeOut(question_text),
            run_time=0.55
        )#12:46.65

        # ═══════════════════════════════════════════════════════
        #  STEP 8: Weight Update - Mistake Case
        #  Voiceover: 12:07 - 13:38
        # ═══════════════════════════════════════════════════════

        # Highlight weight update lines
        weight_highlights = VGroup()
        for idx in [13, 14, 15, 16, 17]:
            highlight = SurroundingRectangle(
                algo_mobs[idx], color=YELLOW, buff=0.06,
                corner_radius=0.06, stroke_width=2.5
            )
            weight_highlights.add(highlight)

        self.play(*[Create(h) for h in weight_highlights], run_time=0.8)
        self.wait(0.3)#1.1s it takes

        # Mistake Case
        title1 = Text("If Expert Made MISTAKE (", font_size=16, color=RED, weight=BOLD)
        title1_latex = MathTex(r"\boldsymbol{q_i^{(t)} \neq o^{(t)}}", font_size=30, color=RED)
        title1_close = Text("):", font_size=16, color=RED, weight=BOLD)
        title1_group = VGroup(title1, title1_latex, title1_close).arrange(RIGHT, buff=0.1)
        title1_group.next_to(algo_box, RIGHT, buff=1.5)
        
        arrow1 = Arrow(
            algo_box.get_right() + RIGHT * 0.05, title1_group.get_left() + LEFT * 0.05,
            color=WHITE, stroke_width=1.5, buff=0.05, tip_length=0.1, max_tip_length_to_length_ratio=0.4
        )
        
        expand_text = Text("Reducing the weight By Factor Gamma", font_size=14, color=PINK, weight=BOLD)
        expand_text.next_to(title1_group, DOWN, buff=0.2).align_to(title1_group, LEFT)
        
        eq2 = MathTex(r"\boldsymbol{w_i^{(t+1)} = w_i^{(t)} - \gamma \cdot w_i^{(t)}}", font_size=30).set_color(PURE_GREEN)
        eq2.next_to(expand_text, DOWN, buff=0.15).align_to(title1_group, LEFT)
        
        factor_text = MathTex(r"\boldsymbol{\text{ Factor out }} \boldsymbol{w_i^{(t)}} :", font_size=30, color=YELLOW)
        factor_text.next_to(eq2, DOWN, buff=0.2).align_to(title1_group, LEFT)
        
        eq3 = MathTex(r"\boldsymbol{w_i^{(t+1)} = w_i^{(t)} \, (1 - \gamma)}", font_size=30).set_color(BLUE)
        eq3.next_to(factor_text, DOWN, buff=0.15).align_to(title1_group, LEFT)
        
        meaning_text = Text(
            "Weight reduced by factor (1-γ)\n So Next Time His Belief/Weight is Less than what he have now",
            font_size=18, color=WHITE, weight=BOLD
        )
        meaning_text.next_to(eq3, DOWN, buff=0.25).align_to(title1_group, LEFT)

        self.play(GrowArrow(arrow1), Write(title1_group), run_time=0.6)
        self.wait(0.81)#12:49.16
        self.play(Write(expand_text), run_time=0.5)
        self.wait(0.5)
        self.play(Write(eq2), run_time=1)
        self.wait(1.5)
        self.play(Write(factor_text), run_time=0.5)
        self.wait(0.5)
        self.play(Write(eq3), run_time=1)
        self.wait(1.5)
        self.play(Write(meaning_text), run_time=1)
        self.wait(58.65)#13:55.81

        self.play(
            FadeOut(arrow1), FadeOut(title1_group), FadeOut(expand_text),
            FadeOut(eq2), FadeOut(factor_text), FadeOut(eq3), FadeOut(meaning_text),
            run_time=0.2
        )#13:56.02
        # ═══════════════════════════════════════════════════════
        #  STEP 9: Correct Case
        #  Voiceover: 13:38 - 13:46
        # ═══════════════════════════════════════════════════════

        title2 = Text("If Expert Made NO MISTAKE (q_i = o):", font_size=16, color=PURE_GREEN, weight=BOLD)
        title2.next_to(algo_box, RIGHT, buff=1.5)
        arrow2 = Arrow(
            algo_box.get_right() + RIGHT * 0.05, title2.get_left() + LEFT * 0.05,
            color=WHITE, stroke_width=1.5, buff=0.05, tip_length=0.1, max_tip_length_to_length_ratio=0.4
        )
        eq_correct = MathTex(r"\boldsymbol{w_i^{(t+1)} = w_i^{(t)}}", font_size=30).set_color(PURE_GREEN)
        eq_correct.next_to(title2, DOWN, buff=0.3).align_to(title2, LEFT)
        meaning_correct = Text(
            "Weight remains unchanged\n→ Correct prediction maintains belief",
            font_size=18, color=WHITE, weight=BOLD
        )
        meaning_correct.next_to(eq_correct, DOWN, buff=0.3).align_to(title2, LEFT)

        self.play(GrowArrow(arrow2), Write(title2), run_time=1)
        self.wait(0.6)  # Adjust
        self.play(Write(eq_correct), run_time=0.8)
        self.wait(1.5)  # Adjust
        self.play(Write(meaning_correct), run_time=1)
        self.wait(18.88)  # Adjust

        self.play(
            FadeOut(arrow2), FadeOut(title2), FadeOut(eq_correct), FadeOut(meaning_correct),
            *[FadeOut(h) for h in weight_highlights],
            run_time=0.6
        )#14:20.40

        # Final Box
        final_box = RoundedRectangle(
            corner_radius=0.18,
            width=7.5,
            height=2.5,
            fill_color="#0A1628",
            fill_opacity=0.95,
            stroke_color=YELLOW,
            stroke_width=3
        )
        final_box.next_to(algo_box, RIGHT, buff=0.8)

        final_text = Paragraph(
            "After T rounds,",
            "The Algorithm Naturally Learns",
            "Who Deserves More Trust.",
            font_size=18,
            color=WHITE,
            weight=BOLD,
            line_spacing=0.6,
            alignment="center"
        )
        final_text.move_to(final_box.get_center())
        final_arrow = Arrow(
            algo_box.get_right() + RIGHT * 0.05,
            final_box.get_left() + LEFT * 0.05,
            color=YELLOW, stroke_width=2.5, buff=0.05,
            tip_length=0.15, max_tip_length_to_length_ratio=0.4
        )
        text3=Paragraph("The Example Iteration and Proof for value of Gamma"," and Upper bound of Mistakes will be in Next Part",color=PURE_GREEN,font_size=16,weight=BOLD,line_spacing=0.6,alignment="center")
        text3.next_to(final_box,DOWN,buff=0.5)
        self.play(
            Create(final_box),
            GrowArrow(final_arrow),
            Write(final_text),
            Write(text3),
            run_time=2.0
        )
        self.wait(6.61)#14:30.96