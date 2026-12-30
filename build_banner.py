#!/usr/bin/env python3
"""Build the two reading-mode variants of the profile banner SVG."""

from pathlib import Path

OUT = Path("/opt/data/work/github-profile/assets")
OUT.mkdir(parents=True, exist_ok=True)

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"


def banner(dark: bool) -> str:
    if dark:
        bg1, bg2 = "#0A1122", "#0F1B33"
        title, role_muted, company = "#F8FAFC", "#94A3B8", "#E2E8F0"
        faint = "#64748B"
        dot = "#94A3B8"
        dot_op = "0.10"
        node_fill, node_text, arrow = "#0D1A31", "#E2E8F0", "#475569"
        acc1, acc2 = "#22D3EE", "#818CF8"
        glow_op = "0.26"
        glow_col = "#6366F1"
        rule = "#1E293B"
    else:
        bg1, bg2 = "#FFFFFF", "#F1F5F9"
        title, role_muted, company = "#0F172A", "#475569", "#0F172A"
        faint = "#64748B"
        dot = "#0F172A"
        dot_op = "0.08"
        node_fill, node_text, arrow = "#FFFFFF", "#0F172A", "#94A3B8"
        acc1, acc2 = "#0891B2", "#4F46E5"
        glow_op = "0.10"
        glow_col = "#6366F1"
        rule = "#E2E8F0"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="320" viewBox="0 0 1280 320" fill="none" role="img" aria-label="Hamza Masood — Forward Deployed Engineer at Camunda, Dublin">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1280" y2="320" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{bg1}"/>
      <stop offset="1" stop-color="{bg2}"/>
    </linearGradient>
    <linearGradient id="acc" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{acc1}"/>
      <stop offset="1" stop-color="{acc2}"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{glow_col}" stop-opacity="{glow_op}"/>
      <stop offset="1" stop-color="{glow_col}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.3" fill="{dot}" opacity="{dot_op}"/>
    </pattern>
    <marker id="arrow" viewBox="0 0 8 8" refX="6.5" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0.5 L7 4 L0 7.5 Z" fill="{arrow}"/>
    </marker>
  </defs>

  <rect width="1280" height="320" fill="url(#bg)"/>
  <rect width="1280" height="320" fill="url(#dots)"/>
  <ellipse cx="1020" cy="130" rx="430" ry="330" fill="url(#glow)"/>

  <!-- left: wordmark -->
  <rect x="64" y="66" width="46" height="5" rx="2.5" fill="url(#acc)"/>
  <text x="64" y="158" font-family="{SANS}" font-size="70" font-weight="700" letter-spacing="-1.5" fill="{title}">Hamza Masood</text>
  <text x="64" y="206" font-family="{SANS}" font-size="27" font-weight="400" fill="{role_muted}">Forward Deployed Engineer at <tspan font-weight="600" fill="{company}">Camunda</tspan></text>
  <text x="64" y="258" font-family="{MONO}" font-size="14.5" letter-spacing="2.4" fill="{faint}">DUBLIN, IRELAND <tspan fill="{acc1}">·</tspan> KUBERNETES <tspan fill="{acc1}">·</tspan> IDENTITY <tspan fill="{acc1}">·</tspan> GO</text>

  <!-- right: the OAuth happy path -->
  <g font-family="{SANS}">
    <rect x="760" y="112" width="128" height="50" rx="14" fill="{node_fill}" stroke="url(#acc)" stroke-width="1.6"/>
    <text x="824" y="143" text-anchor="middle" font-size="17" font-weight="600" fill="{node_text}">Client</text>

    <rect x="936" y="112" width="128" height="50" rx="14" fill="{node_fill}" stroke="url(#acc)" stroke-width="1.6"/>
    <text x="1000" y="143" text-anchor="middle" font-size="17" font-weight="600" fill="{node_text}">IdP</text>

    <rect x="1112" y="112" width="104" height="50" rx="14" fill="{node_fill}" stroke="url(#acc)" stroke-width="1.6"/>
    <text x="1164" y="143" text-anchor="middle" font-size="17" font-weight="600" fill="{node_text}">API</text>
  </g>
  <path d="M894 137 H 928" stroke="{arrow}" stroke-width="2" stroke-dasharray="4 5" marker-end="url(#arrow)"/>
  <path d="M1070 137 H 1104" stroke="{arrow}" stroke-width="2" stroke-dasharray="4 5" marker-end="url(#arrow)"/>

  <text x="824" y="192" text-anchor="middle" font-family="{MONO}" font-size="11.5" letter-spacing="1.6" fill="{faint}">authorize</text>
  <text x="1000" y="192" text-anchor="middle" font-family="{MONO}" font-size="11.5" letter-spacing="1.6" fill="{faint}">token + jwks</text>
  <text x="1164" y="192" text-anchor="middle" font-family="{MONO}" font-size="11.5" letter-spacing="1.6" fill="{faint}">verify</text>

  <rect x="64" y="286" width="1152" height="1" fill="{rule}"/>
  <text x="1216" y="306" text-anchor="end" font-family="{MONO}" font-size="12.5" fill="{faint}">hamzamasood.dev</text>
</svg>
'''


if __name__ == "__main__":
    (OUT / "banner-dark.svg").write_text(banner(True))
    (OUT / "banner-light.svg").write_text(banner(False))
    print("wrote", *sorted(p.name for p in OUT.glob("banner-*.svg")))
