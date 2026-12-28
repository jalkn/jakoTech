import json
from pathlib import Path

PROJECT_DIR = Path(__file__).parent
CONFIG_PATH = PROJECT_DIR / "project.json"
OUTPUT_PATH = PROJECT_DIR / "diagram.svg"

with CONFIG_PATH.open("r", encoding="utf-8") as file:
    config = json.load(file)

stages = [
    ("INPUT", "Structured Data"),
    ("ENGINE", "Python Processing"),
    ("OUTPUT", "SVG · Animation · Documentation")
]

width = 960
height = 320
box_width = 260
box_height = 120
positions = [30, 350, 670]
y = 125

elements = []

for index, (label, description) in enumerate(stages):
    x = positions[index]

    elements.append(f"""
    <text x="{x + box_width / 2}" y="85"
          text-anchor="middle"
          fill="#20C4E8"
          font-family="Arial, sans-serif"
          font-size="15"
          font-weight="bold"
          letter-spacing="3">{label}</text>

    <rect x="{x}" y="{y}"
          width="{box_width}" height="{box_height}"
          rx="14"
          fill="#171C24"
          stroke="#20C4E8"
          stroke-width="2"/>

    <text x="{x + box_width / 2}" y="{y + 68}"
          text-anchor="middle"
          fill="#FFFFFF"
          font-family="Arial, sans-serif"
          font-size="18">{description}</text>
    """)

    if index < len(stages) - 1:
        start = x + box_width + 8
        end = positions[index + 1] - 12
        center_y = y + box_height / 2

        elements.append(f"""
        <line x1="{start}" y1="{center_y}"
              x2="{end}" y2="{center_y}"
              stroke="#20C4E8"
              stroke-width="3"/>

        <polygon points="{end},{center_y}
                         {end - 12},{center_y - 7}
                         {end - 12},{center_y + 7}"
                 fill="#20C4E8"/>
        """)

svg = f"""<svg xmlns="http://www.w3.org/2000/svg"
     width="100%" height="auto"
     viewBox="0 0 {width} {height}"
     preserveAspectRatio="xMidYMid meet">

  <rect width="100%" height="100%" fill="#0B0F14"/>

  <text x="30" y="38"
        fill="#FFFFFF"
        font-family="Arial, sans-serif"
        font-size="23"
        font-weight="bold">{config["name"]}</text>

  {''.join(elements)}

</svg>
"""

OUTPUT_PATH.write_text(svg, encoding="utf-8")
print(f"Generated: {OUTPUT_PATH}")
