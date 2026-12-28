#!/usr/bin/env python3
"""
build_docs_hub.py — O.N.E. Interactive Platform Hub Builder (Agent H1 & H3)

Compiles both 'game/' (Living Commons Game) and 'sim/app/' (O-ASIS Epistemic Sandbox),
assembles the unified Subpath Hub in 'docs/' (with root launcher, /game/, and /sim/),
embeds the Bioregional Watershed Explorer reusing the real satellite Earth map from sim/
with strict zero-jumping fixed box dimensions and non-redundant single action buttons.

Author: Kyberlex <kyberlex@proton.me>
License: AGPL-3.0-or-later
"""

import json
import os
import sys
import re
import shutil
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
GAME_DIR = REPO_ROOT / "game"
GAME_DIST = GAME_DIR / "dist"
SIM_APP_DIR = REPO_ROOT / "sim" / "app"
SIM_DIST = SIM_APP_DIR / "dist"

FORBIDDEN_PATTERNS = [
    (re.compile(r"/Users/[a-zA-Z0-9_-]+/", re.IGNORECASE), "Workstation directory path '/Users/...'"),
    (re.compile(r"192\.168\.\d{1,3}\.\d{1,3}"), "Private LAN IP telemetry '192.168.x.x'"),
    (re.compile(r"[a-zA-Z0-9._%+-]+@(?!proton\.me|one-earth|surge)[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", re.IGNORECASE), "Non-pseudonymous personal email address"),
]


def load_private_patterns():
    """Private terms are never written in this public file. They come from the file named in
    ONE_LEAK_TERMS_FILE or, by default, from the untracked <git dir>/leak-terms (one per line)."""
    try:
        path = os.environ.get("ONE_LEAK_TERMS_FILE")
        if not path:
            git_dir = subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=REPO_ROOT,
                                     capture_output=True, text=True, check=True).stdout.strip()
            path = REPO_ROOT / git_dir / "leak-terms"
        lines = Path(path).read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError, subprocess.CalledProcessError) as e:
        print(f"[!] WARNING: private leak terms not available ({type(e).__name__}).")
        lines = []
    patterns = [(re.compile(re.escape(line.strip()), re.IGNORECASE), f"Private term {n}")
                for n, line in enumerate(lines, 1) if line.strip()]
    if not patterns:
        print("[!] WARNING: no private terms loaded; running only the generic checks (paths, LAN IPs, emails).")
    return patterns


BINARY_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".webp", ".ico", ".bin", ".woff", ".woff2",
    ".ttf", ".eot", ".mp4", ".webm", ".m4a", ".wav", ".svg", ".json"
}


LAUNCHER_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>O.N.E. • The Living Interactive Platform (Watershed Explorer, Commons Game & O-ASIS)</title>
  <meta name="description" content="Open Networked Earth Interactive Hub: Explore the planet by bioregional watersheds, experience the Living Commons Game, and audit the macroscopic O-ASIS thermodynamic sandbox." />
  <link rel="icon" type="image/svg+xml" href="./favicon.svg" />
  <link rel="preload" as="image" href="./assets/map/world_high.webp" type="image/webp" />
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Outfit:wght@600;700;800&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg-dark: #040907;
      --bg-card: rgba(8, 20, 16, 0.78);
      --border-card: rgba(52, 211, 153, 0.22);
      --border-hover: rgba(52, 211, 153, 0.6);
      --accent-emerald: #10b981;
      --accent-emerald-glow: rgba(16, 185, 129, 0.4);
      --accent-amber: #f59e0b;
      --accent-cyan: #06b6d4;
      --text-main: #f1f5f9;
      --text-muted: #94a3b8;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      background-color: var(--bg-dark);
      color: var(--text-main);
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      position: relative;
      overflow-x: hidden;
      background-image: 
        radial-gradient(circle at 15% 20%, rgba(16, 185, 129, 0.12) 0%, transparent 45%),
        radial-gradient(circle at 85% 75%, rgba(6, 182, 212, 0.1) 0%, transparent 50%),
        radial-gradient(circle at 50% 50%, rgba(245, 158, 11, 0.04) 0%, transparent 60%);
      background-attachment: fixed;
    }

    /* Ambient animated solar grid backdrop */
    .ambient-grid {
      position: fixed;
      inset: 0;
      background-size: 40px 40px;
      background-image: 
        linear-gradient(to right, rgba(255, 255, 255, 0.02) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(255, 255, 255, 0.02) 1px, transparent 1px);
      pointer-events: none;
      z-index: 0;
    }

    /* Top Navigation Header */
    header {
      position: relative;
      z-index: 10;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 18px 32px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.06);
      backdrop-filter: blur(16px);
      background: rgba(4, 9, 7, 0.65);
    }

    .brand-wrap {
      display: flex;
      align-items: center;
      gap: 14px;
      text-decoration: none;
      color: inherit;
    }

    .brand-logo {
      width: 38px;
      height: 38px;
      filter: drop-shadow(0 0 10px rgba(16, 185, 129, 0.5));
    }

    .brand-text h1 {
      font-family: 'Outfit', sans-serif;
      font-size: 1.25rem;
      font-weight: 700;
      letter-spacing: 0.05em;
      background: linear-gradient(135deg, #ffffff 40%, #a7f3d0 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    .brand-text p {
      font-size: 0.72rem;
      letter-spacing: 0.08em;
      color: var(--accent-emerald);
      text-transform: uppercase;
      font-weight: 600;
    }

    .header-nav {
      display: flex;
      align-items: center;
      gap: 18px;
    }

    .nav-btn {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      color: var(--text-muted);
      text-decoration: none;
      font-size: 0.86rem;
      font-weight: 500;
      padding: 6px 14px;
      border-radius: 8px;
      border: 1px solid rgba(255, 255, 255, 0.08);
      background: rgba(255, 255, 255, 0.02);
      transition: all 0.2s ease;
    }

    .nav-btn:hover {
      color: #fff;
      background: rgba(255, 255, 255, 0.06);
      border-color: rgba(255, 255, 255, 0.2);
      transform: translateY(-1px);
    }

    .nav-btn-highlight {
      border-color: rgba(16, 185, 129, 0.35);
      color: #34d399;
      background: rgba(16, 185, 129, 0.08);
    }

    .nav-btn-highlight:hover {
      border-color: #34d399;
      color: #fff;
      background: rgba(16, 185, 129, 0.2);
    }

    /* Main Container */
    main {
      position: relative;
      z-index: 1;
      flex: 1;
      max-width: 1240px;
      width: 100%;
      margin: 0 auto;
      padding: 44px 24px 60px;
      display: flex;
      flex-direction: column;
      align-items: center;
    }

    .hero-intro {
      text-align: center;
      max-width: 840px;
      margin-bottom: 38px;
    }

    .hero-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 6px 14px;
      border-radius: 999px;
      background: rgba(16, 185, 129, 0.1);
      border: 1px solid rgba(16, 185, 129, 0.25);
      color: #34d399;
      font-size: 0.78rem;
      font-weight: 600;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      margin-bottom: 18px;
    }

    .hero-title {
      font-family: 'Outfit', sans-serif;
      font-size: clamp(2rem, 4.5vw, 3.2rem);
      font-weight: 800;
      line-height: 1.15;
      margin-bottom: 16px;
      letter-spacing: -0.02em;
    }

    .hero-title span {
      background: linear-gradient(135deg, #34d399 0%, #06b6d4 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    .hero-desc {
      color: var(--text-muted);
      font-size: 1.05rem;
      line-height: 1.6;
    }

    /* =====================================================================
       BIOREGIONAL WATERSHED EXPLORER (STEP 1: MACRO-PLANETARY GATEWAY)
       ===================================================================== */
    .watershed-explorer-section {
      width: 100%;
      max-width: 1120px;
      margin-bottom: 48px;
    }

    .we-header {
      text-align: center;
      margin-bottom: 22px;
    }

    .we-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 5px 14px;
      border-radius: 999px;
      background: rgba(6, 182, 212, 0.12);
      border: 1px solid rgba(6, 182, 212, 0.3);
      color: #22d3ee;
      font-size: 0.74rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      margin-bottom: 12px;
    }

    .we-pill-dot {
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: #22d3ee;
      box-shadow: 0 0 8px #22d3ee;
      animation: pulseDot 2s infinite ease-in-out;
    }

    @keyframes pulseDot {
      0%, 100% { opacity: 0.4; transform: scale(0.9); }
      50% { opacity: 1; transform: scale(1.3); }
    }

    .we-title {
      font-family: 'Outfit', sans-serif;
      font-size: clamp(1.6rem, 3.2vw, 2.2rem);
      font-weight: 800;
      line-height: 1.2;
      margin-bottom: 10px;
      color: #fff;
    }

    .we-title span {
      background: linear-gradient(135deg, #22d3ee 0%, #34d399 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    .we-desc {
      color: var(--text-muted);
      font-size: 0.94rem;
      line-height: 1.55;
      max-width: 780px;
      margin: 0 auto;
    }

    /* Main Explorer Card */
    .we-card {
      background: var(--bg-card);
      border: 1px solid var(--border-card);
      border-radius: 20px;
      padding: 24px;
      backdrop-filter: blur(20px);
      box-shadow: 0 16px 36px -10px rgba(0, 0, 0, 0.5);
      position: relative;
      overflow: hidden;
    }

    .we-card::before {
      content: "";
      position: absolute;
      top: 0; left: 0; right: 0;
      height: 2px;
      background: linear-gradient(90deg, transparent, rgba(6, 182, 212, 0.6), rgba(52, 211, 153, 0.6), transparent);
    }

    /* Single Unified Location Scope Selector: World, Basin, City */
    .we-toolbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      margin-bottom: 18px;
      flex-wrap: wrap;
    }

    .we-unified-nav {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .we-scope-btn {
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid rgba(255, 255, 255, 0.12);
      color: #94a3b8;
      font-size: 0.8rem;
      font-weight: 600;
      padding: 7px 14px;
      border-radius: 8px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.2s ease;
      font-family: inherit;
    }

    .we-scope-btn:hover {
      background: rgba(6, 182, 212, 0.12);
      border-color: rgba(6, 182, 212, 0.35);
      color: #22d3ee;
    }

    .we-scope-btn.active {
      background: rgba(6, 182, 212, 0.2);
      border-color: #22d3ee;
      color: #fff;
      box-shadow: 0 0 12px rgba(6, 182, 212, 0.25);
    }

    .we-scope-sep {
      color: #475569;
      font-size: 1rem;
      font-weight: 700;
      user-select: none;
    }

    .we-scope-select-wrap {
      position: relative;
      display: inline-flex;
      align-items: center;
      background: rgba(4, 12, 10, 0.88);
      border: 1px solid rgba(255, 255, 255, 0.14);
      border-radius: 8px;
      padding: 2px 10px 2px 8px;
      transition: all 0.2s ease;
    }

    .we-scope-select-wrap:hover {
      border-color: rgba(52, 211, 153, 0.45);
      background: rgba(16, 185, 129, 0.08);
    }

    .we-scope-icon {
      font-size: 0.85rem;
      margin-right: 6px;
      pointer-events: none;
    }

    .we-scope-select {
      background: transparent;
      border: none;
      color: #e2e8f0;
      font-size: 0.8rem;
      font-weight: 600;
      padding: 5px 2px;
      cursor: pointer;
      outline: none;
      font-family: inherit;
      max-width: 240px;
    }

    .we-scope-select option {
      background: #040c0a;
      color: #e2e8f0;
    }

    .we-view-status-row {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .we-count-badge {
      font-size: 0.76rem;
      color: #64748b;
      font-family: 'JetBrains Mono', monospace;
    }

    /* 2-Column Grid: Fixed 500px Height (Zero Jumping) */
    .we-grid {
      display: grid;
      grid-template-columns: 1.65fr 1fr;
      gap: 22px;
      align-items: start;
    }

    .we-canvas-box {
      position: relative;
      background: #020605;
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 14px;
      overflow: hidden;
      height: 560px;
      max-height: 560px;
      display: flex;
      flex-direction: column;
    }

    #watershedCanvas {
      width: 100%;
      height: 100%;
      display: block;
      cursor: crosshair;
    }

    .we-canvas-overlay {
      position: absolute;
      bottom: 14px;
      left: 14px;
      display: flex;
      align-items: center;
      pointer-events: none;
      z-index: 10;
    }

    /* Clean Dual-Button Zoom HUD inside Map: [-] Zoom Info [+] */
    .we-map-zoom-hud {
      pointer-events: auto;
      display: inline-flex;
      align-items: center;
      background: rgba(2, 6, 5, 0.92);
      border: 1px solid rgba(52, 211, 153, 0.35);
      border-radius: 8px;
      overflow: hidden;
      box-shadow: 0 4px 18px rgba(0, 0, 0, 0.65);
      backdrop-filter: blur(8px);
    }

    .we-zoom-btn {
      background: transparent;
      border: none;
      color: #38bdf8;
      font-size: 1.25rem;
      font-weight: 700;
      width: 38px;
      height: 34px;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.15s ease;
      user-select: none;
      font-family: inherit;
    }

    .we-zoom-btn:hover:not(:disabled) {
      background: rgba(56, 189, 248, 0.2);
      color: #fff;
    }

    .we-zoom-btn:disabled {
      color: #64748b;
      cursor: not-allowed;
      opacity: 0.45;
    }

    .we-zoom-info-badge {
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding: 3px 14px;
      min-width: 145px;
      border-left: 1px solid rgba(255, 255, 255, 0.08);
      border-right: 1px solid rgba(255, 255, 255, 0.08);
      font-family: 'JetBrains Mono', monospace;
      line-height: 1.25;
    }

    .we-zoom-tag {
      font-size: 0.56rem;
      color: #64748b;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      font-weight: 700;
    }

    .we-zoom-title {
      font-size: 0.72rem;
      color: #34d399;
      font-weight: 700;
    }

    /* Inspector HUD: Fixed 560px Height with Clean Internal Scroll */
    .we-hud {
      background: rgba(4, 12, 10, 0.78);
      border: 1px solid rgba(52, 211, 153, 0.22);
      border-radius: 14px;
      padding: 18px 20px;
      height: 560px;
      max-height: 560px;
      overflow-y: auto;
      overflow-x: hidden;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      position: relative;
      scrollbar-width: thin;
      scrollbar-color: rgba(52, 211, 153, 0.25) rgba(0, 0, 0, 0.2);
    }

    .we-hud::-webkit-scrollbar {
      width: 5px;
    }
    .we-hud::-webkit-scrollbar-track {
      background: rgba(0, 0, 0, 0.2);
      border-radius: 4px;
    }
    .we-hud::-webkit-scrollbar-thumb {
      background: rgba(52, 211, 153, 0.25);
      border-radius: 4px;
    }
    .we-hud::-webkit-scrollbar-thumb:hover {
      background: rgba(52, 211, 153, 0.45);
    }

    .we-hud-top {
      display: flex;
      flex-direction: column;
    }

    .we-hud-tag-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 8px;
      gap: 8px;
      flex-wrap: wrap;
    }

    .we-hud-tag {
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.7rem;
      font-weight: 700;
      color: #34d399;
      background: rgba(52, 211, 153, 0.12);
      padding: 3px 8px;
      border-radius: 4px;
      border: 1px solid rgba(52, 211, 153, 0.25);
    }

    .we-hud-zoom-badge {
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.66rem;
      font-weight: 700;
      color: #22d3ee;
      background: rgba(6, 182, 212, 0.1);
      padding: 3px 8px;
      border-radius: 4px;
      border: 1px solid rgba(6, 182, 212, 0.3);
    }

    .we-hud-status {
      font-size: 0.66rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      color: #f59e0b;
      text-transform: uppercase;
      background: rgba(245, 158, 11, 0.1);
      padding: 3px 8px;
      border-radius: 4px;
      border: 1px solid rgba(245, 158, 11, 0.25);
    }

    .we-hud-title {
      font-family: 'Outfit', sans-serif;
      font-size: 1.2rem;
      font-weight: 700;
      line-height: 1.25;
      color: #fff;
      margin-bottom: 3px;
      min-height: 2.2rem;
      display: flex;
      align-items: center;
    }

    .we-hud-biome {
      display: flex;
      align-items: center;
      gap: 6px;
      font-size: 0.76rem;
      color: #22d3ee;
      margin-bottom: 8px;
    }

    /* Block Selector Pills Strip (Milestone 1.4: Multi-line Wrap & Region Filtering) */
    .we-block-pills {
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
      margin-bottom: 10px;
    }

    .we-block-pill {
      background: rgba(255, 255, 255, 0.03);
      border: 1px solid rgba(255, 255, 255, 0.08);
      color: #94a3b8;
      font-size: 0.68rem;
      font-weight: 600;
      padding: 3px 8px;
      border-radius: 6px;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.2s ease;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      user-select: none;
    }

    .we-block-pill.all-toggle {
      border-style: dashed;
      color: #94a3b8;
    }

    .we-block-pill.all-toggle:hover {
      color: #38bdf8;
      border-color: #38bdf8;
    }

    .we-pill-hint {
      font-size: 0.66rem;
      color: #64748b;
      font-style: italic;
      padding: 3px 6px;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      background: rgba(255, 255, 255, 0.02);
      border-radius: 6px;
      border: 1px solid rgba(255, 255, 255, 0.04);
    }

    .we-block-pill:hover {
      background: rgba(52, 211, 153, 0.12);
      border-color: rgba(52, 211, 153, 0.35);
      color: #e2e8f0;
    }

    .we-block-pill.active {
      background: rgba(52, 211, 153, 0.22);
      border-color: #34d399;
      color: #34d399;
      box-shadow: 0 0 10px rgba(52, 211, 153, 0.25);
    }

    /* Clean readable description height (zero vertical clipping) */
    .we-hud-desc {
      font-size: 0.78rem;
      line-height: 1.45;
      color: var(--text-muted);
      min-height: 38px;
      margin-bottom: 10px;
    }

    /* Interactive Track Toggle: [ Track A: Debt Extraction ] vs [ Track B: O.N.E. Usufruct ] */
    .we-audit-toggle {
      display: flex;
      align-items: center;
      background: rgba(0, 0, 0, 0.4);
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 8px;
      padding: 3px;
      margin-bottom: 8px;
      gap: 4px;
    }

    .we-toggle-btn {
      flex: 1;
      text-align: center;
      padding: 5px 8px;
      font-size: 0.7rem;
      font-weight: 700;
      border-radius: 6px;
      border: 1px solid transparent;
      cursor: pointer;
      transition: all 0.2s ease;
      background: transparent;
      color: #64748b;
    }

    .we-toggle-btn:hover {
      color: #e2e8f0;
    }

    .we-toggle-btn.active-track-a {
      background: rgba(239, 68, 68, 0.18);
      color: #f87171;
      border-color: rgba(239, 68, 68, 0.4);
      box-shadow: 0 0 12px rgba(239, 68, 68, 0.2);
    }

    .we-toggle-btn.active-track-b {
      background: rgba(16, 185, 129, 0.18);
      color: #34d399;
      border-color: rgba(16, 185, 129, 0.4);
      box-shadow: 0 0 12px rgba(16, 185, 129, 0.2);
    }

    .we-metrics {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 6px;
      margin-bottom: 8px;
    }

    .we-metric-item {
      background: rgba(255, 255, 255, 0.02);
      border: 1px solid rgba(255, 255, 255, 0.06);
      border-radius: 8px;
      padding: 5px 8px;
      display: flex;
      flex-direction: column;
    }

    .we-metric-k {
      display: block;
      font-size: 0.6rem;
      color: #64748b;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 1px;
    }

    .we-metric-v {
      display: block;
      font-size: 0.84rem;
      font-weight: 700;
      color: #e2e8f0;
      font-family: 'JetBrains Mono', monospace;
      transition: color 0.2s ease;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .we-metric-v.val-track-a {
      color: #f87171;
    }

    .we-metric-v.val-track-b {
      color: #34d399;
    }

    .we-metric-sub {
      display: block;
      font-size: 0.58rem;
      color: #475569;
      margin-top: 1px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    /* Engineering Bottleneck Card (Milestone 1.4) */
    .we-bottleneck-card {
      background: rgba(245, 158, 11, 0.06);
      border: 1px solid rgba(245, 158, 11, 0.3);
      border-radius: 8px;
      padding: 7px 9px;
      margin-bottom: 6px;
      display: flex;
      flex-direction: column;
      gap: 4px;
      animation: alertPulse 3s infinite ease-in-out;
    }

    @keyframes alertPulse {
      0%, 100% { border-color: rgba(245, 158, 11, 0.3); box-shadow: 0 0 8px rgba(245, 158, 11, 0.08); }
      50% { border-color: rgba(245, 158, 11, 0.6); box-shadow: 0 0 14px rgba(245, 158, 11, 0.22); }
    }

    .we-bottleneck-head {
      display: flex;
      align-items: center;
      gap: 5px;
      font-size: 0.66rem;
      font-weight: 700;
      color: #fbbf24;
      text-transform: uppercase;
      letter-spacing: 0.03em;
    }

    .we-bottleneck-desc {
      font-size: 0.68rem;
      line-height: 1.3;
      color: #cbd5e1;
    }



    .we-node-box {
      background: rgba(16, 185, 129, 0.06);
      border: 1px solid rgba(16, 185, 129, 0.2);
      border-radius: 8px;
      padding: 7px 10px;
      display: flex;
      align-items: center;
      gap: 8px;
      margin-bottom: 8px;
    }

    .we-node-icon {
      font-size: 1rem;
    }

    .we-node-info {
      display: flex;
      flex-direction: column;
    }

    .we-node-title {
      font-size: 0.64rem;
      color: #34d399;
      text-transform: uppercase;
      font-weight: 600;
    }

    .we-node-val {
      font-size: 0.8rem;
      font-weight: 600;
      color: #fff;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    /* Target Dispatch Banner (Replaces redundant buttons in HUD) */
    .we-dispatch-badge {
      background: rgba(6, 182, 212, 0.08);
      border: 1px solid rgba(6, 182, 212, 0.25);
      border-radius: 8px;
      padding: 9px 12px;
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .we-dispatch-icon {
      font-size: 1.1rem;
    }

    .we-dispatch-info {
      display: flex;
      flex-direction: column;
    }

    .we-dispatch-sub {
      font-size: 0.64rem;
      color: #22d3ee;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      font-weight: 700;
    }

    .we-dispatch-main {
      font-size: 0.78rem;
      color: #e2e8f0;
    }

    .we-dispatch-main strong {
      color: #fff;
    }

    @media (max-width: 900px) {
      .we-grid {
        grid-template-columns: 1fr;
      }
      .we-canvas-box {
        height: 360px;
        max-height: 360px;
      }
      .we-hud {
        height: auto;
        max-height: none;
      }
    }

    /* Dual Experience Showcase Grid (The ONLY 2 Launch Buttons on Page) */
    .experience-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 28px;
      width: 100%;
      max-width: 1120px;
      margin-bottom: 48px;
    }

    .exp-card {
      position: relative;
      background: var(--bg-card);
      border: 1px solid var(--border-card);
      border-radius: 20px;
      padding: 36px 32px;
      backdrop-filter: blur(20px);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
      overflow: hidden;
    }

    .exp-card::before {
      content: "";
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 3px;
      background: linear-gradient(90deg, transparent, rgba(52, 211, 153, 0.5), transparent);
      opacity: 0;
      transition: opacity 0.3s ease;
    }

    .exp-card:hover {
      border-color: var(--border-hover);
      transform: translateY(-4px);
      box-shadow: 0 16px 36px -10px rgba(0, 0, 0, 0.5), 0 0 24px -6px var(--accent-emerald-glow);
    }

    .exp-card:hover::before {
      opacity: 1;
    }

    /* Amber theme for sandbox card */
    .exp-card.card-sandbox {
      border-color: rgba(245, 158, 11, 0.2);
    }

    .exp-card.card-sandbox:hover {
      border-color: rgba(245, 158, 11, 0.6);
      box-shadow: 0 16px 36px -10px rgba(0, 0, 0, 0.5), 0 0 24px -6px rgba(245, 158, 11, 0.35);
    }

    .exp-card.card-sandbox::before {
      background: linear-gradient(90deg, transparent, rgba(245, 158, 11, 0.6), transparent);
    }

    .card-top {
      margin-bottom: 24px;
    }

    .card-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 5px 12px;
      border-radius: 6px;
      font-size: 0.72rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      margin-bottom: 18px;
    }

    .badge-game {
      background: rgba(16, 185, 129, 0.15);
      color: #34d399;
      border: 1px solid rgba(16, 185, 129, 0.3);
    }

    .badge-sandbox {
      background: rgba(245, 158, 11, 0.15);
      color: #fbbf24;
      border: 1px solid rgba(245, 158, 11, 0.3);
    }

    .card-title {
      font-family: 'Outfit', sans-serif;
      font-size: 1.7rem;
      font-weight: 700;
      line-height: 1.25;
      margin-bottom: 12px;
    }

    .card-desc {
      color: var(--text-muted);
      font-size: 0.96rem;
      line-height: 1.55;
      margin-bottom: 22px;
    }

    .card-pills-list {
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin-bottom: 28px;
    }

    .card-pill-item {
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 0.88rem;
      color: #cbd5e1;
    }

    .card-pill-icon {
      font-size: 1rem;
      width: 24px;
      display: flex;
      justify-content: center;
    }

    .card-actions {
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .btn-launch {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      width: 100%;
      padding: 15px 24px;
      border-radius: 12px;
      font-size: 1rem;
      font-weight: 600;
      text-decoration: none;
      color: #fff;
      transition: all 0.2s ease;
      cursor: pointer;
    }

    .btn-launch-game {
      background: linear-gradient(135deg, #059669 0%, #10b981 100%);
      box-shadow: 0 4px 18px rgba(16, 185, 129, 0.35);
      border: 1px solid rgba(52, 211, 153, 0.4);
    }

    .btn-launch-game:hover {
      box-shadow: 0 6px 24px rgba(16, 185, 129, 0.55);
      transform: translateY(-2px);
      filter: brightness(1.06);
    }

    .btn-launch-sandbox {
      background: linear-gradient(135deg, #d97706 0%, #f59e0b 100%);
      box-shadow: 0 4px 18px rgba(245, 158, 11, 0.35);
      border: 1px solid rgba(251, 191, 36, 0.4);
    }

    .btn-launch-sandbox:hover {
      box-shadow: 0 6px 24px rgba(245, 158, 11, 0.55);
      transform: translateY(-2px);
      filter: brightness(1.06);
    }

    .card-meta-notes {
      font-size: 0.76rem;
      color: #64748b;
      text-align: center;
    }

    .card-meta-notes strong {
      color: #94a3b8;
    }

    /* Cross-Resource Showcase Bar */
    .resource-band {
      width: 100%;
      max-width: 1120px;
      background: rgba(8, 20, 16, 0.45);
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 16px;
      padding: 24px 30px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      backdrop-filter: blur(14px);
    }

    .resource-band-text h3 {
      font-family: 'Outfit', sans-serif;
      font-size: 1.15rem;
      margin-bottom: 4px;
    }

    .resource-band-text p {
      color: var(--text-muted);
      font-size: 0.88rem;
    }

    .resource-band-links {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }

    .res-link {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 8px 14px;
      border-radius: 8px;
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid rgba(255, 255, 255, 0.09);
      color: #e2e8f0;
      text-decoration: none;
      font-size: 0.84rem;
      font-weight: 500;
      transition: all 0.2s ease;
    }

    .res-link:hover {
      color: #fff;
      background: rgba(255, 255, 255, 0.08);
      border-color: rgba(255, 255, 255, 0.2);
    }

    /* Footer */
    footer {
      position: relative;
      z-index: 10;
      text-align: center;
      padding: 24px 20px;
      border-top: 1px solid rgba(255, 255, 255, 0.06);
      color: #64748b;
      font-size: 0.82rem;
      backdrop-filter: blur(10px);
      background: rgba(4, 9, 7, 0.8);
    }

    footer a {
      color: var(--accent-emerald);
      text-decoration: none;
    }

    footer a:hover {
      text-decoration: underline;
    }

    /* Responsive Design (Mobile Portrait & Landscape) */
    @media (max-width: 900px) {
      header {
        padding: 14px 20px;
        flex-direction: column;
        gap: 12px;
      }
      .header-nav {
        width: 100%;
        justify-content: center;
        flex-wrap: wrap;
      }
      .experience-grid {
        grid-template-columns: 1fr;
        gap: 20px;
      }
      .resource-band {
        flex-direction: column;
        gap: 18px;
        text-align: center;
      }
      .resource-band-links {
        justify-content: center;
      }
    }

    @media (max-width: 480px) {
      .hero-title {
        font-size: 1.85rem;
      }
      .exp-card {
        padding: 24px 20px;
      }
      .card-title {
        font-size: 1.45rem;
      }
    }
  
    .we-assump { margin-top: 10px; font-size: 0.78rem; color: #cbd5e1; border: 1px solid rgba(148,163,184,0.25); border-radius: 8px; padding: 6px 10px; }
    .we-assump summary { cursor: pointer; font-weight: 600; color: #e2e8f0; }
    .we-assump-body { margin-top: 8px; line-height: 1.45; max-height: 220px; overflow-y: auto; }
    .we-assump-body code { font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; color: #a7f3d0; }
    .we-assump-body a { color: #38bdf8; text-decoration: underline; }
    .we-assump-body .we-flag { color: #fbbf24; }
    .we-cta-row { display: flex; gap: 6px; margin-top: 8px; flex-wrap: wrap; }
    .we-cta-btn { flex: 1; min-width: 135px; background: rgba(16, 185, 129, 0.12); border: 1px solid rgba(52, 211, 153, 0.4); color: #ecfdf5; font-size: 0.74rem; font-weight: 600; padding: 7px 9px; border-radius: 7px; cursor: pointer; transition: all 0.18s ease; text-align: center; }
    .we-cta-btn:hover { background: rgba(16, 185, 129, 0.24); border-color: #34d399; }
    .we-cta-btn.alt { background: rgba(56, 189, 248, 0.11); border-color: rgba(56, 189, 248, 0.38); color: #e0f2fe; }
    .we-cta-btn.alt:hover { background: rgba(56, 189, 248, 0.22); border-color: #38bdf8; }
    .we-inline-form { display: none; margin-top: 8px; padding: 10px; background: rgba(2, 6, 23, 0.78); border: 1px solid rgba(52, 211, 153, 0.35); border-radius: 8px; font-size: 0.75rem; color: #cbd5e1; }
    .we-inline-form.open { display: block; }
    .we-inline-form label { display: block; font-weight: 600; color: #e2e8f0; margin-bottom: 3px; margin-top: 7px; font-size: 0.72rem; }
    .we-inline-form label:first-child { margin-top: 0; }
    .we-inline-form select, .we-inline-form input, .we-inline-form textarea { width: 100%; background: rgba(15, 23, 42, 0.9); border: 1px solid rgba(148, 163, 184, 0.32); border-radius: 5px; color: #f8fafc; padding: 6px 8px; font-size: 0.74rem; font-family: inherit; box-sizing: border-box; }
    .we-inline-form textarea { resize: vertical; min-height: 52px; }
    .we-form-actions { display: flex; align-items: center; justify-content: space-between; gap: 8px; margin-top: 9px; flex-wrap: wrap; }
    .we-form-submit { background: #10b981; color: #022c22; border: none; border-radius: 6px; padding: 6px 12px; font-weight: 700; font-size: 0.74rem; cursor: pointer; }
    .we-form-submit:hover { background: #34d399; }
    .we-form-links { font-size: 0.69rem; color: #94a3b8; }
    .we-form-links a { color: #38bdf8; text-decoration: none; }
    .we-form-links a:hover { text-decoration: underline; }
    .we-form-status { margin-top: 7px; font-size: 0.73rem; font-weight: 600; color: #34d399; display: none; }
  </style>
</head>
<body>
  <div class="ambient-grid"></div>

  <!-- Header Navigation -->
  <header>
    <a href="https://one-commons.github.io" class="brand-wrap" title="Visit Open Networked Earth (O.N.E.) Master Portal">
      <img src="./one-logo-white.svg" alt="O.N.E. Logo" class="brand-logo" />
      <div class="brand-text">
        <h1>O.N.E. PLATFORM</h1>
        <p>Open Networked Earth</p>
      </div>
    </a>

    <nav class="header-nav">
      <a href="https://one-commons.github.io" class="nav-btn nav-btn-highlight" target="_blank" rel="noopener noreferrer">
        🌐 Master Portal ↗
      </a>
      <a href="https://one-commons.github.io#constitution" class="nav-btn" target="_blank" rel="noopener noreferrer">
        📜 Constitution ↗
      </a>
      <a href="https://one-commons.github.io#books" class="nav-btn" target="_blank" rel="noopener noreferrer">
        📚 Ebooks ↗
      </a>
      <a href="https://github.com/kyberlex/ONE" class="nav-btn" target="_blank" rel="noopener noreferrer">
        💻 GitHub ↗
      </a>
    </nav>
  </header>

  <!-- Main Experience Selector -->
  <main>
    <div class="hero-intro">
      <div class="hero-pill">
        <span>✨ The Living Interactive Platform</span>
      </div>
      <h2 class="hero-title">
        Choose your gateway into <span>Open Networked Earth</span>
      </h2>
      <p class="hero-desc">
        Experience the physical transition to a post-scarcity, moneyless civilization.
        Explore Earth's living watersheds on authentic satellite relief, settle a solarpunk village from the ground up,
        or audit the macroscopic thermodynamic balances and constitutional demarchy.
      </p>
    </div>

    <!-- =====================================================================
         STEP 1: BIOREGIONAL WATERSHED EXPLORER (MACRO-PLANETARY GATEWAY)
         ===================================================================== -->
    <section class="watershed-explorer-section" id="watershedExplorer">
      <div class="we-header">
        <div class="we-pill">
          <span class="we-pill-dot"></span>
          <span>🌍 Step 1: Explore &amp; Audit</span>
        </div>
        <h3 class="we-title">Living Earth &amp; Urban Commons Explorer</h3>
        <p class="we-desc">
          Select a bioregion to configure the simulations below, or audit real neighborhoods to discover how post-scarcity housing, rooftop solar, and rainwater autonomy replace predatory utility debt.
        </p>
      </div>

      <div class="we-card">
        <!-- Single Unified Location Scope Selector: World, Basin, City -->
        <div class="we-toolbar">
          <div class="we-unified-nav" id="weUnifiedNav">
            <button type="button" class="we-scope-btn active" id="btnScopeWorld" title="Zoom out to World Planetary Map">
              <span class="we-scope-icon">🌐</span>
              <span>World Map</span>
            </button>
            <span class="we-scope-sep">›</span>
            <div class="we-scope-select-wrap">
              <span class="we-scope-icon">🏞️</span>
              <select id="selScopeBasin" class="we-scope-select" title="Select a Sovereign River Basin">
                <!-- Dynamically populated -->
              </select>
            </div>
            <span class="we-scope-sep">›</span>
            <div class="we-scope-select-wrap">
              <span class="we-scope-icon">🏢</span>
              <select id="selScopeCity" class="we-scope-select" title="Select an Urban Block to Audit">
                <!-- Dynamically populated -->
              </select>
            </div>
          </div>
          <div class="we-view-status-row">
            <div class="we-count-badge" id="weScopeStatus">
              🌐 Planetary Satellite View
            </div>
          </div>
        </div>

        <!-- 2-Column Canvas + Inspector Grid -->
        <div class="we-grid">
          <!-- Canvas Viewport Area -->
          <div class="we-canvas-box">
            <canvas id="watershedCanvas" width="900" height="500"></canvas>
            <div class="we-canvas-overlay">
              <div class="we-map-zoom-hud" id="weMapZoomHud">
                <button type="button" class="we-zoom-btn" id="btnZoomOut" title="Zoom Out (City → Basin → World)">−</button>
                <div class="we-zoom-info-badge" id="weZoomInfo">
                  <span class="we-zoom-tag">ZOOM LEVEL</span>
                  <span class="we-zoom-title" id="weZoomTitle">WORLD VIEW (1x)</span>
                </div>
                <button type="button" class="we-zoom-btn" id="btnZoomIn" title="Zoom In (World → Basin → City)">+</button>
              </div>
            </div>
          </div>

          <!-- Inspector HUD: Pure Information & Dual Track (Zero Clutter) -->
          <aside class="we-hud" id="weHud">
            <div class="we-hud-top">
              <div class="we-hud-tag-row">
                <span class="we-hud-tag" id="hudBasinTag">MILAN // URBAN AUDIT</span>
                <span class="we-hud-status" id="hudStatus">COMMONS AUDIT</span>
              </div>

              <h4 class="we-hud-title" id="hudBasinName">What if this block was self-sufficient?</h4>
              <div class="we-hud-biome">
                <span id="hudBiomeIcon">🏢</span>
                <span id="hudBiomeText">Milan (Loreto / NoLo) • 164 homes • 4,850 m² of rooftops</span>
              </div>

              <p class="we-hud-desc" id="hudBasinDesc">
                Compare what this real neighborhood pays today in rent and utility bills versus what it would produce for free if managed as an open commons.
              </p>

              <!-- Community Block Proposal & Parameter Calibration CTA (Above the fold!) -->
              <div id="weCommunityCta" style="margin-bottom: 10px;">
                <div class="we-cta-row" style="margin-top: 2px;">
                  <button type="button" class="we-cta-btn" id="btnOpenPropose">📍 Propose a Block in Your City</button>
                  <button type="button" class="we-cta-btn alt" id="btnOpenChallenge">🔧 Challenge a Number / Join</button>
                </div>
                <form class="we-inline-form" id="weInlineForm">
                  <label for="weFormType">What would you like to submit?</label>
                  <select id="weFormType" name="entry.576823116">
                    <option value="Propose a new city block to audit">Propose a new city block to audit</option>
                    <option value="Challenge / refine a number in an existing block">Challenge / refine a number in an existing block</option>
                    <option value="Collaborate on O.N.E. (Code / CAD / Local Activism)">Collaborate on O.N.E. (Code / CAD / Local Activism)</option>
                  </select>
                  <label for="weFormBlock">City, Neighborhood &amp; Google Maps / OSM link (or 4 bounding streets)</label>
                  <input type="text" id="weFormBlock" name="entry.1074797178" placeholder="e.g. Berlin Neukölln + Google Maps link" required />
                  <label for="weFormNotes">Notes, local rent/utility prices, or parameter you are challenging</label>
                  <textarea id="weFormNotes" name="entry.1791166800" placeholder="e.g. EH55 retrofit demand, local heat network rate, or floor count..."></textarea>
                  <label for="weFormContact">Your contact (Email or Reddit/GitHub handle — private, to send you the updated model)</label>
                  <input type="text" id="weFormContact" name="entry.1449222351" placeholder="Email or Reddit / GitHub username" />
                  <label for="weFormFoundVia">Where did you find this form?</label>
                  <input type="text" id="weFormFoundVia" name="entry.1300868167" placeholder="e.g. a Reddit thread, a friend, a search" />
                  <label for="weFormDelivery">How would you like to get the result?</label>
                  <select id="weFormDelivery" name="entry.1215984912">
                    <option value="Reply in the Reddit thread">Reply in the Reddit thread</option>
                    <option value="Reddit DM">Reddit DM</option>
                    <option value="Email">Email</option>
                    <option value="Just publish it, no need to contact me">Just publish it, no need to contact me</option>
                  </select>
                  <div class="we-form-actions">
                    <button type="submit" class="we-form-submit" id="weFormSubmitBtn">Send to O.N.E. ➔</button>
                    <span class="we-form-links">
                      <a href="https://docs.google.com/forms/d/e/1FAIpQLScp4ULb3aKpRNd4HZ8kGJUbYCT3qCIvrPq7S8wrjHI8w6IfUw/viewform" target="_blank" rel="noopener noreferrer">Full Form ↗</a>
                      •
                      <a href="https://github.com/kyberlex/ONE/issues" target="_blank" rel="noopener noreferrer">GitHub Issues ↗</a>
                    </span>
                  </div>
                  <div class="we-form-status" id="weFormStatus">✓ Received! We'll run the OpenStreetMap &amp; PVGIS audit and reach out.</div>
                </form>
              </div>

              <!-- Human Comparison Toggle: Today vs With O.N.E. -->
              <div class="we-audit-toggle" id="weAuditToggle">
                <button type="button" class="we-toggle-btn active-track-a" id="btnTrackA">🔴 Today (Rent &amp; Bills)</button>
                <button type="button" class="we-toggle-btn" id="btnTrackB">🟢 With O.N.E. (Free Commons)</button>
              </div>

              <!-- 4 Plain-Language Human Telemetry Cards -->
              <div class="we-metrics" id="weMetrics">
                <div class="we-metric-item">
                  <span class="we-metric-k" id="hudMetricLabel1">30-Year Drain</span>
                  <span class="we-metric-v" id="hudMetricVal1">€79 Million</span>
                  <span class="we-metric-sub" id="hudMetricSub1">Paid by 164 families</span>
                </div>
                <div class="we-metric-item">
                  <span class="we-metric-k" id="hudMetricLabel2">Monthly Housing</span>
                  <span class="we-metric-v" id="hudMetricVal2">€1,250 / mo</span>
                  <span class="we-metric-sub" id="hudMetricSub2">Average per family</span>
                </div>
                <div class="we-metric-item">
                  <span class="we-metric-k" id="hudMetricLabel3">Electric Grid Bills</span>
                  <span class="we-metric-v" id="hudMetricVal3">€126k / yr</span>
                  <span class="we-metric-sub" id="hudMetricSub3">Paid to power companies</span>
                </div>
                <div class="we-metric-item">
                  <span class="we-metric-k" id="hudMetricLabel4">Water Bills</span>
                  <span class="we-metric-v" id="hudMetricVal4">€48k / yr</span>
                  <span class="we-metric-sub" id="hudMetricSub4">While rain floods sewers</span>
                </div>
              </div>

              <!-- Winter Reality Check Card (Simple & Honest) -->
              <div class="we-bottleneck-card" id="hudBottleneckCard">
                <div class="we-bottleneck-head">
                  <span id="hudBottleneckIcon">⚠️</span>
                  <span id="hudBottleneckTitle">Winter Challenge (72% Jan Deficit)</span>
                </div>
                <div class="we-bottleneck-desc" id="hudBottleneckDesc">
                  Modelled January solar output against heating and household electricity.
                </div>
              </div>

              <details class="we-assump" id="weAssump">
                <summary>Assumptions, formulas &amp; data sources</summary>
                <div class="we-assump-body" id="weAssumpBody"></div>
              </details>

              <!-- Canonical Node Box (Watershed mode only) -->
              <div class="we-node-box" id="hudNodeBox" style="display: none;">
                <span class="we-node-icon">🏡</span>
                <div class="we-node-info">
                  <span class="we-node-title">Canonical O.N.E. Node</span>
                  <span class="we-node-val" id="hudNodeName">Val di Susa Pioneer Node (34 Citizens)</span>
                </div>
              </div>
            </div>

            <!-- Single Clean Dispatch Banner -->
            <div class="we-dispatch-badge">
              <span class="we-dispatch-icon">🎯</span>
              <div class="we-dispatch-info">
                <span class="we-dispatch-sub">Ready to explore?</span>
                <span class="we-dispatch-main">Experience this bioregion in the <strong>Game</strong> or <strong>Sandbox</strong> below ↓</span>
              </div>
            </div>
          </aside>
        </div>
      </div>
    </section>

    <!-- =====================================================================
         STEPS 2 & 3: DUAL DEEP ENGINES (GAME & SANDBOX)
         THE ONLY 2 LAUNCH BUTTONS ON THE PAGE
         ===================================================================== -->
    <div class="experience-grid">

      <!-- Card 1: Living Commons Game (THE 1 BUTTON TO OPEN GAME) -->
      <article class="exp-card card-game">
        <div class="card-top">
          <div class="card-badge badge-game">
            <span>🎮 Step 2: Micro-Habitat Experience</span>
          </div>
          <h3 class="card-title">Living Commons Game</h3>
          <p class="card-desc">
            A bottom-up, longitudinal settlement builder. Found your node with 3 pioneers and a camper van, 
            place biophilic modules along real hydrological and solar contours, balance the 14h chore pool, 
            and experience moneyless dynamic usufruct in a living 60 FPS canvas world.
          </p>

          <div class="card-pills-list">
            <div class="card-pill-item">
              <span class="card-pill-icon">🚐</span>
              <span><strong>Camper Van Genesis:</strong> Siting, solar noon vectors & water flumes</span>
            </div>
            <div class="card-pill-item">
              <span class="card-pill-icon">☀️</span>
              <span><strong>Thermodynamic Balances:</strong> Conserved energy, water, crops & compute</span>
            </div>
            <div class="card-pill-item">
              <span class="card-pill-icon">📋</span>
              <span><strong>Labor Emancipation:</strong> 14h/week chore pool & weekend pizza feast</span>
            </div>
            <div class="card-pill-item">
              <span class="card-pill-icon">📡</span>
              <span><strong>P2P Mesh Network:</strong> Local-first Reticulum & sister node trade</span>
            </div>
          </div>
        </div>

        <div class="card-actions">
          <a href="./game/?bioregion=alpine" class="btn-launch btn-launch-game" id="btnLaunchGame" title="Launch O.N.E. Living Commons Game">
            <span>Launch Living Commons Game</span>
            <span>➔</span>
          </a>
          <p class="card-meta-notes" id="gameTargetNote">Selected Bioregion: <strong>Po Valley & Western Alpine Arc</strong></p>
        </div>
      </article>

      <!-- Card 2: O-ASIS Thermodynamic Sandbox (THE 1 BUTTON TO OPEN SIM) -->
      <article class="exp-card card-sandbox">
        <div class="card-top">
          <div class="card-badge badge-sandbox">
            <span>🔬 Step 3: Meso-Governance Cockpit</span>
          </div>
          <h3 class="card-title">O-ASIS Epistemic Sandbox</h3>
          <p class="card-desc">
            A macroscopic engineering simulator and formal stress-testing cockpit. 
            Audit closed-loop Leontief input-output matrices, Athenian sortition assemblies in odd parity 
            (75% qualified supermajority), and stress-test the Living Constitution against banking debt & systemic shocks.
          </p>

          <div class="card-pills-list">
            <div class="card-pill-item">
              <span class="card-pill-icon">⚡</span>
              <span><strong>Leontief Input-Output:</strong> Rigorous 4-balance physical conservation</span>
            </div>
            <div class="card-pill-item">
              <span class="card-pill-icon">🏛️</span>
              <span><strong>Demarchic Sortition Juries:</strong> Odd parity juries & 75% consensus</span>
            </div>
            <div class="card-pill-item">
              <span class="card-pill-icon">🛡️</span>
              <span><strong>Red Team AI:</strong> Adversarial stress-tests against financial extraction</span>
            </div>
            <div class="card-pill-item">
              <span class="card-pill-icon">🛠️</span>
              <span><strong>Dual-Track Bridge:</strong> Real 3D CAD (.STL) & Home Assistant YAML</span>
            </div>
          </div>
        </div>

        <div class="card-actions">
          <a href="./sim/?basin=po-valley" class="btn-launch btn-launch-sandbox" id="btnLaunchSandbox" title="Launch O-ASIS Epistemic Sandbox">
            <span>Launch O-ASIS Sandbox</span>
            <span>➔</span>
          </a>
          <p class="card-meta-notes" id="simTargetNote">Selected Catchment: <strong>Po Valley & Western Alpine Arc</strong></p>
        </div>
      </article>

    </div>

    <!-- Secondary Resource Showcase Band -->
    <div class="resource-band">
      <div class="resource-band-text">
        <h3>Civilizational Blueprints & Open Knowledge</h3>
        <p>All virtual simulations correspond to legally sound jurisprudence and verified open hardware.</p>
      </div>

      <div class="resource-band-links">
        <a href="https://one-commons.github.io#constitution" class="res-link" target="_blank" rel="noopener noreferrer">
          📜 Living Constitution
        </a>
        <a href="https://one-commons.github.io#blueprints" class="res-link" target="_blank" rel="noopener noreferrer">
          🛠️ 3D CAD Blueprints
        </a>
        <a href="https://one-commons.github.io#books" class="res-link" target="_blank" rel="noopener noreferrer">
          📚 6-Volume Fiction
        </a>
        <a href="https://github.com/kyberlex/ONE/discussions" class="res-link" target="_blank" rel="noopener noreferrer">
          💬 Dialectic Forum
        </a>
      </div>
    </div>
  </main>

  <!-- Canonical Footer -->
  <footer>
    <p>
      <strong>Open Networked Earth (O.N.E.)</strong> • 100% Free & Open Knowledge (<a href="https://www.gnu.org/licenses/agpl-3.0.html" target="_blank" rel="noopener noreferrer">AGPL-3.0</a>) • 
      Maintained under persona <strong>Kyberlex</strong> (<a href="mailto:kyberlex@proton.me">kyberlex@proton.me</a>) • Zero Microtransactions & Zero Speculation
    </p>
  </footer>

  <!-- =====================================================================
       CLIENT-SIDE INTERACTIVE ENGINE: REAL SATELLITE CARTOGRAPHY (SIM REUSE)
       - Strict Single Action Controls (1 Zoom Button, 1 Sim Button, 1 Game Button)
       - Fixed 500px Box Height (Zero Jumping on Bioregion Change)
       ===================================================================== -->
  <script>
    (function () {
      const MAP_SIZE = 2048; // Size of base satellite raster world_low.webp

      // Web Mercator projection: [lon, lat] -> [worldX, worldY] in [0, 2048]
      function toWorldPx(lon, lat) {
        const x = ((lon + 180.0) / 360.0) * MAP_SIZE;
        const latClamped = Math.max(-85.051128, Math.min(85.051128, lat));
        const latRad = latClamped * Math.PI / 180.0;
        const mercY = Math.log(Math.tan(Math.PI / 4.0 + latRad / 2.0));
        const y = (0.5 - mercY / (2.0 * Math.PI)) * MAP_SIZE;
        return [x, y];
      }

      // Canonical Planetary Watersheds Dataset with calibrated 3-line descriptions
      const WATERSHEDS = [
        {
          id: "basin-po",
          tag: "BASIN-EUR-04",
          name: "Po Valley & Western Alpine Arc",
          biome: "alpine",
          biomeIcon: "⛰️",
          biomeName: "Alpine Headwaters & Alluvial Plain",
          desc: "Glacial runoff from the Western Alps feeds the fertile Po plain before discharging into the Northern Adriatic. Primary zone for alpine micro-hydro, gravity water conduits, and agroforestry.",
          area: "74,970 km²",
          discharge: "1,540 m³/s",
          exergy: "Micro-Hydro + Solar",
          demarchy: "101 Citizens (Odd)",
          nodeName: "Val di Susa Watershed Node (34 Pioneers)",
          simParam: "po-valley",
          gameParam: "alpine",
          center: [9.096, 45.341],
          zoomLevel: 5.5,
          polygon: [[8.085,46.237],[8.568,46.567],[8.775,46.546],[8.954,46.63],[9.045,46.586],[9.021,46.513],[9.06,46.48],[9.237,46.508],[9.247,46.445],[9.369,46.508],[9.425,46.371],[9.683,46.425],[9.775,46.342],[10.195,46.463],[10.208,46.558],[10.415,46.554],[10.62,46.448],[10.602,46.38],[10.517,46.353],[10.579,46.302],[10.579,46.221],[10.828,46.254],[11.037,46.156],[10.999,46.116],[11.033,45.989],[10.909,45.881],[10.812,45.659],[10.746,45.637],[10.814,45.471],[11.032,45.378],[11.458,45.062],[11.699,45.016],[12.15,45.088],[12.249,45.066],[12.305,44.962],[12.456,44.992],[12.517,44.958],[12.357,44.924],[12.121,44.992],[12.042,44.966],[12.027,44.896],[11.862,44.938],[11.621,44.842],[11.454,44.896],[11.479,44.833],[11.329,44.821],[11.242,44.736],[11.208,44.622],[11.072,44.541],[11.038,44.438],[10.959,44.419],[11.021,44.34],[11.012,44.28],[10.829,44.117],[10.708,44.158],[10.592,44.117],[10.469,44.229],[10.254,44.267],[10.008,44.392],[9.963,44.471],[9.833,44.471],[9.681,44.363],[9.602,44.437],[9.454,44.404],[9.436,44.483],[9.304,44.438],[9.258,44.492],[9.015,44.479],[8.957,44.553],[8.867,44.567],[8.802,44.488],[8.388,44.392],[8.316,44.263],[8.17,44.215],[8.187,44.176],[8.06,44.187],[7.752,44.055],[7.67,44.122],[7.673,44.175],[7.355,44.116],[7.009,44.234],[6.893,44.367],[6.937,44.441],[6.854,44.52],[6.929,44.573],[6.959,44.678],[7.075,44.679],[7.021,44.825],[6.739,44.905],[6.741,45.016],[6.55,45.096],[6.765,45.159],[6.896,45.143],[6.932,45.182],[6.849,45.233],[6.912,45.267],[7.075,45.213],[7.133,45.256],[7.108,45.32],[7.179,45.404],[7.001,45.505],[7.003,45.641],[6.821,45.715],[6.818,45.837],[6.999,45.872],[7.042,45.921],[7.1,45.858],[7.3,45.925],[7.386,45.896],[7.56,45.991],[7.858,45.917],[7.904,46.0],[7.991,45.997],[8.03,46.047],[7.984,46.257],[8.085,46.237]],
          rivers: [
            [[7.0, 44.7], [7.7, 45.1], [8.6, 45.1], [9.7, 45.1], [11.5, 45.0], [12.4, 44.9]],
            [[8.6, 46.1], [8.9, 45.6], [9.0, 45.2]],
            [[10.5, 46.7], [11.1, 46.1], [11.3, 45.5], [12.3, 45.1]]
          ]
        },
        {
          id: "basin-rhine",
          tag: "BASIN-EUR-01",
          name: "Rhine-Meuse-Danube Corridor",
          biome: "riverine",
          biomeIcon: "🌊",
          biomeName: "Temperate Oceanic Riverine Delta",
          desc: "European river network connecting the Alps to the North Sea. Dense industrial conversion zone focused on circular steel reuse, electric barge corridors, and shared riparian commons.",
          area: "185,000 km²",
          discharge: "2,900 m³/s",
          exergy: "Bio-Fab + River Hydro",
          demarchy: "301 Citizens (Odd)",
          nodeName: "Rhineland Industrial Conversion Commons",
          simParam: "rhine-meuse",
          gameParam: "riverine",
          center: [7.98, 49.234],
          zoomLevel: 4.8,
          polygon: [[6.434,46.866],[6.986,47.163],[6.972,47.236],[7.181,47.338],[7.242,47.436],[7.175,47.439],[7.021,47.746],[6.496,47.996],[6.437,48.124],[6.313,48.175],[6.188,48.092],[6.018,48.155],[5.959,48.49],[5.83,48.547],[5.753,48.745],[5.626,48.797],[5.675,48.983],[5.425,49.206],[5.568,49.304],[5.788,49.233],[5.817,49.333],[5.928,49.397],[5.891,49.477],[5.958,49.56],[5.851,49.601],[5.812,49.712],[5.701,49.717],[5.738,49.808],[5.508,49.85],[5.526,49.942],[5.866,50.071],[6.017,50.179],[6.009,50.283],[6.695,50.468],[6.5,50.592],[6.587,50.777],[6.358,50.953],[6.454,50.992],[6.475,51.088],[6.625,51.146],[6.621,51.271],[6.546,51.31],[6.625,51.36],[6.566,51.495],[6.287,51.672],[6.301,51.716],[5.931,51.746],[5.917,51.821],[5.783,51.796],[5.669,51.858],[5.132,51.758],[4.722,51.812],[4.537,51.72],[4.15,51.944],[4.327,52.12],[4.498,52.145],[4.8,52.042],[5.342,52.104],[5.369,52.042],[5.617,51.974],[5.704,52.021],[5.654,52.088],[5.919,52.104],[5.995,52.041],[5.977,51.951],[6.352,51.879],[6.67,51.658],[7.042,51.838],[7.067,51.925],[7.329,51.971],[7.558,51.924],[7.534,51.884],[7.646,51.807],[7.601,51.738],[7.708,51.721],[8.477,51.75],[8.885,51.866],[8.992,51.752],[9.012,51.576],[8.572,51.374],[8.598,51.225],[8.167,51.062],[8.187,50.934],[8.383,50.992],[8.59,50.951],[8.616,51.003],[8.837,50.992],[9.025,51.067],[9.047,50.838],[9.192,50.77],[9.167,50.668],[9.25,50.6],[9.238,50.517],[9.488,50.44],[9.495,50.383],[9.882,50.396],[10.024,50.463],[10.088,50.575],[10.37,50.5],[10.46,50.404],[10.498,50.458],[10.899,50.358],[11.043,50.474],[11.249,50.501],[11.579,50.417],[11.646,50.239],[11.866,50.044],[11.755,49.924],[11.754,49.838],[11.659,49.82],[11.708,49.721],[11.621,49.619],[11.692,49.571],[11.667,49.435],[11.525,49.396],[11.567,49.342],[11.503,49.243],[11.344,49.324],[11.271,49.275],[11.263,49.129],[11.108,49.113],[10.933,48.979],[10.783,49.192],[10.568,49.246],[10.305,49.434],[10.25,49.388],[10.271,49.283],[10.138,49.158],[10.196,49.021],[10.3,48.988],[10.283,48.863],[10.155,48.862],[10.128,48.749],[9.917,48.758],[9.937,48.651],[9.829,48.533],[9.739,48.583],[9.555,48.52],[9.579,48.463],[9.495,48.426],[9.3,48.488],[9.274,48.397],[9.058,48.349],[9.1,48.276],[8.971,48.296],[8.971,48.175],[8.771,48.175],[8.759,48.049],[8.497,48.016],[8.503,48.087],[8.369,48.154],[8.154,48.1],[8.243,47.95],[8.609,47.816],[8.9,47.975],[9.1,47.874],[9.215,47.92],[9.4,47.829],[9.499,47.856],[9.473,47.966],[9.703,48.02],[9.805,47.847],[9.891,47.858],[9.922,47.783],[9.983,47.803],[10.11,47.692],[10.217,47.699],[10.165,47.588],[10.03,47.57],[10.159,47.544],[10.104,47.49],[10.179,47.425],[10.071,47.336],[10.132,47.233],[9.992,47.188],[10.221,47.154],[10.134,47.086],[10.141,46.851],[9.993,46.791],[9.841,46.576],[9.696,46.542],[9.733,46.447],[9.425,46.371],[9.369,46.508],[9.247,46.445],[9.237,46.508],[9.06,46.48],[9.045,46.586],[8.954,46.63],[8.775,46.546],[8.612,46.58],[8.475,46.529],[8.408,46.65],[8.261,46.53],[8.002,46.559],[7.707,46.409],[7.221,46.317],[7.196,46.379],[6.993,46.396],[6.991,46.545],[6.828,46.491],[6.694,46.612],[6.436,46.688],[6.063,46.477],[6.434,46.866]],
          rivers: [
            [[9.5, 46.8], [8.6, 47.6], [7.6, 48.6], [7.7, 50.0], [7.0, 50.8], [6.0, 51.8], [4.2, 51.9]],
            [[5.5, 49.8], [6.0, 50.6], [7.0, 51.4]]
          ]
        },
        {
          id: "basin-amazon",
          tag: "BASIN-SAM-01",
          name: "Amazon Basin & Tapajós Sanctuary",
          biome: "rainforest",
          biomeIcon: "🌴",
          biomeName: "Equatorial Rainforest Biosphere",
          desc: "Planetary thermodynamic lung. Over 20% of global river discharge to oceans. Inviolable Jus Biosphaerae protection against deforestation, industrial concessions, and destructive mega-dams.",
          area: "6,915,000 km²",
          discharge: "209,000 m³/s",
          exergy: "Megadiverse Biomass",
          demarchy: "301 Citizens (Odd)",
          nodeName: "Tapajós Agro-Ecological Sanctuary",
          simParam: "amazon",
          gameParam: "rainforest",
          center: [-64.36, -7.598],
          zoomLevel: 2.8,
          polygon: [[-64.442,-20.237],[-64.722,-19.272],[-64.854,-19.15],[-65.171,-19.2],[-65.568,-18.705],[-65.808,-18.783],[-65.863,-18.966],[-66.071,-18.954],[-66.11,-19.091],[-66.433,-18.963],[-66.829,-18.207],[-66.717,-17.9],[-66.922,-17.543],[-67.325,-17.133],[-67.329,-17.279],[-67.842,-17.158],[-68.192,-16.577],[-68.104,-16.296],[-68.481,-15.863],[-68.602,-15.929],[-69.017,-15.725],[-69.175,-14.717],[-69.587,-14.55],[-69.796,-14.267],[-70.208,-14.054],[-70.487,-14.221],[-70.792,-14.083],[-70.967,-14.567],[-71.117,-14.65],[-70.975,-14.765],[-70.971,-15.231],[-71.18,-15.28],[-71.168,-15.096],[-71.455,-15.041],[-71.738,-15.521],[-71.946,-15.25],[-71.841,-15.085],[-72.281,-14.963],[-72.471,-14.658],[-72.792,-14.65],[-72.842,-14.758],[-73.033,-14.626],[-73.283,-14.737],[-73.544,-14.509],[-73.821,-14.729],[-74.208,-14.454],[-74.183,-14.296],[-74.32,-14.276],[-74.39,-14.412],[-74.683,-14.258],[-74.788,-13.764],[-75.049,-13.678],[-75.067,-13.4],[-75.221,-13.236],[-75.043,-13.084],[-75.541,-12.765],[-75.63,-12.13],[-76.025,-11.975],[-76.205,-11.576],[-76.349,-11.541],[-76.725,-10.475],[-77.063,-9.869],[-77.242,-9.808],[-77.317,-9.304],[-77.517,-9.242],[-77.583,-8.767],[-77.725,-8.648],[-77.746,-8.08],[-78.25,-7.971],[-78.359,-7.327],[-78.624,-7.141],[-78.505,-6.968],[-78.659,-6.663],[-79.183,-6.404],[-79.604,-5.741],[-79.454,-5.508],[-79.571,-5.279],[-79.433,-4.75],[-79.325,-4.508],[-79.108,-4.402],[-79.351,-3.742],[-79.159,-3.716],[-78.925,-3.271],[-79.358,-3.004],[-79.129,-2.646],[-78.775,-2.633],[-78.791,-2.369],[-78.622,-2.304],[-78.63,-2.102],[-78.842,-1.992],[-78.837,-1.467],[-78.937,-1.354],[-78.712,-0.662],[-78.33,-0.658],[-77.67,0.728],[-77.397,0.805],[-77.182,1.178],[-76.913,1.309],[-76.708,1.958],[-76.375,1.667],[-76.035,1.588],[-75.738,1.78],[-74.936,2.908],[-74.675,2.888],[-74.587,2.667],[-74.749,2.28],[-74.358,2.021],[-73.883,1.921],[-73.387,2.067],[-73.179,1.975],[-72.804,2.279],[-72.19,1.725],[-71.9,1.617],[-71.633,1.779],[-71.235,1.504],[-70.79,1.737],[-70.51,1.726],[-70.233,1.967],[-70.082,1.916],[-69.573,2.42],[-69.039,2.442],[-68.325,2.942],[-68.068,2.912],[-67.845,3.042],[-67.546,2.978],[-67.466,2.791],[-67.23,2.72],[-66.746,2.967],[-66.426,2.963],[-66.288,2.78],[-66.025,2.863],[-65.962,3.046],[-65.375,2.763],[-65.38,2.059],[-65.583,1.734],[-65.289,1.538],[-64.737,2.02],[-64.517,1.921],[-64.147,2.049],[-64.085,1.917],[-63.429,2.121],[-63.371,2.244],[-63.417,2.45],[-64.049,2.496],[-63.979,2.724],[-64.22,3.115],[-64.12,3.468],[-64.762,4.051],[-64.791,4.292],[-64.627,4.113],[-64.125,4.1],[-63.967,3.871],[-63.667,3.913],[-63.692,4.029],[-63.517,3.85],[-63.436,3.979],[-63.205,3.949],[-63.221,3.836],[-62.955,3.616],[-62.742,3.689],[-62.753,4.032],[-62.562,4.017],[-62.462,4.175],[-61.939,4.104],[-61.555,4.251],[-61.319,4.537],[-60.958,4.546],[-60.912,4.713],[-60.592,4.935],[-60.736,5.216],[-60.037,5.283],[-59.842,5.088],[-59.912,4.917],[-59.484,4.702],[-59.508,4.225],[-59.337,4.258],[-59.417,4.09],[-59.28,4.107],[-59.537,3.812],[-59.421,3.698],[-59.687,2.575],[-59.562,2.251],[-59.271,2.223],[-59.683,1.763],[-58.824,1.172],[-58.502,1.275],[-58.337,1.604],[-58.009,1.505],[-57.999,1.654],[-57.562,1.688],[-57.301,1.996],[-57.083,2.021],[-56.787,1.85],[-56.45,1.95],[-55.971,1.842],[-55.908,2.042],[-56.133,2.264],[-55.974,2.53],[-55.375,2.408],[-55.321,2.525],[-54.939,2.616],[-54.896,2.421],[-54.698,2.458],[-54.658,2.326],[-54.149,2.112],[-53.769,2.37],[-53.229,2.267],[-53.278,2.184],[-52.875,1.533],[-52.95,1.075],[-52.392,0.4],[-52.242,-0.121],[-52.429,-0.413],[-52.378,-0.916],[-52.051,-1.088],[-51.802,-0.938],[-51.792,-1.062],[-51.642,-1.059],[-51.688,-1.253],[-51.371,-1.062],[-51.517,-0.844],[-51.238,-0.597],[-50.951,-0.823],[-50.983,-1.069],[-50.82,-1.17],[-51.357,-1.396],[-51.533,-1.683],[-51.908,-1.746],[-51.937,-2.24],[-51.829,-2.707],[-51.421,-3.285],[-51.333,-3.958],[-50.88,-4.447],[-50.928,-5.145],[-50.72,-5.182],[-50.955,-5.535],[-50.854,-5.708],[-51.4,-6.027],[-51.146,-6.21],[-51.083,-6.7],[-50.384,-7.235],[-50.346,-7.654],[-50.567,-7.835],[-50.551,-8.141],[-50.887,-8.356],[-51.046,-8.673],[-51.059,-9.444],[-51.262,-9.577],[-51.379,-9.907],[-51.368,-10.455],[-51.87,-10.322],[-51.908,-10.512],[-52.121,-10.588],[-52.082,-11.237],[-51.824,-11.582],[-51.683,-11.592],[-51.571,-11.867],[-51.741,-11.859],[-51.779,-12.05],[-51.634,-12.287],[-51.825,-12.854],[-51.813,-13.515],[-52.134,-13.78],[-52.096,-13.982],[-52.821,-14.212],[-52.83,-14.452],[-53.059,-14.628],[-53.307,-14.609],[-53.383,-14.737],[-53.974,-14.913],[-54.148,-14.775],[-54.658,-14.921],[-54.662,-14.758],[-54.846,-14.629],[-55.279,-14.617],[-55.017,-14.324],[-55.073,-14.204],[-55.698,-14.279],[-55.774,-14.362],[-55.677,-14.429],[-55.94,-14.384],[-56.214,-14.559],[-56.209,-14.446],[-56.562,-14.217],[-57.382,-14.146],[-58.682,-14.555],[-58.88,-15.016],[-58.842,-15.207],[-59.095,-15.451],[-59.305,-15.941],[-59.528,-16.072],[-59.498,-16.192],[-60.749,-16.563],[-60.135,-16.992],[-59.975,-17.337],[-60.154,-17.433],[-60.196,-17.946],[-60.291,-17.93],[-60.404,-18.421],[-60.767,-18.946],[-62.022,-18.999],[-62.664,-19.85],[-63.654,-20.462],[-63.898,-20.375],[-64.065,-20.475],[-64.442,-20.237]],
          rivers: [
            [[-73.5, -4.5], [-65.0, -3.2], [-58.5, -2.8], [-51.0, -0.2]],
            [[-56.0, -9.0], [-55.0, -5.5], [-54.8, -2.4]],
            [[-65.0, -10.0], [-60.0, -5.5], [-58.7, -3.4]]
          ]
        },
        {
          id: "basin-greatlakes",
          tag: "BASIN-NAM-02",
          name: "Great Lakes & Laurentian Basin",
          biome: "temperate",
          biomeIcon: "🌲",
          biomeName: "Laurentian Mixed Forest & Freshwater",
          desc: "Holding 21% of the world surface liquid fresh water. Anchored by the regenerated fablabs of Detroit Delray, combining high-yield greenhouses, microgrids, and lake water cooling.",
          area: "1,344,000 km²",
          discharge: "16,800 m³/s",
          exergy: "Freshwater Lake + Wind",
          demarchy: "101 Citizens (Odd)",
          nodeName: "Detroit Delray Commons (28 Pioneers)",
          simParam: "great-lakes",
          gameParam: "temperate",
          center: [-79.878, 45.579],
          zoomLevel: 3.6,
          polygon: [[-85.295,41.395],[-85.433,41.267],[-85.612,41.392],[-85.907,41.296],[-86.0,41.442],[-85.954,41.508],[-86.219,41.625],[-86.281,41.571],[-86.283,41.693],[-86.442,41.784],[-87.07,41.52],[-87.016,41.399],[-87.171,41.454],[-87.362,41.372],[-87.501,41.459],[-87.746,41.4],[-87.704,41.538],[-87.892,41.605],[-87.862,41.721],[-87.695,41.82],[-87.809,41.873],[-87.92,42.273],[-87.875,42.579],[-87.931,42.712],[-87.983,42.621],[-88.082,42.683],[-88.108,43.154],[-88.229,43.246],[-88.35,43.574],[-88.717,43.784],[-88.947,43.613],[-89.302,43.517],[-89.704,43.663],[-89.67,43.89],[-89.346,44.192],[-89.426,44.63],[-89.296,44.785],[-89.274,44.955],[-88.897,45.247],[-89.237,45.396],[-88.937,45.828],[-89.042,45.995],[-88.926,46.124],[-89.067,46.192],[-89.37,46.133],[-89.768,46.174],[-89.88,46.3],[-90.141,46.229],[-90.42,46.267],[-90.667,46.175],[-90.966,46.213],[-91.067,46.305],[-91.271,46.233],[-91.288,46.391],[-91.462,46.475],[-91.672,46.363],[-91.929,46.442],[-92.333,46.321],[-92.641,46.417],[-92.574,46.634],[-92.623,46.729],[-92.724,46.659],[-92.809,46.791],[-93.124,46.82],[-93.204,46.897],[-93.071,47.004],[-93.212,47.093],[-93.195,47.186],[-92.899,47.512],[-92.455,47.562],[-92.502,47.475],[-92.337,47.554],[-92.358,47.633],[-92.247,47.667],[-92.249,47.749],[-92.075,47.796],[-91.837,47.554],[-91.717,47.613],[-91.719,47.459],[-91.475,47.454],[-91.312,47.624],[-91.148,47.621],[-91.04,47.771],[-90.954,47.775],[-90.919,47.941],[-90.797,47.934],[-90.345,48.224],[-90.105,48.287],[-90.072,48.333],[-90.189,48.378],[-90.413,48.381],[-90.387,48.508],[-90.566,48.563],[-90.559,48.667],[-90.837,48.699],[-90.159,48.842],[-90.107,48.742],[-89.922,48.78],[-89.897,48.895],[-90.228,49.025],[-90.287,49.175],[-90.134,49.363],[-90.275,49.421],[-90.204,49.551],[-90.262,49.64],[-90.066,49.767],[-90.124,49.891],[-89.712,50.161],[-89.442,50.179],[-89.299,50.337],[-89.083,50.317],[-89.003,50.491],[-88.837,50.551],[-88.913,50.584],[-88.883,50.649],[-88.677,50.749],[-88.354,50.721],[-88.511,50.63],[-88.455,50.529],[-88.205,50.641],[-88.146,50.521],[-88.217,50.492],[-88.129,50.429],[-87.716,50.35],[-87.517,50.388],[-87.605,50.308],[-87.483,50.267],[-87.567,50.218],[-87.417,50.242],[-87.358,50.184],[-87.428,50.126],[-87.305,50.163],[-87.262,50.071],[-87.491,49.888],[-87.347,49.824],[-87.004,49.846],[-87.426,49.403],[-87.454,49.317],[-87.384,49.32],[-87.349,49.193],[-87.436,49.117],[-87.321,49.088],[-87.342,49.166],[-87.155,49.276],[-87.099,49.137],[-86.983,49.129],[-86.928,49.363],[-86.573,49.546],[-86.474,49.707],[-86.371,49.7],[-86.347,49.863],[-86.171,49.567],[-86.006,49.526],[-85.893,49.6],[-85.787,49.517],[-85.742,49.583],[-85.669,49.508],[-85.501,49.584],[-85.421,49.535],[-85.579,49.275],[-85.412,49.217],[-85.437,49.047],[-85.217,49.192],[-85.341,49.047],[-85.218,49.03],[-85.141,49.104],[-85.027,48.963],[-84.805,48.903],[-84.805,48.818],[-84.949,48.716],[-84.982,48.488],[-84.774,48.491],[-84.521,48.751],[-84.35,48.725],[-84.466,48.497],[-84.034,48.633],[-84.117,48.55],[-83.921,48.55],[-83.924,48.446],[-83.842,48.446],[-84.095,48.205],[-83.9,48.267],[-83.874,48.187],[-83.704,48.217],[-83.824,48.043],[-83.557,47.95],[-83.446,47.983],[-83.616,47.818],[-83.427,47.812],[-83.433,47.683],[-82.871,47.583],[-82.874,47.459],[-82.773,47.35],[-82.439,47.542],[-82.215,47.408],[-82.229,47.466],[-81.996,47.533],[-81.755,47.437],[-81.671,47.483],[-81.616,47.305],[-81.454,47.201],[-81.359,47.285],[-81.408,47.388],[-81.283,47.496],[-81.371,47.665],[-80.984,47.822],[-80.85,48.07],[-80.7,48.075],[-80.699,48.187],[-79.959,48.222],[-79.468,48.384],[-79.43,48.308],[-79.304,48.358],[-79.182,48.262],[-79.132,48.395],[-78.984,48.368],[-79.084,48.445],[-79.021,48.533],[-78.571,48.496],[-78.662,48.633],[-78.406,48.717],[-78.188,48.519],[-78.134,48.348],[-78.367,48.188],[-78.254,47.883],[-77.967,47.892],[-77.913,47.955],[-77.868,47.846],[-77.776,47.938],[-77.467,48.001],[-77.187,47.779],[-76.786,48.054],[-76.487,48.133],[-76.077,48.088],[-75.801,48.213],[-75.714,48.005],[-75.612,48.142],[-75.454,48.163],[-75.47,48.427],[-75.2,48.754],[-75.271,48.765],[-75.018,48.884],[-74.937,49.045],[-74.721,49.175],[-74.766,49.063],[-74.629,49.032],[-74.67,48.976],[-74.35,48.938],[-74.4,48.848],[-74.284,48.862],[-74.282,48.787],[-74.117,48.8],[-74.004,48.908],[-73.838,48.799],[-73.638,48.853],[-73.62,48.709],[-73.548,48.688],[-73.385,48.817],[-73.192,48.649],[-72.971,48.713],[-72.941,48.572],[-72.762,48.554],[-72.759,48.468],[-72.505,48.332],[-72.486,48.209],[-72.383,48.146],[-72.428,48.009],[-72.127,47.97],[-71.954,47.743],[-72.008,47.671],[-71.962,47.575],[-71.655,47.429],[-71.624,47.628],[-71.493,47.613],[-71.427,47.716],[-71.118,47.666],[-71.13,47.538],[-71.262,47.458],[-71.174,47.365],[-71.179,47.167],[-71.437,47.037],[-71.5,46.868],[-71.375,46.858],[-71.313,46.766],[-70.988,46.77],[-71.01,46.638],[-70.676,46.701],[-70.581,46.587],[-70.396,46.6],[-70.35,46.517],[-70.429,46.439],[-70.275,46.321],[-70.396,45.721],[-70.724,45.51],[-70.637,45.383],[-70.806,45.42],[-70.856,45.23],[-71.008,45.346],[-71.133,45.242],[-71.283,45.304],[-71.629,45.138],[-71.725,45.026],[-71.654,44.929],[-71.845,44.917],[-71.862,44.758],[-71.986,44.77],[-72.187,44.648],[-72.171,44.529],[-72.267,44.433],[-72.226,44.318],[-72.321,44.3],[-72.396,44.075],[-72.783,44.1],[-72.92,44.016],[-72.967,43.825],[-72.771,43.473],[-72.788,43.38],[-72.984,43.246],[-73.25,43.263],[-73.35,43.408],[-73.749,43.333],[-73.705,43.621],[-73.583,43.742],[-73.613,44.04],[-73.558,44.108],[-73.826,44.096],[-73.879,44.021],[-73.917,44.121],[-74.065,44.149],[-74.189,44.034],[-74.311,44.074],[-74.376,43.953],[-74.305,43.931],[-74.483,43.832],[-74.517,43.663],[-74.874,43.542],[-74.835,43.484],[-75.007,43.37],[-75.152,43.342],[-75.484,43.517],[-75.53,43.188],[-75.471,42.956],[-75.729,42.929],[-75.802,42.788],[-76.012,42.896],[-76.075,42.771],[-76.092,42.846],[-76.178,42.758],[-76.232,42.795],[-76.266,42.601],[-76.184,42.472],[-76.318,42.35],[-76.47,42.357],[-76.484,42.27],[-76.636,42.32],[-76.69,42.424],[-76.862,42.171],[-76.991,42.331],[-77.005,42.488],[-77.303,42.358],[-77.2,42.481],[-77.213,42.616],[-77.419,42.555],[-77.528,42.666],[-77.63,42.434],[-77.896,42.385],[-77.667,42.033],[-77.753,41.983],[-77.73,41.897],[-77.86,41.845],[-78.45,42.446],[-78.556,42.441],[-78.717,42.275],[-78.87,42.288],[-79.009,42.445],[-79.159,42.43],[-79.187,42.329],[-79.375,42.375],[-79.634,42.146],[-79.754,42.183],[-80.045,42.045],[-80.027,41.967],[-80.333,41.821],[-80.348,41.659],[-80.479,41.771],[-80.754,41.54],[-80.801,41.326],[-80.954,41.287],[-81.108,41.388],[-81.251,41.212],[-81.196,41.046],[-81.256,40.926],[-81.562,40.988],[-81.547,41.112],[-81.634,41.141],[-81.772,41.146],[-81.767,41.071],[-81.987,41.133],[-81.979,41.056],[-82.085,40.992],[-82.686,40.949],[-82.771,40.875],[-82.667,40.823],[-82.676,40.73],[-82.976,40.801],[-83.227,40.587],[-83.89,40.725],[-83.911,40.637],[-84.396,40.379],[-84.45,40.404],[-84.412,40.55],[-84.904,40.621],[-85.149,40.797],[-85.267,41.055],[-85.146,41.221],[-85.32,41.271],[-85.295,41.395]],
          rivers: [
            [[-89.0, 47.5], [-84.5, 45.8], [-82.5, 43.5], [-76.0, 44.0], [-71.0, 47.0]]
          ]
        },
        {
          id: "basin-cascadia",
          tag: "BASIN-NAM-01",
          name: "Cascadia & Columbia Catchment",
          biome: "alpine",
          biomeIcon: "⛰️",
          biomeName: "Temperate Coastal Rainforest",
          desc: "Pacific maritime slopes with dense fir canopies and abundant run-of-river headwaters. Base for modular timber architecture, open hardware CNC machining, and salmon corridor restoration.",
          area: "668,000 km²",
          discharge: "7,500 m³/s",
          exergy: "Run-of-River + Wind",
          demarchy: "101 Citizens (Odd)",
          nodeName: "Cascadia Bio-Fab Node",
          simParam: "cascadia",
          gameParam: "alpine",
          center: [-118.174, 47.009],
          zoomLevel: 4.4,
          polygon: [[-122.73,43.516],[-123.121,43.525],[-123.129,43.871],[-123.319,43.888],[-123.549,44.059],[-123.426,44.23],[-123.441,44.338],[-123.65,44.6],[-123.574,44.645],[-123.568,44.732],[-123.654,44.771],[-123.584,44.937],[-123.758,44.992],[-123.716,45.203],[-123.539,45.209],[-123.417,45.313],[-123.449,45.391],[-123.346,45.417],[-123.409,45.501],[-123.301,45.603],[-123.404,45.692],[-123.05,45.796],[-123.037,45.918],[-123.298,46.079],[-123.449,46.084],[-123.468,46.27],[-124.08,46.278],[-124.07,46.649],[-124.012,46.379],[-123.955,46.375],[-124.009,46.462],[-123.895,46.541],[-123.961,46.638],[-123.842,46.711],[-124.085,46.734],[-124.138,46.907],[-124.067,46.863],[-124.017,46.921],[-123.858,46.954],[-124.119,47.041],[-124.105,46.929],[-124.179,46.926],[-124.205,47.202],[-124.425,47.736],[-124.68,47.964],[-124.738,48.165],[-124.662,48.33],[-124.733,48.382],[-123.98,48.166],[-123.132,48.159],[-123.003,48.024],[-123.027,48.087],[-122.913,48.099],[-122.875,47.996],[-122.885,48.11],[-122.75,48.145],[-122.796,48.085],[-122.703,48.028],[-122.73,48.093],[-122.683,48.103],[-122.667,48.017],[-122.716,47.989],[-122.608,47.885],[-122.741,47.808],[-122.785,47.684],[-122.796,47.819],[-122.867,47.807],[-122.901,47.645],[-122.984,47.611],[-123.159,47.355],[-123.023,47.355],[-122.851,47.434],[-123.121,47.391],[-122.575,47.858],[-122.62,47.942],[-122.526,47.917],[-122.466,47.759],[-122.55,47.742],[-122.478,47.584],[-122.558,47.593],[-122.492,47.51],[-122.571,47.322],[-122.547,47.28],[-122.616,47.217],[-122.699,47.285],[-122.63,47.387],[-122.724,47.336],[-122.75,47.263],[-122.641,47.209],[-122.715,47.126],[-122.696,47.195],[-122.774,47.167],[-122.841,47.255],[-122.791,47.301],[-122.791,47.357],[-122.825,47.404],[-122.817,47.322],[-122.904,47.288],[-122.845,47.302],[-122.851,47.18],[-122.933,47.183],[-122.912,47.059],[-122.824,47.18],[-122.679,47.104],[-122.587,47.183],[-122.53,47.29],[-122.549,47.321],[-122.438,47.266],[-122.326,47.35],[-122.421,47.572],[-122.341,47.601],[-122.438,47.66],[-122.208,48.033],[-122.281,48.046],[-122.345,48.097],[-122.397,48.23],[-122.476,48.178],[-122.355,48.055],[-122.516,48.134],[-122.532,48.254],[-122.38,48.298],[-122.574,48.445],[-122.612,48.413],[-122.586,48.355],[-122.505,48.293],[-122.729,48.225],[-122.605,48.211],[-122.533,48.022],[-122.488,48.099],[-122.345,47.971],[-122.393,47.904],[-122.55,47.967],[-122.61,48.15],[-122.771,48.225],[-122.658,48.404],[-122.7,48.503],[-122.601,48.524],[-122.47,48.472],[-122.563,48.584],[-122.434,48.584],[-122.496,48.75],[-122.649,48.705],[-122.867,49.088],[-123.087,48.97],[-123.217,49.124],[-122.871,49.121],[-122.895,49.17],[-122.773,49.199],[-122.542,49.054],[-122.351,49.066],[-122.318,49.012],[-122.391,48.976],[-122.28,48.845],[-122.058,49.042],[-122.027,48.98],[-121.371,48.858],[-121.242,48.971],[-121.35,49.096],[-121.275,49.167],[-121.328,49.274],[-121.026,49.301],[-121.096,49.345],[-121.079,49.519],[-120.871,49.853],[-120.692,49.892],[-120.642,49.988],[-120.573,49.821],[-120.352,49.908],[-120.059,49.842],[-119.772,50.009],[-119.792,50.2],[-119.684,50.268],[-119.666,50.436],[-119.297,50.417],[-119.271,50.65],[-119.183,50.584],[-119.137,50.376],[-119.013,50.337],[-119.179,50.054],[-118.817,50.02],[-118.254,50.163],[-118.308,50.373],[-118.209,50.429],[-118.166,50.615],[-118.268,50.891],[-118.566,51.193],[-118.621,51.462],[-118.833,51.529],[-118.817,51.627],[-118.925,51.683],[-118.896,51.783],[-118.991,51.868],[-118.804,52.183],[-118.887,52.262],[-118.788,52.31],[-118.942,52.388],[-118.887,52.49],[-119.114,52.683],[-119.354,52.588],[-119.369,52.658],[-119.532,52.629],[-119.729,52.773],[-119.289,52.771],[-118.976,52.888],[-118.725,52.688],[-118.505,52.687],[-118.515,52.559],[-118.201,52.488],[-118.215,52.367],[-118.05,52.404],[-117.993,52.5],[-117.717,52.387],[-117.817,52.217],[-117.643,52.204],[-117.602,52.134],[-117.317,52.188],[-117.298,52.066],[-117.071,51.942],[-116.921,51.717],[-116.659,51.799],[-116.591,51.663],[-116.291,51.462],[-116.256,51.305],[-115.604,50.958],[-115.566,50.899],[-115.641,50.843],[-115.308,50.721],[-115.206,50.534],[-115.027,50.591],[-114.77,50.356],[-114.637,49.788],[-114.746,49.604],[-114.575,49.558],[-114.592,49.396],[-114.394,49.209],[-114.162,49.154],[-114.004,48.833],[-113.784,48.845],[-113.704,48.717],[-113.741,48.609],[-113.471,48.549],[-113.479,48.45],[-113.354,48.425],[-113.349,48.297],[-113.228,48.172],[-112.997,48.133],[-112.896,48.019],[-112.908,47.95],[-113.091,47.911],[-113.067,47.78],[-113.167,47.728],[-113.116,47.498],[-112.742,47.238],[-112.442,47.163],[-112.312,47.021],[-112.492,46.917],[-112.537,46.771],[-112.322,46.724],[-112.313,46.417],[-112.532,46.333],[-112.592,46.233],[-112.404,45.883],[-112.523,45.792],[-112.608,45.9],[-112.915,45.925],[-112.954,46.025],[-113.279,46.058],[-113.539,45.876],[-113.908,45.757],[-113.737,45.326],[-113.455,45.056],[-113.458,44.867],[-113.134,44.774],[-113.008,44.46],[-112.852,44.359],[-112.782,44.483],[-112.383,44.45],[-112.295,44.57],[-111.467,44.542],[-111.526,44.615],[-111.383,44.758],[-110.882,44.337],[-110.635,44.495],[-110.662,44.425],[-110.561,44.334],[-110.392,44.338],[-110.387,44.217],[-110.2,44.179],[-110.169,44.021],[-109.858,43.958],[-109.822,43.859],[-110.079,43.742],[-110.058,43.593],[-109.766,43.417],[-110.082,43.449],[-110.262,43.333],[-110.158,43.235],[-110.209,43.105],[-110.637,42.996],[-110.571,42.823],[-110.637,42.803],[-110.639,42.53],[-110.753,42.604],[-110.858,42.488],[-110.958,42.542],[-111.233,42.475],[-111.242,42.596],[-111.341,42.568],[-111.659,42.855],[-111.726,42.732],[-111.659,42.693],[-111.937,42.545],[-112.096,42.271],[-112.209,42.351],[-112.323,42.325],[-112.297,42.453],[-112.446,42.563],[-112.525,42.333],[-112.696,42.463],[-112.822,42.263],[-113.125,42.153],[-113.262,41.921],[-113.646,41.871],[-113.712,41.75],[-113.874,41.891],[-114.1,41.688],[-114.262,41.679],[-114.448,41.849],[-114.684,41.497],[-114.934,41.441],[-115.428,41.784],[-115.359,41.523],[-115.413,41.409],[-115.622,41.624],[-115.758,41.5],[-115.986,41.604],[-115.987,41.24],[-116.204,41.129],[-116.304,41.177],[-116.33,41.366],[-116.517,41.425],[-116.625,41.379],[-116.762,41.696],[-117.072,41.62],[-117.291,41.767],[-117.337,41.967],[-117.592,42.096],[-117.663,42.316],[-117.953,42.326],[-118.046,42.629],[-118.152,42.712],[-118.27,42.688],[-118.079,43.025],[-118.223,43.108],[-118.408,43.042],[-118.479,43.104],[-118.396,43.169],[-118.529,43.394],[-118.53,43.661],[-118.841,43.86],[-118.85,44.011],[-118.708,44.133],[-118.7,44.275],[-118.827,44.188],[-119.109,44.301],[-119.257,44.233],[-119.287,44.163],[-119.184,44.04],[-119.235,43.921],[-119.667,43.95],[-119.816,43.787],[-119.812,43.618],[-119.908,43.579],[-119.903,43.483],[-120.6,43.625],[-120.979,43.613],[-121.171,43.713],[-121.464,43.317],[-121.651,43.333],[-121.805,43.22],[-121.979,43.263],[-122.062,43.4],[-122.479,43.404],[-122.598,43.595],[-122.73,43.516]],
          rivers: [
            [[-117.0, 50.0], [-118.5, 47.5], [-120.0, 46.0], [-124.0, 46.2]],
            [[-114.0, 44.0], [-117.0, 46.0]]
          ]
        },
        {
          id: "basin-atacama",
          tag: "BASIN-SAM-03",
          name: "Atacama Endorheic Basin & Altiplano",
          biome: "arid",
          biomeIcon: "☀️",
          biomeName: "Hyper-Arid High-Altitude Plateau",
          desc: "Highest solar irradiance on Earth (2,800 kWh/m²/yr). Completely closed endorheic drainage with atmospheric water harvesting nets and decentralized high-yield solar thermal smelting.",
          area: "105,000 km²",
          discharge: "0 m³/s (Endorheic)",
          exergy: "Solar + Geothermal",
          demarchy: "15 Citizens (Odd)",
          nodeName: "Atacama Solar Oasis (22 Pioneers)",
          simParam: "atacama",
          gameParam: "arid",
          center: [-67.525, -20.886],
          zoomLevel: 5.2,
          polygon: [[-68.296,-27.037],[-68.571,-27.179],[-68.783,-27.1],[-68.866,-27.234],[-68.825,-27.292],[-68.987,-27.45],[-68.946,-27.525],[-69.054,-27.61],[-69.042,-27.7],[-69.216,-27.673],[-69.321,-27.5],[-69.249,-27.334],[-69.129,-27.304],[-69.259,-27.105],[-69.2,-27.021],[-69.216,-26.806],[-69.006,-26.762],[-68.837,-26.858],[-68.798,-26.766],[-68.726,-26.791],[-68.725,-26.698],[-68.633,-26.608],[-68.708,-26.59],[-68.712,-26.462],[-68.937,-26.354],[-69.029,-26.169],[-68.896,-26.035],[-69.134,-26.047],[-68.992,-25.379],[-69.175,-25.283],[-69.245,-25.173],[-69.117,-24.882],[-69.183,-24.652],[-69.17,-24.402],[-69.054,-24.204],[-69.108,-24.075],[-69.042,-23.927],[-69.167,-23.766],[-69.025,-23.561],[-69.05,-23.425],[-68.958,-23.096],[-68.542,-23.083],[-68.529,-22.898],[-68.392,-22.728],[-68.391,-22.638],[-68.195,-22.455],[-68.094,-22.495],[-68.071,-22.421],[-67.937,-22.379],[-67.967,-22.054],[-67.804,-22.021],[-67.962,-21.875],[-68.07,-21.97],[-68.52,-21.544],[-68.433,-21.129],[-68.568,-21.025],[-68.687,-21.017],[-68.812,-20.45],[-68.983,-20.335],[-68.975,-19.937],[-68.887,-19.917],[-68.775,-19.764],[-68.949,-19.52],[-68.942,-19.348],[-69.107,-19.237],[-69.008,-19.154],[-69.018,-19.066],[-69.504,-18.344],[-69.4,-18.196],[-69.433,-18.092],[-69.37,-18.065],[-69.37,-17.932],[-69.5,-17.787],[-69.632,-17.749],[-69.643,-17.671],[-69.871,-17.567],[-69.849,-17.353],[-69.983,-17.204],[-70.092,-17.196],[-70.075,-17.027],[-70.15,-16.921],[-69.996,-16.937],[-69.904,-16.825],[-70.023,-16.634],[-70.171,-16.612],[-70.183,-16.537],[-70.38,-16.385],[-70.225,-16.008],[-70.558,-15.9],[-70.81,-15.738],[-70.912,-15.753],[-70.92,-15.641],[-70.999,-15.583],[-71.021,-15.496],[-70.929,-15.35],[-70.987,-15.246],[-70.95,-15.073],[-71.009,-14.995],[-70.975,-14.765],[-71.117,-14.65],[-70.967,-14.567],[-70.982,-14.376],[-70.909,-14.337],[-70.887,-14.171],[-70.752,-14.075],[-70.487,-14.221],[-70.184,-14.063],[-69.931,-14.28],[-69.784,-14.276],[-69.716,-14.425],[-69.516,-14.599],[-69.196,-14.689],[-69.125,-14.957],[-69.055,-15.002],[-69.141,-15.141],[-69.009,-15.302],[-69.092,-15.485],[-69.017,-15.725],[-68.602,-15.929],[-68.481,-15.863],[-68.296,-16.054],[-68.104,-16.296],[-68.192,-16.577],[-68.063,-16.743],[-68.091,-16.819],[-67.825,-17.175],[-67.686,-17.258],[-67.583,-17.196],[-67.527,-17.263],[-67.329,-17.279],[-67.325,-17.133],[-67.137,-17.419],[-66.946,-17.512],[-66.717,-17.9],[-66.837,-18.054],[-66.775,-18.158],[-66.829,-18.207],[-66.651,-18.464],[-66.495,-18.87],[-66.362,-18.977],[-66.571,-19.154],[-66.446,-19.289],[-66.478,-19.412],[-66.354,-19.462],[-66.359,-19.573],[-66.449,-19.659],[-66.433,-19.746],[-66.541,-19.801],[-66.533,-19.9],[-66.708,-20.012],[-66.668,-20.113],[-66.409,-20.28],[-66.276,-20.663],[-66.183,-20.69],[-66.338,-20.867],[-66.275,-21.412],[-66.445,-21.476],[-66.409,-21.587],[-66.541,-21.597],[-66.499,-21.668],[-66.555,-21.795],[-66.752,-21.937],[-66.883,-21.917],[-66.946,-21.998],[-66.89,-22.12],[-66.758,-22.099],[-66.734,-22.299],[-67.008,-22.358],[-66.883,-22.446],[-66.759,-22.442],[-66.724,-22.524],[-66.613,-22.564],[-66.575,-22.737],[-66.654,-22.929],[-66.496,-23.037],[-66.446,-23.152],[-66.599,-23.622],[-66.62,-24.015],[-66.471,-24.187],[-66.516,-24.295],[-66.359,-24.561],[-66.412,-24.804],[-66.542,-24.821],[-66.6,-24.935],[-66.646,-25.25],[-66.567,-25.307],[-66.767,-25.544],[-66.733,-25.7],[-66.65,-25.737],[-66.596,-25.865],[-66.629,-25.996],[-66.583,-26.062],[-66.625,-26.125],[-66.782,-26.045],[-66.975,-26.133],[-67.087,-26.617],[-67.454,-26.754],[-67.522,-26.912],[-67.533,-26.835],[-67.714,-26.771],[-68.032,-26.754],[-68.2,-26.837],[-68.267,-26.791],[-68.333,-26.829],[-68.262,-26.912],[-68.342,-26.986],[-68.296,-27.037]],
          rivers: [
            [[-67.5, -22.0], [-68.5, -23.5]],
            [[-69.5, -25.0], [-68.8, -23.8]]
          ]
        },
        {
          id: "basin-congo",
          tag: "BASIN-AFR-01",
          name: "Congo Basin Equatorial Peatlands",
          biome: "rainforest",
          biomeIcon: "🌴",
          biomeName: "Equatorial Rainforest & Peat Swamps",
          desc: "Central freshwater heart of the African continent with massive peatland carbon storage. Non-extractive agroforestry cooperatives and decentralized micro-hydro water turbines.",
          area: "4,014,000 km²",
          discharge: "41,000 m³/s",
          exergy: "Hydro + Peat Biomass",
          demarchy: "301 Citizens (Odd)",
          nodeName: "Kisangani Agro-Forestry Cooperative",
          simParam: "congo",
          gameParam: "rainforest",
          center: [21.876, -2.1],
          zoomLevel: 3.2,
          polygon: [[14.113,-6.55],[13.924,-6.812],[13.817,-6.82],[13.675,-6.737],[13.654,-6.529],[13.305,-6.571],[13.313,-6.479],[13.004,-6.371],[12.933,-6.23],[12.723,-6.175],[12.628,-6.246],[12.463,-6.067],[12.591,-5.861],[12.538,-5.584],[12.676,-5.601],[12.885,-5.421],[12.997,-5.526],[13.299,-5.457],[13.251,-5.351],[13.442,-5.154],[13.375,-4.883],[13.72,-4.708],[13.734,-4.451],[13.942,-4.521],[14.524,-4.2],[14.695,-4.237],[14.741,-4.103],[14.55,-3.808],[14.703,-3.093],[14.409,-3.195],[14.321,-3.017],[14.417,-2.871],[14.304,-2.679],[14.133,-2.657],[14.2,-2.592],[14.108,-2.508],[14.258,-2.346],[14.154,-2.229],[14.27,-2.132],[14.259,-1.981],[14.433,-1.9],[14.479,-1.708],[14.392,-1.617],[14.516,-1.437],[14.425,-1.367],[14.504,-1.262],[14.421,-1.025],[14.525,-0.612],[14.437,-0.484],[14.183,-0.442],[14.128,-0.259],[13.796,-0.171],[13.937,-0.052],[13.942,0.35],[14.128,0.563],[14.278,0.542],[14.488,0.825],[14.458,1.673],[14.287,1.847],[14.217,2.133],[14.045,2.254],[13.805,2.237],[13.712,2.487],[13.596,2.463],[13.561,2.57],[13.435,2.521],[13.311,2.633],[13.042,2.425],[12.667,2.713],[12.494,2.559],[12.459,2.69],[12.285,2.692],[12.195,2.804],[11.892,2.767],[11.86,3.413],[12.451,3.679],[12.817,3.583],[13.003,3.618],[13.142,3.8],[13.421,3.738],[13.488,3.986],[13.284,4.039],[13.284,4.416],[13.446,4.463],[13.425,4.65],[13.833,4.704],[13.771,4.924],[14.049,4.972],[13.971,5.233],[14.054,5.429],[14.204,5.542],[14.302,5.5],[14.571,5.808],[14.641,6.139],[14.952,6.667],[15.242,6.638],[15.3,6.275],[15.229,6.198],[15.339,6.075],[15.658,5.949],[15.817,6.0],[15.844,5.85],[16.053,5.787],[16.256,5.916],[16.322,5.809],[16.474,5.803],[16.898,5.309],[17.232,5.522],[17.154,5.688],[17.358,6.063],[17.856,6.083],[17.869,5.954],[18.028,5.992],[18.074,5.814],[18.251,5.795],[18.448,5.575],[18.62,5.667],[18.596,5.979],[18.879,6.188],[18.883,6.355],[19.071,6.317],[19.207,6.459],[19.831,6.492],[19.933,6.717],[20.224,6.638],[20.603,6.822],[20.704,7.029],[20.791,6.976],[20.926,7.352],[21.07,7.456],[21.118,8.008],[21.348,8.249],[21.463,8.213],[21.8,8.358],[21.851,8.196],[21.94,8.192],[22.013,8.591],[22.542,8.571],[22.671,8.683],[23.107,8.747],[23.112,8.909],[23.312,8.98],[23.371,9.2],[23.475,9.258],[23.446,9.017],[23.588,8.992],[23.517,8.721],[24.257,8.704],[24.18,8.326],[24.858,8.175],[24.963,7.984],[25.287,7.798],[25.197,7.493],[25.481,7.271],[25.828,7.153],[26.042,7.004],[26.1,6.817],[26.412,6.653],[26.288,6.483],[26.297,6.38],[26.534,6.228],[26.45,6.075],[26.817,5.983],[26.838,5.897],[27.196,5.74],[27.292,5.596],[27.259,5.317],[27.547,4.879],[27.767,4.788],[27.798,4.605],[28.411,4.283],[28.758,4.551],[29.228,4.338],[29.424,4.476],[29.495,4.692],[29.628,4.653],[29.829,4.558],[29.8,4.371],[30.163,4.117],[30.208,3.938],[30.55,3.838],[30.559,3.622],[30.771,3.675],[30.851,3.484],[30.942,3.499],[30.767,3.05],[30.888,2.817],[30.717,2.333],[30.899,2.059],[30.792,2.057],[30.627,1.696],[30.388,1.621],[30.242,1.304],[29.609,0.857],[29.383,0.252],[29.359,-0.164],[29.158,-0.32],[29.208,-0.781],[29.017,-0.951],[29.25,-1.517],[29.471,-1.517],[29.424,-1.913],[29.504,-2.067],[29.351,-2.201],[29.371,-2.337],[29.275,-2.442],[29.566,-3.073],[29.537,-3.543],[29.709,-3.883],[29.846,-3.908],[29.847,-3.805],[30.074,-3.753],[30.434,-3.276],[30.649,-3.199],[30.596,-2.958],[30.771,-2.867],[30.844,-2.68],[31.002,-2.821],[31.129,-2.692],[31.179,-2.804],[31.339,-2.659],[31.579,-2.704],[31.716,-3.076],[32.202,-2.98],[32.326,-3.076],[32.242,-3.342],[32.525,-3.51],[32.388,-3.624],[32.7,-3.883],[32.633,-4.104],[32.988,-4.154],[33.022,-4.262],[33.237,-4.293],[33.282,-4.388],[33.238,-4.523],[33.313,-4.637],[33.196,-4.717],[33.176,-4.886],[33.325,-5.017],[33.172,-5.188],[33.2,-5.408],[33.037,-5.514],[33.025,-5.64],[33.098,-5.712],[33.308,-5.671],[33.309,-5.77],[33.58,-5.938],[33.854,-5.908],[33.967,-6.067],[34.008,-6.283],[33.921,-6.478],[34.017,-6.626],[33.917,-6.717],[33.674,-6.629],[32.688,-6.771],[32.471,-6.729],[32.392,-6.612],[32.254,-6.696],[32.092,-6.587],[31.796,-6.779],[31.475,-6.404],[31.117,-6.171],[30.954,-6.108],[30.777,-6.216],[30.583,-6.067],[30.521,-6.233],[30.596,-6.5],[30.68,-6.584],[30.792,-6.543],[30.904,-6.708],[30.867,-7.042],[31.0,-7.158],[30.946,-7.392],[31.033,-7.446],[30.938,-7.619],[31.189,-8.091],[31.399,-7.817],[31.691,-8.435],[31.534,-8.588],[31.579,-8.733],[31.425,-8.797],[31.488,-8.984],[31.371,-9.087],[31.61,-9.183],[32.075,-9.029],[32.441,-9.121],[32.546,-9.254],[32.958,-9.396],[33.05,-9.569],[32.933,-9.742],[32.767,-9.775],[32.716,-10.086],[32.474,-10.475],[32.058,-10.725],[32.058,-10.969],[31.83,-11.206],[31.77,-11.512],[31.621,-11.539],[31.47,-11.953],[31.305,-12.08],[31.3,-12.237],[31.113,-12.317],[30.863,-12.95],[30.727,-12.916],[30.608,-13.083],[30.452,-13.017],[30.279,-13.271],[30.079,-13.267],[29.718,-13.459],[29.613,-13.408],[29.674,-13.239],[29.592,-13.204],[29.183,-13.45],[29.125,-13.371],[28.993,-13.412],[28.783,-12.925],[28.654,-12.812],[28.567,-12.904],[28.45,-12.725],[28.529,-12.635],[28.446,-12.512],[27.956,-12.358],[27.929,-12.242],[27.631,-12.274],[27.467,-11.929],[27.23,-11.782],[27.215,-11.55],[27.026,-11.609],[27.009,-11.843],[26.854,-11.995],[26.415,-11.905],[25.979,-11.946],[25.888,-11.804],[25.714,-11.812],[25.657,-11.73],[25.506,-11.791],[25.338,-11.629],[25.283,-11.362],[25.354,-11.196],[24.754,-11.3],[24.438,-11.471],[24.279,-11.387],[24.388,-11.307],[24.388,-11.102],[24.146,-11.042],[24.067,-10.883],[23.863,-11.029],[23.426,-10.941],[23.1,-11.121],[22.865,-11.058],[22.723,-11.117],[22.563,-11.021],[22.254,-11.287],[22.065,-11.138],[21.789,-11.096],[21.575,-11.35],[21.233,-11.404],[21.004,-11.558],[20.832,-11.499],[20.816,-11.575],[20.297,-11.354],[20.021,-11.579],[19.717,-11.7],[19.585,-11.655],[19.346,-11.946],[19.169,-11.951],[18.667,-12.217],[18.978,-11.962],[18.933,-11.792],[19.138,-11.672],[18.858,-11.496],[18.696,-11.229],[18.583,-11.217],[18.595,-11.11],[18.417,-10.94],[18.387,-10.665],[18.138,-10.471],[18.163,-10.342],[18.05,-10.275],[17.942,-10.366],[17.804,-10.087],[17.474,-10.076],[17.188,-9.945],[17.288,-9.75],[17.146,-9.429],[16.826,-9.424],[16.725,-9.179],[16.222,-8.737],[16.275,-8.596],[16.153,-8.367],[16.025,-8.4],[15.906,-8.3],[15.458,-7.647],[15.301,-7.633],[15.071,-7.279],[15.175,-7.183],[15.238,-6.844],[15.0,-6.496],[15.057,-6.076],[14.947,-6.08],[14.757,-6.305],[14.728,-6.168],[14.455,-6.13],[14.5,-6.383],[14.421,-6.6],[14.113,-6.55]],
          rivers: [
            [[28.0, -2.0], [25.0, 0.5], [20.0, 1.5], [16.0, -1.0], [12.3, -6.0]],
            [[22.0, -5.0], [19.0, -2.0]]
          ]
        },
        {
          id: "basin-nile",
          tag: "BASIN-AFR-02",
          name: "Nilotic Riverine & Sudd Catchment",
          biome: "riverine",
          biomeIcon: "🌊",
          biomeName: "Alluvial Riverine & Sudd Wetlands",
          desc: "Planetary river corridor flowing northward from Lake Victoria across arid landscapes. Managed under strict upstream-downstream ecological covenants without water blockades.",
          area: "3,254,000 km²",
          discharge: "2,830 m³/s",
          exergy: "Solar Irrigation + Silt",
          demarchy: "101 Citizens (Odd)",
          nodeName: "Nubian Permaculture Cooperative",
          simParam: "nile",
          gameParam: "riverine",
          center: [32.073, 13.724],
          zoomLevel: 3.2,
          polygon: [[31.373,-2.667],[31.179,-2.804],[31.126,-2.693],[31.036,-2.82],[30.844,-2.68],[30.771,-2.867],[30.596,-2.958],[30.649,-3.199],[30.397,-3.309],[30.074,-3.753],[29.856,-3.796],[29.846,-3.908],[29.722,-3.892],[29.537,-3.543],[29.521,-2.917],[29.275,-2.442],[29.371,-2.337],[29.351,-2.201],[29.504,-2.067],[29.424,-1.913],[29.471,-1.517],[29.25,-1.517],[29.013,-0.987],[29.208,-0.781],[29.158,-0.32],[29.359,-0.164],[29.496,0.675],[29.738,1.004],[29.891,0.988],[30.054,1.221],[30.242,1.304],[30.388,1.621],[30.627,1.696],[30.792,2.057],[30.899,2.059],[30.717,2.333],[30.888,2.817],[30.767,3.05],[30.942,3.499],[30.851,3.484],[30.771,3.675],[30.559,3.622],[30.55,3.838],[30.208,3.938],[30.163,4.117],[29.8,4.371],[29.829,4.558],[29.628,4.653],[29.495,4.692],[29.424,4.476],[29.228,4.338],[28.758,4.551],[28.423,4.284],[28.08,4.422],[28.042,4.542],[27.881,4.542],[27.767,4.788],[27.547,4.879],[27.259,5.317],[27.292,5.596],[27.196,5.74],[26.838,5.897],[26.817,5.983],[26.45,6.075],[26.534,6.228],[26.297,6.38],[26.288,6.483],[26.412,6.653],[26.1,6.817],[26.042,7.004],[25.828,7.153],[25.481,7.271],[25.197,7.493],[25.167,7.587],[25.296,7.671],[25.22,7.879],[24.963,7.984],[24.858,8.175],[24.208,8.3],[24.163,8.479],[24.257,8.704],[23.517,8.721],[23.587,8.998],[23.446,9.017],[23.646,9.399],[23.929,9.538],[24.092,9.821],[24.013,10.019],[24.263,10.559],[24.13,10.943],[24.174,11.077],[23.813,11.552],[23.745,12.452],[23.933,12.542],[24.079,12.808],[24.408,13.071],[24.366,13.685],[24.437,13.777],[24.342,13.838],[24.392,14.057],[24.254,14.188],[24.383,14.239],[24.422,14.413],[24.65,14.35],[24.779,14.446],[24.963,14.388],[25.051,14.217],[25.303,14.179],[25.521,14.304],[25.646,14.575],[26.028,14.718],[26.187,14.863],[26.213,15.042],[26.379,15.067],[26.5,15.225],[26.924,15.337],[27.071,15.146],[27.283,15.188],[27.346,15.329],[27.462,15.297],[27.342,15.646],[27.375,15.957],[27.125,16.058],[27.158,16.5],[26.999,16.659],[27.009,16.952],[27.358,17.376],[27.425,17.76],[27.329,17.938],[27.463,18.083],[27.383,18.225],[27.282,18.137],[27.163,18.171],[27.2,18.554],[26.989,18.696],[27.025,18.865],[26.859,19.073],[26.999,19.226],[26.933,19.379],[27.042,19.601],[26.946,19.748],[26.996,19.861],[27.425,20.275],[27.62,20.334],[27.877,20.255],[28.404,20.413],[28.486,20.534],[28.855,20.529],[29.75,20.879],[29.929,21.189],[29.917,21.382],[30.13,21.678],[30.762,21.834],[30.82,22.072],[31.183,22.475],[31.296,22.888],[31.794,22.846],[31.988,22.933],[32.062,23.127],[31.949,23.555],[32.271,24.168],[32.118,24.297],[32.142,24.439],[32.009,24.58],[32.099,24.683],[31.9,24.713],[31.717,25.233],[31.279,25.505],[31.25,25.704],[31.445,26.073],[31.038,26.742],[30.97,27.128],[30.846,27.129],[30.543,27.546],[30.642,27.745],[30.301,28.375],[30.404,28.504],[30.379,28.649],[29.971,28.854],[29.808,29.162],[29.868,29.387],[30.995,29.889],[30.845,30.233],[30.388,30.418],[30.434,30.517],[30.67,30.551],[30.738,30.676],[30.679,31.02],[30.455,31.098],[30.363,31.417],[30.426,31.463],[30.634,31.362],[30.676,31.121],[30.812,31.036],[31.071,30.443],[31.033,30.264],[31.625,29.938],[31.746,29.754],[31.645,29.643],[32.007,29.262],[31.97,29.092],[31.771,29.01],[31.767,28.734],[31.958,28.758],[32.197,28.537],[32.371,28.638],[32.454,28.467],[32.242,28.127],[32.292,28.013],[32.775,28.029],[32.996,27.406],[33.217,27.317],[33.264,27.109],[33.599,26.87],[33.492,26.707],[33.563,26.432],[33.47,26.324],[33.666,26.212],[33.804,25.896],[34.195,25.599],[34.213,25.234],[34.403,25.158],[34.401,25.038],[34.645,24.84],[34.471,24.802],[34.584,24.605],[34.555,24.426],[35.083,24.094],[35.154,23.879],[34.671,23.8],[34.729,23.567],[34.48,23.449],[34.521,23.138],[34.263,22.835],[34.962,22.42],[35.155,22.159],[35.328,22.212],[35.467,22.077],[35.408,21.997],[35.47,21.926],[35.201,21.735],[35.258,21.609],[34.971,21.427],[34.991,21.202],[34.883,21.002],[35.088,20.628],[35.054,20.412],[35.179,20.108],[35.429,19.779],[35.696,19.742],[35.675,19.654],[35.95,19.725],[36.119,19.392],[36.333,19.479],[36.43,18.984],[36.606,18.775],[36.727,18.908],[36.769,18.755],[36.99,18.804],[37.129,18.713],[36.992,18.569],[37.133,18.392],[37.041,18.205],[36.718,18.226],[36.537,17.913],[36.408,17.896],[36.379,17.758],[36.258,17.7],[36.354,17.532],[36.246,17.375],[36.338,16.802],[36.515,16.621],[36.751,16.549],[36.883,16.617],[36.892,16.447],[36.967,16.433],[36.775,16.004],[36.834,15.459],[37.22,15.449],[37.296,15.131],[37.458,15.0],[37.808,15.171],[38.078,15.116],[38.104,15.033],[38.661,14.963],[38.721,15.217],[38.942,15.275],[39.042,15.076],[39.338,15.013],[39.342,14.833],[39.433,14.79],[39.408,14.25],[39.588,14.188],[39.788,13.942],[39.704,13.473],[39.525,13.325],[39.663,13.079],[39.508,12.817],[39.546,12.563],[39.379,12.33],[39.4,11.839],[39.567,11.692],[39.613,11.258],[39.538,11.246],[39.675,11.025],[39.571,10.952],[39.596,10.8],[39.717,10.695],[39.808,10.383],[39.733,9.673],[39.559,9.528],[39.541,9.298],[39.342,9.417],[39.249,9.288],[38.874,9.226],[38.708,9.088],[38.392,9.304],[38.383,9.118],[38.185,9.174],[38.076,9.078],[37.992,8.904],[38.041,8.818],[37.638,8.704],[37.475,8.779],[37.612,8.919],[37.395,9.113],[37.058,9.367],[36.954,9.308],[36.867,9.127],[37.071,8.569],[36.85,8.05],[36.883,7.783],[36.596,7.712],[36.371,7.833],[35.546,7.508],[35.95,7.371],[35.7,7.027],[35.858,6.991],[35.851,6.843],[35.95,6.771],[35.908,6.446],[35.629,6.383],[35.546,6.196],[35.275,6.058],[35.317,5.642],[35.057,5.659],[34.959,5.516],[34.867,5.525],[34.858,5.113],[34.373,4.838],[33.959,4.791],[33.912,4.547],[33.721,4.415],[33.659,4.248],[34.074,3.945],[34.117,3.7],[34.379,3.615],[34.425,3.127],[34.634,2.78],[34.741,2.766],[34.763,2.51],[34.924,2.366],[34.683,2.192],[34.709,1.76],[34.825,1.719],[34.866,1.456],[34.576,1.257],[34.529,1.117],[35.133,1.275],[35.398,1.096],[35.484,1.138],[35.555,0.881],[35.47,0.573],[35.583,0.354],[35.529,0.004],[35.729,-0.112],[35.659,-0.282],[35.871,-0.479],[35.596,-0.759],[35.479,-1.162],[35.816,-1.648],[35.817,-1.762],[35.671,-1.8],[35.713,-1.979],[35.572,-1.98],[35.371,-2.604],[34.842,-2.917],[34.788,-3.129],[34.508,-3.196],[34.348,-3.05],[33.882,-3.279],[33.754,-3.187],[33.498,-3.263],[33.333,-3.527],[33.179,-3.583],[33.213,-3.811],[32.897,-3.759],[32.912,-3.932],[32.8,-4.029],[32.388,-3.624],[32.525,-3.51],[32.233,-3.327],[32.304,-3.051],[32.179,-2.971],[31.716,-3.076],[31.621,-2.99],[31.595,-2.713],[31.373,-2.667]],
          rivers: [
            [[31.5, 0.0], [31.5, 10.0], [32.5, 15.5], [31.0, 24.0], [31.2, 31.0]]
          ]
        },
        {
          id: "basin-rojava",
          tag: "BASIN-MEA-01",
          name: "Fertile Crescent / Tigris-Euphrates",
          biome: "arid",
          biomeIcon: "☀️",
          biomeName: "Semi-Arid Steppe & Alluvial Plain",
          desc: "Historic cradle of agriculture transitioning into cooperative direct democracy. Solar-powered low-pressure drip irrigation, communal seed banks, and municipal self-management.",
          area: "765,000 km²",
          discharge: "1,400 m³/s",
          exergy: "Solar Drip Irrigation",
          demarchy: "101 Citizens (Odd)",
          nodeName: "Rojava Agro-Ecological Node",
          simParam: "rojava",
          gameParam: "arid",
          center: [43.344, 34.019],
          zoomLevel: 4.5,
          polygon: [[45.818,28.662],[45.588,28.146],[44.95,27.913],[44.959,27.834],[44.853,27.817],[44.792,27.7],[44.663,27.892],[44.338,28.026],[44.0,28.442],[43.408,28.404],[43.413,28.54],[43.508,28.621],[43.483,29.013],[43.938,29.23],[44.188,29.584],[43.854,29.829],[43.508,30.371],[43.355,30.451],[43.313,30.929],[43.525,31.129],[43.338,31.305],[43.321,31.533],[42.987,31.667],[42.822,31.545],[42.886,31.405],[42.7,31.325],[42.555,31.38],[42.583,31.479],[42.394,31.6],[41.969,31.437],[41.879,31.533],[41.58,31.571],[41.071,31.229],[40.965,31.25],[40.748,31.134],[39.897,31.134],[39.804,31.021],[39.659,31.009],[39.632,31.087],[39.488,31.106],[39.545,31.416],[39.212,31.58],[39.254,31.975],[39.2,32.15],[39.296,32.233],[39.217,32.264],[39.242,32.383],[39.071,32.438],[38.98,32.602],[38.988,32.807],[38.869,32.884],[38.688,32.858],[38.624,32.987],[38.5,33.017],[38.367,33.342],[38.004,33.567],[37.957,33.779],[37.617,34.021],[37.385,34.045],[37.163,33.933],[37.1,34.041],[36.971,34.051],[36.945,34.264],[37.133,34.372],[37.196,34.688],[37.487,34.768],[37.73,34.983],[37.804,34.938],[37.875,35.058],[37.783,35.318],[37.97,35.35],[37.967,35.508],[38.054,35.588],[38.038,35.954],[37.95,36.025],[37.925,36.285],[37.767,36.375],[37.796,36.492],[37.579,36.633],[37.496,36.788],[37.118,36.913],[37.23,37.122],[37.071,37.172],[37.787,37.826],[37.419,37.75],[37.121,37.928],[37.571,38.042],[37.754,38.221],[37.271,38.5],[37.295,38.578],[36.797,38.705],[36.913,39.028],[36.805,39.207],[37.342,39.388],[37.408,39.433],[37.371,39.504],[37.523,39.57],[37.933,39.604],[37.9,39.688],[38.128,39.701],[38.417,39.863],[38.783,39.821],[39.195,39.938],[39.627,39.842],[39.902,39.934],[39.971,40.054],[40.41,39.992],[40.811,40.08],[40.918,40.258],[41.132,40.338],[41.246,40.188],[41.425,40.233],[41.554,40.161],[41.184,39.661],[41.343,39.321],[41.422,39.449],[42.133,39.608],[42.238,39.731],[42.123,39.833],[43.023,40.008],[43.324,39.987],[43.505,39.73],[43.663,39.696],[43.792,39.384],[44.026,39.375],[44.216,39.132],[44.195,38.938],[44.317,38.808],[44.283,38.66],[44.101,38.624],[43.963,38.463],[44.174,38.329],[44.507,38.349],[44.234,37.894],[44.404,37.85],[44.446,37.771],[44.308,37.725],[44.47,37.657],[44.5,37.475],[44.8,37.313],[44.755,37.113],[44.899,37.029],[44.913,36.9],[45.524,36.762],[45.542,36.675],[45.434,36.615],[45.475,36.404],[46.017,36.063],[46.16,35.805],[46.336,35.829],[46.435,35.679],[46.607,35.725],[46.771,35.521],[46.97,35.667],[47.312,35.67],[47.333,35.6],[47.116,35.352],[47.154,35.154],[47.452,35.038],[47.529,35.1],[47.723,35.07],[47.856,34.934],[48.074,34.958],[48.197,34.792],[48.396,34.758],[48.522,34.613],[48.804,34.517],[49.116,34.253],[49.167,34.096],[49.072,34.02],[49.096,33.934],[49.332,33.77],[49.467,33.829],[49.795,33.666],[49.717,33.563],[49.954,33.381],[49.85,33.169],[50.312,32.783],[50.042,32.583],[50.122,32.43],[50.379,32.296],[50.4,32.404],[50.496,32.388],[50.608,32.563],[50.716,32.545],[51.233,32.233],[51.408,32.029],[51.413,31.829],[51.628,31.754],[51.78,31.614],[51.746,31.471],[51.87,31.453],[51.988,31.12],[51.933,30.968],[51.774,30.905],[51.883,30.789],[51.717,30.658],[51.912,30.357],[51.863,30.279],[51.243,30.622],[51.1,30.843],[51.138,30.975],[50.967,31.158],[50.763,31.133],[50.416,31.458],[50.176,31.501],[50.083,31.674],[49.867,31.617],[49.705,31.691],[49.767,31.583],[49.646,31.399],[49.691,31.272],[49.259,31.074],[49.052,30.838],[48.789,30.795],[48.619,30.583],[48.242,30.365],[48.513,30.096],[48.466,30.059],[48.475,30.014],[48.463,29.992],[48.427,29.95],[48.051,30.238],[48.037,30.42],[47.813,30.499],[47.171,30.048],[47.004,29.75],[46.455,29.291],[46.412,29.113],[46.088,28.87],[45.916,28.593],[45.818,28.662]],
          rivers: [
            [[38.0, 38.0], [40.5, 35.5], [44.0, 32.5], [48.0, 30.5]],
            [[41.0, 38.5], [44.0, 34.0], [47.5, 31.5]]
          ]
        },
        {
          id: "basin-indus",
          tag: "BASIN-SAS-01",
          name: "Indus Glacial Runoff & Punjab Basin",
          biome: "alpine",
          biomeIcon: "⛰️",
          biomeName: "Himalayan Glacial Runoff to Sea",
          desc: "Glacial headwaters feeding a vital agricultural breadbasket. Cooperative water allocation treaties replace nation-state conflicts with shared gravity channels.",
          area: "1,120,000 km²",
          discharge: "6,600 m³/s",
          exergy: "Glacial Melt + Gravity Canals",
          demarchy: "101 Citizens (Odd)",
          nodeName: "Punjab Glacial Melt Irrigation Commons",
          simParam: "indus",
          gameParam: "alpine",
          center: [71.382, 30.564],
          zoomLevel: 4.2,
          polygon: [[68.954,27.542],[68.774,27.071],[68.501,27.016],[68.309,26.782],[68.315,26.583],[68.158,26.451],[68.154,26.071],[68.329,26.033],[68.429,25.746],[68.526,25.72],[68.463,25.6],[68.646,25.439],[68.62,25.031],[68.224,24.938],[68.169,24.792],[68.083,24.838],[67.996,24.667],[68.059,24.6],[68.033,24.447],[67.847,24.307],[67.694,24.03],[67.596,24.163],[67.754,24.326],[67.958,24.871],[67.717,24.988],[67.6,25.39],[67.492,25.381],[67.433,25.679],[67.513,25.692],[67.512,25.782],[67.417,25.906],[67.424,26.136],[67.176,26.548],[67.15,26.858],[66.994,26.863],[66.917,26.992],[66.788,27.018],[66.575,27.558],[66.388,27.558],[66.429,27.721],[66.321,27.925],[66.158,27.967],[66.279,28.235],[66.246,28.308],[66.574,28.584],[66.758,28.94],[66.783,29.128],[66.683,29.155],[66.9,29.654],[67.162,29.826],[67.125,29.982],[67.237,30.072],[67.184,30.181],[67.304,30.267],[67.229,30.403],[67.432,30.6],[67.604,30.529],[67.717,30.604],[67.695,30.666],[67.513,30.66],[67.484,30.848],[67.612,30.898],[67.633,31.046],[67.555,31.111],[67.841,31.134],[67.834,31.303],[68.124,31.43],[68.025,31.598],[68.225,31.785],[68.18,31.95],[68.575,32.193],[68.533,32.443],[68.738,32.781],[68.988,32.921],[69.17,33.126],[69.288,33.458],[69.489,33.549],[69.555,33.685],[69.364,33.891],[68.942,33.617],[68.693,33.604],[68.658,33.729],[68.558,33.683],[68.467,33.771],[68.529,33.915],[68.408,33.971],[68.033,33.729],[68.067,33.825],[67.869,33.792],[67.767,33.904],[67.663,33.801],[67.583,33.872],[67.759,34.128],[67.7,34.257],[67.944,34.259],[68.042,34.407],[68.233,34.458],[68.365,34.413],[68.682,34.643],[68.558,34.7],[68.188,34.609],[68.155,34.748],[68.267,34.796],[68.192,35.025],[68.277,35.07],[68.612,35.076],[68.854,35.3],[69.009,35.245],[69.173,35.42],[69.574,35.455],[69.771,35.554],[69.817,35.713],[70.192,35.888],[70.292,35.858],[70.281,35.65],[70.371,35.717],[70.504,35.678],[70.546,35.45],[70.688,35.546],[70.863,35.475],[70.883,35.633],[71.013,35.683],[70.979,35.756],[71.142,36.017],[71.579,36.325],[71.638,36.475],[71.808,36.396],[71.809,36.503],[72.083,36.592],[72.246,36.75],[72.573,36.837],[73.833,36.921],[74.05,36.829],[74.427,37.012],[74.542,36.963],[74.516,37.016],[74.689,37.096],[74.739,37.021],[74.842,37.054],[74.888,36.933],[75.142,37.029],[75.4,36.95],[75.454,36.717],[75.759,36.56],[75.654,36.388],[75.781,36.017],[75.946,36.071],[76.104,36.021],[76.171,35.821],[76.579,35.929],[76.567,35.814],[76.75,35.663],[77.193,35.521],[77.358,35.554],[77.692,35.458],[77.817,35.525],[77.912,35.472],[78.034,35.583],[78.154,35.55],[78.389,35.388],[78.454,35.416],[78.308,35.196],[78.558,35.077],[78.422,34.933],[78.55,34.842],[78.658,34.879],[78.668,34.738],[78.757,34.749],[78.824,34.703],[78.797,34.621],[79.133,34.442],[79.7,34.484],[79.898,34.275],[80.318,34.392],[80.528,34.291],[80.559,34.006],[80.712,33.97],[80.723,33.846],[81.167,33.746],[81.009,33.495],[81.13,33.416],[81.054,33.308],[81.158,33.092],[81.358,33.001],[81.085,33.0],[80.925,32.733],[81.254,32.479],[81.367,32.283],[81.604,32.235],[81.559,32.152],[81.667,31.904],[81.525,31.594],[81.825,31.331],[81.788,31.208],[81.614,31.204],[81.526,31.113],[81.616,31.142],[81.672,31.03],[81.824,31.032],[81.892,30.913],[82.054,30.888],[82.063,30.813],[82.179,30.832],[82.438,30.642],[82.446,30.554],[82.025,30.533],[81.999,30.324],[81.638,30.446],[81.49,30.38],[81.204,30.583],[80.676,30.692],[80.608,30.625],[80.667,30.442],[80.542,30.45],[80.217,30.588],[80.241,30.758],[79.929,30.879],[79.875,30.97],[79.598,30.942],[79.433,31.025],[79.102,31.454],[79.015,31.346],[78.817,31.296],[78.842,31.228],[78.767,31.183],[78.484,31.196],[78.104,31.421],[77.963,31.404],[77.425,31.25],[77.304,31.083],[77.143,31.104],[77.104,30.908],[76.915,30.825],[76.796,30.879],[76.681,30.796],[76.479,30.879],[76.171,30.667],[76.031,30.754],[75.929,30.683],[75.504,30.775],[74.833,30.375],[74.635,30.42],[74.332,30.187],[73.814,30.104],[73.663,30.024],[73.634,29.855],[73.422,29.762],[73.226,29.874],[73.085,29.862],[72.973,29.609],[72.673,29.501],[72.315,29.562],[72.038,29.47],[72.021,29.401],[71.477,29.259],[71.157,29.258],[71.085,29.334],[70.512,28.755],[70.402,28.8],[69.455,28.091],[69.172,28.008],[69.188,27.942],[68.904,27.667],[68.954,27.542]],
          rivers: [
            [[76.0, 35.0], [72.5, 32.0], [70.5, 28.5], [67.5, 24.5]]
          ]
        },
        {
          id: "basin-kerala",
          tag: "BASIN-SAS-02",
          name: "Western Ghats & Malabar Catchment",
          biome: "rainforest",
          biomeIcon: "🌴",
          biomeName: "Tropical Monsoon Moist Forest",
          desc: "Multi-tiered tropical agroforestry receiving heavy seasonal monsoon rains. World pioneer in village-level participatory budgeting, community health, and watershed decentralization.",
          area: "160,000 km²",
          discharge: "3,200 m³/s",
          exergy: "Monsoon Agroforestry",
          demarchy: "101 Citizens (Odd)",
          nodeName: "Kerala Agro-Forestry Node",
          simParam: "kerala",
          gameParam: "rainforest",
          center: [73.617, 16.336],
          zoomLevel: 5.6,
          polygon: [[72.596,21.248],[72.7,21.529],[72.623,21.491],[72.609,21.59],[72.714,21.666],[72.785,21.645],[72.811,21.655],[72.829,21.671],[72.521,21.681],[72.604,21.867],[72.522,21.845],[72.567,21.878],[72.505,21.898],[72.555,22.173],[72.908,22.242],[72.855,22.26],[72.888,22.391],[73.016,22.43],[73.195,22.655],[73.212,22.795],[73.338,22.858],[73.308,23.117],[73.434,23.28],[73.675,23.384],[73.642,23.475],[73.8,23.59],[73.795,23.704],[73.501,23.766],[73.505,23.895],[73.325,24.194],[73.558,24.292],[73.547,24.428],[73.626,24.512],[73.75,24.488],[73.95,24.592],[74.249,24.512],[74.392,24.329],[74.516,24.309],[74.513,24.386],[74.626,24.453],[74.783,24.385],[74.808,24.163],[74.758,24.125],[74.833,24.013],[74.787,23.899],[74.842,23.763],[74.78,23.703],[74.796,23.621],[74.9,23.546],[74.92,23.403],[75.033,23.383],[75.238,23.183],[75.225,23.054],[75.283,23.008],[75.158,22.875],[75.188,22.754],[75.1,22.604],[75.32,22.609],[75.417,22.479],[75.55,22.525],[75.688,22.454],[75.863,22.533],[75.85,22.6],[75.925,22.642],[76.139,22.691],[76.363,22.6],[76.504,22.8],[76.767,22.825],[76.949,22.913],[77.1,23.108],[77.324,23.112],[77.498,22.896],[77.603,22.876],[77.762,22.943],[77.713,23.145],[77.842,23.254],[77.958,23.305],[78.12,23.255],[78.146,23.333],[78.233,23.308],[78.489,23.42],[78.929,23.342],[79.038,23.209],[79.256,23.138],[79.699,23.4],[79.805,23.67],[79.99,23.676],[80.131,23.775],[80.2,23.613],[80.492,23.621],[80.426,23.043],[80.616,23.051],[80.65,23.138],[80.933,23.283],[80.988,23.138],[81.05,23.167],[81.157,22.983],[81.611,22.862],[81.753,22.745],[81.766,22.672],[81.717,22.692],[81.611,22.541],[81.543,22.555],[81.4,22.446],[81.327,22.53],[81.188,22.463],[81.045,22.013],[80.85,21.704],[80.728,22.012],[80.638,22.008],[80.593,21.905],[80.437,22.095],[80.238,22.197],[80.305,22.299],[80.283,22.518],[80.192,22.692],[79.473,22.545],[79.158,22.45],[79.054,22.354],[78.798,22.395],[78.393,22.262],[78.503,22.114],[78.231,22.054],[78.046,21.896],[78.063,21.842],[78.157,21.871],[78.271,21.804],[78.253,21.618],[78.158,21.567],[77.842,21.617],[77.75,21.544],[77.821,21.482],[77.783,21.323],[77.933,21.15],[77.903,20.951],[77.547,20.691],[77.442,20.454],[77.225,20.392],[77.117,20.283],[77.122,20.133],[76.876,20.172],[76.75,20.267],[76.661,20.233],[76.569,20.259],[76.175,20.542],[75.925,20.542],[75.788,20.458],[75.468,20.501],[75.144,20.325],[74.853,20.284],[74.715,20.075],[74.507,20.2],[74.35,20.208],[74.288,20.342],[73.738,20.45],[73.625,20.342],[73.649,20.172],[73.492,20.046],[73.48,19.918],[73.571,19.921],[73.592,19.831],[73.526,19.781],[73.546,19.673],[73.804,19.322],[73.554,19.163],[73.567,18.996],[73.471,18.953],[73.342,18.579],[73.425,18.519],[73.455,18.299],[73.683,18.152],[73.617,18.104],[73.642,17.967],[73.554,17.902],[73.629,17.792],[73.579,17.725],[73.692,17.688],[73.75,17.558],[73.667,17.383],[73.713,17.156],[73.842,17.05],[73.742,16.825],[73.846,16.746],[73.833,16.542],[73.896,16.459],[73.846,16.344],[73.913,16.338],[73.892,16.279],[73.967,16.204],[73.88,16.105],[74.009,16.097],[74.005,15.917],[74.089,15.845],[74.325,15.842],[74.333,15.746],[74.232,15.75],[74.213,15.701],[74.441,15.632],[74.388,15.542],[74.426,15.513],[74.548,15.558],[74.617,15.479],[74.687,15.567],[74.874,15.549],[74.934,15.455],[75.17,15.353],[75.141,14.963],[75.024,14.759],[74.938,14.779],[74.838,14.625],[74.917,14.433],[74.842,14.226],[75.06,14.096],[75.129,14.192],[75.213,14.063],[75.316,14.052],[75.133,13.783],[75.155,13.618],[75.05,13.571],[75.158,13.458],[75.088,13.339],[75.235,13.142],[75.428,13.17],[75.521,13.132],[75.571,12.975],[75.758,12.956],[75.771,12.638],[75.654,12.479],[75.699,12.409],[75.492,12.392],[75.596,12.217],[75.745,12.212],[75.97,12.07],[75.933,11.826],[75.796,11.838],[75.975,11.542],[76.215,11.551],[76.223,11.634],[76.348,11.484],[76.521,11.521],[76.567,11.338],[76.458,11.233],[76.463,11.066],[76.588,11.067],[76.613,10.955],[76.752,10.892],[76.977,10.958],[77.142,10.884],[77.112,10.703],[77.204,10.431],[77.062,10.218],[77.094,10.133],[77.241,10.166],[77.195,10.102],[77.271,9.964],[77.208,9.893],[77.204,9.692],[77.138,9.668],[77.4,9.521],[77.267,9.151],[77.15,9.021],[77.262,8.861],[77.192,8.718],[77.272,8.575],[77.45,8.496],[77.521,8.292],[77.599,8.266],[77.65,8.158],[77.558,8.076],[77.311,8.12],[76.976,8.38],[76.542,8.906],[76.338,9.406],[76.238,9.971],[75.733,11.35],[75.529,11.704],[75.201,12.005],[74.822,12.847],[74.716,13.31],[74.679,13.349],[74.696,13.417],[74.671,13.638],[74.501,14.019],[74.354,14.503],[74.374,14.531],[74.309,14.522],[74.246,14.74],[74.085,14.791],[74.129,14.846],[73.908,15.084],[73.946,15.154],[73.895,15.327],[73.779,15.415],[73.904,15.413],[73.788,15.459],[73.804,15.468],[73.821,15.5],[73.818,15.509],[73.764,15.492],[73.624,15.854],[73.51,15.933],[73.454,16.039],[73.441,16.181],[73.368,16.359],[73.383,16.396],[73.308,16.541],[73.355,16.561],[73.255,17.017],[73.283,17.106],[73.187,17.307],[73.256,17.274],[73.271,17.292],[73.172,17.388],[73.134,17.717],[73.025,17.948],[73.067,17.988],[73.001,18.019],[72.934,18.287],[73.079,18.219],[72.908,18.362],[72.933,18.542],[72.854,18.695],[72.868,18.809],[72.999,18.776],[72.904,18.901],[72.958,18.913],[72.925,18.97],[72.998,18.971],[73.025,19.0],[72.967,19.058],[72.805,18.887],[72.837,19.036],[72.774,19.282],[72.859,19.328],[72.754,19.379],[72.779,19.504],[72.718,19.539],[72.649,19.832],[72.755,20.295],[72.883,20.5],[72.879,20.742],[72.842,20.755],[72.791,20.936],[72.742,20.964],[72.763,21.063],[72.685,21.087],[72.667,21.138],[72.659,21.064],[72.625,21.076],[72.596,21.248]],
          rivers: [
            [[76.5, 12.0], [75.8, 11.5]],
            [[77.0, 10.0], [76.2, 9.8]]
          ]
        },
        {
          id: "basin-yangtze",
          tag: "BASIN-EAS-01",
          name: "Yangtze & Southern River Commons",
          biome: "riverine",
          biomeIcon: "🌊",
          biomeName: "Subtropical Wetland & Canal Network",
          desc: "Enormous freshwater network spanning the Tibetan Plateau to Shanghai. De-industrialized ecological buffer zones restore the river porpoise while maintaining clean aquaculture.",
          area: "1,800,000 km²",
          discharge: "30,000 m³/s",
          exergy: "Inland Canals + Hydro",
          demarchy: "301 Citizens (Odd)",
          nodeName: "Dongting Ecological Lake Commons",
          simParam: "yangtze",
          gameParam: "riverine",
          center: [108.467, 30.188],
          zoomLevel: 3.5,
          polygon: [[113.754,25.485],[113.579,25.35],[113.44,25.362],[113.226,25.543],[113.225,25.692],[113.1,25.667],[113.03,25.555],[112.68,25.52],[112.375,25.3],[112.407,25.145],[112.184,25.187],[112.128,24.734],[111.756,24.841],[111.523,24.641],[111.413,24.95],[111.458,25.125],[111.306,25.109],[111.113,25.292],[110.791,25.154],[110.72,25.324],[110.558,25.288],[110.5,25.44],[110.525,25.521],[110.674,25.542],[110.662,25.74],[110.463,25.915],[110.563,26.075],[110.478,26.184],[110.342,26.088],[110.042,26.279],[109.769,25.988],[109.632,26.059],[109.413,25.967],[109.054,26.013],[108.994,26.187],[108.733,26.183],[108.699,26.243],[108.804,26.39],[108.646,26.488],[108.553,26.275],[108.263,26.251],[108.228,26.328],[108.079,26.288],[107.963,26.358],[107.874,26.213],[107.742,26.204],[107.594,26.059],[107.435,26.158],[107.308,26.138],[107.271,26.25],[107.358,26.267],[107.308,26.355],[107.044,26.184],[107.002,26.25],[106.875,26.208],[106.854,26.415],[106.787,26.438],[106.592,26.413],[106.574,26.292],[106.341,26.154],[106.24,26.242],[106.058,26.163],[105.979,26.304],[105.733,26.158],[105.653,26.238],[105.338,26.229],[105.077,26.6],[105.057,26.501],[104.937,26.508],[104.35,26.825],[104.342,26.758],[104.096,26.792],[104.125,26.718],[103.967,26.663],[103.843,26.424],[104.075,26.321],[103.792,26.175],[103.846,25.879],[103.754,25.7],[103.55,25.583],[103.675,25.546],[103.641,25.405],[103.711,25.258],[103.648,25.226],[103.636,25.304],[103.473,25.371],[103.407,25.293],[103.271,25.342],[103.192,25.282],[102.958,24.979],[102.816,24.509],[102.688,24.475],[102.606,24.562],[102.358,24.475],[102.284,24.535],[102.354,24.919],[102.133,24.967],[102.358,25.248],[102.288,25.513],[102.179,25.367],[101.971,25.488],[101.883,25.258],[101.505,24.822],[101.4,25.029],[101.271,25.054],[101.149,25.201],[100.996,25.163],[100.846,25.392],[100.583,25.317],[100.538,25.596],[100.448,25.583],[100.289,25.754],[100.321,25.951],[100.187,25.941],[100.121,26.065],[100.101,26.417],[100.025,26.479],[100.121,26.721],[99.98,26.78],[99.729,26.625],[99.601,26.705],[99.575,26.871],[99.396,27.063],[99.454,27.144],[99.196,27.463],[99.133,27.882],[99.013,28.004],[99.054,28.138],[98.975,28.208],[98.958,28.354],[99.042,28.417],[98.975,28.494],[98.98,28.74],[98.95,28.816],[98.83,28.822],[98.713,29.253],[98.488,29.554],[98.474,29.902],[98.404,29.988],[98.496,30.005],[98.508,30.425],[98.208,30.688],[98.204,30.813],[97.955,30.851],[97.879,31.133],[97.701,31.272],[97.7,31.508],[97.85,31.492],[97.913,31.608],[97.82,31.92],[97.847,32.057],[97.967,32.149],[97.349,32.433],[97.383,32.5],[97.258,32.574],[96.9,32.675],[96.657,32.991],[96.473,32.963],[96.073,33.233],[95.931,33.176],[95.691,33.338],[95.563,33.299],[95.216,33.437],[95.132,33.583],[94.813,33.563],[94.825,33.671],[94.583,33.821],[94.438,33.77],[94.392,33.629],[94.255,33.611],[94.228,33.318],[94.098,33.355],[94.013,33.292],[93.939,33.358],[93.858,33.266],[93.98,33.055],[94.396,32.975],[94.359,32.755],[94.609,32.732],[94.591,32.634],[94.192,32.516],[94.139,32.433],[93.858,32.479],[93.741,32.579],[93.513,32.475],[93.24,32.667],[93.059,32.63],[93.019,32.741],[92.25,32.725],[92.144,32.892],[91.956,32.826],[91.476,33.118],[91.366,33.251],[91.399,33.316],[90.867,33.404],[90.896,33.525],[90.696,33.654],[90.763,33.746],[90.724,33.873],[90.55,34.025],[90.592,34.529],[91.158,34.821],[91.153,35.041],[90.992,35.125],[90.988,35.211],[90.809,35.265],[90.908,35.367],[91.004,35.346],[90.948,35.475],[91.244,35.438],[91.542,35.555],[91.512,35.766],[91.367,35.851],[91.404,35.896],[92.123,35.816],[92.278,35.679],[92.552,35.763],[92.533,35.888],[92.692,35.888],[94.582,35.6],[94.629,35.471],[95.307,35.366],[95.423,35.221],[95.938,34.996],[95.909,34.897],[96.117,34.588],[96.37,34.508],[96.613,34.3],[96.841,34.316],[96.905,34.155],[97.219,33.946],[97.449,34.026],[97.611,34.212],[97.783,33.979],[97.769,33.863],[98.007,33.95],[98.462,33.849],[98.741,33.478],[98.765,33.275],[99.023,33.345],[99.423,33.055],[99.771,33.083],[99.866,33.138],[99.867,33.254],[99.963,33.179],[100.218,33.375],[100.362,33.367],[100.375,33.65],[100.543,33.517],[100.737,33.512],[100.767,33.392],[100.956,33.251],[101.29,33.266],[101.388,33.154],[101.398,33.224],[101.491,33.229],[101.782,33.004],[102.042,32.933],[102.208,32.671],[102.133,32.304],[102.244,32.316],[102.373,32.158],[102.496,32.446],[102.788,32.475],[102.83,32.662],[102.966,32.735],[102.975,32.875],[103.098,32.908],[103.208,32.825],[103.338,32.9],[103.408,33.131],[103.3,33.171],[103.087,33.769],[103.158,33.808],[103.021,33.913],[103.05,33.967],[102.529,34.088],[102.883,34.317],[103.213,34.304],[103.507,34.166],[103.656,34.188],[103.728,34.292],[103.874,34.28],[104.029,34.129],[104.162,34.213],[104.108,34.321],[104.2,34.379],[104.358,34.37],[104.452,34.225],[104.565,34.2],[104.686,34.238],[104.683,34.35],[104.789,34.42],[104.953,34.379],[105.144,34.529],[105.291,34.526],[105.383,34.463],[105.575,34.492],[105.647,34.366],[106.019,34.325],[106.144,34.437],[106.258,34.375],[106.352,34.433],[106.587,34.254],[106.896,34.296],[107.085,34.121],[107.402,34.158],[107.392,33.964],[107.703,33.933],[107.827,33.701],[108.579,33.767],[109.041,33.926],[109.5,33.85],[109.591,33.906],[109.638,34.104],[109.837,34.188],[110.083,34.053],[110.094,33.976],[110.392,33.946],[110.796,33.771],[110.833,33.9],[111.046,33.867],[111.406,33.991],[111.496,33.896],[111.354,33.892],[111.388,33.759],[111.8,33.658],[111.974,33.734],[111.992,33.927],[112.354,34.217],[112.82,34.372],[112.825,34.479],[112.977,34.558],[113.417,34.588],[113.577,34.862],[113.888,34.796],[114.007,34.884],[114.673,34.855],[114.89,34.929],[115.503,34.787],[115.518,34.7],[115.674,34.734],[115.818,34.587],[116.036,34.654],[116.744,34.487],[117.134,34.295],[117.22,34.324],[117.358,34.27],[117.337,34.204],[117.887,34.17],[118.033,33.979],[118.067,34.038],[118.246,33.979],[118.304,34.046],[118.446,33.876],[118.499,33.909],[118.673,33.78],[118.741,33.856],[118.718,34.042],[118.803,34.037],[119.012,33.756],[119.021,33.58],[119.153,33.58],[119.213,33.683],[119.243,33.609],[119.338,33.654],[119.396,33.594],[119.421,33.525],[119.171,33.421],[119.566,32.848],[119.442,32.778],[119.514,32.455],[119.687,32.43],[119.679,32.557],[119.996,32.858],[120.167,32.817],[120.358,32.625],[120.279,32.446],[120.101,32.366],[120.225,32.163],[120.155,32.084],[120.259,32.013],[120.068,31.878],[120.091,31.772],[119.979,31.65],[119.878,31.887],[119.748,31.888],[119.617,32.133],[119.233,32.117],[119.32,31.689],[119.079,31.425],[119.067,31.285],[119.646,31.114],[119.475,30.696],[119.234,30.557],[119.324,30.538],[119.349,30.384],[119.2,30.292],[118.948,30.362],[118.798,30.155],[118.612,30.234],[118.561,30.146],[118.433,30.188],[118.294,30.076],[117.942,30.046],[117.829,29.967],[117.924,29.838],[117.771,29.792],[117.642,29.623],[117.69,29.551],[118.019,29.579],[118.126,29.467],[118.208,29.483],[118.142,29.292],[118.195,29.184],[118.066,29.048],[118.096,28.963],[118.307,28.929],[118.487,28.765],[118.392,28.443],[118.6,28.225],[118.331,28.009],[118.238,28.083],[118.083,27.971],[117.851,27.95],[117.74,27.805],[117.516,27.984],[117.296,27.842],[117.125,27.6],[117.096,27.342],[117.162,27.277],[117.058,27.113],[116.933,27.017],[116.694,26.991],[116.547,26.845],[116.513,26.698],[116.592,26.671],[116.533,26.567],[116.624,26.452],[116.399,26.278],[116.537,26.114],[116.054,25.69],[115.949,25.055],[115.869,25.026],[115.551,25.203],[115.538,25.117],[115.214,25.041],[115.1,24.846],[114.929,24.796],[114.703,24.53],[114.62,24.58],[114.418,24.492],[114.175,24.679],[114.337,24.755],[114.388,25.004],[114.7,25.129],[114.713,25.321],[114.635,25.387],[114.026,25.254],[114.026,25.445],[113.754,25.485]],
          rivers: [
            [[96.0, 33.0], [104.0, 30.5], [112.0, 30.0], [121.5, 31.5]]
          ]
        },
        {
          id: "basin-murray",
          tag: "BASIN-OCE-01",
          name: "Murray-Darling Basin",
          biome: "arid",
          biomeIcon: "☀️",
          biomeName: "Semi-Arid Inland Drainage Basin",
          desc: "Vital food bowl facing severe drought and salinity shocks. Re-engineered with deep sand aquifer storage, cultural Indigenous burning protocols, and large-scale solar micro-grids.",
          area: "1,061,000 km²",
          discharge: "767 m³/s",
          exergy: "Solar + Sand Aquifers",
          demarchy: "101 Citizens (Odd)",
          nodeName: "Barwon Solar & Sand Aquifer Storage",
          simParam: "murray-darling",
          gameParam: "arid",
          center: [147.023, -31.134],
          zoomLevel: 3.8,
          polygon: [[148.562,-36.099],[148.267,-36.443],[148.271,-36.692],[148.016,-36.974],[147.907,-36.916],[147.721,-37.022],[147.529,-37.317],[147.142,-36.975],[146.66,-37.113],[146.392,-37.433],[146.499,-37.559],[146.458,-37.621],[146.185,-37.58],[146.058,-37.667],[145.853,-37.524],[145.738,-37.571],[145.766,-37.665],[145.713,-37.671],[145.599,-37.567],[144.963,-37.374],[144.772,-37.208],[144.588,-37.247],[144.621,-37.371],[144.428,-37.457],[144.196,-37.408],[143.965,-37.504],[143.446,-37.275],[143.144,-37.337],[142.969,-37.171],[142.867,-37.362],[142.616,-37.367],[142.479,-37.142],[142.263,-37.062],[142.079,-37.112],[141.838,-37.054],[141.771,-37.129],[141.684,-37.079],[141.608,-36.58],[140.741,-35.588],[140.595,-35.508],[140.314,-35.579],[139.703,-35.151],[139.525,-35.154],[139.499,-35.303],[139.395,-35.363],[139.254,-35.129],[139.072,-35.162],[139.059,-34.948],[138.98,-34.881],[139.083,-34.746],[139.021,-34.633],[139.167,-34.5],[139.017,-34.037],[138.813,-33.827],[138.888,-33.775],[138.838,-33.592],[138.908,-33.437],[138.846,-33.4],[138.929,-33.296],[138.83,-33.198],[138.867,-33.035],[139.042,-33.012],[139.166,-32.803],[139.176,-32.619],[139.418,-32.392],[139.577,-32.38],[139.694,-32.47],[139.92,-32.345],[139.883,-32.262],[140.069,-32.254],[140.142,-32.146],[140.329,-32.137],[140.601,-32.305],[140.977,-32.279],[141.413,-31.925],[141.346,-31.792],[141.5,-31.729],[141.585,-31.488],[141.948,-31.334],[142.324,-31.349],[142.435,-31.174],[142.583,-31.104],[142.638,-30.817],[142.863,-30.792],[143.044,-30.875],[143.191,-30.749],[143.272,-30.397],[143.425,-30.37],[143.464,-30.213],[143.613,-30.196],[143.529,-29.975],[143.608,-29.767],[144.007,-29.37],[144.101,-29.024],[144.013,-28.85],[144.071,-28.71],[143.988,-28.525],[144.025,-28.402],[143.946,-28.329],[144.033,-28.215],[143.984,-28.034],[144.083,-27.9],[144.245,-27.874],[144.355,-27.605],[144.562,-27.562],[144.529,-27.217],[144.737,-26.987],[144.658,-26.841],[144.817,-26.771],[144.896,-26.287],[145.095,-26.153],[145.046,-26.023],[145.146,-25.683],[145.292,-25.513],[145.41,-25.567],[145.512,-25.466],[145.483,-25.264],[145.598,-25.233],[145.788,-24.963],[146.067,-24.9],[146.127,-24.995],[146.49,-24.999],[146.621,-24.767],[146.858,-24.592],[146.937,-24.698],[146.874,-24.863],[146.993,-25.037],[147.758,-24.724],[148.057,-24.909],[148.388,-25.283],[148.404,-25.444],[148.259,-25.768],[148.276,-26.066],[148.387,-25.999],[148.682,-26.025],[149.0,-26.308],[149.406,-26.276],[149.623,-26.362],[149.721,-26.321],[149.726,-26.387],[149.874,-26.425],[150.099,-26.391],[150.224,-26.266],[150.175,-26.158],[150.232,-26.125],[150.588,-26.275],[151.052,-26.18],[151.093,-26.316],[151.242,-26.354],[151.204,-26.498],[151.417,-26.745],[151.517,-26.767],[151.9,-27.242],[152.062,-27.31],[151.938,-27.472],[151.992,-27.762],[152.221,-27.958],[152.375,-27.967],[152.487,-28.243],[152.388,-28.367],[151.954,-28.517],[152.075,-28.708],[152.017,-28.9],[152.088,-28.957],[152.05,-29.091],[152.116,-29.252],[152.004,-29.4],[152.062,-29.502],[151.676,-29.929],[151.686,-30.309],[151.526,-30.396],[151.533,-30.662],[151.4,-30.837],[151.442,-31.0],[151.549,-31.021],[151.675,-31.24],[151.663,-31.329],[151.419,-31.384],[151.357,-31.487],[151.233,-31.471],[151.171,-31.629],[151.0,-31.6],[150.725,-31.837],[150.063,-31.784],[149.671,-32.25],[149.705,-32.374],[149.887,-32.451],[149.875,-32.533],[150.358,-32.842],[150.276,-32.917],[149.996,-32.888],[149.93,-32.973],[149.968,-33.137],[150.104,-33.242],[149.95,-33.408],[150.046,-33.458],[150.046,-33.754],[149.829,-33.921],[149.962,-34.101],[149.937,-34.265],[149.809,-34.313],[149.75,-34.45],[149.563,-34.429],[149.438,-34.529],[149.418,-34.695],[149.608,-34.85],[149.488,-35.837],[149.58,-36.078],[149.421,-36.221],[149.513,-36.412],[149.471,-36.504],[149.406,-36.549],[149.051,-36.399],[148.508,-35.783],[148.442,-35.898],[148.562,-36.099]],
          rivers: [
            [[149.0, -29.0], [144.0, -32.0], [141.0, -34.0], [139.0, -35.5]],
            [[146.0, -36.0], [142.0, -34.5]]
          ]
        },
        {
          id: "basin-baltic",
          tag: "BASIN-EUR-02",
          name: "Baltic Taiga & Boreal Peatland Catchment",
          biome: "temperate",
          biomeIcon: "🌲",
          biomeName: "Boreal Taiga & Peatland Sink",
          desc: "Glaciated catchment surrounded by continuous-cover boreal timber commons and coastal wind streams. Key node for timber prefabrication and district heating bio-reactors.",
          area: "1,700,000 km²",
          discharge: "15,000 m³/s",
          exergy: "Wind + Timber Commons",
          demarchy: "101 Citizens (Odd)",
          nodeName: "Nordic Bio-Mass Resilience Cluster",
          simParam: "baltic",
          gameParam: "temperate",
          center: [28.748, 59.112],
          zoomLevel: 3.8,
          polygon: [[8.523,56.692],[8.642,56.622],[8.54,56.576],[8.267,56.775],[8.252,56.698],[8.208,56.724],[8.589,57.124],[9.39,57.163],[9.957,57.601],[10.646,57.745],[10.425,57.581],[10.563,57.444],[10.549,57.226],[10.263,56.987],[10.367,56.663],[10.308,56.608],[10.491,56.516],[10.84,56.533],[10.963,56.442],[10.916,56.339],[10.719,56.142],[10.588,56.22],[10.513,56.091],[10.524,56.171],[10.341,56.197],[10.499,56.274],[10.356,56.266],[10.234,56.174],[10.238,56.145],[10.218,56.137],[10.283,56.018],[10.198,55.837],[10.088,55.884],[9.972,55.88],[9.97,55.859],[9.875,55.858],[10.058,55.825],[10.034,55.697],[9.563,55.704],[9.863,55.628],[9.704,55.521],[9.733,55.508],[10.323,55.624],[10.554,55.528],[10.521,55.466],[10.618,55.486],[10.566,55.521],[10.63,55.522],[10.587,55.609],[10.588,55.626],[10.624,55.62],[10.751,55.484],[10.672,55.447],[10.855,55.303],[10.808,55.177],[10.624,54.945],[10.512,55.003],[10.584,55.042],[10.22,55.096],[10.072,55.074],[10.163,55.13],[10.113,55.186],[9.976,55.13],[9.875,55.349],[9.784,55.363],[9.821,55.424],[9.594,55.52],[9.696,55.465],[9.596,55.418],[9.716,55.234],[9.647,55.174],[9.503,55.157],[9.553,55.072],[9.424,55.032],[9.59,55.045],[9.846,54.938],[9.638,55.042],[9.754,55.088],[10.076,54.879],[9.705,54.901],[9.729,54.833],[9.587,54.905],[9.425,54.828],[9.616,54.878],[9.844,54.759],[9.958,54.783],[10.042,54.688],[10.028,54.547],[9.842,54.468],[10.16,54.479],[10.15,54.326],[10.302,54.438],[10.695,54.308],[10.941,54.388],[11.128,54.395],[11.095,54.197],[10.755,54.053],[10.891,53.958],[11.185,54.016],[11.442,53.913],[11.478,53.962],[11.371,53.994],[11.5,54.001],[11.62,54.081],[11.509,54.038],[11.556,54.099],[12.119,54.184],[12.516,54.488],[13.054,54.461],[13.11,54.283],[13.426,54.174],[13.459,54.092],[13.816,54.178],[14.367,53.912],[14.498,53.966],[15.28,54.149],[16.102,54.275],[16.535,54.545],[17.952,54.833],[18.335,54.837],[18.781,54.658],[18.813,54.591],[18.426,54.787],[18.396,54.73],[18.567,54.455],[18.723,54.38],[19.298,54.363],[19.836,54.596],[19.978,54.963],[20.536,54.984],[21.02,55.364],[21.108,55.627],[20.97,56.341],[21.055,56.836],[21.375,57.006],[21.418,57.295],[21.693,57.566],[22.607,57.762],[22.601,57.622],[23.124,57.37],[23.26,57.092],[23.657,56.962],[24.4,57.248],[24.33,57.827],[24.479,58.077],[24.468,58.249],[24.584,58.313],[24.331,58.383],[24.121,58.225],[24.012,58.316],[23.753,58.333],[23.684,58.52],[23.501,58.564],[23.529,58.611],[23.487,58.689],[23.733,58.775],[23.443,58.762],[23.438,58.837],[23.53,58.815],[23.422,58.904],[23.424,58.945],[23.562,58.961],[23.404,59.024],[23.542,59.092],[23.508,59.234],[24.09,59.276],[24.034,59.391],[24.241,59.347],[24.174,59.397],[24.375,59.48],[24.794,59.446],[24.776,59.596],[24.917,59.501],[25.431,59.492],[25.546,59.529],[25.497,59.651],[25.681,59.567],[25.699,59.679],[25.816,59.566],[25.979,59.638],[26.952,59.438],[27.919,59.405],[28.079,59.523],[27.999,59.691],[28.097,59.792],[28.385,59.663],[28.468,59.828],[28.96,59.808],[29.13,59.988],[30.029,59.862],[30.25,59.917],[29.969,60.009],[29.873,60.162],[29.145,60.158],[28.797,60.358],[28.619,60.349],[28.445,60.546],[28.502,60.549],[28.569,60.48],[28.677,60.434],[28.711,60.438],[28.683,60.554],[28.554,60.603],[28.574,60.646],[28.607,60.612],[28.696,60.596],[28.687,60.738],[28.6,60.649],[28.547,60.68],[28.317,60.621],[28.244,60.508],[27.852,60.541],[27.855,60.476],[27.81,60.47],[27.751,60.58],[27.748,60.483],[27.583,60.507],[27.627,60.466],[27.21,60.508],[27.176,60.567],[26.884,60.483],[26.899,60.42],[26.447,60.492],[26.409,60.422],[26.51,60.362],[26.512,60.426],[26.663,60.421],[26.529,60.341],[26.429,60.341],[26.392,60.412],[26.25,60.446],[26.269,60.391],[26.176,60.421],[26.185,60.363],[26.074,60.433],[26.017,60.388],[26.103,60.349],[26.155,60.292],[26.134,60.274],[25.938,60.266],[25.917,60.353],[25.93,60.243],[25.79,60.234],[25.668,60.276],[25.633,60.322],[25.642,60.354],[25.453,60.224],[25.378,60.271],[25.243,60.254],[25.065,60.137],[24.845,60.209],[24.847,60.164],[24.725,60.108],[24.656,60.133],[24.62,60.051],[24.413,59.954],[24.388,59.979],[24.45,60.042],[24.371,60.026],[24.396,59.997],[24.346,59.983],[24.313,60.083],[24.207,60.024],[24.092,60.012],[24.024,60.042],[23.955,60.012],[24.017,59.971],[24.023,59.908],[23.834,59.891],[23.707,59.925],[23.711,59.887],[23.722,59.908],[23.754,59.912],[23.709,59.862],[23.562,59.917],[23.613,59.863],[23.479,59.833],[23.445,59.854],[23.417,59.854],[23.318,59.833],[23.363,59.886],[23.235,59.895],[23.224,59.89],[23.247,59.855],[23.292,59.843],[23.271,59.828],[23.208,59.837],[23.188,59.824],[23.094,59.834],[23.088,59.813],[22.925,59.82],[22.9,59.778],[22.918,59.841],[23.063,59.876],[23.096,59.957],[23.028,59.892],[23.007,59.909],[22.984,59.883],[22.871,59.884],[22.899,59.912],[22.81,60.02],[22.856,59.971],[22.909,59.995],[22.999,59.98],[23.02,59.991],[23.006,60.045],[23.116,60.03],[23.195,60.07],[23.004,60.062],[23.046,60.124],[22.867,60.188],[22.884,60.136],[22.784,60.078],[22.761,59.991],[22.704,59.997],[22.675,60.046],[22.634,60.008],[22.575,60.029],[22.468,60.012],[22.5,59.963],[22.517,60.0],[22.511,60.013],[22.655,59.982],[22.661,59.916],[22.535,59.942],[22.508,59.958],[22.475,59.896],[22.591,59.917],[22.628,59.891],[22.583,59.894],[22.583,59.863],[22.503,59.855],[22.507,59.826],[22.497,59.824],[22.48,59.834],[22.442,59.825],[22.467,59.812],[22.454,59.793],[22.386,59.774],[22.366,59.78],[22.383,59.845],[22.358,59.85],[22.349,59.871],[22.333,59.863],[22.359,59.801],[22.309,59.791],[22.304,59.865],[22.353,59.884],[22.374,59.862],[22.384,59.874],[22.329,59.95],[22.341,59.995],[22.392,60.003],[22.366,60.084],[22.546,60.161],[22.416,60.182],[22.497,60.245],[22.5,60.209],[22.546,60.203],[22.599,60.217],[22.459,60.266],[22.617,60.388],[22.395,60.233],[22.325,60.242],[22.216,60.187],[22.118,60.234],[22.095,60.321],[22.297,60.317],[22.326,60.387],[22.109,60.345],[22.116,60.387],[22.176,60.426],[21.993,60.42],[21.925,60.487],[22.011,60.466],[22.026,60.49],[21.872,60.55],[21.954,60.38],[22.054,60.355],[21.883,60.349],[22.042,60.321],[21.911,60.27],[21.888,60.276],[21.876,60.312],[21.947,60.318],[21.85,60.338],[21.783,60.426],[21.853,60.495],[21.695,60.47],[21.85,60.646],[21.683,60.592],[21.636,60.501],[21.482,60.479],[21.242,60.514],[21.266,60.676],[21.425,60.559],[21.571,60.526],[21.429,60.601],[21.433,60.608],[21.438,60.61],[21.43,60.637],[21.458,60.633],[21.45,60.649],[21.347,60.683],[21.392,60.736],[21.334,60.766],[21.4,60.781],[21.362,60.862],[21.216,60.912],[21.328,61.001],[21.445,60.912],[21.299,61.082],[21.499,61.076],[21.418,61.208],[21.608,61.225],[21.491,61.268],[21.575,61.35],[21.532,61.408],[21.459,61.426],[21.592,61.449],[21.459,61.508],[21.634,61.516],[21.492,61.583],[21.524,61.599],[21.634,61.559],[21.716,61.558],[21.559,61.658],[21.591,61.733],[21.441,61.933],[21.292,61.991],[21.316,62.149],[21.442,62.217],[21.326,62.241],[21.366,62.366],[21.25,62.383],[21.242,62.442],[21.176,62.418],[21.209,62.482],[21.126,62.476],[21.159,62.524],[21.109,62.549],[21.234,62.608],[21.074,62.676],[21.268,62.892],[21.416,62.876],[21.476,63.058],[21.692,63.05],[21.609,63.084],[21.592,63.117],[21.516,63.159],[21.551,63.266],[21.677,63.208],[21.991,63.258],[21.95,63.183],[21.993,63.158],[22.043,63.241],[22.183,63.233],[22.241,63.251],[22.285,63.309],[22.367,63.283],[22.383,63.349],[22.301,63.384],[22.291,63.408],[22.258,63.417],[22.258,63.424],[22.234,63.426],[22.199,63.457],[22.399,63.433],[22.291,63.51],[22.334,63.576],[22.41,63.474],[22.517,63.583],[22.426,63.599],[22.617,63.716],[22.846,63.65],[22.934,63.709],[22.882,63.801],[22.701,63.734],[22.751,63.784],[22.674,63.81],[22.701,63.842],[22.899,63.834],[22.816,63.885],[22.907,63.899],[23.007,63.774],[23.042,63.874],[23.115,63.858],[23.126,63.916],[23.416,63.934],[23.384,64.066],[23.616,64.043],[23.592,64.124],[23.726,64.185],[23.693,64.216],[24.375,64.542],[24.374,64.607],[24.393,64.624],[24.408,64.626],[24.408,64.633],[24.416,64.634],[24.408,64.665],[24.566,64.726],[24.559,64.824],[25.093,64.926],[25.341,64.834],[25.401,64.899],[25.217,65.008],[25.491,64.959],[25.374,65.108],[25.234,65.126],[25.334,65.259],[25.241,65.326],[25.334,65.351],[25.266,65.384],[25.366,65.417],[25.324,65.483],[25.208,65.558],[25.118,65.549],[25.049,65.624],[24.891,65.666],[24.668,65.633],[24.659,65.699],[24.524,65.766],[24.468,65.749],[24.5,65.783],[24.034,65.826],[23.801,65.776],[23.724,65.842],[23.582,65.783],[23.468,65.851],[23.41,65.766],[23.059,65.884],[23.241,65.757],[23.134,65.758],[23.093,65.699],[22.674,65.908],[22.691,65.759],[22.616,65.808],[22.509,65.783],[22.458,65.866],[22.35,65.867],[22.349,65.742],[22.208,65.75],[22.243,65.608],[22.324,65.658],[22.399,65.541],[22.216,65.574],[22.374,65.491],[22.066,65.616],[22.174,65.534],[22.076,65.524],[22.074,65.508],[21.858,65.542],[21.849,65.524],[21.899,65.524],[22.024,65.466],[21.999,65.408],[21.932,65.451],[21.442,65.391],[21.501,65.316],[21.641,65.333],[21.64,65.233],[21.324,65.374],[21.25,65.342],[21.591,65.142],[21.234,64.949],[21.158,64.817],[21.058,64.867],[21.008,64.842],[21.282,64.774],[21.224,64.74],[21.291,64.684],[21.157,64.716],[21.108,64.683],[21.474,64.583],[21.557,64.526],[21.451,64.549],[21.418,64.508],[21.616,64.443],[20.975,64.158],[20.908,63.984],[20.674,63.791],[20.558,63.807],[20.583,63.751],[20.549,63.733],[20.509,63.832],[20.408,63.674],[20.317,63.783],[20.324,63.658],[20.026,63.666],[19.674,63.433],[19.451,63.574],[19.516,63.492],[19.275,63.467],[19.266,63.333],[19.034,63.266],[19.049,63.191],[18.892,63.3],[18.726,63.291],[18.826,63.241],[18.909,63.257],[18.765,63.183],[18.742,63.184],[18.716,63.21],[18.766,63.241],[18.693,63.258],[18.734,63.167],[18.534,63.158],[18.482,63.033],[18.226,63.016],[18.466,63.008],[18.549,62.991],[18.55,62.967],[18.416,62.974],[18.517,62.926],[18.357,62.833],[18.251,62.899],[18.217,62.834],[18.283,62.826],[18.132,62.767],[17.993,62.809],[18.165,62.808],[18.066,62.858],[17.926,62.826],[17.934,62.915],[17.783,63.067],[17.701,62.992],[17.841,62.941],[18.001,62.715],[17.99,62.649],[17.867,62.675],[17.951,62.649],[17.899,62.518],[17.693,62.491],[17.749,62.391],[17.558,62.442],[17.516,62.499],[17.441,62.549],[17.349,62.491],[17.392,62.308],[17.667,62.232],[17.508,62.224],[17.466,62.001],[17.317,61.854],[17.416,61.816],[17.401,61.716],[17.517,61.707],[17.491,61.616],[17.34,61.717],[17.117,61.717],[17.258,61.659],[17.165,61.624],[17.101,61.641],[17.141,61.584],[17.059,61.574],[17.101,61.559],[17.217,61.549],[17.067,61.542],[17.226,61.44],[17.101,61.393],[17.267,61.307],[17.125,61.3],[17.217,61.232],[17.142,61.208],[17.16,61.008],[17.242,61.016],[17.147,60.942],[17.346,60.876],[17.259,60.808],[17.357,60.751],[17.229,60.688],[17.446,60.633],[17.622,60.649],[17.646,60.61],[17.596,60.585],[17.683,60.504],[18.016,60.595],[18.029,60.535],[17.991,60.509],[18.283,60.378],[18.242,60.333],[18.444,60.345],[18.612,60.253],[18.45,60.196],[18.588,60.054],[18.599,60.146],[18.771,60.05],[18.767,60.107],[18.846,60.111],[18.914,59.95],[19.088,59.878],[19.06,59.805],[18.992,59.85],[18.997,59.771],[19.091,59.748],[19.025,59.699],[18.891,59.698],[18.901,59.672],[18.963,59.658],[18.985,59.621],[18.922,59.616],[18.89,59.571],[18.865,59.566],[18.834,59.572],[18.846,59.583],[18.763,59.57],[18.811,59.576],[18.867,59.506],[18.816,59.501],[18.796,59.542],[18.607,59.484],[18.613,59.466],[18.671,59.492],[18.696,59.475],[18.752,59.48],[18.712,59.484],[18.791,59.497],[18.793,59.508],[18.821,59.487],[18.87,59.496],[18.808,59.47],[18.809,59.43],[18.779,59.463],[18.709,59.441],[18.775,59.428],[18.709,59.407],[18.751,59.336],[18.708,59.29],[18.712,59.276],[18.595,59.241],[18.607,59.216],[18.56,59.208],[18.495,59.212],[18.471,59.232],[18.445,59.233],[18.433,59.238],[18.432,59.241],[18.423,59.242],[18.408,59.254],[18.413,59.23],[18.474,59.212],[18.476,59.192],[18.488,59.188],[18.483,59.155],[18.429,59.133],[18.463,59.116],[18.533,59.116],[18.533,59.1],[18.49,59.104],[18.429,59.039],[18.442,59.014],[18.397,59.004],[18.401,58.98],[18.45,58.959],[18.097,58.851],[18.074,58.863],[18.088,58.899],[18.176,58.949],[18.382,58.993],[18.317,59.058],[18.426,59.102],[18.355,59.097],[18.405,59.111],[18.391,59.124],[18.417,59.128],[18.391,59.138],[18.374,59.117],[18.322,59.121],[18.255,59.053],[18.191,59.063],[18.221,59.096],[18.067,59.049],[18.233,59.023],[18.19,58.976],[18.044,58.958],[18.029,58.92],[17.981,58.933],[17.99,58.879],[17.925,58.865],[17.933,58.801],[17.855,58.809],[17.866,58.737],[17.788,58.796],[17.816,58.817],[17.834,58.895],[17.795,58.862],[17.73,58.926],[17.754,58.993],[17.741,59.058],[17.707,59.059],[17.695,59.038],[17.726,58.976],[17.708,58.961],[17.699,58.891],[17.642,58.901],[17.636,58.946],[17.591,58.923],[17.642,58.893],[17.621,58.855],[17.666,58.849],[17.612,58.84],[17.707,58.797],[17.479,58.871],[17.542,58.804],[17.488,58.771],[17.542,58.738],[17.501,58.724],[17.497,58.713],[17.519,58.712],[17.528,58.699],[17.488,58.7],[17.482,58.674],[17.432,58.729],[17.382,58.725],[17.367,58.733],[17.36,58.753],[17.314,58.754],[17.281,58.691],[17.219,58.726],[17.197,58.704],[17.113,58.733],[17.176,58.633],[16.887,58.604],[16.858,58.608],[16.858,58.616],[16.596,58.633],[16.887,58.512],[16.909,58.563],[16.959,58.549],[16.954,58.529],[16.929,58.522],[16.972,58.504],[17.03,58.515],[16.992,58.479],[16.872,58.47],[16.884,58.459],[16.793,58.442],[16.788,58.425],[16.908,58.428],[16.891,58.42],[16.924,58.401],[16.909,58.394],[16.895,58.347],[16.883,58.345],[16.938,58.333],[16.916,58.313],[16.838,58.317],[16.945,58.292],[16.916,58.238],[16.984,58.243],[16.954,58.262],[16.975,58.284],[16.992,58.263],[17.041,58.276],[17.071,58.266],[16.921,58.216],[16.944,58.163],[16.829,58.158],[16.88,58.132],[16.834,58.078],[16.75,58.096],[16.829,58.052],[16.75,58.049],[16.825,57.996],[16.842,57.961],[16.783,57.938],[16.834,57.884],[16.8,57.896],[16.737,57.847],[16.792,57.828],[16.792,57.792],[16.726,57.816],[16.717,57.73],[16.778,57.716],[16.753,57.662],[16.637,57.636],[16.663,57.613],[16.714,57.638],[16.749,57.624],[16.679,57.558],[16.726,57.507],[16.728,57.438],[16.653,57.372],[16.566,57.374],[16.592,57.318],[16.467,57.192],[16.582,57.029],[16.439,56.988],[16.476,56.899],[16.445,56.891],[16.458,56.876],[16.42,56.826],[16.442,56.814],[16.412,56.785],[16.483,56.772],[16.375,56.75],[16.377,56.655],[16.251,56.632],[16.215,56.524],[16.188,56.528],[16.179,56.485],[16.146,56.479],[16.142,56.443],[16.097,56.411],[16.048,56.237],[15.846,56.07],[15.788,56.095],[15.796,56.075],[15.774,56.045],[15.584,56.105],[15.746,56.144],[15.609,56.171],[15.587,56.145],[15.582,56.2],[15.544,56.162],[15.458,56.153],[15.517,56.094],[15.492,56.087],[15.421,56.113],[15.45,56.123],[15.438,56.146],[15.298,56.126],[15.304,56.171],[15.246,56.145],[15.188,56.155],[15.167,56.137],[15.029,56.175],[14.983,56.125],[14.949,56.159],[14.846,56.133],[14.7,56.163],[14.769,56.017],[14.538,56.059],[14.238,55.854],[14.2,55.721],[14.362,55.548],[14.175,55.374],[12.804,55.376],[12.949,55.421],[12.967,55.455],[12.887,55.564],[13.054,55.69],[12.901,55.751],[12.916,55.827],[12.445,56.303],[12.808,56.234],[12.618,56.425],[12.879,56.438],[12.942,56.579],[12.345,56.932],[12.188,57.113],[12.18,57.131],[12.213,57.129],[12.22,57.154],[12.209,57.187],[12.143,57.187],[12.213,57.221],[12.092,57.235],[12.162,57.289],[12.149,57.333],[12.064,57.333],[12.121,57.394],[12.091,57.396],[12.08,57.391],[12.074,57.38],[12.062,57.374],[12.045,57.385],[12.109,57.432],[12.064,57.462],[12.008,57.338],[11.934,57.342],[11.883,57.437],[11.912,57.46],[11.917,57.553],[11.906,57.555],[11.9,57.558],[11.899,57.562],[11.896,57.563],[11.891,57.584],[11.921,57.621],[11.838,57.625],[11.867,57.688],[11.695,57.697],[11.712,57.736],[11.821,57.792],[11.721,57.78],[11.658,57.858],[11.541,57.854],[11.589,57.917],[11.671,57.913],[11.705,57.895],[11.754,57.916],[11.483,57.92],[11.541,57.951],[11.521,58.003],[11.441,58.013],[11.478,58.016],[11.504,58.054],[11.421,58.068],[11.467,58.082],[11.421,58.084],[11.434,58.103],[11.401,58.113],[11.404,58.124],[11.382,58.141],[11.367,58.127],[11.374,58.108],[11.342,58.105],[11.346,58.14],[11.638,58.391],[11.378,58.212],[11.363,58.249],[11.394,58.246],[11.437,58.293],[11.4,58.346],[11.325,58.32],[11.317,58.361],[11.209,58.354],[11.23,58.445],[11.283,58.446],[11.287,58.49],[11.221,58.53],[11.242,58.557],[11.199,58.575],[11.229,58.64],[11.179,58.694],[11.217,58.707],[11.13,58.763],[11.138,58.808],[11.196,58.825],[11.129,58.83],[11.159,58.861],[11.114,58.871],[11.095,58.905],[11.124,58.937],[11.083,58.963],[11.115,58.963],[11.091,58.987],[11.184,59.078],[11.27,59.108],[11.329,59.196],[11.46,59.184],[11.612,59.315],[11.624,59.433],[11.308,59.771],[11.3,59.896],[11.408,59.883],[11.396,59.97],[11.505,60.063],[11.661,60.041],[11.68,60.124],[12.24,60.138],[12.193,60.225],[12.404,60.288],[12.221,60.557],[12.671,60.647],[12.629,60.796],[12.418,60.821],[12.363,60.963],[11.98,61.159],[12.12,61.243],[12.083,61.363],[11.944,61.376],[11.628,61.729],[11.471,61.696],[11.451,61.858],[11.53,61.909],[11.254,62.125],[11.305,62.402],[11.537,62.28],[11.463,62.488],[11.53,62.563],[11.662,62.513],[11.883,62.601],[12.102,62.509],[12.158,62.554],[12.071,62.671],[12.192,62.683],[12.038,62.838],[12.275,62.783],[12.487,62.863],[11.92,63.23],[12.183,63.371],[12.117,63.575],[12.329,63.613],[12.313,63.725],[12.645,63.888],[12.463,63.913],[12.513,64.117],[13.312,64.246],[13.225,64.339],[13.306,64.383],[14.004,64.326],[13.837,64.47],[13.446,64.517],[13.467,64.616],[13.663,64.692],[13.238,64.838],[13.414,65.016],[14.112,64.946],[14.063,65.196],[14.456,65.233],[14.562,65.363],[15.653,65.309],[15.6,65.429],[14.46,65.496],[14.512,65.62],[14.304,65.629],[14.288,65.741],[14.653,65.776],[14.508,65.858],[14.704,65.946],[14.308,66.0],[14.362,66.094],[14.23,66.113],[14.233,66.179],[14.373,66.249],[15.027,66.075],[15.433,66.37],[15.649,66.338],[15.691,66.424],[15.455,66.433],[15.434,66.512],[15.695,66.622],[15.685,66.688],[15.946,66.696],[16.012,66.769],[15.921,66.861],[16.2,66.983],[16.179,67.129],[16.288,67.15],[15.979,67.358],[16.312,67.522],[16.371,67.657],[16.288,67.7],[16.582,67.645],[16.733,67.904],[16.638,67.97],[16.966,68.084],[17.013,68.233],[17.907,67.951],[18.163,68.121],[18.047,68.312],[18.236,68.304],[18.067,68.409],[18.067,68.542],[18.375,68.608],[18.583,68.512],[18.966,68.555],[18.825,68.735],[18.896,68.808],[19.146,68.792],[19.281,68.659],[19.668,68.562],[20.186,68.634],[20.237,68.744],[20.142,68.75],[20.129,68.854],[20.392,68.863],[20.126,69.006],[20.388,69.025],[20.196,69.15],[20.269,69.23],[21.575,68.938],[21.596,68.821],[22.006,68.696],[22.379,68.813],[22.441,68.712],[23.273,68.638],[23.538,68.683],[23.663,68.837],[23.996,68.85],[24.217,68.717],[24.771,68.65],[24.875,68.542],[24.804,68.45],[25.196,68.254],[26.774,68.321],[27.296,68.196],[27.513,68.292],[27.641,68.204],[28.05,68.283],[28.417,68.179],[28.363,68.06],[28.433,68.042],[29.221,68.071],[29.654,67.821],[29.592,67.7],[30.358,67.528],[30.342,67.367],[30.754,67.148],[30.213,67.154],[30.246,67.092],[29.97,66.921],[29.788,66.912],[29.393,66.67],[29.088,66.875],[28.945,66.688],[28.771,66.708],[28.895,66.534],[28.567,66.388],[28.654,66.283],[28.45,66.2],[27.983,66.179],[27.61,66.291],[27.601,66.222],[27.87,66.111],[27.817,65.975],[28.913,66.0],[29.112,65.883],[29.858,65.824],[29.721,65.708],[29.422,65.703],[29.795,65.558],[29.764,65.474],[29.958,65.344],[29.816,65.122],[29.87,65.063],[29.6,65.054],[29.58,64.859],[29.707,64.787],[30.138,64.817],[30.104,64.681],[30.267,64.592],[30.488,64.621],[30.438,64.488],[30.661,64.404],[30.679,64.312],[31.383,64.12],[31.463,63.743],[31.811,63.655],[31.968,63.412],[32.281,63.366],[32.712,63.12],[32.764,62.821],[32.919,62.763],[33.142,62.967],[33.416,62.904],[33.661,62.966],[33.909,62.837],[33.863,62.936],[33.995,62.931],[33.954,63.088],[34.045,63.083],[34.05,63.167],[34.807,62.949],[34.848,62.863],[35.188,62.825],[35.338,62.967],[35.664,62.833],[35.801,62.88],[35.928,62.828],[35.984,62.676],[36.248,62.683],[36.419,62.546],[36.989,62.655],[37.104,62.592],[37.079,62.679],[37.341,62.753],[37.296,62.5],[37.046,62.366],[37.12,62.222],[36.909,62.081],[37.676,61.858],[37.979,61.908],[37.862,61.699],[37.967,61.617],[37.883,61.554],[37.967,61.388],[37.708,61.392],[37.544,61.541],[37.305,61.507],[37.526,61.338],[37.388,61.063],[37.188,61.065],[37.279,60.991],[37.242,60.888],[37.053,60.776],[36.773,60.783],[36.707,60.667],[36.483,60.704],[36.486,60.546],[36.104,60.571],[36.129,60.496],[35.938,60.417],[35.29,60.391],[35.017,60.246],[35.008,60.055],[34.783,59.983],[34.887,59.83],[34.745,59.679],[34.579,59.67],[34.624,59.543],[34.3,59.388],[34.163,59.445],[34.179,59.172],[33.717,59.067],[33.737,58.931],[33.6,58.896],[33.892,58.738],[34.183,58.771],[34.467,58.683],[34.616,58.762],[34.79,58.417],[35.196,58.333],[35.021,58.198],[35.232,57.913],[34.908,57.829],[34.813,57.88],[34.821,58.0],[34.688,57.979],[34.671,57.823],[34.804,57.836],[34.879,57.696],[34.688,57.696],[34.374,57.28],[34.03,57.334],[33.881,57.258],[33.842,57.209],[34.02,57.142],[33.79,57.0],[33.376,57.217],[33.463,57.258],[33.35,57.492],[32.985,57.6],[32.937,57.434],[32.775,57.421],[32.746,57.293],[31.985,57.067],[32.01,56.971],[32.57,56.887],[32.53,56.48],[32.798,56.408],[33.004,56.513],[33.172,56.313],[33.504,56.3],[33.393,56.213],[33.621,56.188],[33.697,56.013],[33.878,56.008],[33.858,55.863],[33.563,55.875],[33.558,55.788],[33.383,55.775],[33.274,55.609],[32.906,55.72],[32.65,55.479],[32.376,55.504],[32.232,55.22],[32.025,55.242],[32.183,55.133],[32.021,55.015],[32.078,54.858],[31.903,54.93],[31.783,54.829],[31.443,54.804],[31.387,54.834],[31.495,54.924],[31.216,55.042],[30.967,54.879],[30.733,54.925],[30.788,54.833],[30.719,54.763],[30.004,54.725],[30.003,54.618],[29.699,54.467],[29.384,54.584],[29.208,54.504],[29.245,54.405],[29.083,54.379],[28.923,54.579],[28.685,54.58],[28.676,54.686],[28.513,54.692],[28.434,54.808],[28.588,54.933],[28.296,54.881],[28.4,55.121],[28.205,55.138],[28.163,55.05],[27.845,55.126],[27.587,54.753],[27.957,54.737],[27.888,54.604],[27.98,54.545],[27.908,54.5],[27.979,54.363],[27.714,54.32],[27.379,54.063],[27.148,54.058],[27.208,53.95],[27.092,53.858],[27.459,53.713],[27.495,53.209],[26.576,53.167],[26.521,53.058],[26.4,53.071],[26.388,52.929],[26.092,52.788],[26.154,52.723],[26.078,52.646],[25.905,52.583],[25.277,52.651],[25.058,52.783],[24.898,52.73],[24.754,52.838],[24.393,52.828],[24.291,52.697],[24.363,52.609],[24.862,52.331],[24.896,52.067],[24.808,52.042],[24.87,51.959],[24.524,51.704],[23.789,51.441],[23.721,51.325],[24.092,51.3],[24.175,51.158],[24.308,51.15],[24.3,50.917],[24.838,50.729],[24.846,50.575],[24.597,50.458],[24.637,50.306],[24.541,50.176],[24.594,50.063],[25.157,49.825],[25.053,49.73],[24.835,49.795],[24.294,49.671],[23.846,49.988],[23.564,50.062],[23.662,49.717],[23.21,49.704],[22.547,49.483],[22.713,49.342],[22.688,49.271],[22.888,49.171],[22.904,49.004],[22.052,49.217],[21.844,49.391],[21.329,49.467],[21.05,49.425],[21.1,49.373],[20.988,49.329],[21.0,49.233],[20.1,48.996],[20.049,49.195],[19.763,49.204],[19.829,49.544],[19.625,49.621],[19.264,49.533],[19.191,49.409],[18.981,49.396],[18.919,49.558],[18.542,49.5],[18.447,49.391],[18.304,49.492],[17.801,49.554],[17.646,49.675],[17.521,49.608],[17.492,49.874],[17.154,49.988],[17.221,50.104],[16.978,50.246],[16.625,50.117],[16.144,50.679],[15.891,50.658],[15.82,50.753],[15.279,50.892],[15.146,50.815],[15.233,50.713],[15.058,50.695],[14.539,50.854],[14.458,50.967],[14.908,51.096],[14.988,51.28],[14.916,51.416],[14.726,51.42],[14.542,51.581],[14.679,51.625],[14.48,51.772],[14.583,51.869],[14.434,51.918],[14.555,52.13],[14.438,52.222],[14.424,52.383],[14.215,52.495],[14.064,52.459],[14.016,52.603],[13.848,52.695],[13.488,52.713],[13.484,52.876],[13.674,52.934],[13.717,53.099],[13.632,53.199],[13.372,53.199],[13.378,53.384],[13.181,53.342],[12.964,53.43],[12.933,53.538],[12.811,53.479],[12.53,53.634],[12.467,53.55],[11.842,53.472],[11.505,53.588],[11.525,53.813],[11.308,53.783],[11.227,53.638],[10.976,53.745],[10.721,53.554],[10.448,53.646],[10.452,53.716],[10.281,53.687],[10.192,53.829],[9.424,53.787],[8.897,53.942],[8.816,54.022],[8.963,54.037],[8.982,54.063],[8.805,54.171],[8.842,54.276],[8.666,54.266],[8.592,54.289],[8.58,54.319],[8.671,54.358],[8.615,54.391],[8.89,54.413],[9.004,54.499],[8.805,54.467],[8.88,54.593],[8.595,54.883],[8.404,54.845],[8.339,54.876],[8.28,54.751],[8.292,54.902],[8.401,55.058],[8.467,55.043],[8.375,54.897],[8.628,54.901],[8.671,55.332],[8.298,55.591],[8.295,55.474],[8.076,55.555],[8.175,55.764],[8.113,56.527],[8.212,56.709],[8.301,56.554],[8.666,56.583],[8.587,56.501],[8.727,56.48],[8.676,56.625],[9.046,56.851],[9.18,56.705],[9.059,56.628],[9.059,56.559],[9.151,56.658],[9.294,56.617],[9.277,56.546],[9.367,56.538],[9.284,56.564],[9.325,56.656],[9.298,56.695],[9.159,56.672],[9.242,56.751],[9.162,56.892],[9.286,57.0],[9.125,57.038],[8.672,56.949],[8.474,56.786],[8.483,56.721],[8.546,56.706],[8.523,56.692]],
          rivers: [
            [[24.0, 66.0], [21.5, 62.0]],
            [[28.0, 58.0], [24.0, 57.0]]
          ]
        },
        Object.assign({
          id: "basin-elbe",
          tag: "BASIN-EUR-03",
          name: "Elbe & Central European Lowland",
          biome: "temperate",
          biomeIcon: "🌾",
          biomeName: "Central European Lowland & River Corridor",
          desc: "Drains Czechia and eastern Germany to the North Sea past Dresden, Magdeburg and Hamburg. Berlin sits in its Havel-Spree sub-catchment. Dense courtyard-block cities with a cold, dark winter: the hardest test for rooftop solar. Boundary: HydroBASINS (WWF / HydroSHEDS), upstream of the Hamburg estuary.",
          area: "≈148,000 km²",
          discharge: "≈860 m³/s",
          exergy: "Rooftop Solar + Biomass",
          demarchy: "101 Citizens (Odd)",
          nodeName: "Elbe Courtyard-Block Audit",
          simParam: "baltic",
          gameParam: "temperate",
          zoomLevel: 4.8
        }, __ELBE_BASIN_JSON__),
        __ADDITIONAL_BASINS_LIST__
      ];

      // Convert all watershed polygons & rivers into precalculated Web Mercator pixels
      WATERSHEDS.forEach(b => {
        b.centerPx = toWorldPx(b.center[0], b.center[1]);
        b.polygonPx = b.polygon.map(([lon, lat]) => toWorldPx(lon, lat));
        b.riversPx = b.rivers.map(r => r.map(([lon, lat]) => toWorldPx(lon, lat)));
      });

      // 2. Real Earth Satellite Map Assets (Reused from sim/)
      const earthImgLow = new Image();
      earthImgLow.src = "./assets/map/world_low.webp";
      let currentEarthImg = earthImgLow;

      const earthImgHigh = new Image();
      earthImgHigh.src = "./assets/map/world_high.webp";
      earthImgHigh.onload = () => {
        currentEarthImg = earthImgHigh;
      };

      // 3. Canvas 2D Engine State & Camera
      const canvas = document.getElementById("watershedCanvas");
      if (!canvas) return;
      const ctx = canvas.getContext("2d");

      let width = canvas.width;
      let height = canvas.height;
      let hoveredBasin = null;
      let selectedBasin = WATERSHEDS[0]; // Po Valley default
      let activeFilter = "all";
      let particles = [];

      const worldCenter = [MAP_SIZE / 2.0, MAP_SIZE / 2.0]; // Longitude 0° & Latitude 0° (Equator) - perfect planetary balance
      const camera = { x: worldCenter[0], y: worldCenter[1], zoom: 1.0 };
      const targetCamera = { x: worldCenter[0], y: worldCenter[1], zoom: 1.0 };
      let zoomMode = "WORLD"; // 'WORLD' or 'REGION'

      function getBaseScale() {
        // Fits world width across canvas (zero duplication) while showing all inhabited continents
        return Math.max(width / MAP_SIZE, (height / MAP_SIZE) * 1.15);
      }

      function getScale() {
        return getBaseScale() * camera.zoom;
      }

      function worldToScreen(wx, wy) {
        const scale = getScale();
        const sx = width / 2.0 + (wx - camera.x) * scale;
        const sy = height / 2.0 + (wy - camera.y) * scale;
        return [sx, sy];
      }

      function screenToWorld(sx, sy) {
        const scale = getScale();
        const wx = camera.x + (sx - width / 2.0) / scale;
        const wy = camera.y + (sy - height / 2.0) / scale;
        return [wx, wy];
      }

      function resizeCanvas() {
        const rect = canvas.getBoundingClientRect();
        const dpr = window.devicePixelRatio || 1;
        width = rect.width || 900;
        height = rect.height || 500;
        canvas.width = Math.round(width * dpr);
        canvas.height = Math.round(height * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      }

      // Initialize flow particles along river arteries in world pixels
      function initParticles() {
        particles = [];
        WATERSHEDS.forEach((b) => {
          b.riversPx.forEach((river) => {
            const count = Math.max(2, Math.floor(river.length * 1.5));
            for (let i = 0; i < count; i++) {
              particles.push({
                basinId: b.id,
                river: river,
                progress: Math.random(),
                speed: 0.003 + Math.random() * 0.005,
                color: b.biome === 'rainforest' ? '#10b981' : (b.biome === 'arid' ? '#f59e0b' : '#06b6d4')
              });
            }
          });
        });
      }

      // Point in polygon test (executed in world pixel space)
      function isPointInPoly(pt, poly) {
        const [x, y] = pt;
        let inside = false;
        for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
          const xi = poly[i][0], yi = poly[i][1];
          const xj = poly[j][0], yj = poly[j][1];
          const intersect = ((yi > y) !== (yj > y)) && (x < (xj - xi) * (y - yi) / (yj - yi) + xi);
          if (intersect) inside = !inside;
        }
        return inside;
      }

      // Urban Blocks Benchmark Dataset (Milestone 1.1 & 1.4)
      const URBAN_BLOCKS = __URBAN_BLOCKS_JSON__;
      const MODEL_ASSUMPTIONS = __MODEL_ASSUMPTIONS_JSON__;
      const MODEL_ATTRIBUTION = __MODEL_ATTRIBUTION_JSON__;

      // Pre-calculate Web Mercator projection coordinates for Urban Blocks
      URBAN_BLOCKS.forEach(block => {
        block.centerPx = toWorldPx(block.center[0], block.center[1]);
        block.polygonsPx = block.polygons.map(poly => poly.map(pt => toWorldPx(pt[0], pt[1])));
      });

      // Inspector HUD State
      let currentBlock = null;
      let currentTrack = "A"; // "A": Debt Extraction, "B": O.N.E. Usufruct
      let activeAnimations = {};

      // Dynamic numeric counter roll-up with easing (ease-out cubic)
      function animateNumericValue(elementId, targetVal, prefix = "", suffix = "", duration = 800) {
        const el = document.getElementById(elementId);
        if (!el) return;
        if (activeAnimations[elementId]) {
          cancelAnimationFrame(activeAnimations[elementId]);
        }
        const startTime = performance.now();
        const startVal = 0;

        function step(now) {
          const elapsed = now - startTime;
          const progress = Math.min(elapsed / duration, 1.0);
          const ease = 1 - Math.pow(1 - progress, 3);
          const current = startVal + (targetVal - startVal) * ease;

          let formatted;
          if (Number.isInteger(targetVal)) {
            formatted = Math.round(current).toLocaleString();
          } else {
            formatted = current.toFixed(1);
          }
          el.textContent = `${prefix}${formatted}${suffix}`;

          if (progress < 1.0) {
            activeAnimations[elementId] = requestAnimationFrame(step);
          } else {
            delete activeAnimations[elementId];
          }
        }
        activeAnimations[elementId] = requestAnimationFrame(step);
      }

      let activeLastBlock = null;
      let urbanMix = 0.0; // 0.0 = Satellite World/Region, 1.0 = Tactical Urban Orthophoto
      let targetUrbanMix = 0.0;

      // Single Unified Location Scope Selector: World, Basin, City
      function populateScopeSelectors() {
        const selBasin = document.getElementById("selScopeBasin");
        const selCity = document.getElementById("selScopeCity");
        if (!selBasin || !selCity) return;

        selBasin.innerHTML = '<option value="">-- Select River Basin (14) --</option>';
        WATERSHEDS.forEach(b => {
          const opt = document.createElement("option");
          opt.value = b.id;
          opt.textContent = b.name;
          selBasin.appendChild(opt);
        });

        selCity.innerHTML = '<option value="">-- Select City Block (8) --</option>';
        URBAN_BLOCKS.forEach(c => {
          const opt = document.createElement("option");
          opt.value = c.id;
          opt.textContent = `${c.flag ? c.flag + ' ' : ''}${c.name}`;
          selCity.appendChild(opt);
        });

        const btnWorld = document.getElementById("btnScopeWorld");
        if (btnWorld) {
          btnWorld.addEventListener("click", () => setViewWorld());
        }

        selBasin.addEventListener("change", (e) => {
          if (!e.target.value) {
            setViewWorld();
          } else {
            const basin = WATERSHEDS.find(b => b.id === e.target.value);
            if (basin) setViewRegion(basin);
          }
        });

        selCity.addEventListener("change", (e) => {
          if (!e.target.value) {
            setBasinOverview();
          } else {
            setUrbanBlock(e.target.value);
          }
        });

        const btnIn = document.getElementById("btnZoomIn");
        const btnOut = document.getElementById("btnZoomOut");

        if (btnIn) {
          btnIn.addEventListener("click", () => {
            if (zoomMode === "WORLD") {
              setViewRegion(selectedBasin || WATERSHEDS[0]);
            } else if (zoomMode === "REGION") {
              const cityInBasin = URBAN_BLOCKS.find(b => b.basinId === (selectedBasin ? selectedBasin.id : "")) || URBAN_BLOCKS[0];
              setUrbanBlock(cityInBasin.id);
            }
          });
        }

        if (btnOut) {
          btnOut.addEventListener("click", () => {
            if (zoomMode === "URBAN") {
              setBasinOverview();
            } else if (zoomMode === "REGION") {
              setViewWorld();
            }
          });
        }
      }

      function setViewWorld() {
        zoomMode = "WORLD";
        currentBlock = null;
        targetUrbanMix = 0.0;
        targetCamera.x = worldCenter[0];
        targetCamera.y = worldCenter[1];
        targetCamera.zoom = 1.0;
        updateHUD(selectedBasin || WATERSHEDS[0]);
        updateZoomState();
      }

      function setViewRegion(b) {
        if (!b) return;
        zoomMode = "REGION";
        selectedBasin = b;
        currentBlock = null;
        targetUrbanMix = 0.0;
        targetCamera.x = b.centerPx[0];
        targetCamera.y = b.centerPx[1];
        targetCamera.zoom = b.zoomLevel || 3.8;
        updateHUD(b);
        updateZoomState();
      }

      function setBasinOverview() {
        zoomMode = "REGION";
        currentBlock = null;
        targetUrbanMix = 0.0;
        if (selectedBasin) {
          targetCamera.x = selectedBasin.centerPx[0];
          targetCamera.y = selectedBasin.centerPx[1];
          targetCamera.zoom = selectedBasin.zoomLevel || 3.8;
        }
        updateHUD(selectedBasin);
        updateZoomState();
      }

      function setUrbanBlock(blockId) {
        const blk = URBAN_BLOCKS.find(x => x.id === blockId);
        if (!blk) return;
        zoomMode = "URBAN";
        currentBlock = blk;
        activeLastBlock = blk;
        targetUrbanMix = 1.0;

        const parentBasin = WATERSHEDS.find(b => b.id === blk.basinId);
        if (parentBasin) selectedBasin = parentBasin;

        targetCamera.x = blk.centerPx[0];
        targetCamera.y = blk.centerPx[1];
        targetCamera.zoom = 8.5;

        updateHUD();
        updateZoomState();
      }

      // Synchronizes the On-Map Zoom HUD: [-] Zoom Info [+] and the Single Scope Selector
      function updateZoomState() {
        const infoTitle = document.getElementById("weZoomTitle");
        const btnIn = document.getElementById("btnZoomIn");
        const btnOut = document.getElementById("btnZoomOut");
        const statusBadge = document.getElementById("weScopeStatus");

        const btnWorld = document.getElementById("btnScopeWorld");
        const selBasin = document.getElementById("selScopeBasin");
        const selCity = document.getElementById("selScopeCity");

        if (zoomMode === "URBAN" && currentBlock) {
          if (infoTitle) infoTitle.textContent = `${currentBlock.name.split('—')[0].trim().toUpperCase()} (32x)`;
          if (btnIn) btnIn.disabled = true;
          if (btnOut) btnOut.disabled = false;
          if (statusBadge) statusBadge.textContent = `🎯 Tactical Rooftop Audit`;
          if (btnWorld) btnWorld.classList.remove("active");
          if (selCity) selCity.value = currentBlock.id;
          if (selBasin && currentBlock.basinId) selBasin.value = currentBlock.basinId;
        } else if (zoomMode === "REGION" && selectedBasin) {
          if (infoTitle) infoTitle.textContent = `BASIN: ${selectedBasin.name.split('&')[0].trim().toUpperCase()}`;
          if (btnIn) btnIn.disabled = false;
          if (btnOut) btnOut.disabled = false;
          if (statusBadge) statusBadge.textContent = `🏞️ Sovereign Catchment Focus`;
          if (btnWorld) btnWorld.classList.remove("active");
          if (selBasin) selBasin.value = selectedBasin.id;
          if (selCity) selCity.value = "";
        } else {
          zoomMode = "WORLD";
          if (infoTitle) infoTitle.textContent = "WORLD VIEW (1x)";
          if (btnIn) btnIn.disabled = false;
          if (btnOut) btnOut.disabled = true;
          if (statusBadge) statusBadge.textContent = `🌐 Planetary Satellite View`;
          if (btnWorld) btnWorld.classList.add("active");
          if (selBasin) selBasin.value = "";
          if (selCity) selCity.value = "";
        }
      }

      // Update Inspector HUD Panel & Dual Launch Buttons (Human & Crystal Clear)
      function updateHUD(b = selectedBasin) {
        const bSafe = b || selectedBasin || WATERSHEDS[0];
        if (!bSafe) return;

        const auditToggle = document.getElementById("weAuditToggle");
        const bottleneckCard = document.getElementById("hudBottleneckCard");
        const nodeBox = document.getElementById("hudNodeBox");
        const statusEl = document.getElementById("hudStatus");
        const tagEl = document.getElementById("hudBasinTag");
        const titleEl = document.getElementById("hudBasinName");
        const descEl = document.getElementById("hudBasinDesc");

        const l1 = document.getElementById("hudMetricLabel1");
        const v1 = document.getElementById("hudMetricVal1");
        const s1 = document.getElementById("hudMetricSub1");

        const l2 = document.getElementById("hudMetricLabel2");
        const v2 = document.getElementById("hudMetricVal2");
        const s2 = document.getElementById("hudMetricSub2");

        const l3 = document.getElementById("hudMetricLabel3");
        const v3 = document.getElementById("hudMetricVal3");
        const s3 = document.getElementById("hudMetricSub3");

        const l4 = document.getElementById("hudMetricLabel4");
        const v4 = document.getElementById("hudMetricVal4");
        const s4 = document.getElementById("hudMetricSub4");

        const biomeIconEl = document.getElementById("hudBiomeIcon");
        const biomeTextEl = document.getElementById("hudBiomeText");
        const nodeNameEl = document.getElementById("hudNodeName");

        [v1, v2, v3, v4].forEach(el => {
          if (el) el.classList.remove("val-track-a", "val-track-b");
        });

        if (!currentBlock) {
          // 🌐 WATERSHED MACRO VIEW
          if (statusEl) statusEl.textContent = "NATURAL COMMONS";
          if (tagEl) tagEl.textContent = bSafe.tag;
          if (titleEl) titleEl.textContent = bSafe.name;
          if (biomeIconEl) biomeIconEl.textContent = bSafe.biomeIcon || "🏞️";
          if (biomeTextEl) biomeTextEl.textContent = bSafe.biomeName || "Bioregional Commons";
          if (descEl) descEl.textContent = bSafe.desc;

          if (auditToggle) auditToggle.style.display = "none";
          if (bottleneckCard) bottleneckCard.style.display = "none";
          if (nodeBox) nodeBox.style.display = "flex";

          if (l1) l1.textContent = "Catchment Area";
          if (v1) v1.textContent = bSafe.area;
          if (s1) s1.textContent = "Natural river basin";

          if (l2) l2.textContent = "River Flow";
          if (v2) v2.textContent = bSafe.discharge;
          if (s2) s2.textContent = "Average water discharge";

          if (l3) l3.textContent = "Renewable Source";
          if (v3) v3.textContent = bSafe.exergy;
          if (s3) s3.textContent = "Clean regional energy";

          if (l4) l4.textContent = "Demarchic Assembly";
          if (v4) v4.textContent = bSafe.demarchy;
          if (s4) s4.textContent = "Random citizen sortition";

          if (nodeNameEl) nodeNameEl.textContent = bSafe.nodeName || "Watershed Node";
        } else {
          // 🏢 NEIGHBORHOOD COMMONS AUDIT (Clear Human Before/After)
          const blk = currentBlock;
          if (statusEl) statusEl.textContent = "NEIGHBORHOOD AUDIT";
          if (tagEl) tagEl.textContent = `${blk.name.split('—')[0].trim().toUpperCase()} • ~${blk.units} HOMES (EST.)`;
          if (titleEl) titleEl.textContent = "What if this block was self-sufficient?";
          if (biomeIconEl) biomeIconEl.textContent = blk.flag || "🏢";
          if (biomeTextEl) biomeTextEl.textContent = `${blk.name} • ~${blk.units} homes (estimated) • ${blk.roofArea_m2.toLocaleString()} m² building footprint`;
          if (descEl) descEl.textContent = "Real building footprints from OpenStreetMap. Homes and prices are estimates; solar and rain are modelled from satellite-era climate data. Open the assumptions below to check or challenge every number.";

          if (auditToggle) auditToggle.style.display = "flex";
          if (bottleneckCard) bottleneckCard.style.display = "flex";
          if (nodeBox) nodeBox.style.display = "none";

          // Winter Reality Check Card (Concise & Punchy)
          const bTitle = document.getElementById("hudBottleneckTitle");
          const bDesc = document.getElementById("hudBottleneckDesc");
          const at = blk.audit_thermodynamics;
          const noLevels = ((blk.data_quality || {}).levels || "").indexOf("0/") === 0;
          if (noLevels) {
            if (bTitle) bTitle.textContent = "Data gap: building heights are not mapped here";
            if (bDesc) bDesc.textContent = "OpenStreetMap has no storey counts for this block, so floor area, homes and winter coverage cannot be modelled reliably. Survey the levels to unlock a real audit.";
          } else {
            if (bTitle) bTitle.textContent = `Winter Challenge: solar covers ${at.jan_pv_coverage_unrenovated_pct}% of January demand`;
            if (bDesc) bDesc.textContent = `After a deep retrofit: ${at.jan_pv_coverage_deep_retrofit_pct}% (modelled, heat pump COP 3). The yearly balance can be positive while winter stays short, so how would you close the gap?`;
          }

          if (currentTrack === "A") {
            // 🔴 TODAY: THE DEBT MACHINE
            [v1, v2, v3, v4].forEach(el => el && el.classList.add("val-track-a"));

            if (l1) l1.textContent = "30-Year Drain (illustrative prices)";
            const drainMil = blk.legacy_financial.drain_30y_eur / 1000000;
            animateNumericValue("hudMetricVal1", drainMil, "€", " Million", 750);
            if (s1) s1.textContent = `Paid by ${blk.units} families in rent & bills`;

            if (l2) l2.textContent = "Monthly Rent / Mortgage";
            animateNumericValue("hudMetricVal2", blk.legacy_financial.monthly_rent_eur, "€", " / month", 750);
            if (s2) s2.textContent = "Average cost per home";

            if (l3) l3.textContent = "Electric Power Bills";
            const elecCostYear = Math.round(blk.legacy_financial.grid_elec_eur_kwh * blk.legacy_financial.elec_demand_kwh_unit_yr * blk.units / 1000);
            animateNumericValue("hudMetricVal3", elecCostYear, "€", "k / year", 750);
            if (s3) s3.textContent = `Paid to commercial utilities`;

            if (l4) l4.textContent = "Municipal Water Bills";
            const waterCostYear = Math.round(blk.legacy_financial.water_eur_m3 * blk.legacy_financial.water_demand_m3_capita_yr * blk.inhabitants / 1000);
            animateNumericValue("hudMetricVal4", waterCostYear, "€", "k / year", 750);
            if (s4) s4.textContent = `While rainwater is lost to sewers`;
          } else {
            // 🟢 WITH O.N.E.: THE LIVING COMMONS
            [v1, v2, v3, v4].forEach(el => el && el.classList.add("val-track-b"));

            if (l1) l1.textContent = "Housing Cost";
            if (v1) v1.textContent = "Rent €0 • upkeep pooled";
            if (s1) s1.textContent = "Maintenance is shared, not abolished";

            if (l2) l2.textContent = "Clean Solar Power";
            animateNumericValue("hudMetricVal2", blk.audit_thermodynamics.epv_mwh_yr, "", " MWh / yr", 750);
            if (s2) s2.textContent = (((blk.data_quality || {}).levels || "").indexOf("0/") === 0)
              ? "Demand not modelled: building heights missing"
              : `${Math.round(100 * blk.audit_thermodynamics.epv_mwh_yr / blk.audit_thermodynamics.elec_demand_deep_retrofit_mwh_yr)}% of yearly demand after deep retrofit (${Math.round(100 * blk.audit_thermodynamics.epv_mwh_yr / blk.audit_thermodynamics.elec_demand_unrenovated_mwh_yr)}% today)`;

            if (l3) l3.textContent = "Rainwater Captured";
            const rainMil = blk.audit_thermodynamics.rain_liters_yr / 1000000;
            animateNumericValue("hudMetricVal3", rainMil, "", "M Liters / yr", 750);
            if (s3) s3.textContent = "Clean water diverted from storm drains";

            if (l4) l4.textContent = "Toilet Flush from Rain";
            animateNumericValue("hudMetricVal4", blk.audit_thermodynamics.flush_demand_met_pct, "", " % of flushes", 750);
            if (s4) s4.textContent = `Simulated daily with ${blk.audit_thermodynamics.tank_m3} m³ of distributed tanks`;
          }
        }

        // Assumptions & data sources panel (neighborhood mode only)
        const assumpEl = document.getElementById("weAssump");
        const assumpBody = document.getElementById("weAssumpBody");
        if (assumpEl) assumpEl.style.display = currentBlock ? "block" : "none";
        if (assumpBody && currentBlock) {
          const q = currentBlock.data_quality || {};
          const esc = t => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;");
          let h = "<p><strong>This block</strong>: " + esc(currentBlock.typology) + ". Bounded by " + esc((currentBlock.bounding_streets || []).join(", ")) + ".</p>";
          h += "<p>Geometry: " + esc(q.geometry) + "<br>Levels: " + esc(q.levels) + "<br>Homes / inhabitants: " + esc(q.homes_inhabitants) + "<br>Climate: " + esc(q.energy_climate) + "<br>Heat demand: " + esc(q.heat_demand) + "<br><span class='we-flag'>Prices: " + esc(q.financial_inputs) + "</span></p>";
          if ((q.levels || "").indexOf("0/") === 0) h += "<p class='we-flag'>No building heights are mapped here: floor area, homes and demand are unreliable. Treat as a placeholder until levels are surveyed.</p>";
          h += "<p><strong>Model parameters</strong></p><ul>";
          Object.keys(MODEL_ASSUMPTIONS).forEach(k => {
            const a = MODEL_ASSUMPTIONS[k];
            h += "<li><code>" + esc(k) + "</code> = " + esc(a.value) + " <em>(" + esc(a.status) + ")</em>: " + esc(a.note) + "</li>";
          });
          h += "</ul><p>" + esc(MODEL_ATTRIBUTION) + " Full code and raw data: <a href='https://github.com/kyberlex/ONE/blob/main/scripts/compute_urban_blocks.py' target='_blank' rel='noopener noreferrer'><code>scripts/compute_urban_blocks.py</code></a>, <a href='https://github.com/kyberlex/ONE/blob/main/data/osm/PROVENANCE.md' target='_blank' rel='noopener noreferrer'><code>data/osm/PROVENANCE.md</code></a>.</p>";
          assumpBody.innerHTML = h;
        }

        // Configure Dual Launch Buttons
        const gameBtn = document.getElementById("btnLaunchGame");
        const gameNote = document.getElementById("gameTargetNote");
        if (gameBtn && bSafe) gameBtn.href = `./game/?bioregion=${bSafe.gameParam || 'alpine'}`;
        if (gameNote && bSafe) gameNote.innerHTML = `Selected: <strong>${currentBlock ? currentBlock.name : bSafe.name}</strong>`;

        const simBtn = document.getElementById("btnLaunchSandbox");
        const simNote = document.getElementById("simTargetNote");
        if (simBtn && bSafe) simBtn.href = `./sim/?basin=${bSafe.simParam || 'po-valley'}`;
        if (simNote && bSafe) simNote.innerHTML = `Selected: <strong>${currentBlock ? currentBlock.name : bSafe.name}</strong>`;
      }

      // Level 4: Tactical High-Resolution Orthophoto & Real Rooftop Audit Renderer
      function renderTacticalNeighborhoodBlueprint(blk, alpha) {
        if (!blk || alpha <= 0.005) return;

        ctx.save();
        ctx.globalAlpha = Math.min(1.0, Math.max(0.0, alpha));

        // 1. Base fill when fully zoomed in to guarantee contrast
        if (alpha >= 0.98) {
          ctx.fillStyle = "#020705";
          ctx.fillRect(0, 0, width, height);
        }

        // 2. Real OpenStreetMap building footprints (no photo, no hand-placed shapes)
        const isTrackB = currentTrack === "B";
        const primaryColor = isTrackB ? "#34d399" : "#f87171";
        const strokeColor = isTrackB ? "#10b981" : "#ef4444";
        const fillColor = isTrackB ? "rgba(16, 185, 129, 0.42)" : "rgba(239, 68, 68, 0.42)";

        const ext = blk.extent_m || [160, 140];
        const pad = 70;
        const pxPerM = Math.min((width - 2 * pad) / ext[0], (height - 2 * pad) / ext[1]);
        const bw = ext[0] * pxPerM;
        const bh = ext[1] * pxPerM;
        const dx = (width - bw) / 2;
        const dy = (height - bh) / 2 + 8;
        const toScreen = pt => [dx + pt[0] * bw, dy + pt[1] * bh];

        ctx.fillStyle = "#050c09";
        ctx.fillRect(0, 0, width, height);

        if (blk.block_outline && blk.block_outline.length) {
          ctx.save();
          ctx.strokeStyle = "rgba(148, 163, 184, 0.45)";
          ctx.setLineDash([6, 5]);
          ctx.lineWidth = 1.2;
          ctx.beginPath();
          blk.block_outline.forEach((pt, idx) => {
            const [x, y] = toScreen(pt);
            if (idx === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
          });
          ctx.closePath();
          ctx.stroke();
          ctx.restore();
        }

        if (alpha > 0.15) {
          ctx.save();
          ctx.strokeStyle = strokeColor;
          ctx.fillStyle = fillColor;
          ctx.lineWidth = 1.4;
          (blk.footprints || []).forEach(ring => {
            ctx.beginPath();
            ring.forEach((pt, idx) => {
              const [x, y] = toScreen(pt);
              if (idx === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
            });
            ctx.closePath();
            ctx.fill();
            ctx.stroke();
          });
          ctx.restore();
        }

        ctx.save();
        ctx.font = "500 9px 'JetBrains Mono', monospace";
        ctx.fillStyle = "rgba(203, 213, 225, 0.75)";
        ctx.textAlign = "center";
        ctx.fillText("Building data © OpenStreetMap contributors (ODbL)", width / 2, height - 8);
        ctx.restore();

        // 4. Clean Architectural Metric Scale Bar at Bottom-Right (100m)
        if (alpha > 0.4) {
          const uiAlpha = Math.min(1.0, (alpha - 0.4) / 0.6);
          ctx.save();
          ctx.globalAlpha = alpha * uiAlpha;

          // Scale Bar positioned at bottom-right (away from bottom-left zoom HUD)
          const sbW = 100 * pxPerM; // true scale: 100 m
          const sbX = width - sbW - 20;
          const sbY = height - 24;

          ctx.strokeStyle = "#ffffff";
          ctx.lineWidth = 1.5;
          ctx.beginPath();
          ctx.moveTo(sbX, sbY);
          ctx.lineTo(sbX + sbW, sbY);
          ctx.moveTo(sbX, sbY - 4);
          ctx.lineTo(sbX, sbY + 4);
          ctx.moveTo(sbX + sbW / 2, sbY - 3);
          ctx.lineTo(sbX + sbW / 2, sbY + 3);
          ctx.moveTo(sbX + sbW, sbY - 4);
          ctx.lineTo(sbX + sbW, sbY + 4);
          ctx.stroke();

          ctx.font = "600 9px 'JetBrains Mono', monospace";
          ctx.fillStyle = "#ffffff";
          ctx.shadowColor = "rgba(0,0,0,0.9)";
          ctx.shadowBlur = 4;
          ctx.fillText("0", sbX - 2, sbY - 6);
          ctx.fillText("50m", sbX + sbW / 2 - 8, sbY - 6);
          ctx.fillText("100m", sbX + sbW - 12, sbY - 6);
          ctx.shadowBlur = 0;

          // Header Telemetry Badge at Top-Left
          const headerW = 440;
          const headerH = 36;
          const headerX = 18;
          const headerY = 16;

          ctx.fillStyle = "rgba(2, 6, 5, 0.88)";
          ctx.strokeStyle = strokeColor;
          ctx.lineWidth = 1.2;
          ctx.beginPath();
          if (ctx.roundRect) {
            ctx.roundRect(headerX, headerY, headerW, headerH, 6);
          } else {
            ctx.rect(headerX, headerY, headerW, headerH);
          }
          ctx.fill();
          ctx.stroke();

          ctx.font = "700 11px 'JetBrains Mono', monospace";
          ctx.fillStyle = primaryColor;
          ctx.fillText(`TARGET AUDIT: ${blk.name.toUpperCase()}`, headerX + 10, headerY + 15);

          ctx.font = "600 9.5px 'JetBrains Mono', monospace";
          ctx.fillStyle = "#cbd5e1";
          const metaText = `~${blk.units} HOMES • ${blk.roofArea_m2.toLocaleString()} m² FOOTPRINT • ${isTrackB ? blk.audit_thermodynamics.epv_mwh_yr + ' MWh/yr SOLAR (MODELLED)' : blk.legacy_financial.drain_30y_label + ' 30Y DRAIN (ILLUSTR.)'}`;
          ctx.fillText(metaText, headerX + 10, headerY + 28);

          ctx.restore();
        }

        ctx.restore();
      }

      // 1. BASE PLANETARY & BIOREGIONAL SATELLITE VIEW (Levels 1 & 2)
      function drawSatelliteBaseMap() {
        if (currentEarthImg && currentEarthImg.complete) {
          ctx.imageSmoothingEnabled = true;
          ctx.imageSmoothingQuality = "high";

          const imgNativeW = currentEarthImg.naturalWidth || MAP_SIZE;
          const imgRatio = imgNativeW / MAP_SIZE;

          const [wLeft, wTop] = screenToWorld(0, 0);
          const [wRight, wBottom] = screenToWorld(width, height);

          // Clamped vertical bounds in world coordinates [0, MAP_SIZE]
          const clampedTop = Math.max(0, wTop);
          const clampedBottom = Math.min(MAP_SIZE, wBottom);

          if (clampedBottom > clampedTop) {
            const [, screenTop] = worldToScreen(0, clampedTop);
            const [, screenBottom] = worldToScreen(0, clampedBottom);
            const destH = screenBottom - screenTop;
            const srcH = (clampedBottom - clampedTop) * imgRatio;
            const srcY = clampedTop * imgRatio;

            if (wLeft >= 0 && wRight <= MAP_SIZE) {
              const srcX = wLeft * imgRatio;
              const srcW = (wRight - wLeft) * imgRatio;
              ctx.drawImage(currentEarthImg, srcX, srcY, srcW, srcH, 0, screenTop, width, destH);
            } else {
              const mainLeft = Math.max(0, wLeft);
              const mainRight = Math.min(MAP_SIZE, wRight);
              if (mainRight > mainLeft) {
                const [screenLeft] = worldToScreen(mainLeft, 0);
                const [screenRight] = worldToScreen(mainRight, 0);
                const destW = screenRight - screenLeft;
                const srcX = mainLeft * imgRatio;
                const srcW = (mainRight - mainLeft) * imgRatio;
                ctx.drawImage(currentEarthImg, srcX, srcY, srcW, srcH, screenLeft, screenTop, destW, destH);
              }
              if (wLeft < 0) {
                const wrapLeft = MAP_SIZE + wLeft;
                const wrapRight = MAP_SIZE;
                const [wrapScreenLeft] = worldToScreen(wLeft, 0);
                const [wrapScreenRight] = worldToScreen(0, 0);
                const destW = wrapScreenRight - wrapScreenLeft;
                const srcX = wrapLeft * imgRatio;
                const srcW = (wrapRight - wrapLeft) * imgRatio;
                ctx.drawImage(currentEarthImg, srcX, srcY, srcW, srcH, wrapScreenLeft, screenTop, destW, destH);
              }
              if (wRight > MAP_SIZE) {
                const wrapLeft = 0;
                const wrapRight = wRight - MAP_SIZE;
                const [wrapScreenLeft] = worldToScreen(MAP_SIZE, 0);
                const [wrapScreenRight] = worldToScreen(wRight, 0);
                const destW = wrapScreenRight - wrapScreenLeft;
                const srcX = 0;
                const srcW = (wrapRight - wrapLeft) * imgRatio;
                ctx.drawImage(currentEarthImg, srcX, srcY, srcW, srcH, wrapScreenLeft, screenTop, destW, destH);
              }
            }
          }
        }

        // 2. Ambient Graticule
        ctx.strokeStyle = "rgba(255, 255, 255, 0.04)";
        ctx.lineWidth = 1;
        for (let lon = -150; lon <= 180; lon += 30) {
          const [gx] = worldToScreen(toWorldPx(lon, 0)[0], 0);
          ctx.beginPath();
          ctx.moveTo(gx, 0);
          ctx.lineTo(gx, height);
          ctx.stroke();
        }

        // 3. Draw Watershed Basins on Real Satellite Relief
        WATERSHEDS.forEach(b => {
          const isSelected = selectedBasin && selectedBasin.id === b.id;
          const isHovered = hoveredBasin && hoveredBasin.id === b.id;

          const screenPoly = b.polygonPx.map(([wx, wy]) => worldToScreen(wx, wy));

          ctx.beginPath();
          screenPoly.forEach(([sx, sy], idx) => {
            if (idx === 0) ctx.moveTo(sx, sy);
            else ctx.lineTo(sx, sy);
          });
          ctx.closePath();

          let fillColor = "rgba(52, 211, 153, 0.12)";
          let strokeColor = "rgba(52, 211, 153, 0.4)";

          if (b.biome === "alpine") {
            fillColor = "rgba(6, 182, 212, 0.16)";
            strokeColor = "rgba(6, 182, 212, 0.55)";
          } else if (b.biome === "rainforest") {
            fillColor = "rgba(16, 185, 129, 0.18)";
            strokeColor = "rgba(16, 185, 129, 0.65)";
          } else if (b.biome === "arid") {
            fillColor = "rgba(245, 158, 11, 0.16)";
            strokeColor = "rgba(245, 158, 11, 0.55)";
          } else if (b.biome === "riverine") {
            fillColor = "rgba(14, 165, 233, 0.16)";
            strokeColor = "rgba(14, 165, 233, 0.6)";
          }

          if (isHovered || isSelected) {
            fillColor = isSelected ? "rgba(52, 211, 153, 0.32)" : "rgba(6, 182, 212, 0.25)";
            strokeColor = isSelected ? "#34d399" : "#22d3ee";
            ctx.shadowColor = strokeColor;
            ctx.shadowBlur = isSelected ? 18 : 10;
          }

          ctx.fillStyle = fillColor;
          ctx.fill();
          ctx.strokeStyle = strokeColor;
          ctx.lineWidth = isSelected ? 2.5 : (isHovered ? 2 : 1.2);
          ctx.stroke();
          ctx.shadowBlur = 0;

          // River network veins
          b.riversPx.forEach(river => {
            if (river.length < 2) return;
            ctx.beginPath();
            river.forEach(([wx, wy], idx) => {
              const [rx, ry] = worldToScreen(wx, wy);
              if (idx === 0) ctx.moveTo(rx, ry);
              else ctx.lineTo(rx, ry);
            });
            ctx.strokeStyle = (isHovered || isSelected) ? "rgba(34, 211, 238, 0.95)" : "rgba(34, 211, 238, 0.6)";
            ctx.lineWidth = isSelected ? 2.2 : (isHovered ? 1.6 : 1.2);
            ctx.stroke();
          });

          // Seed Node beacon marker
          const [cx, cy] = worldToScreen(b.centerPx[0], b.centerPx[1]);
          ctx.beginPath();
          ctx.arc(cx, cy, isSelected ? 6 : 4, 0, Math.PI * 2);
          ctx.fillStyle = isSelected ? "#34d399" : (isHovered ? "#22d3ee" : "#f59e0b");
          ctx.shadowColor = ctx.fillStyle;
          ctx.shadowBlur = isSelected ? 16 : 8;
          ctx.fill();
          ctx.shadowBlur = 0;

          // Pulsing halo when selected
          if (isSelected) {
            const pulse = (Date.now() % 2000) / 2000;
            ctx.beginPath();
            ctx.arc(cx, cy, 6 + pulse * 14, 0, Math.PI * 2);
            ctx.strokeStyle = `rgba(52, 211, 153, ${0.8 - pulse * 0.8})`;
            ctx.lineWidth = 1.5;
            ctx.stroke();
          }

          // Node label visible when zoomed into Region view
          if (camera.zoom > 2.2 && (isSelected || isHovered)) {
            ctx.font = "600 11px 'Inter', sans-serif";
            ctx.fillStyle = "#ffffff";
            ctx.shadowColor = "rgba(0,0,0,0.9)";
            ctx.shadowBlur = 6;
            ctx.fillText(b.name, cx + 10, cy + 4);
            ctx.shadowBlur = 0;
          }
        });

        // 4. Draw River Flow Particles
        particles.forEach(p => {
          p.progress += p.speed;
          if (p.progress >= 1) p.progress = 0;

          const r = p.river;
          if (r.length < 2) return;

          const totalSegments = r.length - 1;
          const segProgress = p.progress * totalSegments;
          const segIdx = Math.floor(segProgress);
          const segFraction = segProgress - segIdx;

          const p0 = r[segIdx];
          const p1 = r[Math.min(segIdx + 1, totalSegments)];

          const wx = p0[0] + (p1[0] - p0[0]) * segFraction;
          const wy = p0[1] + (p1[1] - p0[1]) * segFraction;
          const [px, py] = worldToScreen(wx, wy);

          const isBasinActive = (selectedBasin && selectedBasin.id === p.basinId) || (hoveredBasin && hoveredBasin.id === p.basinId);

          ctx.beginPath();
          ctx.arc(px, py, isBasinActive ? 3.0 : 1.8, 0, Math.PI * 2);
          ctx.fillStyle = isBasinActive ? "#38bdf8" : p.color;
          ctx.shadowColor = ctx.fillStyle;
          ctx.shadowBlur = 10;
          ctx.fill();
          ctx.shadowBlur = 0;
        });

        // 5. Draw City Node Beacons on Planetary Map
        URBAN_BLOCKS.forEach(blk => {
          const [cx, cy] = worldToScreen(blk.centerPx[0], blk.centerPx[1]);
          if (cx >= -40 && cx <= width + 40 && cy >= -40 && cy <= height + 40) {
            const isCurrent = currentBlock && currentBlock.id === blk.id;
            const pulse = (Math.sin(performance.now() * 0.005) + 1) * 0.5;

            ctx.beginPath();
            ctx.arc(cx, cy, isCurrent ? 5.5 : 3.5, 0, Math.PI * 2);
            ctx.fillStyle = isCurrent ? "#34d399" : "#38bdf8";
            ctx.shadowColor = ctx.fillStyle;
            ctx.shadowBlur = 8 + pulse * 6;
            ctx.fill();
            ctx.shadowBlur = 0;

            ctx.beginPath();
            ctx.arc(cx, cy, (isCurrent ? 9 : 6.5) + pulse * 3.5, 0, Math.PI * 2);
            ctx.strokeStyle = isCurrent ? "rgba(52, 211, 153, 0.6)" : "rgba(56, 189, 248, 0.35)";
            ctx.lineWidth = 1;
            ctx.stroke();

            // Label visible on region focus
            if (camera.zoom > 1.8) {
              ctx.font = "600 10px 'JetBrains Mono', monospace";
              ctx.fillStyle = "#ffffff";
              ctx.shadowColor = "rgba(0,0,0,0.9)";
              ctx.shadowBlur = 4;
              ctx.fillText(`${blk.flag || '🏢'} ${blk.name.split('—')[0].trim()}`, cx + 9, cy + 3);
              ctx.shadowBlur = 0;
            }
          }
        });
      }

      // Drawing Loop (60 FPS with Camera Lerping & Smooth Deterministic Altitude Transition)
      function draw() {
        try {
          camera.x += (targetCamera.x - camera.x) * 0.085;
          camera.y += (targetCamera.y - camera.y) * 0.085;
          camera.zoom += (targetCamera.zoom - camera.zoom) * 0.085;

          // Smoothly interpolate transition factor between Satellite (0.0) and Urban (1.0)
          urbanMix += (targetUrbanMix - urbanMix) * 0.075;
          if (Math.abs(urbanMix - targetUrbanMix) < 0.001) urbanMix = targetUrbanMix;

          ctx.clearRect(0, 0, width, height);

          const blk = currentBlock || activeLastBlock;

          if (urbanMix <= 0.005) {
            // 1. Pure Satellite Map View (World or Region)
            activeLastBlock = null;
            ctx.fillStyle = "#020705";
            ctx.fillRect(0, 0, width, height);
            drawSatelliteBaseMap();
          } else if (urbanMix >= 0.995 && blk) {
            // 2. Pure Tactical City Blueprint View
            renderTacticalNeighborhoodBlueprint(blk, 1.0);
          } else if (blk) {
            // 3. Cinematic Optical Fake Zoom Dive (Continuous Transition between Region and City)
            ctx.fillStyle = "#020705";
            ctx.fillRect(0, 0, width, height);

            // Phase A: Underlying Satellite Map zooming toward target city dot
            if (urbanMix < 0.85) {
              ctx.save();
              ctx.globalAlpha = Math.max(0, 1.0 - urbanMix * 1.15);
              drawSatelliteBaseMap();

              // Tactical targeting crosshairs on city beacon
              if (blk.centerPx) {
                const [cx, cy] = worldToScreen(blk.centerPx[0], blk.centerPx[1]);
                const targetPulse = (Math.sin(performance.now() * 0.01) + 1) * 0.5;
                ctx.strokeStyle = "rgba(52, 211, 153, 0.8)";
                ctx.lineWidth = 1.5;
                ctx.beginPath();
                ctx.arc(cx, cy, 18 + (1.0 - urbanMix) * 28 + targetPulse * 4, 0, Math.PI * 2);
                ctx.stroke();
              }
              ctx.restore();
            }

            // Phase B: High-res urban orthophoto expanding down from flight altitude
            if (urbanMix > 0.05) {
              const orthoAlpha = Math.min(1.0, (urbanMix - 0.05) / 0.95);
              renderTacticalNeighborhoodBlueprint(blk, orthoAlpha);
            }
          } else {
            ctx.fillStyle = "#020705";
            ctx.fillRect(0, 0, width, height);
            drawSatelliteBaseMap();
          }
        } catch (err) {
          console.error("Watershed Explorer draw error:", err);
        } finally {
          requestAnimationFrame(draw);
        }
      }

      // Event Listeners: Mouse Move, Drag-Pan & Click
      let isDragging = false;
      let dragStart = { x: 0, y: 0 };
      let cameraStart = { x: 0, y: 0 };
      let hasDragged = false;

      canvas.addEventListener("mousedown", (e) => {
        if (e.button !== 0) return;
        isDragging = true;
        hasDragged = false;
        dragStart = { x: e.clientX, y: e.clientY };
        cameraStart = { x: targetCamera.x, y: targetCamera.y };
        canvas.style.cursor = "grabbing";
      });

      window.addEventListener("mousemove", (e) => {
        if (isDragging) {
          const dx = e.clientX - dragStart.x;
          const dy = e.clientY - dragStart.y;
          if (Math.abs(dx) > 3 || Math.abs(dy) > 3) hasDragged = true;

          const scale = getScale();
          targetCamera.x = cameraStart.x - dx / scale;
          targetCamera.y = cameraStart.y - dy / scale;
          return;
        }

        const rect = canvas.getBoundingClientRect();
        const mouseX = e.clientX - rect.left;
        const mouseY = e.clientY - rect.top;
        const [wx, wy] = screenToWorld(mouseX, mouseY);

        let found = null;
        for (let i = WATERSHEDS.length - 1; i >= 0; i--) {
          const b = WATERSHEDS[i];
          if (isPointInPoly([wx, wy], b.polygonPx)) {
            found = b;
            break;
          }
        }

        hoveredBasin = found;
        canvas.style.cursor = found ? "pointer" : "crosshair";
      });

      window.addEventListener("mouseup", () => {
        if (isDragging) {
          isDragging = false;
          canvas.style.cursor = hoveredBasin ? "pointer" : "crosshair";
        }
      });

      canvas.addEventListener("click", (e) => {
        if (hasDragged) return;

        const rect = canvas.getBoundingClientRect();
        const mouseX = e.clientX - rect.left;
        const mouseY = e.clientY - rect.top;

        // Check if user clicked directly on a city beacon pinpoint
        for (let i = URBAN_BLOCKS.length - 1; i >= 0; i--) {
          const blk = URBAN_BLOCKS[i];
          const [cx, cy] = worldToScreen(blk.centerPx[0], blk.centerPx[1]);
          if (Math.hypot(mouseX - cx, mouseY - cy) <= 15) {
            setUrbanBlock(blk.id);
            return;
          }
        }

        // When in tactical city view, clicks on the aerial photo do not trigger background basin switches
        if (zoomMode === "URBAN") return;

        const [wx, wy] = screenToWorld(mouseX, mouseY);

        for (let i = WATERSHEDS.length - 1; i >= 0; i--) {
          const b = WATERSHEDS[i];
          if (isPointInPoly([wx, wy], b.polygonPx)) {
            setViewRegion(b);
            break;
          }
        }
      });

      // Interactive Track A / Track B Toggle Handlers (Milestone 1.4)
      const btnTrackA = document.getElementById("btnTrackA");
      const btnTrackB = document.getElementById("btnTrackB");

      if (btnTrackA && btnTrackB) {
        btnTrackA.addEventListener("click", () => {
          currentTrack = "A";
          btnTrackA.classList.add("active-track-a");
          btnTrackB.classList.remove("active-track-b");
          updateHUD();
        });

        btnTrackB.addEventListener("click", () => {
          currentTrack = "B";
          btnTrackB.classList.add("active-track-b");
          btnTrackA.classList.remove("active-track-a");
          updateHUD();
        });
      }

      // Community Proposal & Parameter Calibration Form Handlers
      const btnOpenPropose = document.getElementById("btnOpenPropose");
      const btnOpenChallenge = document.getElementById("btnOpenChallenge");
      const weInlineForm = document.getElementById("weInlineForm");
      const weFormType = document.getElementById("weFormType");
      const weFormBlock = document.getElementById("weFormBlock");
      const weFormNotes = document.getElementById("weFormNotes");
      const weFormStatus = document.getElementById("weFormStatus");
      const weFormSubmitBtn = document.getElementById("weFormSubmitBtn");

      if (btnOpenPropose && weInlineForm) {
        btnOpenPropose.addEventListener("click", () => {
          weInlineForm.classList.add("open");
          if (weFormType) weFormType.value = "Propose a new city block to audit";
          if (weFormBlock) {
            weFormBlock.value = "";
            weFormBlock.placeholder = "e.g. Berlin Neukölln + Google Maps / OSM link";
            weFormBlock.focus();
          }
          if (weFormStatus) weFormStatus.style.display = "none";
        });
      }

      if (btnOpenChallenge && weInlineForm) {
        btnOpenChallenge.addEventListener("click", () => {
          weInlineForm.classList.add("open");
          if (weFormType) weFormType.value = "Challenge / refine a number in an existing block";
          if (weFormBlock) {
            weFormBlock.value = currentBlock ? currentBlock.name : (selectedBasin ? selectedBasin.name : "");
          }
          if (weFormNotes) weFormNotes.focus();
          if (weFormStatus) weFormStatus.style.display = "none";
        });
      }

      if (weInlineForm) {
        weInlineForm.addEventListener("submit", async (e) => {
          e.preventDefault();
          if (weFormSubmitBtn) {
            weFormSubmitBtn.disabled = true;
            weFormSubmitBtn.textContent = "Sending...";
          }
          const formData = new URLSearchParams(new FormData(weInlineForm));
          try {
            await fetch("https://docs.google.com/forms/d/e/1FAIpQLScp4ULb3aKpRNd4HZ8kGJUbYCT3qCIvrPq7S8wrjHI8w6IfUw/formResponse", {
              method: "POST",
              mode: "no-cors",
              headers: { "Content-Type": "application/x-www-form-urlencoded" },
              body: formData.toString()
            });
            if (weFormStatus) {
              weFormStatus.textContent = "✓ Received! We'll run the OpenStreetMap & PVGIS audit and reach out.";
              weFormStatus.style.display = "block";
            }
            if (weFormNotes) weFormNotes.value = "";
          } catch (err) {
            if (weFormStatus) {
              weFormStatus.textContent = "Please use the 'Full Form ↗' link next to the button.";
              weFormStatus.style.display = "block";
            }
          } finally {
            if (weFormSubmitBtn) {
              weFormSubmitBtn.disabled = false;
              weFormSubmitBtn.textContent = "Send to O.N.E. ➔";
            }
          }
        });
      }

      // Initial Setup
      window.addEventListener("resize", resizeCanvas);
      resizeCanvas();
      initParticles();
      populateScopeSelectors();

      // Check URL query parameters for ?audit=<id>
      try {
        const urlParams = new URLSearchParams(window.location.search);
        const auditParam = urlParams.get("audit");
        const basinParam = urlParams.get("basin");
        if (auditParam) {
          const matchBlock = URBAN_BLOCKS.find(b => b.id === auditParam || b.id.includes(auditParam));
          if (matchBlock) {
            setUrbanBlock(matchBlock.id);
            setTimeout(() => {
              const cardEl = document.querySelector(".we-card");
              if (cardEl) cardEl.scrollIntoView({ behavior: "smooth", block: "start" });
            }, 150);
          } else {
            updateHUD(selectedBasin);
          }
        } else if (basinParam) {
          const matchBasin = WATERSHEDS.find(b => b.id === basinParam || b.id === ("basin-" + basinParam) || b.id.includes(basinParam));
          if (matchBasin) {
            setViewRegion(matchBasin);
          } else {
            updateHUD(selectedBasin);
          }
        } else {
          updateHUD(selectedBasin);
        }
      } catch (err) {
        updateHUD(selectedBasin);
      }

      updateZoomState();
      requestAnimationFrame(draw);
    })();
  </script>
</body>
</html>
"""


def run_command(cmd, cwd=None):
    cmd_str = " ".join(cmd) if isinstance(cmd, list) else cmd
    print(f"[*] Running: {cmd_str}")
    res = subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), capture_output=True, text=True)
    if res.returncode != 0:
        print(f"[!] Command failed (code {res.returncode}):\n{res.stderr}")
        sys.exit(res.returncode)
    return res.stdout


def audit_for_leaks(target_dir):
    print(f"[*] Auditing {target_dir} for Class-0 Zero-Leak violations...")
    private_patterns = load_private_patterns()
    violations = []
    scanned_count = 0
    for root, dirs, files in os.walk(target_dir):
        if ".git" in dirs:
            dirs.remove(".git")
        for fname in files:
            fpath = Path(root) / fname
            if fpath.suffix.lower() in BINARY_EXTENSIONS:
                continue
            scanned_count += 1
            try:
                content = fpath.read_text(encoding="utf-8", errors="ignore")
                for pat, desc in FORBIDDEN_PATTERNS:
                    m = pat.search(content)
                    if m:
                        private = any(p.search(m.group(0)) for p, _ in private_patterns)
                        violations.append((fpath.relative_to(target_dir), desc, "<hidden>" if private else m.group(0)))
                for pat, desc in private_patterns:
                    if pat.search(content):
                        violations.append((fpath.relative_to(target_dir), desc, "<hidden>"))
            except Exception as e:
                print(f"[!] Warning reading {fpath}: {e}")

    if violations:
        print(f"[ABORT] Detected {len(violations)} OpSec leak violations:")
        for rel_path, desc, match in violations:
            print(f"  - {rel_path}: {desc} -> '{match}'")
        sys.exit(1)
    print(f"[✓] Scanned {scanned_count} text files cleanly. Zero identity leaks detected.")


def build_all(quick_mode=False):
    print("=" * 70)
    print(" [O.N.E. HUB BUILDER] Compiling Game & Sandbox for GitHub Pages (docs/)")
    print("=" * 70)

    docs_game = DOCS_DIR / "game"
    docs_sim = DOCS_DIR / "sim"

    if quick_mode and docs_game.exists() and docs_sim.exists():
        print("\n--- Quick Mode Active: Preserving existing compiled game/ and sim/ in docs/ ---")
    else:
        # 1. Build game/
        print("\n--- 1. Building game/ (one-game) ---")
        run_command("npm run build", cwd=GAME_DIR)

        # 2. Build sim/app/
        print("\n--- 2. Building sim/app/ (o-asis-dual-track) ---")
        run_command("npm run build", cwd=SIM_APP_DIR)

        # 3. Setup docs directory structure
        print("\n--- 3. Assembling docs/ Subpath Hub ---")
        DOCS_DIR.mkdir(parents=True, exist_ok=True)

        if docs_game.exists():
            shutil.rmtree(docs_game)
        if docs_sim.exists():
            shutil.rmtree(docs_sim)

        # Copy game/dist into docs/game/
        print("  [>] Copying game/dist/ -> docs/game/...")
        shutil.copytree(GAME_DIST, docs_game)

        # Copy sim/app/dist into docs/sim/
        print("  [>] Copying sim/app/dist/ -> docs/sim/...")
        shutil.copytree(SIM_DIST, docs_sim)

    # Remove any CNAME file in docs/, docs/game/, docs/sim/
    for cname_candidate in [DOCS_DIR / "CNAME", docs_game / "CNAME", docs_sim / "CNAME"]:
        if cname_candidate.exists():
            print(f"  [x] Removing legacy CNAME: {cname_candidate}")
            cname_candidate.unlink()

    # Ensure .nojekyll in docs/
    nojekyll = DOCS_DIR / ".nojekyll"
    nojekyll.touch()
    print("  [✓] docs/.nojekyll confirmed.")

    # Write Launcher Hub index.html
    hub_html_path = DOCS_DIR / "index.html"
    blocks_json = (REPO_ROOT / "docs" / "data" / "urban_blocks.json").read_text(encoding="utf-8")
    elbe = json.loads((REPO_ROOT / "data" / "basins" / "elbe_basin.json").read_text(encoding="utf-8"))
    add_b = json.loads((REPO_ROOT / "data" / "basins" / "additional_hydrobasins_3.json").read_text(encoding="utf-8"))
    model = json.loads((REPO_ROOT / "data" / "urban_blocks_model.json").read_text(encoding="utf-8"))
    html = (LAUNCHER_HTML
            .replace("__URBAN_BLOCKS_JSON__", json.dumps(json.loads(blocks_json), ensure_ascii=False, separators=(",", ":")))
            .replace("__ELBE_BASIN_JSON__", json.dumps({k: elbe[k] for k in ("center", "polygon", "rivers")}, separators=(",", ":")))
            .replace("__ADDITIONAL_BASINS_LIST__", ",".join(json.dumps(b, separators=(",", ":")) for b in add_b.values()))
            .replace("__MODEL_ASSUMPTIONS_JSON__", json.dumps(model["assumptions"], ensure_ascii=False))
            .replace("__MODEL_ATTRIBUTION_JSON__", json.dumps(model["attribution"], ensure_ascii=False)))
    hub_html_path.write_text(html, encoding="utf-8")
    print(f"  [✓] Wrote Solarpunk Launcher Hub (Clean Zero-Jumping Layout): {hub_html_path}")

    # Guarantee docs/data/urban_blocks.json is present
    data_dir = DOCS_DIR / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    urban_blocks_file = data_dir / "urban_blocks.json"
    if not urban_blocks_file.exists():
        src_blocks = REPO_ROOT / "docs" / "data" / "urban_blocks.json"
        if src_blocks.exists():
            shutil.copy2(src_blocks, urban_blocks_file)

    # Copy brand assets to docs/ root for the Launcher
    for logo_name in [
        "one-logo-white.svg", "one-logo.svg", "one-logo.png",
        "one-logo-glow.png", "favicon.svg", "icons.svg"
    ]:
        src_logo = REPO_ROOT / "webapp" / logo_name
        if not src_logo.exists():
            src_logo = SIM_APP_DIR / "public" / logo_name
        if src_logo.exists():
            shutil.copy2(src_logo, DOCS_DIR / logo_name)

    # 4. Run Agent H0 Zero-Leak Audit
    print("\n--- 4. Pre-Flight Zero-Leak OpSec Audit ---")
    audit_for_leaks(DOCS_DIR)

    print("\n" + "=" * 70)
    print(" [✓] DOCS SUBPATH HUB SUCCESSFULLY BUILT & CERTIFIED CLEAN!")
    print(f"     Root Launcher : {DOCS_DIR / 'index.html'} -> https://kyberlex.github.io/ONE/")
    print(f"     Watershed Hub : Real Earth Satellite Relief (Zero Jumping & Minimalist UI)")
    print(f"     Commons Game  : {docs_game / 'index.html'} -> https://kyberlex.github.io/ONE/game/")
    print(f"     O-ASIS Sandbox: {docs_sim / 'index.html'} -> https://kyberlex.github.io/ONE/sim/")
    print("=" * 70)


if __name__ == "__main__":
    is_quick = "--quick" in sys.argv or "--launcher-only" in sys.argv
    build_all(quick_mode=is_quick)
