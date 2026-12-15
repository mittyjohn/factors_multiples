# Factors & Multiples

An interactive learning website for 5th graders on factors, multiples, the GCF, the LCM, and the "magic formula" that links them (LCM × GCF = a × b).

**Live site:** https://mittyjohn.github.io/factors_multiples/

## What's in this repository

| Path | What it is |
|---|---|
| `index.html` | **The complete source code of the website.** It is a single self-contained page: all HTML, CSS, and JavaScript are in this one file, with no build step and no external libraries. |
| `Narrated Video Files/` | The eight narrated lesson videos that the website plays (M1V1–M2V4). |
| `manim_scripts/` | The Python source code used to animate each video with [Manim Community Edition](https://www.manim.community/). |

The `.mp4` files and `Narrated Video Files.zip` at the top level are earlier copies of the videos. The website only uses the ones inside `Narrated Video Files/`.

## Running the website locally

No installation is needed. Download or clone the repository and open `index.html` in a web browser. Keep the `Narrated Video Files` folder next to `index.html` so the videos load.

## How the website is organized (inside `index.html`)

- **Configuration** at the top of the `<script>`: `DEMO` mode (unlocks every page and shows Skip buttons), plus the `PAGES` and `MODULES` objects that list every lesson, practice set, quiz question, and video file.
- **Pages:** the pre-quiz, Module 1 (Factors and Multiples), Module 2 (Tiles and Formulas), and the post-quiz. Lessons unlock in order when demo mode is off.
- **Interactive pieces:**
  - a skip-counting number line game (find the factors of a number by clicking where the first skip lands)
  - a tiling game (drag square tiles onto a rectangle, or use Autofill, to find the biggest tile that covers it evenly, i.e. the GCF)
  - a pattern chart for LCM, a × b, and GCF laid out like the chart in the Magic Formula video
  - practice and quiz questions with input checking and strategy-based feedback
- **Progress** is saved in each learner's own browser (`localStorage`). No accounts and no server; nothing is sent anywhere.
- **Accessibility:** a color-blind-friendly palette used consistently in the videos and the website, keyboard support for the games, and reduced-motion support.

## Video source code (`manim_scripts/`)

Each script renders one video. Render with Manim CE, for example:

```
manim -qh M1V1_factors_lesson_CD3.py FactorsLesson
```

| Video | Script | Scene |
|---|---|---|
| M1V1 Factors | `M1V1_factors_lesson_CD3.py` | `FactorsLesson` |
| M1V2 Factors follow-up | `M1V2_factors_followup_CD14.py` | `FactorsFollowUp` |
| M1V3 Common Factors | `M1V3_common_factors_followup_CD8.py` | `CommonFactorsVenn` |
| M1V4 Multiples | `M1V4_multiples_intro_CD13.py` | `MultiplesIntro` |
| M2V1 Tiling Rectangles | `M2V1_tiling_intro_CD5.py` | `Module2Part1Intro` |
| M2V2 Tiling follow-up | `M2V2_tiling_followup_CD2.py` | `Module2Part1Tiling` |
| M2V3 Common Multiples | `M2V3_common_multiples_CD6.py` | `Module2Part2CommonMultiples` |
| M2V4 Magic Formula | `M2V4_magic_formula_CD15.py` | `Module2Part3MagicFormula` |

Narration was recorded separately and added to the rendered animations.
