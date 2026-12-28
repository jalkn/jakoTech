import json
from pathlib import Path

PROJECT_DIR = Path(__file__).parent
CONFIG_PATH = PROJECT_DIR / "project.json"
OUTPUT_PATH = PROJECT_DIR / "animation.svg"

with CONFIG_PATH.open("r", encoding="utf-8") as file:
    config = json.load(file)

svg = f"""<svg xmlns="http://www.w3.org/2000/svg"
     viewBox="0 0 1000 420"
     width="100%" height="auto">

  <rect width="1000" height="420" fill="#0B0F14"/>

  <text x="50" y="55" fill="#FFFFFF"
        font-family="Arial, sans-serif"
        font-size="24" font-weight="bold">
    {config["name"]}
  </text>

  <g fill="none" stroke="#20C4E8" stroke-width="2">
    <rect x="80" y="155" width="180" height="110" rx="12">
      <animate attributeName="rx"
               values="12;55;12" dur="6s"
               repeatCount="indefinite"/>
    </rect>

    <path d="M260 210 H410">
      <animate attributeName="stroke-dasharray"
               values="0 150;150 0"
               dur="2s" repeatCount="indefinite"/>
    </path>

    <rect x="410" y="155" width="180" height="110" rx="12">
      <animate attributeName="width"
               values="180;110;180"
               dur="6s" repeatCount="indefinite"/>
      <animate attributeName="x"
               values="410;445;410"
               dur="6s" repeatCount="indefinite"/>
    </rect>

    <path d="M590 210 H740">
      <animate attributeName="stroke-dasharray"
               values="0 150;150 0"
               dur="2s" begin="2s"
               repeatCount="indefinite"/>
    </path>
  </g>

  <g fill="#20C4E8">
    <circle cx="170" cy="210" r="8">
      <animate attributeName="r"
               values="8;20;8"
               dur="3s" repeatCount="indefinite"/>
    </circle>

    <circle cx="500" cy="210" r="8">
      <animate attributeName="r"
               values="8;16;8"
               dur="3s" begin="1s"
               repeatCount="indefinite"/>
    </circle>
  </g>

  <g fill="#FFFFFF"
     font-family="Arial, sans-serif"
     font-size="17"
     text-anchor="middle">
    <text x="170" y="305">INPUT</text>
    <text x="500" y="305">ENGINE</text>
    <text x="830" y="305">OUTPUT</text>
  </g>

  <g fill="#20C4E8">
    <rect x="740" y="155" width="180" height="110" rx="12">
      <animate attributeName="rx"
               values="12;35;12"
               dur="6s" begin="3s"
               repeatCount="indefinite"/>
    </rect>
  </g>

  <g fill="#0B0F14"
     font-family="Arial, sans-serif"
     font-size="14"
     text-anchor="middle">
    <text x="830" y="205">SVG</text>
    <text x="830" y="225">ANIMATION</text>
    <text x="830" y="245">DOCUMENTATION</text>
  </g>

</svg>
"""

OUTPUT_PATH.write_text(svg, encoding="utf-8")
print(f"Generated: {OUTPUT_PATH}")
