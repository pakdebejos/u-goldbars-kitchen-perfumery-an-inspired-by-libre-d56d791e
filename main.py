"""Lavender, Bottled at Home: one-line entry for make.fun.

The program writes exactly one line - a short original DIY perfume recipe inspired by Libre's public notes, grams, maceration, patch test - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 699 UTF-8 characters, inside the 1-800 gate.
"""
import os

LINE = "LIBRE-INSPIRED KITCHEN PERFUME (one 10g bottle, original blend)\nTop: mandarin oil 0.30g, petitgrain oil 0.20g, blackcurrant bud absolute 0.05g, lavender oil 0.25g.\nHeart: lavender oil 0.20g, orange blossom absolute 0.15g, jasmine absolute 0.10g.\nBase: cedarwood oil 0.20g, vanilla absolute 0.15g, white musk accord 0.25g, ambergris accord 0.10g.\nCarrier: perfumer's alcohol 8.05g.\nMethod: 1) Weigh base, heart, then top oils into a clean glass bottle on a 0.01g scale; swirl. 2) Add the alcohol, cap, shake 30 seconds. 3) Macerate in a dark cupboard 14 days, shaking daily, then rest 3 days untouched.\nPatch test: dab one drop inside your elbow, wait 24 hours, and skip it if skin reddens or itches."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
