from turtle import heading
from weakref import ref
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

class Scene3_WeightRule(Scene):
    def construct(self):

        # ═══════════════════════════════════════════════════
        #  CONSTANTS
        # ═══════════════════════════════════════════════════
        Q_COLORS = [BLUE, TEAL, PURE_GREEN, ORANGE, PINK]
        Q_NAMES  = ["Q1", "Q2", "Q3", "Q4", "Q5"]
        GAMMA    = 0.25
        BAR_W    = 0.75
        BAR_H    = 0.22
        SPACING  = 1.65

        # ═══════════════════════════════════════════════════
        #  LEFT — Algorithm box
        # ═══════════════════════════════════════════════════
        algo_lines_text = [
            r"\textbf{ALGORITHM:}\\",
            r"\textbf{Weighted-Majority}(E, T, n, \gamma)\\",
            r"L1.\quad \textbf{for}\ i = 1\ \text{to}\ n\textbf{:}",
            r"L2.\qquad w_i^{(1)} = 1",
            r"L3.\quad \textbf{for}\ t = 1\ \text{to}\ T\textbf{:}",
            r"L4.\qquad \text{each}\ E_i \in E\ \text{predicts}\ q_i^{(t)}",
            r"L5.\qquad U = \{E_i : q_i^{(t)} = 1\}",
            r"L6.\qquad \text{upweight}^{(t)} = \sum_{i:\,E_i \in U} w_i^{(t)}",
            r"L7.\qquad D = \{E_i : q_i^{(t)} = 0\}",
            r"L8.\qquad \text{downweight}^{(t)} = \sum_{i:\,E_i \in D} w_i^{(t)}",
            r"L9.\qquad \textbf{if}\ \text{upweight}^{(t)} \geq \text{downweight}^{(t)}\textbf{:}",
            r"L10.\qquad\quad p^{(t)} = 1",
            r"L11.\qquad \textbf{else:}\quad p^{(t)} = 0",
            r"L12.\qquad \text{outcome}\ o^{(t)}\ \text{is revealed}",
            r"L13.\qquad \textbf{for}\ i = 1\ \text{to}\ n\textbf{:}",
            r"L14.\qquad\quad \textbf{if}\ q_i^{(t)} \neq o^{(t)}\textbf{:}",
            r"L15.\qquad\qquad w_i^{(t+1)} = (1 - \gamma)\,w_i^{(t)}",
            r"L16.\qquad\quad \textbf{else:}",
            r"L17.\qquad\qquad w_i^{(t+1)} = w_i^{(t)}",
            r"L18.\quad \textbf{return}\ p^{(t)}",
        ]

        algo_mobs = VGroup()
        for line in algo_lines_text:
            mob = MathTex(line, font_size=18, color=WHITE)
            algo_mobs.add(mob)

        algo_mobs.arrange(DOWN, buff=0.06, aligned_edge=LEFT)

        algo_box = RoundedRectangle(
            corner_radius=0.2,
            width=algo_mobs.width + 0.6,
            height=algo_mobs.height + 0.5,
            color=BLUE_D,
            stroke_width=1.5
        ).set_fill("#060F2A", opacity=1)

        algo_group = VGroup(algo_box, algo_mobs)
        algo_mobs.move_to(algo_box.get_center())
        algo_group.to_edge(LEFT, buff=0.1)
        algo_group.to_edge(UP, buff=0.1)

        self.play(FadeIn(algo_box), Write(algo_mobs), run_time=1.2)
        self.wait(0.3)

        # ═══════════════════════════════════════════════════
        #  HELPER FUNCTIONS
        # ═══════════════════════════════════════════════════
        def glow_pulse(mob, color=YELLOW, duration=0.8):
            ring1 = SurroundingRectangle(
                mob, color=color, buff=0.04, stroke_width=3, corner_radius=0.08
            )
            ring2 = SurroundingRectangle(
                mob, color=color, buff=0.1, stroke_width=1.5, corner_radius=0.08
            )
            return AnimationGroup(
                Succession(
                    Create(ring1, run_time=0.15),
                    ring1.animate.scale(1.08).set_stroke(opacity=0),
                    FadeOut(ring1)
                ),
                Succession(
                    Create(ring2, run_time=0.2),
                    ring2.animate.scale(1.12).set_stroke(opacity=0),
                    FadeOut(ring2)
                ),
                lag_ratio=0.1
            )

        def highlight_algo_line(line_indices, color=YELLOW):
            highlights = VGroup()
            for idx in line_indices:
                if 0 <= idx < len(algo_mobs):
                    highlight = SurroundingRectangle(
                        algo_mobs[idx],
                        color=color,
                        buff=0.04,
                        stroke_width=2,
                        corner_radius=0.04
                    )
                    highlights.add(highlight)
            return highlights

        # ═══════════════════════════════════════════════════
        #  RIGHT PANEL — Y COORDINATES
        # ═══════════════════════════════════════════════════
        panel_cx = (algo_group.get_right()[0] + config.frame_width / 2) / 2 - 0.5
        col_xs   = [panel_cx - 2 * SPACING + i * SPACING for i in range(5)]

        Y_HEADING  =  3.65
        Y_ITER     =  3.3
        Y_FACE     =  2.55
        Y_NAME     =  1.95
        Y_BAR      =  1.4
        Y_WVAL     =  0.85
        Y_PRED_LBL =  0.35
        Y_PRED     =  0.35
        Y_MIST_LBL = -0.1
        Y_MIST     = -0.1
        Y_OUT      = -0.55
        Y_UPDN     = -1.0
        Y_APRED    = -1.5
        Y_BOX_CY   = -2.4

        ROW_LBL_X = col_xs[0] - 0.8

        COL_BOX_TOP    = Y_BAR + 0.28
        COL_BOX_BOTTOM = Y_WVAL - 0.22
        COL_BOX_HEIGHT = COL_BOX_TOP - COL_BOX_BOTTOM
        COL_BOX_CY     = (COL_BOX_TOP + COL_BOX_BOTTOM) / 2

        # ═══════════════════════════════════════════════════
        #  HEADING
        # ═══════════════════════════════════════════════════
        heading = Text("MULTIPLICATIVE  WEIGHT  ALGORITHM", font_size=28, weight=BOLD)
        heading.set_color_by_gradient(BLUE, GREEN)
        heading.move_to([panel_cx, Y_HEADING, 0])
        self.play(Write(heading))
        self.wait(0.2)

        # ═══════════════════════════════════════════════════
        #  FACES + NAMES
        # ═══════════════════════════════════════════════════
        faces     = VGroup()
        name_mobs = VGroup()
        for i in range(5):
            f = make_face(Q_COLORS[i])
            f.scale(0.85)
            f.move_to([col_xs[i], Y_FACE, 0])
            faces.add(f)
            n = Text(Q_NAMES[i], font_size=12, color=WHITE, weight=BOLD)
            n.move_to([col_xs[i], Y_NAME, 0])
            name_mobs.add(n)

        self.play(FadeIn(faces, lag_ratio=0.12), FadeIn(name_mobs, lag_ratio=0.12))
        self.wait(0.2)

        # ═══════════════════════════════════════════════════
        #  WEIGHT BARS
        # ═══════════════════════════════════════════════════
        wt_vals     = [1.0, 1.0, 1.0, 1.0, 1.0]
        border_mobs = []
        fill_mobs   = []

        for i in range(5):
            border = RoundedRectangle(
                corner_radius=0.07,
                width=BAR_W + 0.1,
                height=BAR_H + 0.08,
                stroke_color=WHITE,
                stroke_width=1.6,
                fill_opacity=0
            )
            border.move_to([col_xs[i], Y_BAR, 0])
            border_mobs.append(border)

            fill = Rectangle(
                width=BAR_W,
                height=BAR_H,
                fill_color=Q_COLORS[i],
                fill_opacity=1,
                stroke_width=0
            )
            fill.align_to(border, LEFT)
            fill.shift(RIGHT * 0.05)
            fill.set_y(Y_BAR)
            fill_mobs.append(fill)

        self.play(FadeIn(VGroup(*border_mobs)), FadeIn(VGroup(*fill_mobs)))
        self.wait(0.2)

        wval_mobs = []
        for i in range(5):
            t = Text(f"w={wt_vals[i]:.3f}", font_size=10, color=WHITE, weight=BOLD)
            t.move_to([col_xs[i], Y_WVAL, 0])
            wval_mobs.append(t)
        self.play(FadeIn(VGroup(*wval_mobs)))
        self.wait(0.2)

        def rlbl(txt, y, color=YELLOW):
            t = Text(txt, font_size=10, color=color, weight=BOLD)
            t.move_to([ROW_LBL_X, y, 0])
            return t

        lbl_pred = rlbl("Predict:", Y_PRED_LBL, YELLOW)
        lbl_mist = rlbl("Mistake:", Y_MIST_LBL, ORANGE)
        self.play(Write(lbl_pred), Write(lbl_mist))
        self.wait(0.2)

        def make_wbox(lines_list):
            content = VGroup(*[m.copy() for m in lines_list])
            content.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            bg = RoundedRectangle(
                corner_radius=0.12,
                width=max(content.width + 0.4, 2.5),
                height=content.height + 0.35,
                stroke_color=ORANGE,
                stroke_width=1.8,
                fill_color="#12100E",
                fill_opacity=1
            )
            bg.to_corner(DR, buff=0.4)
            content.move_to(bg.get_center())
            return VGroup(bg, content)


        # ╔═══════════════════════════════════════════════════════════╗
        # ║                  ITERATION 1                              ║
        # ║         preds = [1, 0, 1, 0, 1]   outcome = 1            ║
        # ╚═══════════════════════════════════════════════════════════╝

        # ── L3–L4: Iteration label ─────────────────────────────────
        hl1_r1 = highlight_algo_line([3, 4], color=BLUE)
        self.play(Create(hl1_r1), run_time=0.3)
        self.wait(0.2)

        iter_mob = Text("Iteration\nt = 1", font_size=13, color=YELLOW, weight=BOLD)
        iter_mob.move_to([col_xs[4] + 1.5, Y_ITER, 0])
        self.play(Write(iter_mob), run_time=0.35)
        self.wait(0.2)

        # ── L5–L6: Predictions one by one ─────────────────────────
        self.play(FadeOut(hl1_r1), run_time=0.15)
        hl2_r1 = highlight_algo_line([5, 6], color=TEAL)
        self.play(Create(hl2_r1), run_time=0.3)
        self.wait(0.2)

        # Q1 predicts 1
        pred_r1_q1 = Text("1", font_size=14, color=BLUE_C, weight=BOLD)
        pred_r1_q1.move_to([col_xs[0], Y_PRED, 0])
        self.play(FadeIn(pred_r1_q1), run_time=0.25)
        self.play(glow_pulse(pred_r1_q1, color=BLUE_C), run_time=0.4)
        self.wait(0.3)

        # Q2 predicts 0
        pred_r1_q2 = Text("0", font_size=14, color=ORANGE, weight=BOLD)
        pred_r1_q2.move_to([col_xs[1], Y_PRED, 0])
        self.play(FadeIn(pred_r1_q2), run_time=0.25)
        self.play(glow_pulse(pred_r1_q2, color=ORANGE), run_time=0.4)
        self.wait(0.3)

        # Q3 predicts 1
        pred_r1_q3 = Text("1", font_size=14, color=BLUE_C, weight=BOLD)
        pred_r1_q3.move_to([col_xs[2], Y_PRED, 0])
        self.play(FadeIn(pred_r1_q3), run_time=0.25)
        self.play(glow_pulse(pred_r1_q3, color=BLUE_C), run_time=0.4)
        self.wait(0.3)

        # Q4 predicts 0
        pred_r1_q4 = Text("0", font_size=14, color=ORANGE, weight=BOLD)
        pred_r1_q4.move_to([col_xs[3], Y_PRED, 0])
        self.play(FadeIn(pred_r1_q4), run_time=0.25)
        self.play(glow_pulse(pred_r1_q4, color=ORANGE), run_time=0.4)
        self.wait(0.3)

        # Q5 predicts 1
        pred_r1_q5 = Text("1", font_size=14, color=BLUE_C, weight=BOLD)
        pred_r1_q5.move_to([col_xs[4], Y_PRED, 0])
        self.play(FadeIn(pred_r1_q5), run_time=0.25)
        self.play(glow_pulse(pred_r1_q5, color=BLUE_C), run_time=0.4)
        self.wait(0.3)

        # ── L7–L8: Upweight and Downweight ────────────────────────
        self.play(FadeOut(hl2_r1), run_time=0.15)
        hl3_r1 = highlight_algo_line([7, 8], color=PURPLE)
        self.play(Create(hl3_r1), run_time=0.3)
        self.wait(0.2)

        # R1: preds=[1,0,1,0,1], all weights=1.0
        # upweight = w[0]+w[2]+w[4] = 3.0,  downweight = w[1]+w[3] = 2.0
        upw_r1 = VGroup(
            Text("UPWEIGHT",  font_size=13, color=BLUE_C, weight=BOLD),
            Text("= 3.000",   font_size=13, color=BLUE_C, weight=BOLD),
        ).arrange(RIGHT, buff=0.12)
        upw_r1.move_to([panel_cx - 1.5, Y_UPDN, 0])
        self.play(Write(upw_r1), run_time=0.4)
        self.wait(0.15)
        self.play(glow_pulse(upw_r1, color=BLUE_C))
        self.wait(0.3)

        dnw_r1 = VGroup(
            Text("DOWNWEIGHT", font_size=13, color=ORANGE, weight=BOLD),
            Text("= 2.000",    font_size=13, color=ORANGE, weight=BOLD),
        ).arrange(RIGHT, buff=0.12)
        dnw_r1.move_to([panel_cx + 1.5, Y_UPDN, 0])
        self.play(Write(dnw_r1), run_time=0.4)
        self.wait(0.15)
        self.play(glow_pulse(dnw_r1, color=ORANGE))
        self.wait(0.3)

        # ── L9–L11: Algorithm prediction ──────────────────────────
        self.play(FadeOut(hl3_r1), run_time=0.15)
        hl4_r1 = highlight_algo_line([9, 10, 11], color=ORANGE)
        self.play(Create(hl4_r1), run_time=0.3)
        self.wait(0.2)

        # upweight(3) >= downweight(2) → p=1
        ap_label_r1 = Text("Algorithm Prediction:", font_size=13, color=YELLOW, weight=BOLD)
        ap_label_r1.move_to([panel_cx - 0.9, Y_APRED, 0])
        ap_value_r1 = MathTex(
            r"\boldsymbol{upweight \geq downweight\ \Rightarrow\ p^{(t)} = 1}",
            font_size=15
        ).set_color(PURE_GREEN)
        ap_value_r1.next_to(ap_label_r1, RIGHT, buff=0.15)
        self.play(Write(ap_label_r1), run_time=0.35)
        self.wait(0.15)
        self.play(Write(ap_value_r1), run_time=0.4)
        self.play(glow_pulse(ap_value_r1, color=PURE_GREEN))
        self.wait(0.4)

        # ── L12: Outcome revealed ──────────────────────────────────
        self.play(FadeOut(hl4_r1), run_time=0.15)
        hl5_r1 = highlight_algo_line([12], color=PINK)
        self.play(Create(hl5_r1), run_time=0.3)
        self.wait(0.2)

        out_label_r1 = Text("Outcome:", font_size=13, color=PINK, weight=BOLD)
        out_label_r1.move_to([panel_cx - 0.55, Y_OUT, 0])
        out_value_r1 = Text("1", font_size=16, color=PINK, weight=BOLD)
        out_value_r1.next_to(out_label_r1, RIGHT, buff=0.18)
        out_mob_r1 = VGroup(out_label_r1, out_value_r1)
        self.play(Write(out_label_r1), run_time=0.3)
        self.wait(0.1)
        self.play(Write(out_value_r1), run_time=0.3)
        self.play(glow_pulse(out_mob_r1, color=PINK))
        self.wait(0.4)

        # ── L13–L14: Mistakes one by one ──────────────────────────
        # outcome=1, preds=[1,0,1,0,1]
        # Q1→correct, Q2→wrong, Q3→correct, Q4→wrong, Q5→correct
        self.play(FadeOut(hl5_r1), run_time=0.15)
        hl6_r1 = highlight_algo_line([13, 14], color=RED)
        self.play(Create(hl6_r1), run_time=0.3)
        self.wait(0.2)

        # Q1 — correct
        mist_r1_q1 = Text("0", font_size=14, color=PURE_GREEN, weight=BOLD)
        mist_r1_q1.move_to([col_xs[0], Y_MIST, 0])
        self.play(FadeIn(mist_r1_q1), run_time=0.25)
        self.wait(0.3)

        # Q2 — wrong
        mist_r1_q2 = Text("1", font_size=14, color=RED, weight=BOLD)
        mist_r1_q2.move_to([col_xs[1], Y_MIST, 0])
        self.play(FadeIn(mist_r1_q2), run_time=0.25)
        self.play(glow_pulse(mist_r1_q2, color=RED), run_time=0.4)
        self.wait(0.3)

        # Q3 — correct
        mist_r1_q3 = Text("0", font_size=14, color=PURE_GREEN, weight=BOLD)
        mist_r1_q3.move_to([col_xs[2], Y_MIST, 0])
        self.play(FadeIn(mist_r1_q3), run_time=0.25)
        self.wait(0.3)

        # Q4 — wrong
        mist_r1_q4 = Text("1", font_size=14, color=RED, weight=BOLD)
        mist_r1_q4.move_to([col_xs[3], Y_MIST, 0])
        self.play(FadeIn(mist_r1_q4), run_time=0.25)
        self.play(glow_pulse(mist_r1_q4, color=RED), run_time=0.4)
        self.wait(0.3)

        # Q5 — correct
        mist_r1_q5 = Text("0", font_size=14, color=PURE_GREEN, weight=BOLD)
        mist_r1_q5.move_to([col_xs[4], Y_MIST, 0])
        self.play(FadeIn(mist_r1_q5), run_time=0.25)
        self.wait(0.3)

        # ── L15–L17: Weight updates one expert at a time ──────────
        # wrong experts: Q2(idx1), Q4(idx3)
        # new weights: Q2: 1.0*0.75=0.75, Q4: 1.0*0.75=0.75, rest unchanged
        self.play(FadeOut(hl6_r1), run_time=0.15)
        hl7_r1 = highlight_algo_line([15, 16, 17], color=GREEN)
        self.play(Create(hl7_r1), run_time=0.3)
        self.wait(0.2)

        wbox_title_r1 = Text("Weight Update  (γ = 0.25)", font_size=10, color=YELLOW, weight=BOLD)
        wbox_lines_r1 = [wbox_title_r1]
        wbox_mob_r1   = make_wbox(wbox_lines_r1)
        self.play(FadeIn(wbox_mob_r1), run_time=0.3)
        self.wait(0.2)

        # ── Q1 — correct, unchanged ────────────────────────────────
        col_box_r1_q1 = RoundedRectangle(
            corner_radius=0.1, width=BAR_W + 0.45, height=COL_BOX_HEIGHT,
            stroke_color=PURE_GREEN, stroke_width=2.2, fill_opacity=0
        )
        col_box_r1_q1.move_to([col_xs[0], COL_BOX_CY, 0])
        self.play(Create(col_box_r1_q1), run_time=0.3)
        self.wait(0.2)

        line_r1_q1 = MathTex(
            r"\boldsymbol{w_{Q1}:\ \text{unchanged}}", font_size=16
        ).set_color(PURE_GREEN)
        wbox_lines_r1.append(line_r1_q1)
        new_wbox_r1 = make_wbox(wbox_lines_r1)
        self.play(ReplacementTransform(wbox_mob_r1, new_wbox_r1), run_time=0.45)
        wbox_mob_r1 = new_wbox_r1
        self.wait(0.25)

        # bar stays full — no transform needed
        new_wv_r1_q1 = Text("w=1.000", font_size=10, color=WHITE, weight=BOLD)
        new_wv_r1_q1.move_to([col_xs[0], Y_WVAL, 0])
        self.play(Transform(wval_mobs[0], new_wv_r1_q1), run_time=0.35)
        self.wait(0.15)
        self.play(FadeOut(col_box_r1_q1), run_time=0.25)
        self.wait(0.5)

        # ── Q2 — wrong, 1.0 → 0.75 ────────────────────────────────
        col_box_r1_q2 = RoundedRectangle(
            corner_radius=0.1, width=BAR_W + 0.45, height=COL_BOX_HEIGHT,
            stroke_color=RED, stroke_width=2.2, fill_opacity=0
        )
        col_box_r1_q2.move_to([col_xs[1], COL_BOX_CY, 0])
        self.play(Create(col_box_r1_q2), run_time=0.3)
        self.wait(0.2)

        line_r1_q2 = MathTex(
            r"\boldsymbol{w_{Q2}: 1.000 \times (1-0.25) = 0.7500}", font_size=16
        ).set_color(PINK)
        wbox_lines_r1.append(line_r1_q2)
        new_wbox_r1 = make_wbox(wbox_lines_r1)
        self.play(ReplacementTransform(wbox_mob_r1, new_wbox_r1), run_time=0.45)
        wbox_mob_r1 = new_wbox_r1
        self.wait(0.25)

        new_fill_r1_q2 = Rectangle(
            width=BAR_W * 0.75, height=BAR_H,
            fill_color=Q_COLORS[1], fill_opacity=1, stroke_width=0
        )
        new_fill_r1_q2.align_to(border_mobs[1], LEFT)
        new_fill_r1_q2.shift(RIGHT * 0.04)
        new_fill_r1_q2.set_y(Y_BAR)
        self.play(Transform(fill_mobs[1], new_fill_r1_q2), run_time=0.45)
        self.wait(0.15)

        new_wv_r1_q2 = Text("w=0.750", font_size=10, color=PINK, weight=BOLD)
        new_wv_r1_q2.move_to([col_xs[1], Y_WVAL, 0])
        self.play(Transform(wval_mobs[1], new_wv_r1_q2), run_time=0.35)
        self.wait(0.15)
        self.play(glow_pulse(border_mobs[1], color=Q_COLORS[1]))
        self.play(glow_pulse(wval_mobs[1],   color=PINK))
        self.play(FadeOut(col_box_r1_q2), run_time=0.25)
        self.wait(0.5)

        # ── Q3 — correct, unchanged ────────────────────────────────
        col_box_r1_q3 = RoundedRectangle(
            corner_radius=0.1, width=BAR_W + 0.45, height=COL_BOX_HEIGHT,
            stroke_color=PURE_GREEN, stroke_width=2.2, fill_opacity=0
        )
        col_box_r1_q3.move_to([col_xs[2], COL_BOX_CY, 0])
        self.play(Create(col_box_r1_q3), run_time=0.3)
        self.wait(0.2)

        line_r1_q3 = MathTex(
            r"\boldsymbol{w_{Q3}:\ \text{unchanged}}", font_size=16
        ).set_color(PURE_GREEN)
        wbox_lines_r1.append(line_r1_q3)
        new_wbox_r1 = make_wbox(wbox_lines_r1)
        self.play(ReplacementTransform(wbox_mob_r1, new_wbox_r1), run_time=0.45)
        wbox_mob_r1 = new_wbox_r1
        self.wait(0.25)

        new_wv_r1_q3 = Text("w=1.000", font_size=10, color=WHITE, weight=BOLD)
        new_wv_r1_q3.move_to([col_xs[2], Y_WVAL, 0])
        self.play(Transform(wval_mobs[2], new_wv_r1_q3), run_time=0.35)
        self.wait(0.15)
        self.play(FadeOut(col_box_r1_q3), run_time=0.25)
        self.wait(0.5)

        # ── Q4 — wrong, 1.0 → 0.75 ────────────────────────────────
        col_box_r1_q4 = RoundedRectangle(
            corner_radius=0.1, width=BAR_W + 0.45, height=COL_BOX_HEIGHT,
            stroke_color=RED, stroke_width=2.2, fill_opacity=0
        )
        col_box_r1_q4.move_to([col_xs[3], COL_BOX_CY, 0])
        self.play(Create(col_box_r1_q4), run_time=0.3)
        self.wait(0.2)

        line_r1_q4 = MathTex(
            r"\boldsymbol{w_{Q4}: 1.000 \times (1-0.25) = 0.7500}", font_size=16
        ).set_color(PINK)
        wbox_lines_r1.append(line_r1_q4)
        new_wbox_r1 = make_wbox(wbox_lines_r1)
        self.play(ReplacementTransform(wbox_mob_r1, new_wbox_r1), run_time=0.45)
        wbox_mob_r1 = new_wbox_r1
        self.wait(0.25)

        new_fill_r1_q4 = Rectangle(
            width=BAR_W * 0.75, height=BAR_H,
            fill_color=Q_COLORS[3], fill_opacity=1, stroke_width=0
        )
        new_fill_r1_q4.align_to(border_mobs[3], LEFT)
        new_fill_r1_q4.shift(RIGHT * 0.04)
        new_fill_r1_q4.set_y(Y_BAR)
        self.play(Transform(fill_mobs[3], new_fill_r1_q4), run_time=0.45)
        self.wait(0.15)

        new_wv_r1_q4 = Text("w=0.750", font_size=10, color=PINK, weight=BOLD)
        new_wv_r1_q4.move_to([col_xs[3], Y_WVAL, 0])
        self.play(Transform(wval_mobs[3], new_wv_r1_q4), run_time=0.35)
        self.wait(0.15)
        self.play(glow_pulse(border_mobs[3], color=Q_COLORS[3]))
        self.play(glow_pulse(wval_mobs[3],   color=PINK))
        self.play(FadeOut(col_box_r1_q4), run_time=0.25)
        self.wait(0.5)

        # ── Q5 — correct, unchanged ────────────────────────────────
        col_box_r1_q5 = RoundedRectangle(
            corner_radius=0.1, width=BAR_W + 0.45, height=COL_BOX_HEIGHT,
            stroke_color=PURE_GREEN, stroke_width=2.2, fill_opacity=0
        )
        col_box_r1_q5.move_to([col_xs[4], COL_BOX_CY, 0])
        self.play(Create(col_box_r1_q5), run_time=0.3)
        self.wait(0.2)

        line_r1_q5 = MathTex(
            r"\boldsymbol{w_{Q5}:\ \text{unchanged}}", font_size=16
        ).set_color(PURE_GREEN)
        wbox_lines_r1.append(line_r1_q5)
        new_wbox_r1 = make_wbox(wbox_lines_r1)
        self.play(ReplacementTransform(wbox_mob_r1, new_wbox_r1), run_time=0.45)
        wbox_mob_r1 = new_wbox_r1
        self.wait(0.25)

        new_wv_r1_q5 = Text("w=1.000", font_size=10, color=WHITE, weight=BOLD)
        new_wv_r1_q5.move_to([col_xs[4], Y_WVAL, 0])
        self.play(Transform(wval_mobs[4], new_wv_r1_q5), run_time=0.35)
        self.wait(0.15)
        self.play(FadeOut(col_box_r1_q5), run_time=0.25)
        self.wait(0.5)

        # ── Final wbox glow R1 ─────────────────────────────────────
        self.play(glow_pulse(wbox_mob_r1, color=ORANGE))
        self.wait(0.4)

        # Update weights after R1
        wt_vals = [1.0, 0.75, 1.0, 0.75, 1.0]

        # ── Clear R1 dynamic mobs ──────────────────────────────────
        self.wait(0.5)
        self.play(
            FadeOut(hl7_r1),
            FadeOut(pred_r1_q1), FadeOut(pred_r1_q2), FadeOut(pred_r1_q3),
            FadeOut(pred_r1_q4), FadeOut(pred_r1_q5),
            FadeOut(mist_r1_q1), FadeOut(mist_r1_q2), FadeOut(mist_r1_q3),
            FadeOut(mist_r1_q4), FadeOut(mist_r1_q5),
            FadeOut(out_mob_r1),
            FadeOut(upw_r1), FadeOut(dnw_r1),
            FadeOut(ap_label_r1), FadeOut(ap_value_r1),
            FadeOut(wbox_mob_r1),
            run_time=0.4,
        )
        self.wait(0.2)


        # ╔═══════════════════════════════════════════════════════════╗
        # ║                  ITERATION 2                              ║
        # ║         preds = [1, 0, 0, 1, 0]   outcome = 1            ║
        # ╚═══════════════════════════════════════════════════════════╝

        # ── L3–L4: Iteration label ─────────────────────────────────
        hl1_r2 = highlight_algo_line([3, 4], color=BLUE)
        self.play(Create(hl1_r2), run_time=0.3)
        self.wait(0.2)

        iter_mob_r2 = Text("Iteration\nt = 2", font_size=13, color=YELLOW, weight=BOLD)
        iter_mob_r2.move_to([col_xs[4] + 1.5, Y_ITER, 0])
        self.play(ReplacementTransform(iter_mob, iter_mob_r2), run_time=0.3)
        self.wait(0.2)

        # ── L5–L6: Predictions one by one ─────────────────────────
        self.play(FadeOut(hl1_r2), run_time=0.15)
        hl2_r2 = highlight_algo_line([5, 6], color=TEAL)
        self.play(Create(hl2_r2), run_time=0.3)
        self.wait(0.2)

        # Q1 predicts 1
        pred_r2_q1 = Text("1", font_size=14, color=BLUE_C, weight=BOLD)
        pred_r2_q1.move_to([col_xs[0], Y_PRED, 0])
        self.play(FadeIn(pred_r2_q1), run_time=0.25)
        self.play(glow_pulse(pred_r2_q1, color=BLUE_C), run_time=0.4)
        self.wait(0.3)

        # Q2 predicts 0
        pred_r2_q2 = Text("0", font_size=14, color=ORANGE, weight=BOLD)
        pred_r2_q2.move_to([col_xs[1], Y_PRED, 0])
        self.play(FadeIn(pred_r2_q2), run_time=0.25)
        self.play(glow_pulse(pred_r2_q2, color=ORANGE), run_time=0.4)
        self.wait(0.3)

        # Q3 predicts 0
        pred_r2_q3 = Text("0", font_size=14, color=ORANGE, weight=BOLD)
        pred_r2_q3.move_to([col_xs[2], Y_PRED, 0])
        self.play(FadeIn(pred_r2_q3), run_time=0.25)
        self.play(glow_pulse(pred_r2_q3, color=ORANGE), run_time=0.4)
        self.wait(0.3)

        # Q4 predicts 1
        pred_r2_q4 = Text("1", font_size=14, color=BLUE_C, weight=BOLD)
        pred_r2_q4.move_to([col_xs[3], Y_PRED, 0])
        self.play(FadeIn(pred_r2_q4), run_time=0.25)
        self.play(glow_pulse(pred_r2_q4, color=BLUE_C), run_time=0.4)
        self.wait(0.3)

        # Q5 predicts 0
        pred_r2_q5 = Text("0", font_size=14, color=ORANGE, weight=BOLD)
        pred_r2_q5.move_to([col_xs[4], Y_PRED, 0])
        self.play(FadeIn(pred_r2_q5), run_time=0.25)
        self.play(glow_pulse(pred_r2_q5, color=ORANGE), run_time=0.4)
        self.wait(0.3)

        # ── L7–L8: Upweight and Downweight ────────────────────────
        self.play(FadeOut(hl2_r2), run_time=0.15)
        hl3_r2 = highlight_algo_line([7, 8], color=PURPLE)
        self.play(Create(hl3_r2), run_time=0.3)
        self.wait(0.2)

        # R2: preds=[1,0,0,1,0], weights=[1.0, 0.75, 1.0, 0.75, 1.0]
        # upweight   = w[0]+w[3] = 1.0+0.75 = 1.75
        # downweight = w[1]+w[2]+w[4] = 0.75+1.0+1.0 = 2.75
        upw_r2 = VGroup(
            Text("UPWEIGHT",  font_size=13, color=BLUE_C, weight=BOLD),
            Text("= 1.750",   font_size=13, color=BLUE_C, weight=BOLD),
        ).arrange(RIGHT, buff=0.12)
        upw_r2.move_to([panel_cx - 1.5, Y_UPDN, 0])
        self.play(Write(upw_r2), run_time=0.4)
        self.wait(0.15)
        self.play(glow_pulse(upw_r2, color=BLUE_C))
        self.wait(0.3)

        dnw_r2 = VGroup(
            Text("DOWNWEIGHT", font_size=13, color=ORANGE, weight=BOLD),
            Text("= 2.750",    font_size=13, color=ORANGE, weight=BOLD),
        ).arrange(RIGHT, buff=0.12)
        dnw_r2.move_to([panel_cx + 1.5, Y_UPDN, 0])
        self.play(Write(dnw_r2), run_time=0.4)
        self.wait(0.15)
        self.play(glow_pulse(dnw_r2, color=ORANGE))
        self.wait(0.3)

        # ── L9–L11: Algorithm prediction ──────────────────────────
        self.play(FadeOut(hl3_r2), run_time=0.15)
        hl4_r2 = highlight_algo_line([9, 10, 11], color=ORANGE)
        self.play(Create(hl4_r2), run_time=0.3)
        self.wait(0.2)

        # upweight(1.75) < downweight(2.75) → p=0
        ap_label_r2 = Text("Algorithm Prediction:", font_size=13, color=YELLOW, weight=BOLD)
        ap_label_r2.move_to([panel_cx - 0.9, Y_APRED, 0])
        ap_value_r2 = MathTex(
            r"\boldsymbol{upweight < downweight\ \Rightarrow\ p^{(t)} = 0}",
            font_size=15
        ).set_color(RED)
        ap_value_r2.next_to(ap_label_r2, RIGHT, buff=0.15)
        self.play(Write(ap_label_r2), run_time=0.35)
        self.wait(0.15)
        self.play(Write(ap_value_r2), run_time=0.4)
        self.play(glow_pulse(ap_value_r2, color=RED))
        self.wait(0.4)

        # ── L12: Outcome revealed ──────────────────────────────────
        self.play(FadeOut(hl4_r2), run_time=0.15)
        hl5_r2 = highlight_algo_line([12], color=PINK)
        self.play(Create(hl5_r2), run_time=0.3)
        self.wait(0.2)

        out_label_r2 = Text("Outcome:", font_size=13, color=PINK, weight=BOLD)
        out_label_r2.move_to([panel_cx - 0.55, Y_OUT, 0])
        out_value_r2 = Text("1", font_size=16, color=PINK, weight=BOLD)
        out_value_r2.next_to(out_label_r2, RIGHT, buff=0.18)
        out_mob_r2 = VGroup(out_label_r2, out_value_r2)
        self.play(Write(out_label_r2), run_time=0.3)
        self.wait(0.1)
        self.play(Write(out_value_r2), run_time=0.3)
        self.play(glow_pulse(out_mob_r2, color=PINK))
        self.wait(0.4)

        # ── L13–L14: Mistakes one by one ──────────────────────────
        # outcome=1, preds=[1,0,0,1,0]
        # Q1→correct, Q2→wrong, Q3→wrong, Q4→correct, Q5→wrong
        self.play(FadeOut(hl5_r2), run_time=0.15)
        hl6_r2 = highlight_algo_line([13, 14], color=RED)
        self.play(Create(hl6_r2), run_time=0.3)
        self.wait(0.2)

        # Q1 — correct
        mist_r2_q1 = Text("0", font_size=14, color=PURE_GREEN, weight=BOLD)
        mist_r2_q1.move_to([col_xs[0], Y_MIST, 0])
        self.play(FadeIn(mist_r2_q1), run_time=0.25)
        self.wait(0.3)

        # Q2 — wrong
        mist_r2_q2 = Text("1", font_size=14, color=RED, weight=BOLD)
        mist_r2_q2.move_to([col_xs[1], Y_MIST, 0])
        self.play(FadeIn(mist_r2_q2), run_time=0.25)
        self.play(glow_pulse(mist_r2_q2, color=RED), run_time=0.4)
        self.wait(0.3)

        # Q3 — wrong
        mist_r2_q3 = Text("1", font_size=14, color=RED, weight=BOLD)
        mist_r2_q3.move_to([col_xs[2], Y_MIST, 0])
        self.play(FadeIn(mist_r2_q3), run_time=0.25)
        self.play(glow_pulse(mist_r2_q3, color=RED), run_time=0.4)
        self.wait(0.3)

        # Q4 — correct
        mist_r2_q4 = Text("0", font_size=14, color=PURE_GREEN, weight=BOLD)
        mist_r2_q4.move_to([col_xs[3], Y_MIST, 0])
        self.play(FadeIn(mist_r2_q4), run_time=0.25)
        self.wait(0.3)

        # Q5 — wrong
        mist_r2_q5 = Text("1", font_size=14, color=RED, weight=BOLD)
        mist_r2_q5.move_to([col_xs[4], Y_MIST, 0])
        self.play(FadeIn(mist_r2_q5), run_time=0.25)
        self.play(glow_pulse(mist_r2_q5, color=RED), run_time=0.4)
        self.wait(0.3)

        # ── L15–L17: Weight updates one expert at a time ──────────
        # wrong experts: Q2(idx1), Q3(idx2), Q5(idx4)
        # new weights: Q2: 0.75*0.75=0.5625, Q3: 1.0*0.75=0.75, Q5: 1.0*0.75=0.75
        self.play(FadeOut(hl6_r2), run_time=0.15)
        hl7_r2 = highlight_algo_line([15, 16, 17], color=GREEN)
        self.play(Create(hl7_r2), run_time=0.3)
        self.wait(0.2)

        wbox_title_r2 = Text("Weight Update  (γ = 0.25)", font_size=10, color=YELLOW, weight=BOLD)
        wbox_lines_r2 = [wbox_title_r2]
        wbox_mob_r2   = make_wbox(wbox_lines_r2)
        self.play(FadeIn(wbox_mob_r2), run_time=0.3)
        self.wait(0.2)

        # ── Q1 — correct, unchanged ────────────────────────────────
        col_box_r2_q1 = RoundedRectangle(
            corner_radius=0.1, width=BAR_W + 0.45, height=COL_BOX_HEIGHT,
            stroke_color=PURE_GREEN, stroke_width=2.2, fill_opacity=0
        )
        col_box_r2_q1.move_to([col_xs[0], COL_BOX_CY, 0])
        self.play(Create(col_box_r2_q1), run_time=0.3)
        self.wait(0.2)

        line_r2_q1 = MathTex(
            r"\boldsymbol{w_{Q1}:\ \text{unchanged}}", font_size=16
        ).set_color(PURE_GREEN)
        wbox_lines_r2.append(line_r2_q1)
        new_wbox_r2 = make_wbox(wbox_lines_r2)
        self.play(ReplacementTransform(wbox_mob_r2, new_wbox_r2), run_time=0.45)
        wbox_mob_r2 = new_wbox_r2
        self.wait(0.25)

        new_wv_r2_q1 = Text("w=1.000", font_size=10, color=WHITE, weight=BOLD)
        new_wv_r2_q1.move_to([col_xs[0], Y_WVAL, 0])
        self.play(Transform(wval_mobs[0], new_wv_r2_q1), run_time=0.35)
        self.wait(0.15)
        self.play(FadeOut(col_box_r2_q1), run_time=0.25)
        self.wait(0.5)

        # ── Q2 — wrong, 0.75 → 0.5625 ─────────────────────────────
        col_box_r2_q2 = RoundedRectangle(
            corner_radius=0.1, width=BAR_W + 0.45, height=COL_BOX_HEIGHT,
            stroke_color=RED, stroke_width=2.2, fill_opacity=0
        )
        col_box_r2_q2.move_to([col_xs[1], COL_BOX_CY, 0])
        self.play(Create(col_box_r2_q2), run_time=0.3)
        self.wait(0.2)

        line_r2_q2 = MathTex(
            r"\boldsymbol{w_{Q2}: 0.750 \times (1-0.25) = 0.5625}", font_size=16
        ).set_color(PINK)
        wbox_lines_r2.append(line_r2_q2)
        new_wbox_r2 = make_wbox(wbox_lines_r2)
        self.play(ReplacementTransform(wbox_mob_r2, new_wbox_r2), run_time=0.45)
        wbox_mob_r2 = new_wbox_r2
        self.wait(0.25)

        new_fill_r2_q2 = Rectangle(
            width=BAR_W * 0.5625, height=BAR_H,
            fill_color=Q_COLORS[1], fill_opacity=1, stroke_width=0
        )
        new_fill_r2_q2.align_to(border_mobs[1], LEFT)
        new_fill_r2_q2.shift(RIGHT * 0.04)
        new_fill_r2_q2.set_y(Y_BAR)
        self.play(Transform(fill_mobs[1], new_fill_r2_q2), run_time=0.45)
        self.wait(0.15)

        new_wv_r2_q2 = Text("w=0.563", font_size=10, color=PINK, weight=BOLD)
        new_wv_r2_q2.move_to([col_xs[1], Y_WVAL, 0])
        self.play(Transform(wval_mobs[1], new_wv_r2_q2), run_time=0.35)
        self.wait(0.15)
        self.play(glow_pulse(border_mobs[1], color=Q_COLORS[1]))
        self.play(glow_pulse(wval_mobs[1],   color=PINK))
        self.play(FadeOut(col_box_r2_q2), run_time=0.25)
        self.wait(0.5)

        # ── Q3 — wrong, 1.0 → 0.75 ────────────────────────────────
        col_box_r2_q3 = RoundedRectangle(
            corner_radius=0.1, width=BAR_W + 0.45, height=COL_BOX_HEIGHT,
            stroke_color=RED, stroke_width=2.2, fill_opacity=0
        )
        col_box_r2_q3.move_to([col_xs[2], COL_BOX_CY, 0])
        self.play(Create(col_box_r2_q3), run_time=0.3)
        self.wait(0.2)

        line_r2_q3 = MathTex(
            r"\boldsymbol{w_{Q3}: 1.000 \times (1-0.25) = 0.7500}", font_size=16
        ).set_color(PINK)
        wbox_lines_r2.append(line_r2_q3)
        new_wbox_r2 = make_wbox(wbox_lines_r2)
        self.play(ReplacementTransform(wbox_mob_r2, new_wbox_r2), run_time=0.45)
        wbox_mob_r2 = new_wbox_r2
        self.wait(0.25)

        new_fill_r2_q3 = Rectangle(
            width=BAR_W * 0.75, height=BAR_H,
            fill_color=Q_COLORS[2], fill_opacity=1, stroke_width=0
        )
        new_fill_r2_q3.align_to(border_mobs[2], LEFT)
        new_fill_r2_q3.shift(RIGHT * 0.04)
        new_fill_r2_q3.set_y(Y_BAR)
        self.play(Transform(fill_mobs[2], new_fill_r2_q3), run_time=0.45)
        self.wait(0.15)

        new_wv_r2_q3 = Text("w=0.750", font_size=10, color=PINK, weight=BOLD)
        new_wv_r2_q3.move_to([col_xs[2], Y_WVAL, 0])
        self.play(Transform(wval_mobs[2], new_wv_r2_q3), run_time=0.35)
        self.wait(0.15)
        self.play(glow_pulse(border_mobs[2], color=Q_COLORS[2]))
        self.play(glow_pulse(wval_mobs[2],   color=PINK))
        self.play(FadeOut(col_box_r2_q3), run_time=0.25)
        self.wait(0.5)

        # ── Q4 — correct, unchanged ────────────────────────────────
        col_box_r2_q4 = RoundedRectangle(
            corner_radius=0.1, width=BAR_W + 0.45, height=COL_BOX_HEIGHT,
            stroke_color=PURE_GREEN, stroke_width=2.2, fill_opacity=0
        )
        col_box_r2_q4.move_to([col_xs[3], COL_BOX_CY, 0])
        self.play(Create(col_box_r2_q4), run_time=0.3)
        self.wait(0.2)

        line_r2_q4 = MathTex(
            r"\boldsymbol{w_{Q4}:\ \text{unchanged}}", font_size=16
        ).set_color(PURE_GREEN)
        wbox_lines_r2.append(line_r2_q4)
        new_wbox_r2 = make_wbox(wbox_lines_r2)
        self.play(ReplacementTransform(wbox_mob_r2, new_wbox_r2), run_time=0.45)
        wbox_mob_r2 = new_wbox_r2
        self.wait(0.25)

        new_wv_r2_q4 = Text("w=0.750", font_size=10, color=WHITE, weight=BOLD)
        new_wv_r2_q4.move_to([col_xs[3], Y_WVAL, 0])
        self.play(Transform(wval_mobs[3], new_wv_r2_q4), run_time=0.35)
        self.wait(0.15)
        self.play(FadeOut(col_box_r2_q4), run_time=0.25)
        self.wait(0.5)

        # ── Q5 — wrong, 1.0 → 0.75 ────────────────────────────────
        col_box_r2_q5 = RoundedRectangle(
            corner_radius=0.1, width=BAR_W + 0.45, height=COL_BOX_HEIGHT,
            stroke_color=RED, stroke_width=2.2, fill_opacity=0
        )
        col_box_r2_q5.move_to([col_xs[4], COL_BOX_CY, 0])
        self.play(Create(col_box_r2_q5), run_time=0.3)
        self.wait(0.2)

        line_r2_q5 = MathTex(
            r"\boldsymbol{w_{Q5}: 1.000 \times (1-0.25) = 0.7500}", font_size=16
        ).set_color(PINK)
        wbox_lines_r2.append(line_r2_q5)
        new_wbox_r2 = make_wbox(wbox_lines_r2)
        self.play(ReplacementTransform(wbox_mob_r2, new_wbox_r2), run_time=0.45)
        wbox_mob_r2 = new_wbox_r2
        self.wait(0.25)

        new_fill_r2_q5 = Rectangle(
            width=BAR_W * 0.75, height=BAR_H,
            fill_color=Q_COLORS[4], fill_opacity=1, stroke_width=0
        )
        new_fill_r2_q5.align_to(border_mobs[4], LEFT)
        new_fill_r2_q5.shift(RIGHT * 0.04)
        new_fill_r2_q5.set_y(Y_BAR)
        self.play(Transform(fill_mobs[4], new_fill_r2_q5), run_time=0.45)
        self.wait(0.15)

        new_wv_r2_q5 = Text("w=0.750", font_size=10, color=PINK, weight=BOLD)
        new_wv_r2_q5.move_to([col_xs[4], Y_WVAL, 0])
        self.play(Transform(wval_mobs[4], new_wv_r2_q5), run_time=0.35)
        self.wait(0.15)
        self.play(glow_pulse(border_mobs[4], color=Q_COLORS[4]))
        self.play(glow_pulse(wval_mobs[4],   color=PINK))
        self.play(FadeOut(col_box_r2_q5), run_time=0.25)
        self.wait(0.5)

        # ── Final wbox glow R2 ─────────────────────────────────────
        self.play(glow_pulse(wbox_mob_r2, color=ORANGE))
        self.wait(0.4)

        # ── Final cleanup ──────────────────────────────────────────
        self.play(FadeOut(hl7_r2), run_time=0.3)
        self.wait(2.0)