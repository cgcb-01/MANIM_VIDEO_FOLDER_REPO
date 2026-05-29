from turtle import heading
from weakref import ref

from manim import *
import numpy as np

# ════════════════════════════════════════════════════════════════════════════
# SCENE 1 - Title
# ════════════════════════════════════════════════════════════════════════════

class S01_Title(Scene):
    def construct(self):
        
        title = Text("Weighted Majority Algorithm", font_size=48, color=GOLD, weight=BOLD)
        subtitle = Text("A Complete Proof of the Mistake Bound", font_size=28, color=BLUE)
        VGroup(title, subtitle).arrange(DOWN, buff=0.4).move_to(ORIGIN)
        
        title_bg = RoundedRectangle(width=11, height=2.5, corner_radius=0.3,
                                     fill_color=GOLD, fill_opacity=0.05,
                                     stroke_color=GOLD, stroke_width=2)
        title_bg.move_to(title)
        
        self.play(FadeIn(title_bg, scale=1.1), Write(title), run_time=1.5)
        self.play(FadeIn(subtitle, shift=UP*0.3), run_time=1)
        self.wait(1.5)
        self.play(FadeOut(title_bg), FadeOut(title), FadeOut(subtitle), run_time=0.8)

from manim import *

class S02_weightOfIndividual(Scene):
    def construct(self):

        # ===================== HEADING =====================
        heading = Text("FOR EACH EXPERTS: ", gradient=(BLUE, GREEN), font_size=30, weight=BOLD)
        heading.to_corner(UR, buff=0.5)
        heading.shift(LEFT * 0.5)

        # ===================== ALGO BOX (LEFT) =====================
        algo = MathTex(
            r"""\boldsymbol{
            \begin{aligned}
            &\textbf{ALGORITHM}:\\
            &\textbf{Weighted-Majority}(E, T, n, \gamma) \\
            &\textbf{for } i = 1 \text{ to } n \\
            &w_i^{(1)} = 1 \\
            &\textbf{for } t = 1 \text{ to } T \\
            &\text{each } E_i \in E \text{ predicts } q_i^{(t)} \\
            &U = \{E_i : q_i^{(t)} = 1\} \\
            &\text{upweight}^{(t)} = \sum_{i:E_i \in U} w_i^{(t)} \\
            &D = \{E_i : q_i^{(t)} = 0\} \\
            &\text{downweight}^{(t)} = \sum_{i:E_i \in D} w_i^{(t)} \\
            &\textbf{if } \text{upweight}^{(t)} \ge \text{downweight}^{(t)} \\
            &p^{(t)} = 1 \\
            &\textbf{else } p^{(t)} = 0 \\
            &\text{outcome } o^{(t)} \text{ is revealed} \\
            &\textbf{for } i = 1 \text{ to } n \\
            &\textbf{if } q_i^{(t)} \ne o^{(t)} \\
            &w_i^{(t+1)} = (1 - \gamma) w_i^{(t)} \\
            &\textbf{else } w_i^{(t+1)} = w_i^{(t)} \\
            &\textbf{return } p^{(t)}
            \end{aligned}}
            """,
            font_size=18
        ).set_color(WHITE)

        box = RoundedRectangle(
            corner_radius=0.3,
            width=algo.width + 1,
            height=algo.height + 1,
            color=BLUE_D,
            stroke_width=0.5
        ).set_fill(color="#081A3D", opacity=0.9)

        algo_group = VGroup(box, algo)
        algo.move_to(box.get_center())
        algo_group.to_edge(LEFT, buff=0.3)

        self.play(FadeIn(box), Write(algo))
        self.wait(2)

        # ===================== RIGHT PANEL (starts just after algo box) =====================
        # Calculate right panel left edge = algo box right edge + small buff
        right_start_x = algo_group.get_right()[0] + 0.6

        def place_right(mob, ref=None, buff=0.8, top_ref=None):
    # Always fix X (right side of algo)
            mob.set_x(right_start_x + mob.width / 2)

            if ref is not None:
                mob.next_to(ref, DOWN, buff=buff)
            elif top_ref is not None:
                mob.next_to(top_ref, DOWN, buff=buff)
            else:
                mob.set_y(3.2)

            return mob

        text1 = Text("Let the weight of an Individual Expert at TIME = (t) be:", font_size=16, color=YELLOW)
        place_right(text1, top_ref=heading, buff=0.4)
        formula1 = MathTex(r"\boldsymbol{w_i^{(t)}}", font_size=28).set_color(WHITE)
        place_right(formula1, text1, buff=0.2)

        text2 = Text("NOW, Weight of All Expert at time= (1s), is takes as:", font_size=16, color=YELLOW)
        place_right(text2, formula1, buff=0.25)

        formula2 = MathTex(r"\boldsymbol{w_i^{(1)} = 1}", font_size=28).set_color(WHITE)
        place_right(formula2, text2, buff=0.2)

        text3 = Text("At each time step, if Expert makes A Mistake\nwe update their weight as:", font_size=16, color=PINK)
        place_right(text3, formula2, buff=0.25)

        formula3 = MathTex(r"\boldsymbol{w_i^{(t+1)} = (1 - \gamma)\, w_i^{(t)} :if Mistake}", font_size=28).set_color(WHITE)
        place_right(formula3, text3, buff=0.2)

        box2 = SurroundingRectangle(formula3, color=PURE_GREEN, fill_opacity=0.1, buff=0.15)

        right_group = VGroup(text1, formula1, text2, formula2, text3)

        self.play(Write(heading))
        self.play(FadeIn(right_group))
        self.play(FadeIn(formula3), Create(box2))
        self.wait(3)

        # Fade only the text group
        self.play(FadeOut(right_group))

        # Move formula3 up below heading
        self.play(
            VGroup(formula3, box2).animate.next_to(heading, DOWN, buff=0.4).align_to(heading, LEFT)
        )
        self.wait(0.8)

        # ===================== PIECEWISE RULE (Image 1) =====================
        rule_label = Text("So after each round  t :", font_size=18, color=WHITE)
        rule_label.next_to(formula3, DOWN, buff=0.35)
        rule_label.set_x(right_start_x + rule_label.width / 2)

        piecewise = MathTex(
            r"\boldsymbol{w_i(t\!+\!1) = \begin{cases} (1-\gamma)\,w_i(t) & \text{if expert makes a mistake} \\ w_i(t) & \text{otherwise} \end{cases}}",
            font_size=22
        ).set_color(WHITE)
        # Colour parts
        piecewise.set_color_by_tex(r"w_i(t\!+\!1)", YELLOW)
        piecewise[0][0:8].set_color(YELLOW)
        piecewise[0][9:19].set_color(PINK)
        piecewise[0][19:27].set_color(BLUE)

        piecewise.next_to(rule_label, DOWN, buff=0.25)
        piecewise.set_x(right_start_x + piecewise.width / 2)

        pw_box = SurroundingRectangle(piecewise, color=YELLOW, buff=0.2, stroke_width=1.8, fill_opacity=0.05)

        self.play(Write(rule_label))
        self.play(FadeIn(piecewise), Create(pw_box))
        self.wait(2)

        # ===================== STEP-BY-STEP ITERATION =====================
        # We will build steps downward. Track y position carefully.
        # Font size kept small so everything fits
        FS = 30  # formula font size

        # -- w(1) = 1  (known base) --
        w1_eq = MathTex(r"\boldsymbol{w_i(1) = 1}", font_size=FS).set_color(YELLOW)
        w1_eq.next_to(piecewise, DOWN, buff=0.55)
        w1_eq.set_x(right_start_x + w1_eq.width / 2)
        self.play(Write(w1_eq))
        self.wait(0.3)

        # -- w(2) = (1-gamma) * w(1)   [MISTAKE at t=1] --
        mistake1_label = Text("Say, Mistake at t=1:", font_size=16, color=RED, weight=BOLD)
        mistake1_label.next_to(w1_eq, DOWN, buff=0.4).set_x(right_start_x + mistake1_label.width / 2)
        self.play(Write(mistake1_label))

        w2_eq = MathTex(r"\boldsymbol{w_i(2) = (1-\gamma)\cdot}", r"\boldsymbol{w_i(1)}", font_size=FS)
        w2_eq[0].set_color(PINK)
        w2_eq[1].set_color(BLUE)  # highlight w_i(1) that we will substitute
        w2_eq.next_to(mistake1_label, DOWN, buff=0.1).set_x(right_start_x + w2_eq.width / 2)
        self.play(Write(w2_eq))
        self.wait(0.4)

        # Underbrace under w_i(1) in w2_eq
        ub1 = Brace(w2_eq[1], direction=DOWN, color=BLUE)
        ub1_text = MathTex(r"=1", font_size=24).set_color(YELLOW)
        ub1_text.next_to(ub1, DOWN, buff=0.1)
        self.play(Create(ub1), Write(ub1_text))
        self.wait(0.8)

        # Remove brace + label, substitute 1 into equation
        w2_sub = MathTex(r"\boldsymbol{w_i(2) = (1-\gamma)\cdot 1}", font_size=FS).set_color(PINK)
        w2_sub.move_to(w2_eq)
        self.play(FadeOut(ub1), FadeOut(ub1_text), ReplacementTransform(w2_eq, w2_sub))
        self.wait(0.4)

        # Simplify
        w2_final = MathTex(r"\boldsymbol{w_i(2) = (1-\gamma)}", font_size=FS).set_color(YELLOW)
        w2_final.move_to(w2_sub)
        self.play(ReplacementTransform(w2_sub, w2_final))
        self.wait(0.5)

        # -- w(3) = w(2)   [NO mistake at t=2] --
        nomistake_label = Text("Say, No mistake at t=2:", font_size=16, color=BLUE, weight=BOLD)
        nomistake_label.next_to(w2_final, DOWN, buff=0.3).set_x(right_start_x + nomistake_label.width / 2)
        self.play(Write(nomistake_label))

        w3_eq = MathTex(r"w_i(3) = ", r"w_i(2)", font_size=FS)
        w3_eq[0].set_color(PINK)
        w3_eq[1].set_color(BLUE)
        w3_eq.next_to(nomistake_label, DOWN, buff=0.2).set_x(right_start_x + w3_eq.width / 2)
        self.play(Write(w3_eq))
        self.wait(0.3)

        # Underbrace under w_i(2)
        ub2 = Brace(w3_eq[1], direction=DOWN, color=BLUE)
        ub2_text = MathTex(r"=(1-\gamma)", font_size=22).set_color(YELLOW)
        ub2_text.next_to(ub2, DOWN, buff=0.1)
        self.play(Create(ub2), Write(ub2_text))
        self.wait(0.8)

        w3_sub = MathTex(r"\boldsymbol{w_i(3) = (1-\gamma)}", font_size=FS).set_color(PINK)
        w3_sub.move_to(w3_eq)
        self.play(FadeOut(ub2), FadeOut(ub2_text), ReplacementTransform(w3_eq, w3_sub))
        self.wait(0.3)

        w3_final = MathTex(r"\boldsymbol{w_i(3) = (1-\gamma)}", font_size=FS).set_color(PINK)
        w3_final.move_to(w3_sub)
        self.play(ReplacementTransform(w3_sub, w3_final))
        self.wait(0.4)

        # -- w(4) = (1-gamma) * w(3)   [MISTAKE at t=3] --
        mistake2_label = Text("Say, Mistake at t=3:", font_size=16, color=RED, weight=BOLD)
        mistake2_label.next_to(w3_final, DOWN, buff=0.3).set_x(right_start_x + mistake2_label.width / 2)
        self.play(Write(mistake2_label))

        w4_eq = MathTex(r"\boldsymbol{w_i(4) = (1-\gamma)\cdot}", r"\boldsymbol{w_i(3)}", font_size=FS)
        w4_eq[0].set_color(PINK)
        w4_eq[1].set_color(BLUE)
        w4_eq.next_to(mistake2_label, DOWN, buff=0.2).set_x(right_start_x + w4_eq.width / 2)
        self.play(Write(w4_eq))
        self.wait(0.3)

        # Underbrace under w_i(3)
        ub3 = Brace(w4_eq[1], direction=DOWN, color=BLUE)
        ub3_text = MathTex(r"=(1-\gamma)", font_size=22).set_color(YELLOW)
        ub3_text.next_to(ub3, DOWN, buff=0.1)
        self.play(Create(ub3), Write(ub3_text))
        self.wait(0.8)

        w4_sub = MathTex(r"\boldsymbol{w_i(4) = (1-\gamma)(1-\gamma)}", font_size=FS).set_color(PINK)
        w4_sub.move_to(w4_eq)
        self.play(FadeOut(ub3), FadeOut(ub3_text), ReplacementTransform(w4_eq, w4_sub))
        self.wait(0.3)

        w4_final = MathTex(r"\boldsymbol{w_i(4) = (1-\gamma)^2}", font_size=FS).set_color(YELLOW)
        w4_final.move_to(w4_sub)
        self.play(ReplacementTransform(w4_sub, w4_final))
        self.wait(0.5)

        # ===================== SCROLL / CLEAR for final generalisation =====================
        # Fade out all the steps, keep formula3/box2, heading, rule, piecewise
        steps_group = VGroup(
            mistake1_label, w2_final,
            nomistake_label, w3_final,
            mistake2_label, w4_final,
            w1_eq
        )
        self.play(FadeOut(steps_group), FadeOut(rule_label), FadeOut(piecewise), FadeOut(pw_box))
        self.wait(0.3)

        # ===================== GENERAL EXPANSION (Image 2) =====================
        expand_label = Text("So at TIME = T,  IF TOTAL MISTAKES BY INDIDIDUAL IS mi:", font_size=18, color=WHITE)
        expand_label.next_to(formula3, DOWN, buff=0.5)
        expand_label.set_x(right_start_x + expand_label.width / 2)
        self.play(Write(expand_label))
        self.wait(0.3)

        # Expansion with underbrace — m_i^T times (1-gamma)
        expansion = MathTex(
            r"\boldsymbol{w_i(T) = w_i(1) \cdot \underbrace{(1-\gamma)(1-\gamma)\cdots(1-\gamma)}_{m_i^T \text{ times}}}",
            font_size=28
        ).set_color(WHITE)
        expansion[0][0:6].set_color(YELLOW)     # w_i(T)
        expansion[0][6:12].set_color(BLUE)      # w_i(1)
        expansion[0][13:].set_color(PINK)       # product + underbrace

        expansion.next_to(expand_label, DOWN, buff=0.4)
        expansion.set_x(right_start_x + expansion.width / 2)
        self.play(Write(expansion))
        self.wait(1.5)

        # "So,"
        so_label = Text("So,", font_size=20, color=WHITE)
        so_label.next_to(expansion, DOWN, buff=0.5)
        so_label.set_x(right_start_x + so_label.width / 2)
        self.play(Write(so_label))
        self.wait(0.3)

        # ===================== FINAL GENERALISATION =====================
        general = MathTex(
            r"\boldsymbol{w_i(T) = w_i(1) \cdot (1-\gamma)^{m_i^T}}",
            font_size=40
        ).set_color(WHITE)
        general[0][0:6].set_color(YELLOW)
        general[0][6:12].set_color(BLUE)
        general[0][13:].set_color(PURE_RED)

        general.next_to(so_label, DOWN, buff=0.35)
        general.set_x(right_start_x + general.width / 2)

        # Transform expansion → general (curved arrow style: copy from above)
        self.play(TransformFromCopy(expansion, general))
        self.wait(0.5)

        # ===================== GLOW BOX =====================
        glow_box = SurroundingRectangle(general, color=YELLOW, buff=0.28, stroke_width=3.5)
        glow_box.set_fill(YELLOW, opacity=0.07)

        glow_layers = VGroup(*[
            SurroundingRectangle(
                general,
                color=YELLOW,
                buff=0.28 + i * 0.07,
                stroke_width=max(0.2, 2.8 - i * 0.4),
                stroke_opacity=max(0.0, 0.32 - i * 0.05)
            )
            for i in range(1, 8)
        ])

        self.play(Create(glow_box))
        self.play(FadeIn(glow_layers))

        # Double pulse
        for _ in range(2):
            self.play(
                VGroup(glow_box, glow_layers).animate.scale(1.04),
                rate_func=there_and_back,
                run_time=0.75
            )

        self.wait(3)
# ════════════════════════════════════════════════════════════════════════════
# SCENE 4 - Weight Update Rule
# ════════════════════════════════════════════════════════════════════════════

class S04_WeightUpdate(Scene):
    def construct(self):
         # ===================== HEADING =====================
        heading = Text("MISTAKES BY ALGORITHM: ", gradient=(BLUE, GREEN), font_size=30, weight=BOLD)
        heading.to_corner(UR, buff=0.5)
        heading.shift(LEFT * 0.5)
 
        # ===================== ALGO BOX (LEFT) =====================
        algo = MathTex(
            r"""\boldsymbol{
            \begin{aligned}
            &\textbf{ALGORITHM}:\\
            &L1. \textbf{ Weighted-Majority}(E, T, n, \gamma) \\
            &L2. \textbf{ for } i = 1 \text{ to } n \\
            &L3. w_i^{(1)} = 1 \\
            &L4. \textbf{for } t = 1 \text{ to } T \\
            &L5. \text{each } E_i \in E \text{ predicts } q_i^{(t)} \\
            &L6. U = \{E_i : q_i^{(t)} = 1\} \\
            &L7. \text{upweight}^{(t)} = \sum_{i:E_i \in U} w_i^{(t)} \\
            &L8. D = \{E_i : q_i^{(t)} = 0\} \\
            &L9. \text{downweight}^{(t)} = \sum_{i:E_i \in D} w_i^{(t)} \\
            &L10. \textbf{if } \text{upweight}^{(t)} \ge \text{downweight}^{(t)} \\
            &L11. p^{(t)} = 1 \\
            &L12. \textbf{else } p^{(t)} = 0 \\
            &L13. \text{outcome } o^{(t)} \text{ is revealed} \\
            &L14. \textbf{for } i = 1 \text{ to } n \\
            &L15. \textbf{if } q_i^{(t)} \ne o^{(t)} \\
            &L16. w_i^{(t+1)} = (1 - \gamma) w_i^{(t)} \\
            &L17. \textbf{else } w_i^{(t+1)} = w_i^{(t)} \\
            &L18. \textbf{return } p^{(t)}
            \end{aligned}}
            """,
            font_size=18
        ).set_color(WHITE)
 
        box = RoundedRectangle(
            corner_radius=0.3,
            width=algo.width + 1,
            height=algo.height + 1,
            color=BLUE_D,
            stroke_width=0.5
        ).set_fill(color="#081A3D", opacity=0.9)
 
        algo_group = VGroup(box, algo)
        algo.move_to(box.get_center())
        algo_group.to_edge(LEFT, buff=0.3)
 
        self.play(FadeIn(box), Write(algo))
        self.wait(2)
        self.play(Write(heading))
        # ===================== RIGHT PANEL SETUP =====================
        right_start_x = algo_group.get_right()[0] + 0.6
 
        def place_right(mob, ref=None, buff=0.3):
            if ref is not None:
                mob.next_to(ref, DOWN, buff=buff)

                # Fix X AFTER next_to (this is key)
            mob.set_x(right_start_x + mob.width / 2)

            return mob
 
        # ===================== INTRO TEXT =====================
        text1 = Text("Let the  TOTAL WEIGHT  at TIME = (t) be:", font_size=16, color=YELLOW)
        place_right(text1,heading, buff=0.4)
 
        formula1 = MathTex(
            r"\boldsymbol{W^{(t)} ={upweight}^{(t)} + {downweight}^{(t)}}",
            font_size=24
        ).set_color(WHITE)
        place_right(formula1, text1, buff=0.2)
 
        self.play(Write(text1), Write(formula1))
        self.wait(1.5)
 
        # ===================== THE WEIGHT BAR — 50/50 =====================
        # Bar dimensions
        bar_total_w = 4.2
        bar_h = 0.6
        bar_center_y = 0.6  # vertical center of bar on screen
 
        # We track the split ratio as a ValueTracker
        ratio = ValueTracker(0.5)  # 0.5 = 50/50
 
        # Helper: build the two-colour bar given a ratio value
        def make_bar(r):
            """r = fraction of blue (upweight). Returns VGroup(blue_rect, orange_rect, border)."""
            blue_w = bar_total_w * r
            orange_w = bar_total_w * (1 - r)
 
            blue_rect = Rectangle(width=blue_w, height=bar_h, fill_color=BLUE_D, fill_opacity=1,
                                  stroke_width=0)
            orange_rect = Rectangle(width=orange_w, height=bar_h, fill_color=ORANGE, fill_opacity=1,
                                    stroke_width=0)
 
            bar = VGroup(blue_rect, orange_rect).arrange(RIGHT, buff=0)
            bar.set_x(right_start_x + bar_total_w / 2)
            bar.set_y(bar_center_y)
 
            border = Rectangle(width=bar_total_w, height=bar_h,
                                stroke_color=WHITE, stroke_width=2, fill_opacity=0)
            border.move_to(bar.get_center())
 
            return bar, border, blue_rect, orange_rect
 
        bar50, border50, blue50, orange50 = make_bar(0.5)
 
        # Labels inside bar
        up_label_50 = Text("upweight", font_size=14, color=WHITE, weight=BOLD)
        up_label_50.move_to(blue50.get_center())
        down_label_50 = Text("downweight", font_size=14, color=WHITE, weight=BOLD)
        down_label_50.move_to(orange50.get_center())
 
        # downbrace spanning full bar — W(t)
        down_brace = Brace(border50, direction=DOWN, color=WHITE)
        down_brace_text = MathTex(r"\boldsymbol{W^{(t)}}", font_size=26).set_color(WHITE)
        down_brace_text.next_to(down_brace, DOWN, buff=0.1)
 
        # upbrace for blue half — upweight(t)
        up_brace_blue = Brace(blue50, direction=UP, color=BLUE)
        up_brace_blue_text = MathTex(r"\boldsymbol{{upweight}^{(t)}}", font_size=22).set_color(BLUE)
        up_brace_blue_text.next_to(up_brace_blue, UP, buff=0.1)
 
        # upbrace for orange half — downweight(t)
        up_brace_orange = Brace(orange50, direction=UP, color=ORANGE)
        up_brace_orange_text = MathTex(r"\boldsymbol{{downweight}^{(t)}}", font_size=22).set_color(ORANGE)
        up_brace_orange_text.next_to(up_brace_orange, UP, buff=0.1)
 
        bar_group_50 = VGroup(
            bar50, border50,
            up_label_50, down_label_50,
            down_brace, down_brace_text,
            up_brace_blue, up_brace_blue_text,
            up_brace_orange, up_brace_orange_text
        )
 
        self.play(FadeIn(bar50), Create(border50))
        self.play(Write(up_label_50), Write(down_label_50))
        self.play(Create(down_brace), Write(down_brace_text))
        self.play(Create(up_brace_blue), Write(up_brace_blue_text))
        self.play(Create(up_brace_orange), Write(up_brace_orange_text))
        self.wait(1.5)
 
        # ===================== MISTAKE CONTEXT =====================
        mistake_text = Text(
            "Algorithm  makes  a mistake ( CASE  1 ):\nPREDICTED: INVEST (UPWARD)\nOUTCOME: LOSS",
            font_size=15,
            color=PINK,
            line_spacing=1.2,
            weight=BOLD
        )
        mistake_text.set_x(right_start_x + mistake_text.width / 2)
        mistake_text.set_y(-1.4)
        self.play(FadeIn(mistake_text))
        self.wait(1.6)
        #======================ANIMATE 20:80===========================
        bar30, border30, blue30, orange30 = make_bar(0.3)
 
        up_label_70 = Text("upweight", font_size=14, color=WHITE, weight=BOLD)
        up_label_70.move_to(blue70.get_center())
        down_label_70 = Text("downweight", font_size=14, color=WHITE, weight=BOLD)
        down_label_70.move_to(orange70.get_center())
 
        up_brace_blue30 = Brace(blue70, direction=UP, color=BLUE)
        up_brace_blue30_text = MathTex(r"\boldsymbol{{upweight}^{(t)}}", font_size=22).set_color(BLUE)
        up_brace_blue30_text.next_to(up_brace_blue30, UP, buff=0.1)
 
        up_brace_orange30 = Brace(orange70, direction=UP, color=ORANGE)
        up_brace_orange30_text = MathTex(r"\boldsymbol{{downweight}^{(t)}}", font_size=22).set_color(ORANGE)
        up_brace_orange30_text.next_to(up_brace_orange30, UP, buff=0.1)
 
        down_brace30 = Brace(border70, direction=DOWN, color=WHITE)
        down_brace30_text = MathTex(r"\boldsymbol{W^{(t)}}", font_size=26).set_color(WHITE)
        down_brace30_text.next_to(down_brace30, DOWN, buff=0.1)
 
 
        # Animate: transform 50/50 bar → 70/30 bar
        self.play(
            ReplacementTransform(bar50, bar70),
            ReplacementTransform(border50, border70),
            ReplacementTransform(up_label_50, up_label_70),
            ReplacementTransform(down_label_50, down_label_70),
            ReplacementTransform(up_brace_blue, up_brace_blue30),
            ReplacementTransform(up_brace_blue_text, up_brace_blue30_text),
            ReplacementTransform(up_brace_orange, up_brace_orange30),
            ReplacementTransform(up_brace_orange_text, up_brace_orange30_text),
            ReplacementTransform(down_brace, down_brace30),
            ReplacementTransform(down_brace_text, down_brace30_text),
            run_time=1.8
        )
        self.wait(1.2)
        self.remove(bar30, border30, up_label_70, down_label_70, up_brace_blue30, up_brace_blue30_text,
                    up_brace_orange30, up_brace_orange30_text, down_brace30, down_brace30_text)
        # ===================== ANIMATE BAR 50→70 =====================
        # Build the 70/30 bar
        bar70, border70, blue70, orange70 = make_bar(0.7)
 
        up_label_70 = Text("upweight", font_size=14, color=WHITE, weight=BOLD)
        up_label_70.move_to(blue70.get_center())
        down_label_70 = Text("downweight", font_size=14, color=WHITE, weight=BOLD)
        down_label_70.move_to(orange70.get_center())
 
        up_brace_blue70 = Brace(blue70, direction=UP, color=BLUE)
        up_brace_blue70_text = MathTex(r"\boldsymbol{{upweight}^{(t)}}", font_size=22).set_color(BLUE)
        up_brace_blue70_text.next_to(up_brace_blue70, UP, buff=0.1)
 
        up_brace_orange70 = Brace(orange70, direction=UP, color=ORANGE)
        up_brace_orange70_text = MathTex(r"\boldsymbol{{downweight}^{(t)}}", font_size=22).set_color(ORANGE)
        up_brace_orange70_text.next_to(up_brace_orange70, UP, buff=0.1)
 
        down_brace70 = Brace(border70, direction=DOWN, color=WHITE)
        down_brace70_text = MathTex(r"\boldsymbol{W^{(t)}}", font_size=26).set_color(WHITE)
        down_brace70_text.next_to(down_brace70, DOWN, buff=0.1)
 
        # Percentage labels
        pct_blue = Text("70%", font_size=14, color=PINK, weight=BOLD)
        pct_blue.next_to(up_brace_blue70_text, RIGHT, buff=0.1)
        pct_orange = Text("30%", font_size=14, color=PINK, weight=BOLD)
        pct_orange.next_to(up_brace_orange70_text, RIGHT, buff=0.2)
 
        # Animate: transform 50/50 bar → 70/30 bar
        self.play(
            ReplacementTransform(bar50, bar70),
            ReplacementTransform(border50, border70),
            ReplacementTransform(up_label_50, up_label_70),
            ReplacementTransform(down_label_50, down_label_70),
            ReplacementTransform(up_brace_blue, up_brace_blue70),
            ReplacementTransform(up_brace_blue_text, up_brace_blue70_text),
            ReplacementTransform(up_brace_orange, up_brace_orange70),
            ReplacementTransform(up_brace_orange_text, up_brace_orange70_text),
            ReplacementTransform(down_brace, down_brace70),
            ReplacementTransform(down_brace_text, down_brace70_text),
            run_time=1.5
        )
        self.play(Write(pct_blue), Write(pct_orange))
        self.wait(1.2)
 
        # ===================== CONCLUSION FORMULA =====================
        # Since upweight ≥ downweight → upweight ≥ W(t)/2
        # ---- Lines (separate, clean) ----
        line1 = Text("For mistake case:", font_size=18, color=PURE_GREEN,weight=BOLD)

        line2 = MathTex(
    r"\boldsymbol{{Downweight}^{(t)} \leq {Upweight}^{(t)}}",
    font_size=26
).set_color(WHITE)

        line3 = Text("Adding UpWeight to both sides", font_size=16, color=BLUE,weight=BOLD)

        line4 = MathTex(
    r"\boldsymbol{{Downweight}^{(t)} + {Upweight}^{(t)} \leq 2\,{Upweight}^{(t)}}",
    font_size=26
).set_color(WHITE)

        # ---- Arrange neatly ----
        conc_group = VGroup(line1, line2, line3, line4)\
    .arrange(DOWN, aligned_edge=LEFT, buff=0.2)

        # ---- Position on right side ----
        conc_group.set_x(right_start_x + conc_group.width / 2)
        conc_group.set_y(-1.4)

        # ---- Animate ----
        self.play(FadeOut(mistake_text))
        self.play(Write(line1))
        self.play(Write(line2))
        self.play(Write(line3))
        self.play(Write(line4))
        self.wait(0.5)
        conc_formula = MathTex(
        r"\frac{W^{(t)}}{2} \leq {Upweight}^{(t)}",
        font_size=36
        )

        # Color styling (better slicing)
        conc_formula.set_color(WHITE)
        conc_formula[0][0:5].set_color(YELLOW)   # W(t)/2
        conc_formula[0][5:].set_color(BLUE_C)    # UpWeight(t)

        # Position
        conc_formula.set_x(right_start_x + conc_formula.width / 2)
        conc_formula.set_y(-2.9)

        # Animate
        self.play(Write(conc_formula))
        self.wait(0.5)
        # Glowing box around final formula
        glow_box = SurroundingRectangle(conc_formula, color=YELLOW, buff=0.18, stroke_width=3)
        glow_box.set_fill(YELLOW, opacity=0.07)
        glow_layers = VGroup(*[
            SurroundingRectangle(
                conc_formula,
                color=YELLOW,
                buff=0.18 + i * 0.07,
                stroke_width=max(0.2, 2.5 - i * 0.38),
                stroke_opacity=max(0.0, 0.3 - i * 0.05)
            )
            for i in range(1, 7)
        ])
 
        self.play(Create(glow_box), FadeIn(glow_layers))
        for _ in range(2):
            self.play(
                VGroup(glow_box, glow_layers).animate.scale(1.04),
                rate_func=there_and_back,
                run_time=0.7
            )
        self.wait(3)
        self.clear()
        self.play(FadeIn(box), Write(algo))
        self.wait(2)
        self.play(Write(heading))
        next_text = Text(
            "Now for  TIME = (t+1):",
            font_size=18,
            color=YELLOW,
            weight=BOLD
        )
        place_right(next_text, heading, buff=0.7)
        self.play(Write(next_text))
        self.wait(0.6)

        # ===================== STEP 2: Expert sets =====================
        # Algorithm predicted 1, outcome = 0  → mistake
        case_text = Text(
            "Predicted: 1   |   Outcome: 0   →   MISTAKE",
            font_size=14,
            color=PINK,
            weight=BOLD
        )
        place_right(case_text, next_text, buff=0.28)
        self.play(FadeIn(case_text))
        self.wait(0.5)

        # Expert sets
        sets_tex = MathTex(
            r"\boldsymbol{U^{(t)} = \{E_1, E_2, E_5\}}",
            r"\quad",
            r"\boldsymbol{D^{(t)} = \{E_3, E_4\}}",
            font_size=22
        )
        sets_tex[0].set_color(BLUE_C)
        sets_tex[2].set_color(ORANGE)
        place_right(sets_tex, case_text, buff=0.32)
        self.play(Write(sets_tex))
        self.wait(0.8)

        # ===================== STEP 3: W(t+1) definition =====================
        wdef_text = Text(
            "W(t+1)  =  upweight(t+1)  +  downweight(t+1)",
            font_size=15,
            color=WHITE,
            weight=BOLD
        )
        place_right(wdef_text, sets_tex, buff=0.4)
        self.play(Write(wdef_text))
        self.wait(0.7)

        # ===================== STEP 4: Expansion — ONE LINE with upbraces =====================
        expand_label = Text(
            "Expanding each expert's new weight:",
            font_size=14,
            color=YELLOW,
            weight=BOLD
        )
        place_right(expand_label, wdef_text, buff=0.36)
        self.play(Write(expand_label))
        self.wait(0.3)
class S04_WeightUpdate(Scene):
    def construct(self):
        # ===================== HEADING =====================
        heading = Text("MISTAKES BY ALGORITHM: ", gradient=(BLUE, GREEN), font_size=30, weight=BOLD)
        heading.to_corner(UR, buff=0.5)
        heading.shift(LEFT * 0.5)

        # ===================== ALGO BOX (LEFT) =====================
        algo = MathTex(
            r"""\boldsymbol{
            \begin{aligned}
            &{ALGORITHM}:\\
            &L1. { Weighted-Majority}(E, T, n, \gamma) \\
            &L2. { for } i = 1 { to } n \\
            &L3. w_i^{(1)} = 1 \\
            &L4. {for } t = 1 { to } T \\
            &L5. {each } E_i \in E { predicts } q_i^{(t)} \\
            &L6. U = \{E_i : q_i^{(t)} = 1\} \\
            &L7. {upweight}^{(t)} = \sum_{i:E_i \in U} w_i^{(t)} \\
            &L8. D = \{E_i : q_i^{(t)} = 0\} \\
            &L9. {downweight}^{(t)} = \sum_{i:E_i \in D} w_i^{(t)} \\
            &L10. {if } {upweight}^{(t)} \ge {downweight}^{(t)} \\
            &L11. p^{(t)} = 1 \\
            &L12. {else } p^{(t)} = 0 \\
            &L13. \text{outcome } o^{(t)} \text{ is revealed} \\
            &L14. \textbf{for } i = 1 \text{ to } n \\
            &L15. \textbf{if } q_i^{(t)} \ne o^{(t)} \\
            &L16. w_i^{(t+1)} = (1 - \gamma) w_i^{(t)} \\
            &L17. \textbf{else } w_i^{(t+1)} = w_i^{(t)} \\
            &L18. \textbf{return } p^{(t)}
            \end{aligned}}
            """,
            font_size=18
        ).set_color(WHITE)

        box = RoundedRectangle(
            corner_radius=0.3,
            width=algo.width + 1,
            height=algo.height + 1,
            color=BLUE_D,
            stroke_width=0.5
        ).set_fill(color="#081A3D", opacity=0.9)

        algo_group = VGroup(box, algo)
        algo.move_to(box.get_center())
        algo_group.to_edge(LEFT, buff=0.3)

        self.play(FadeIn(box), Write(algo))
        self.wait(2)
        self.play(Write(heading))

        # ===================== RIGHT PANEL SETUP =====================
        right_start_x = algo_group.get_right()[0] + 0.6

        def place_right(mob, ref=None, buff=0.3):
            if ref is not None:
                mob.next_to(ref, DOWN, buff=buff)
            mob.set_x(right_start_x + mob.width / 2)
            return mob

        # ===================== INTRO TEXT =====================
        text1 = Text("Let the  TOTAL WEIGHT  at TIME = (t) be:", font_size=16, color=YELLOW, weight=BOLD)
        place_right(text1, heading, buff=0.4)

        formula1 = MathTex(
            r"\boldsymbol{W^{(t)} = \text{upweight}^{(t)} + \text{downweight}^{(t)}}",
            font_size=24
        ).set_color(WHITE)
        place_right(formula1, text1, buff=0.2)

        self.play(Write(text1), Write(formula1))
        self.wait(1.5)

        # ===================== WEIGHT BAR — 50/50 =====================
        bar_total_w = 4.2
        bar_h = 0.6
        bar_center_y = 0.55

        def make_bar(r):
            blue_w = bar_total_w * r
            orange_w = bar_total_w * (1 - r)
            blue_rect = Rectangle(width=blue_w, height=bar_h, fill_color=BLUE_D,
                                   fill_opacity=1, stroke_width=0)
            orange_rect = Rectangle(width=orange_w, height=bar_h, fill_color=ORANGE,
                                     fill_opacity=1, stroke_width=0)
            bar = VGroup(blue_rect, orange_rect).arrange(RIGHT, buff=0)
            bar.set_x(right_start_x + bar_total_w / 2)
            bar.set_y(bar_center_y)
            border = Rectangle(width=bar_total_w, height=bar_h,
                                stroke_color=WHITE, stroke_width=2, fill_opacity=0)
            border.move_to(bar.get_center())
            return bar, border, blue_rect, orange_rect

        bar50, border50, blue50, orange50 = make_bar(0.5)

        up_label_50 = Text("upweight", font_size=14, color=WHITE, weight=BOLD)
        up_label_50.move_to(blue50.get_center())
        down_label_50 = Text("downweight", font_size=14, color=WHITE, weight=BOLD)
        down_label_50.move_to(orange50.get_center())

        down_brace = Brace(border50, direction=DOWN, color=WHITE)
        down_brace_text = MathTex(r"\boldsymbol{W^{(t)}}", font_size=26).set_color(WHITE)
        down_brace_text.next_to(down_brace, DOWN, buff=0.1)

        up_brace_blue = Brace(blue50, direction=UP, color=BLUE)
        up_brace_blue_text = MathTex(r"\boldsymbol{\text{upweight}^{(t)}}", font_size=22).set_color(BLUE)
        up_brace_blue_text.next_to(up_brace_blue, UP, buff=0.1)

        up_brace_orange = Brace(orange50, direction=UP, color=ORANGE)
        up_brace_orange_text = MathTex(r"\boldsymbol{\text{downweight}^{(t)}}", font_size=22).set_color(ORANGE)
        up_brace_orange_text.next_to(up_brace_orange, UP, buff=0.1)

        self.play(FadeIn(bar50), Create(border50))
        self.play(Write(up_label_50), Write(down_label_50))
        self.play(Create(down_brace), Write(down_brace_text))
        self.play(Create(up_brace_blue), Write(up_brace_blue_text))
        self.play(Create(up_brace_orange), Write(up_brace_orange_text))
        self.wait(1.5)

        # ===================== MISTAKE CONTEXT =====================
        mistake_text = Text(
            "Algorithm  makes  a mistake ( CASE  1 ):\nPREDICTED: INVEST (UPWARD)\nOUTCOME: LOSS",
            font_size=15, color=PINK, line_spacing=1.2, weight=BOLD
        )
        mistake_text.set_x(right_start_x + mistake_text.width / 2)
        mistake_text.set_y(-1.5)
        self.play(FadeIn(mistake_text))
        self.wait(1.6)

        # ===================== ANIMATE BAR 50→70 =====================
        bar70, border70, blue70, orange70 = make_bar(0.7)

        up_label_70 = Text("upweight", font_size=14, color=WHITE, weight=BOLD)
        up_label_70.move_to(blue70.get_center())
        down_label_70 = Text("downweight", font_size=14, color=WHITE, weight=BOLD)
        down_label_70.move_to(orange70.get_center())

        up_brace_blue70 = Brace(blue70, direction=UP, color=BLUE)
        up_brace_blue70_text = MathTex(r"\boldsymbol{\text{upweight}^{(t)}}", font_size=22).set_color(BLUE)
        up_brace_blue70_text.next_to(up_brace_blue70, UP, buff=0.1)

        up_brace_orange70 = Brace(orange70, direction=UP, color=ORANGE)
        up_brace_orange70_text = MathTex(r"\boldsymbol{\text{downweight}^{(t)}}", font_size=22).set_color(ORANGE)
        up_brace_orange70_text.next_to(up_brace_orange70, UP, buff=0.1)

        down_brace70 = Brace(border70, direction=DOWN, color=WHITE)
        down_brace70_text = MathTex(r"\boldsymbol{W^{(t)}}", font_size=26).set_color(WHITE)
        down_brace70_text.next_to(down_brace70, DOWN, buff=0.1)

        pct_blue = Text("70%", font_size=14, color=PINK, weight=BOLD)
        pct_blue.next_to(up_brace_blue70_text, RIGHT, buff=0.1)
        pct_orange = Text("30%", font_size=14, color=PINK, weight=BOLD)
        pct_orange.next_to(up_brace_orange70_text, RIGHT, buff=0.2)

        self.play(
            ReplacementTransform(bar50, bar70),
            ReplacementTransform(border50, border70),
            ReplacementTransform(up_label_50, up_label_70),
            ReplacementTransform(down_label_50, down_label_70),
            ReplacementTransform(up_brace_blue, up_brace_blue70),
            ReplacementTransform(up_brace_blue_text, up_brace_blue70_text),
            ReplacementTransform(up_brace_orange, up_brace_orange70),
            ReplacementTransform(up_brace_orange_text, up_brace_orange70_text),
            ReplacementTransform(down_brace, down_brace70),
            ReplacementTransform(down_brace_text, down_brace70_text),
            run_time=1.5
        )
        self.play(Write(pct_blue), Write(pct_orange))
        self.wait(1.2)

        # ===================== CONCLUSION FORMULA =====================
        line1 = Text("For mistake case:", font_size=18, color=PURE_GREEN, weight=BOLD)
        line2 = MathTex(
            r"\boldsymbol{\text{Downweight}^{(t)} \leq \text{Upweight}^{(t)}}",
            font_size=26
        ).set_color(WHITE)
        line3 = Text("Adding UpWeight to both sides", font_size=16, color=BLUE, weight=BOLD)
        line4 = MathTex(
            r"\boldsymbol{\text{Downweight}^{(t)} + \text{Upweight}^{(t)} \leq 2\,\text{Upweight}^{(t)}}",
            font_size=24
        ).set_color(WHITE)

        conc_group = VGroup(line1, line2, line3, line4).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        conc_group.set_x(right_start_x + conc_group.width / 2)
        conc_group.set_y(-1.5)

        self.play(FadeOut(mistake_text))
        self.play(Write(line1))
        self.play(Write(line2))
        self.play(Write(line3))
        self.play(Write(line4))
        self.wait(0.5)

        conc_formula = MathTex(
            r"\boldsymbol{\frac{W^{(t)}}{2} \leq \text{Upweight}^{(t)}}",
            font_size=34
        )
        conc_formula.set_color(WHITE)
        conc_formula[0][0:5].set_color(YELLOW)
        conc_formula[0][5:].set_color(BLUE_C)
        conc_formula.set_x(right_start_x + conc_formula.width / 2)
        conc_formula.set_y(-3)

        self.play(Write(conc_formula))
        self.wait(0.5)

        glow_box = SurroundingRectangle(conc_formula, color=YELLOW, buff=0.18, stroke_width=3)
        glow_box.set_fill(YELLOW, opacity=0.07)
        glow_layers = VGroup(*[
            SurroundingRectangle(
                conc_formula, color=YELLOW,
                buff=0.18 + i * 0.07,
                stroke_width=max(0.2, 2.5 - i * 0.38),
                stroke_opacity=max(0.0, 0.3 - i * 0.05)
            )
            for i in range(1, 7)
        ])
        self.play(Create(glow_box), FadeIn(glow_layers))
        for _ in range(2):
            self.play(
                VGroup(glow_box, glow_layers).animate.scale(1.04),
                rate_func=there_and_back, run_time=0.7
            )
        self.wait(2)

        # ===================== CLEAR → SCENE 2 SETUP =====================
        self.play(FadeOut(VGroup(
            text1, formula1,
            bar70, border70, up_label_70, down_label_70,
            up_brace_blue70, up_brace_blue70_text,
            up_brace_orange70, up_brace_orange70_text,
            down_brace70, down_brace70_text,
            pct_blue, pct_orange,
            line1, line2, line3, line4,
            conc_formula, glow_box, glow_layers
        )))
        self.wait(0.4)

        # ===================== TIME (t+1) SECTION =====================
        next_text = Text("Now for  TIME = (t+1):", font_size=18, color=YELLOW, weight=BOLD)
        place_right(next_text, heading, buff=0.7)
        self.play(Write(next_text))
        self.wait(0.6)

        case_text = Text(
            "Predicted: 1   |   Outcome: 0   →   MISTAKE",
            font_size=14, color=PINK, weight=BOLD
        )
        place_right(case_text, next_text, buff=0.28)
        self.play(FadeIn(case_text))
        self.wait(0.5)

        sets_tex = MathTex(
            r"\boldsymbol{U^{(t)} = \{E_1, E_2, E_5\}}",
            r"\quad",
            r"\boldsymbol{D^{(t)} = \{E_3, E_4\}}",
            font_size=22
        )
        sets_tex[0].set_color(BLUE_C)
        sets_tex[2].set_color(ORANGE)
        place_right(sets_tex, case_text, buff=0.32)
        self.play(Write(sets_tex))
        self.wait(0.8)

        wdef_text = Text(
            "W(t+1)  =  upweight(t+1)  +  downweight(t+1)",
            font_size=15, color=WHITE, weight=BOLD
        )
        place_right(wdef_text, sets_tex, buff=0.38)
        self.play(Write(wdef_text))
        self.wait(0.7)

        expand_label = Text(
            "Expanding each expert's new weight:",
            font_size=14, color=YELLOW, weight=BOLD
        )
        place_right(expand_label, wdef_text, buff=0.32)
        self.play(Write(expand_label))
        self.wait(0.3)

        # ---- Single-line expansion ----
        expand_line = MathTex(
            r"\boldsymbol{(1{-}\gamma)w_{E_1}^{(t)} + (1{-}\gamma)w_{E_2}^{(t)} + (1{-}\gamma)w_{E_5}^{(t)}}",
            r"\boldsymbol{\ +\ }",
            r"\boldsymbol{w_{E_3}^{(t)} + w_{E_4}^{(t)}}",
            font_size=25
        )
        expand_line[0].set_color(BLUE_C)
        expand_line[1].set_color(WHITE)
        expand_line[2].set_color(ORANGE)
        place_right(expand_line, expand_label, buff=0.28)
        self.play(Write(expand_line))
        self.wait(0.5)

        # ---- DOWN-braces (below the line) ----
        ub_up_exp = Brace(expand_line[0], direction=DOWN, color=BLUE_C)
        ub_up_exp_lbl = MathTex(
            r"\boldsymbol{\text{upweight}^{(t+1)}}", font_size=14
        ).set_color(BLUE_C)
        ub_up_exp_lbl.next_to(ub_up_exp, DOWN, buff=0.08)

        ub_down_exp = Brace(expand_line[2], direction=DOWN, color=ORANGE)
        ub_down_exp_lbl = MathTex(
            r"\boldsymbol{\text{downweight}^{(t+1)}}", font_size=14
        ).set_color(ORANGE)
        ub_down_exp_lbl.next_to(ub_down_exp, DOWN, buff=0.08)

        self.play(Create(ub_up_exp), Write(ub_up_exp_lbl))
        self.play(Create(ub_down_exp), Write(ub_down_exp_lbl))
        self.wait(1.0)

        # ===================== STEP 5: Factor out (1-γ) — label then transform, then remove label =====================
        factor_label = Text(
            "Factoring out  (1−γ)  from upweight terms:",
            font_size=14, color=YELLOW, weight=BOLD
        )
        # Place factor_label BELOW the downbraces
        brace_bottom = VGroup(ub_up_exp, ub_up_exp_lbl, ub_down_exp, ub_down_exp_lbl)
        factor_label.next_to(brace_bottom, DOWN, buff=0.28)
        factor_label.set_x(right_start_x + factor_label.width / 2)
        self.play(Write(factor_label))
        self.wait(0.5)

        # Build factored form at same position as expand_line
        factored = MathTex(
            r"\boldsymbol{(1{-}\gamma)}",
            r"\boldsymbol{(}",
            r"\boldsymbol{w_{E_1}^{(t)}{+}w_{E_2}^{(t)}{+}w_{E_5}^{(t)}}",
            r"\boldsymbol{)}",
            r"\boldsymbol{\ +\ }",
            r"\boldsymbol{(}",
            r"\boldsymbol{w_{E_3}^{(t)}{+}w_{E_4}^{(t)}}",
            r"\boldsymbol{)}",
            font_size=25
        )
        factored[0].set_color(GREEN)
        factored[1].set_color(WHITE)
        factored[2].set_color(BLUE_C)
        factored[3].set_color(WHITE)
        factored[4].set_color(WHITE)
        factored[5].set_color(WHITE)
        factored[6].set_color(ORANGE)
        factored[7].set_color(WHITE)
        factored.move_to(expand_line.get_center())

        # Fade down-braces + transform expansion → factored, then remove factor_label
        self.play(
            FadeOut(ub_up_exp), FadeOut(ub_up_exp_lbl),
            FadeOut(ub_down_exp), FadeOut(ub_down_exp_lbl),
            run_time=0.4
        )
        self.play(ReplacementTransform(expand_line, factored), run_time=1.2)
        self.play(FadeOut(factor_label), run_time=0.4)   # ← remove label after transform
        self.wait(0.6)

        # ---- Underbraces on factored form ----
        up_inner = VGroup(factored[1], factored[2], factored[3])
        ub_up = Brace(up_inner, direction=DOWN, color=BLUE_C)
        ub_up_lbl = MathTex(
            r"\boldsymbol{\text{upweight}^{(t)}}", font_size=13
        ).set_color(BLUE_C)
        ub_up_lbl.next_to(ub_up, DOWN, buff=0.07)

        down_inner = VGroup(factored[5], factored[6], factored[7])
        ub_down = Brace(down_inner, direction=DOWN, color=ORANGE)
        ub_down_lbl = MathTex(
            r"\boldsymbol{\text{downweight}^{(t)}}", font_size=25
        ).set_color(ORANGE)
        ub_down_lbl.next_to(ub_down, DOWN, buff=0.07)

        self.play(Create(ub_up), Write(ub_up_lbl))
        self.play(Create(ub_down), Write(ub_down_lbl))
        self.wait(0.9)

        # ===================== STEP 6: Compact substitution (in-place) =====================
        compact = MathTex(
            r"\boldsymbol{(1{-}\gamma)\cdot\text{upweight}^{(t)}}",
            r"\boldsymbol{\ +\ }",
            r"\boldsymbol{\text{downweight}^{(t)}}",
            font_size=25
        )
        compact[0].set_color(BLUE_C)
        compact[0][0:7].set_color(GREEN)
        compact[1].set_color(WHITE)
        compact[2].set_color(ORANGE)
        compact.move_to(factored.get_center())

        self.play(
            FadeOut(ub_up), FadeOut(ub_up_lbl),
            FadeOut(ub_down), FadeOut(ub_down_lbl),
            run_time=0.4
        )
        self.play(ReplacementTransform(factored, compact), run_time=1.2)
        self.wait(0.8)

        # ===================== STEP 7: Expand bracket → W(t) underbrace (in-place) =====================
        rearrange_label = Text(
            "Expanding the bracket:", font_size=14, color=YELLOW, weight=BOLD
        )
        rearrange_label.next_to(compact, DOWN, buff=0.45)
        rearrange_label.set_x(right_start_x + rearrange_label.width / 2)
        self.play(Write(rearrange_label))
        self.wait(0.25)

        rearranged = MathTex(
            r"\boldsymbol{\text{upweight}^{(t)} + \text{downweight}^{(t)}}",
            r"\boldsymbol{\ -\ \gamma\cdot\text{upweight}^{(t)}}",
            font_size=25
        )
        rearranged[0].set_color(BLUE_C)
        rearranged[1].set_color(PINK)
        rearranged.move_to(compact.get_center())

        self.play(
            FadeOut(rearrange_label),
            ReplacementTransform(compact, rearranged),
            run_time=1.2
        )
        self.wait(0.5)

        ub_wt = Brace(rearranged[0], direction=DOWN, color=YELLOW)
        ub_wt_lbl = MathTex(r"\boldsymbol{W^{(t)}}", font_size=16).set_color(YELLOW)
        ub_wt_lbl.next_to(ub_wt, DOWN, buff=0.08)
        self.play(Create(ub_wt), Write(ub_wt_lbl))
        self.wait(0.9)

        # ===================== STEP 8: Final formula (in-place) =====================
        final_formula = MathTex(
            r"\boldsymbol{W^{(t+1)}}",
            r"\boldsymbol{\ =\ }",
            r"\boldsymbol{W^{(t)}}",
            r"\boldsymbol{\ -\ \gamma\cdot\text{upweight}^{(t)}}",
            font_size=26
        )
        final_formula[0].set_color(GREEN)
        final_formula[1].set_color(WHITE)
        final_formula[2].set_color(YELLOW)
        final_formula[3].set_color(PINK)
        final_formula.move_to(rearranged.get_center())

        self.play(FadeOut(ub_wt), FadeOut(ub_wt_lbl), run_time=0.4)
        self.play(ReplacementTransform(rearranged, final_formula), run_time=1.3)
        self.wait(0.6)

        # Glowing box
        glow_box2 = SurroundingRectangle(final_formula, color=GREEN, buff=0.18, stroke_width=3)
        glow_box2.set_fill(GREEN, opacity=0.06)
        glow_layers2 = VGroup(*[
            SurroundingRectangle(
                final_formula, color=GREEN,
                buff=0.18 + i * 0.07,
                stroke_width=max(0.2, 2.5 - i * 0.4),
                stroke_opacity=max(0.0, 0.28 - i * 0.05)
            )
            for i in range(1, 6)
        ])
        self.play(Create(glow_box2), FadeIn(glow_layers2))
        for _ in range(2):
            self.play(
                VGroup(glow_box2, glow_layers2).animate.scale(1.04),
                rate_func=there_and_back, run_time=0.7
            )
        self.wait(1.2)

        # ===================== STEP 9: Clear panel → move boxed formula below heading =====================
        right_panel_all = VGroup(
            next_text, case_text, sets_tex,
            wdef_text, expand_label,
        )
        boxed_final = VGroup(final_formula, glow_box2, glow_layers2)

        self.play(FadeOut(right_panel_all), run_time=1.0)
        self.wait(0.3)

        target_pos = heading.get_center() + DOWN * 1.6
        target_pos[0] = right_start_x + final_formula.width / 2
        self.play(boxed_final.animate.move_to(target_pos), run_time=1.2)
        self.wait(3)

       
# ════════════════════════════════════════════════════════════════════════════
# SCENE 5 - Total Weight Dynamics (Mistake Case)
# ════════════════════════════════════════════════════════════════════════════

class S05_TotalWeightMistake(Scene):
    def construct(self):
        self.camera.background_color = BLACK
        
        weight_title = Text("Total Weight Dynamics", font_size=36, color=GOLD, weight=BOLD)
        weight_title.to_edge(UP, buff=0.5)
        line4 = Line(weight_title.get_left(), weight_title.get_right(), color=GOLD, stroke_width=2)
        line4.next_to(weight_title, DOWN, buff=0.1)
        
        self.play(Write(weight_title), Create(line4))
        
        W_def = MathTex(r"W(t) = \sum_{i=1}^n w_i(t)", color=BLUE, font_size=36)
        W_def.next_to(line4, DOWN, buff=0.5)
        self.play(Write(W_def))
        
        split_text = Text("Split experts by prediction:", font_size=22, color=WHITE)
        split_text.next_to(W_def, DOWN, buff=0.5).to_edge(LEFT, buff=1.0)
        self.play(FadeIn(split_text))
        
        U_def = MathTex(r"U(t) = \text{weight predicting 1}", color=GREEN, font_size=28)
        D_def = MathTex(r"D(t) = \text{weight predicting 0}", color=PINK, font_size=28)
        VGroup(U_def, D_def).arrange(DOWN, buff=0.2).next_to(split_text, DOWN, buff=0.3).to_edge(LEFT, buff=1.2)
        
        self.play(Write(U_def))
        self.play(Write(D_def))
        
        W_eq = MathTex(r"W(t) = U(t) + D(t)", color=ORANGE, font_size=32)
        W_eq.next_to(D_def, DOWN, buff=0.3).to_edge(LEFT, buff=1.2)
        self.play(Write(W_eq))
        self.wait(1)
        
        case1_title = Text("Case 1: Algorithm Makes a Mistake", font_size=26, color=RED, weight=BOLD)
        case1_title.next_to(W_eq, DOWN, buff=0.6).to_edge(LEFT, buff=0.8)
        case1_box = SurroundingRectangle(case1_title, color=RED, fill_opacity=0.08, buff=0.15)
        
        self.play(FadeIn(case1_box), Write(case1_title))
        
        update1 = MathTex(r"W(t+1) = (1-\gamma)U(t) + D(t)", color=WHITE, font_size=30)
        update1.next_to(case1_title, DOWN, buff=0.4).to_edge(LEFT, buff=1.2)
        self.play(Write(update1))
        
        simplify1b = MathTex(r"= W(t) - \gamma U(t)", color=BLUE, font_size=30)
        simplify1b.next_to(update1, DOWN, buff=0.3).to_edge(LEFT, buff=1.4)
        self.play(Write(simplify1b))
        
        condition = MathTex(r"\text{Mistake} \Rightarrow U(t) \geq \frac{W(t)}{2}", color=GOLD, font_size=28)
        condition.next_to(simplify1b, DOWN, buff=0.4).to_edge(LEFT, buff=1.2)
        cond_box = SurroundingRectangle(condition, color=GOLD, fill_opacity=0.1, buff=0.15)
        
        self.play(FadeIn(cond_box), Write(condition))
        
        bound1 = MathTex(r"W(t+1) \leq \left(1 - \frac{\gamma}{2}\right) W(t)", 
                         color=GREEN, font_size=30)
        bound1.next_to(condition, DOWN, buff=0.4).to_edge(LEFT, buff=1.0)
        bound_box = SurroundingRectangle(bound1, color=GREEN, fill_opacity=0.1, buff=0.2)
        
        self.play(FadeIn(bound_box), Write(bound1), run_time=1.5)
        
        key_text = Text("KEY: Each mistake shrinks total weight", font_size=20, color=GREEN)
        key_text.next_to(bound1, DOWN, buff=0.3).to_edge(LEFT, buff=1.2)
        self.play(FadeIn(key_text))
        
        self.wait(2)
        self.play(FadeOut(weight_title), FadeOut(line4), FadeOut(W_def), FadeOut(split_text),
                  FadeOut(U_def), FadeOut(D_def), FadeOut(W_eq), FadeOut(case1_box),
                  FadeOut(case1_title), FadeOut(update1), FadeOut(simplify1b),
                  FadeOut(cond_box), FadeOut(condition), FadeOut(bound_box),
                  FadeOut(bound1), FadeOut(key_text), run_time=0.6)

# ════════════════════════════════════════════════════════════════════════════
# SCENE 6 - No Mistake Case
# ════════════════════════════════════════════════════════════════════════════

class S06_NoMistake(Scene):
    def construct(self):
        self.camera.background_color = BLACK
        
        case2_title = Text("Case 2: Algorithm Is Correct", font_size=26, color=GREEN, weight=BOLD)
        case2_title.to_edge(UP, buff=0.5)
        case2_box = SurroundingRectangle(case2_title, color=GREEN, fill_opacity=0.08, buff=0.15)
        
        self.play(FadeIn(case2_box), Write(case2_title))
        
        update2 = MathTex(r"W(t+1) = U(t) + (1-\gamma)D(t)", color=WHITE, font_size=32)
        update2.next_to(case2_title, DOWN, buff=0.5)
        self.play(Write(update2))
        
        simplify2 = MathTex(r"= W(t) - \gamma D(t)", color=BLUE, font_size=32)
        simplify2.next_to(update2, DOWN, buff=0.3)
        self.play(Write(simplify2))
        
        condition2 = MathTex(r"\text{Correct} \Rightarrow D(t) \leq \frac{W(t)}{2}", color=GOLD, font_size=28)
        condition2.next_to(simplify2, DOWN, buff=0.4)
        cond2_box = SurroundingRectangle(condition2, color=GOLD, fill_opacity=0.1, buff=0.15)
        
        self.play(FadeIn(cond2_box), Write(condition2))
        
        bound2 = MathTex(r"W(t+1) \geq \left(1 - \frac{\gamma}{2}\right) W(t)", color=PURPLE, font_size=32)
        bound2.next_to(condition2, DOWN, buff=0.4)
        bound2_box = SurroundingRectangle(bound2, color=PURPLE, fill_opacity=0.1, buff=0.2)
        
        self.play(FadeIn(bound2_box), Write(bound2))
        
        summary = Text("In both cases: W(t) never increases", font_size=22, color=WHITE)
        summary.next_to(bound2, DOWN, buff=0.5)
        self.play(Write(summary))
        
        self.wait(2)
        self.play(FadeOut(case2_title), FadeOut(case2_box), FadeOut(update2), 
                  FadeOut(simplify2), FadeOut(cond2_box), FadeOut(condition2),
                  FadeOut(bound2_box), FadeOut(bound2), FadeOut(summary), run_time=0.6)

# ════════════════════════════════════════════════════════════════════════════
# SCENE 7 - Iterating the Bound
# ════════════════════════════════════════════════════════════════════════════

class S07_IteratingBound(Scene):
    def construct(self):
        self.camera.background_color = BLACK
        
        iter_title = Text("Iterating the Bound", font_size=36, color=GOLD, weight=BOLD)
        iter_title.to_edge(UP, buff=0.5)
        line5 = Line(iter_title.get_left(), iter_title.get_right(), color=GOLD, stroke_width=2)
        line5.next_to(iter_title, DOWN, buff=0.1)
        
        self.play(Write(iter_title), Create(line5))
        
        step_iter1 = MathTex(r"W(1) = n", color=GREEN, font_size=32)
        step_iter1.next_to(line5, DOWN, buff=0.5).to_edge(LEFT, buff=1.0)
        
        step_iter2 = MathTex(r"W(\text{after 1st mistake}) \leq \left(1-\frac{\gamma}{2}\right) n", color=ORANGE, font_size=32)
        step_iter2.next_to(step_iter1, DOWN, buff=0.35).to_edge(LEFT, buff=1.0)
        
        step_iter3 = MathTex(r"W(\text{after 2nd mistake}) \leq \left(1-\frac{\gamma}{2}\right)^2 n", color=PURPLE, font_size=32)
        step_iter3.next_to(step_iter2, DOWN, buff=0.35).to_edge(LEFT, buff=1.0)
        
        step_iter_dots = Text("...", font_size=32, color=GREY)
        step_iter_dots.next_to(step_iter3, DOWN, buff=0.2)
        
        step_iter_final = MathTex(r"W(T) \leq n\left(1-\frac{\gamma}{2}\right)^{m_T}", color=YELLOW, font_size=34)
        step_iter_final.next_to(step_iter_dots, DOWN, buff=0.2).to_edge(LEFT, buff=1.0)
        
        self.play(Write(step_iter1))
        self.wait(0.3)
        self.play(Write(step_iter2))
        self.wait(0.3)
        self.play(Write(step_iter3))
        self.wait(0.3)
        self.play(Write(step_iter_dots))
        self.wait(0.3)
        self.play(Write(step_iter_final), run_time=1)
        
        final_box = SurroundingRectangle(step_iter_final, color=YELLOW, fill_opacity=0.1, buff=0.2)
        self.play(Create(final_box))
        
        lb_text = Text("Lower bound from single expert i:", font_size=24, color=BLUE)
        lb_text.next_to(step_iter_final, DOWN, buff=0.6).to_edge(LEFT, buff=1.0)
        self.play(FadeIn(lb_text))
        
        lb_ineq = MathTex(r"W(T) \geq w_i(T) = (1-\gamma)^{m_i^T}", color=PINK, font_size=32)
        lb_ineq.next_to(lb_text, DOWN, buff=0.3).to_edge(LEFT, buff=1.2)
        lb_box = SurroundingRectangle(lb_ineq, color=PINK, fill_opacity=0.1, buff=0.15)
        
        self.play(FadeIn(lb_box), Write(lb_ineq))
        
        combine_text = Text("Combining both bounds:", font_size=22, color=WHITE)
        combine_text.next_to(lb_ineq, DOWN, buff=0.5).to_edge(LEFT, buff=1.0)
        self.play(FadeIn(combine_text))
        
        combined = MathTex(
            r"(1-\gamma)^{m_i^T} \leq n\left(1-\frac{\gamma}{2}\right)^{m_T}",
            color=YELLOW, font_size=32
        )
        combined.next_to(combine_text, DOWN, buff=0.3).to_edge(LEFT, buff=0.8)
        combined_box = SurroundingRectangle(combined, color=YELLOW, fill_opacity=0.1, buff=0.2)
        
        self.play(FadeIn(combined_box), Write(combined), run_time=1.5)
        
        self.wait(2)
        self.play(FadeOut(iter_title), FadeOut(line5), FadeOut(step_iter1),
                  FadeOut(step_iter2), FadeOut(step_iter3), FadeOut(step_iter_dots),
                  FadeOut(step_iter_final), FadeOut(final_box), FadeOut(lb_text),
                  FadeOut(lb_box), FadeOut(lb_ineq), FadeOut(combine_text),
                  FadeOut(combined_box), FadeOut(combined), run_time=0.6)

# ════════════════════════════════════════════════════════════════════════════
# SCENE 8 - Taking Logarithms
# ════════════════════════════════════════════════════════════════════════════

class S08_TakingLogarithms(Scene):
    def construct(self):
        self.camera.background_color = BLACK
        
        log_title = Text("Taking Logarithms", font_size=36, color=GOLD, weight=BOLD)
        log_title.to_edge(UP, buff=0.5)
        line6 = Line(log_title.get_left(), log_title.get_right(), color=GOLD, stroke_width=2)
        line6.next_to(log_title, DOWN, buff=0.1)
        
        self.play(Write(log_title), Create(line6))
        
        start_ineq = MathTex(r"(1-\gamma)^{m_i^T} \leq n\left(1-\frac{\gamma}{2}\right)^{m_T}", color=WHITE, font_size=32)
        start_ineq.next_to(line6, DOWN, buff=0.5).to_edge(LEFT, buff=0.5)
        self.play(Write(start_ineq))
        
        log_arrow = Text("Take ln (preserves order since ln is increasing)", font_size=20, color=BLUE)
        log_arrow.next_to(start_ineq, DOWN, buff=0.4)
        self.play(FadeIn(log_arrow))
        
        log_result = MathTex(
            r"m_i^T \ln(1-\gamma) \leq \ln n + m_T \ln\!\left(1-\frac{\gamma}{2}\right)",
            color=BLUE, font_size=30
        )
        log_result.next_to(log_arrow, DOWN, buff=0.4).to_edge(LEFT, buff=0.5)
        self.play(Write(log_result), run_time=1.2)
        
        ineq_text = Text("Using ln(1-x) ≤ -x for x ∈ (0,1):", font_size=22, color=ORANGE)
        ineq_text.next_to(log_result, DOWN, buff=0.5).to_edge(LEFT, buff=0.8)
        self.play(FadeIn(ineq_text))
        
        ln_ineq = MathTex(r"\ln\!\left(1-\frac{\gamma}{2}\right) \leq -\frac{\gamma}{2}", color=ORANGE, font_size=28)
        ln_ineq.next_to(ineq_text, DOWN, buff=0.2).to_edge(LEFT, buff=1.2)
        self.play(Write(ln_ineq))
        
        substitute = MathTex(r"m_T \ln\!\left(1-\frac{\gamma}{2}\right) \leq -m_T \frac{\gamma}{2}", color=ORANGE, font_size=28)
        substitute.next_to(ln_ineq, DOWN, buff=0.3).to_edge(LEFT, buff=1.0)
        self.play(Write(substitute))
        
        final_log = MathTex(
            r"m_i^T \ln(1-\gamma) \leq \ln n - m_T \frac{\gamma}{2}",
            color=GREEN, font_size=32
        )
        final_log.next_to(substitute, DOWN, buff=0.5).to_edge(LEFT, buff=0.5)
        final_log_box = SurroundingRectangle(final_log, color=GREEN, fill_opacity=0.1, buff=0.2)
        
        self.play(FadeIn(final_log_box), Write(final_log), run_time=1.5)
        
        equation_label = Text("Equation (2)", font_size=18, color=GREEN)
        equation_label.next_to(final_log, RIGHT, buff=0.3)
        self.play(FadeIn(equation_label))
        
        self.wait(2)
        self.play(FadeOut(log_title), FadeOut(line6), FadeOut(start_ineq), FadeOut(log_arrow),
                  FadeOut(log_result), FadeOut(ineq_text), FadeOut(ln_ineq), 
                  FadeOut(substitute), FadeOut(final_log), FadeOut(final_log_box),
                  FadeOut(equation_label), run_time=0.6)

# ════════════════════════════════════════════════════════════════════════════
# SCENE 9 - Lower Bound on ln(1-x)
# ════════════════════════════════════════════════════════════════════════════

class S09_LowerBound(Scene):
    def construct(self):
        self.camera.background_color = BLACK
        
        lb_title = Text("Lower Bound on ln(1-x)", font_size=36, color=GOLD, weight=BOLD)
        lb_title.to_edge(UP, buff=0.5)
        line7 = Line(lb_title.get_left(), lb_title.get_right(), color=GOLD, stroke_width=2)
        line7.next_to(lb_title, DOWN, buff=0.1)
        
        self.play(Write(lb_title), Create(line7))
        
        fx_def = MathTex(r"f(x) = \ln(1-x) + x + x^2", color=PURPLE, font_size=34)
        fx_def.next_to(line7, DOWN, buff=0.5).to_edge(LEFT, buff=0.8)
        self.play(Write(fx_def))
        
        f0 = MathTex(r"f(0) = 0", color=WHITE, font_size=28)
        f0.next_to(fx_def, DOWN, buff=0.3).to_edge(LEFT, buff=1.2)
        self.play(Write(f0))
        
        derivative = MathTex(r"f'(x) = \frac{-1}{1-x} + 1 + 2x = \frac{x(1-2x)}{1-x}", color=BLUE, font_size=28)
        derivative.next_to(f0, DOWN, buff=0.3).to_edge(LEFT, buff=0.8)
        self.play(Write(derivative), run_time=1.5)
        
        sign_analysis = Text("For x ∈ (0, ½]: f'(x) > 0, so f is increasing", font_size=22, color=GREEN)
        sign_analysis.next_to(derivative, DOWN, buff=0.4).to_edge(LEFT, buff=0.8)
        self.play(FadeIn(sign_analysis))
        
        conclusion = MathTex(r"\Rightarrow f(x) \geq 0 \text{ for } x \in (0, \tfrac{1}{2}]", color=GREEN, font_size=30)
        conclusion.next_to(sign_analysis, DOWN, buff=0.4).to_edge(LEFT, buff=0.8)
        concl_box = SurroundingRectangle(conclusion, color=GREEN, fill_opacity=0.1, buff=0.15)
        
        self.play(FadeIn(concl_box), Write(conclusion))
        
        axes = Axes(
            x_range=[-0.05, 0.55, 0.1],
            y_range=[-0.12, 0.18, 0.05],
            x_length=5, y_length=3.5,
            axis_config={"color": GREY, "stroke_width": 1.5},
        )
        axes.to_corner(DR, buff=0.4)
        
        curve = axes.plot(lambda x: np.log(1-x) + x + x**2 if x <= 0.5 else -0.1,
                          x_range=[0.001, 0.5], color=PURPLE, stroke_width=3)
        
        zero_line = axes.plot(lambda x: 0, x_range=[-0.02, 0.52], color=GREY, stroke_width=1.5)
        
        x0_label = MathTex("0", font_size=16, color=GREY).next_to(axes.c2p(0, 0), DOWN, buff=0.08)
        xhalf_label = MathTex("\\frac{1}{2}", font_size=16, color=GREY).next_to(axes.c2p(0.5, 0), DOWN, buff=0.08)
        plus_label = Text("+", font_size=24, color=GREEN).move_to(axes.c2p(0.25, 0.06))
        
        self.play(Create(axes), Create(zero_line))
        self.play(Create(curve), run_time=1.5)
        self.play(FadeIn(x0_label), FadeIn(xhalf_label), FadeIn(plus_label))
        
        final_lb_ineq = MathTex(r"\ln(1-\gamma) \geq -\gamma - \gamma^2", color=GREEN, font_size=36)
        final_lb_ineq.next_to(conclusion, DOWN, buff=0.5).to_edge(LEFT, buff=1.0)
        final_lb_box = SurroundingRectangle(final_lb_ineq, color=GREEN, fill_opacity=0.12, buff=0.25)
        
        self.play(FadeIn(final_lb_box), Write(final_lb_ineq), run_time=1.2)
        
        self.wait(2)
        self.play(FadeOut(lb_title), FadeOut(line7), FadeOut(fx_def), FadeOut(f0),
                  FadeOut(derivative), FadeOut(sign_analysis), FadeOut(concl_box),
                  FadeOut(conclusion), FadeOut(final_lb_box), FadeOut(final_lb_ineq),
                  FadeOut(axes), FadeOut(curve), FadeOut(zero_line),
                  FadeOut(x0_label), FadeOut(xhalf_label), FadeOut(plus_label), run_time=0.6)

# ════════════════════════════════════════════════════════════════════════════
# SCENE 10 - Final Bound
# ════════════════════════════════════════════════════════════════════════════

class S10_FinalBound(Scene):
    def construct(self):
        self.camera.background_color = BLACK
        
        final_title = Text("Final Mistake Bound", font_size=40, color=GOLD, weight=BOLD)
        final_title.to_edge(UP, buff=0.5)
        line9 = Line(final_title.get_left(), final_title.get_right(), color=GOLD, stroke_width=2)
        line9.next_to(final_title, DOWN, buff=0.1)
        
        self.play(Write(final_title), Create(line9))
        
        start_final = MathTex(r"m_T \frac{\gamma}{2} \leq \ln n + m_i^T(\gamma + \gamma^2)", color=WHITE, font_size=32)
        start_final.next_to(line9, DOWN, buff=0.5).to_edge(LEFT, buff=0.5)
        self.play(Write(start_final))
        
        multiply_op = MathTex(r"\times \frac{2}{\gamma}:", color=ORANGE, font_size=28)
        multiply_op.next_to(start_final, DOWN, buff=0.4).to_edge(LEFT, buff=1.0)
        self.play(FadeIn(multiply_op))
        
        after_multiply = MathTex(
            r"m_T \leq \frac{2\ln n}{\gamma} + 2m_i^T(1 + \gamma)",
            color=PURPLE, font_size=32
        )
        after_multiply.next_to(multiply_op, DOWN, buff=0.5).to_edge(LEFT, buff=0.5)
        self.play(Write(after_multiply), run_time=1.2)
        
        final_form = MathTex(
            r"m_T \;\leq\; 2m_i^T(1+\gamma) \;+\; \frac{2\ln n}{\gamma}",
            color=GREEN, font_size=40
        )
        final_form.next_to(after_multiply, DOWN, buff=0.6)
        
        grand_box = RoundedRectangle(
            width=final_form.width + 1.2, height=final_form.height + 0.8,
            corner_radius=0.25, fill_color=GREEN, fill_opacity=0.08,
            stroke_color=GREEN, stroke_width=4
        )
        grand_box.move_to(final_form)
        
        self.play(FadeIn(grand_box))
        self.play(Write(final_form), run_time=1.8)
        
        qed = Text("Q.E.D.", font_size=28, color=GOLD, weight=BOLD)
        qed.next_to(final_form, DOWN, buff=0.5)
        qed_line = Line(qed.get_left() + LEFT*0.3, qed.get_right() + RIGHT*0.3, color=GOLD, stroke_width=1.5)
        qed_line.next_to(qed, DOWN, buff=0.05)
        
        self.play(FadeIn(qed), Create(qed_line))
        
        interp_title = Text("Interpretation:", font_size=24, color=BLUE)
        interp_title.next_to(qed_line, DOWN, buff=0.5).to_edge(LEFT, buff=1.0)
        self.play(FadeIn(interp_title))
        
        interpretations = [
            (r"m_T", "Algorithm mistakes", PINK),
            (r"m_i^T", "Best expert's mistakes", PURPLE),
            (r"n", "Number of experts", BLUE),
            (r"\gamma", "Penalty factor", ORANGE),
        ]
        
        interp_group = VGroup()
        for sym, meaning, col in interpretations:
            sym_tex = MathTex(sym, color=col, font_size=24)
            meaning_text = Text(meaning, font_size=20, color=WHITE)
            row = VGroup(sym_tex, meaning_text).arrange(RIGHT, buff=0.3)
            interp_group.add(row)
        
        interp_group.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        interp_group.next_to(interp_title, DOWN, buff=0.3).to_edge(LEFT, buff=1.5)
        
        for row in interp_group:
            self.play(FadeIn(row, shift=RIGHT*0.15), run_time=0.35)
        
        self.wait(3)
        self.play(FadeOut(final_title), FadeOut(line9), FadeOut(start_final),
                  FadeOut(multiply_op), FadeOut(after_multiply), FadeOut(grand_box),
                  FadeOut(final_form), FadeOut(qed), FadeOut(qed_line),
                  FadeOut(interp_title), FadeOut(interp_group), run_time=0.8)

class WeightedMajorityFullProof(Scene):
    def construct(self):
        self.camera.background_color = BLACK
        
        scenes = [
            S01_Title(),
            S02_MainTheorem(),
            S03_Setup(),
            S04_WeightUpdate(),
            S05_TotalWeightMistake(),
            S06_NoMistake(),
            S07_IteratingBound(),
            S08_TakingLogarithms(),
            S09_LowerBound(),
            S10_FinalBound(),
        ]
        
        for scene in scenes:
            scene.camera = self.camera
            scene.renderer = self.renderer
            scene.construct()
            self.wait(0.8)