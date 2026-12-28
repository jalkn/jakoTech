import json
from pathlib import Path

PROJECT_DIR = Path(__file__).parent
CONFIG_PATH = PROJECT_DIR / "project.json"
OUTPUT_PATH = PROJECT_DIR / "animation-002.svg"

config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))

nodes = []

for index in range(12):
    col = index % 4
    row = index // 4

    start_x = 145 + col * 28
    start_y = 170 + row * 28

    center_x = 500 + (col - 1.5) * 9
    center_y = 210 + (row - 1) * 9

    group = index // 4
    output_x = 770 + (col % 2) * 22
    output_y = 125 + group * 85 + (col // 2) * 18

    nodes.append(f"""
    <circle cx="{start_x}" cy="{start_y}" r="5" fill="#20C4E8">
      <animate attributeName="cx"
        values="{start_x};{center_x};{output_x}"
        keyTimes="0;0.45;1"
        dur="8s" repeatCount="indefinite"/>
      <animate attributeName="cy"
        values="{start_y};{center_y};{output_y}"
        keyTimes="0;0.45;1"
        dur="8s" repeatCount="indefinite"/>
      <animate attributeName="r"
        values="5;9;5"
        keyTimes="0;0.45;1"
        dur="8s" repeatCount="indefinite"/>
    </circle>
    """)

svg = f"""<svg xmlns="http://www.w3.org/2000/svg"
  viewBox="0 0 1000 420" width="100%" height="auto">

  <rect width="1000" height="420" fill="#0B0F14"/>

  <text x="50" y="48" fill="#FFFFFF"
    font-family="Arial, sans-serif" font-size="23"
    font-weight="bold">{config["name"]}</text>

  <g font-family="Arial, sans-serif" text-anchor="middle">
    <text x="175" y="105" fill="#20C4E8"
      font-size="15" letter-spacing="3">INPUT</text>
    <text x="500" y="105" fill="#20C4E8"
      font-size="15" letter-spacing="3">ENGINE</text>
    <text x="820" y="80" fill="#20C4E8"
      font-size="15" letter-spacing="3">OUTPUT</text>
  </g>

  <g fill="none" stroke="#20C4E8" stroke-width="1.5"
     opacity="0.55">
    <path d="M220 210 H410"/>
    <path d="M590 210 H720"/>
    <circle cx="500" cy="210" r="58">
      <animate attributeName="r"
        values="58;72;58" dur="8s"
        repeatCount="indefinite"/>
    </circle>
    <circle cx="500" cy="210" r="38"/>
  </g>

  <g>
    {''.join(nodes)}
  </g>

  <g fill="none" stroke="#20C4E8" stroke-width="1.5">
    <rect x="735" y="105" width="170" height="58" rx="9"/>
    <rect x="735" y="190" width="170" height="58" rx="9"/>
    <rect x="735" y="275" width="170" height="58" rx="9"/>
  </g>

  <g fill="#FFFFFF" font-family="Arial, sans-serif"
     font-size="15" text-anchor="middle">
    <text x="820" y="140">SVG</text>
    <text x="820" y="225">ANIMATION</text>
    <text x="820" y="310">DOCUMENTATION</text>
  </g>

  <text x="500" y="365" fill="#7D8996"
    font-family="Arial, sans-serif" font-size="12"
    text-anchor="middle" letter-spacing="2">
    DATA → TRANSFORMATION → GENERATION
  </text>

</svg>
"""

OUTPUT_PATH.write_text(svg, encoding="utf-8")
print(f"Generated: {OUTPUT_PATH}")
