#!/usr/bin/env python3
"""
Deterministic SVG asset generator for Movie Recommendation System (Cinematic Intelligence).
Generates paired dark and light SVGs under assets/readme/.
"""

from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent / "assets" / "readme"

THEMES = {
    "dark": {
        "bg": "#090B14",
        "bg2": "#24132F",
        "surface": "#161827",
        "border": "#2E2A4A",
        "amber": "#F59E0B",
        "rose": "#EC4899",
        "violet": "#8B5CF6",
        "text": "#F8FAFC",
        "muted": "#B9B5C9",
        "grid": "#1B1830",
    },
    "light": {
        "bg": "#FFFDF9",
        "bg2": "#F5F3FF",
        "surface": "#FFFFFF",
        "border": "#DDD6FE",
        "amber": "#D97706",
        "rose": "#DB2777",
        "violet": "#7C3AED",
        "text": "#0F172A",
        "muted": "#475569",
        "grid": "#EDE9FE",
    },
}


def header(w: int, h: int, t: dict, title: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">
  <title>{title}</title>
  <defs>
    <linearGradient id="cinGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['amber']}"/>
      <stop offset="50%" stop-color="{t['rose']}"/>
      <stop offset="100%" stop-color="{t['violet']}"/>
    </linearGradient>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg']}"/>
      <stop offset="100%" stop-color="{t['bg2']}"/>
    </linearGradient>
    <marker id="arrAmber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{t['amber']}"/>
    </marker>
    <marker id="arrRose" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{t['rose']}"/>
    </marker>
    <marker id="arrViolet" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{t['violet']}"/>
    </marker>
  </defs>
  <rect width="{w}" height="{h}" rx="14" fill="url(#bgGrad)" stroke="{t['border']}" stroke-width="1.5"/>
'''


def build_hero(t: dict) -> str:
    s = header(1200, 340, t, "Movie Recommendation System — Cinematic Intelligence")
    # Film-strip perforations top & bottom
    perfs = "".join(
        f'<rect x="{24 + i * 48}" y="10" width="22" height="10" rx="2" fill="{t["border"]}" opacity="0.7"/>'
        f'<rect x="{24 + i * 48}" y="320" width="22" height="10" rx="2" fill="{t["border"]}" opacity="0.7"/>'
        for i in range(24)
    )
    s += perfs
    s += f'''
  <rect x="48" y="48" width="275" height="28" rx="14" fill="{t['surface']}" stroke="{t['amber']}" stroke-width="1"/>
  <circle cx="66" cy="62" r="4.5" fill="{t['rose']}">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text x="80" y="66" font-family="ui-monospace, monospace" font-size="11.5" font-weight="700" fill="{t['amber']}">CONTENT-BASED ML · STREAMLIT</text>

  <text x="48" y="124" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="40" font-weight="800" fill="{t['text']}">Movie Recommendation</text>
  <text x="48" y="170" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="40" font-weight="800" fill="url(#cinGrad)">System</text>

  <text x="48" y="210" font-family="system-ui, sans-serif" font-size="15.5" fill="{t['muted']}">TF-IDF Vectorization &amp; Cosine Similarity over 4,803 films</text>
  <text x="48" y="232" font-family="system-ui, sans-serif" font-size="15.5" fill="{t['muted']}">with difflib fuzzy title matching and interactive Streamlit UI.</text>

  <rect x="48" y="258" width="142" height="32" rx="8" fill="{t['surface']}" stroke="{t['border']}"/>
  <text x="64" y="278" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">4,803 Movies</text>
  <rect x="202" y="258" width="166" height="32" rx="8" fill="{t['surface']}" stroke="{t['border']}"/>
  <text x="218" y="278" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">17,318 TF-IDF Dims</text>
  <rect x="380" y="258" width="136" height="32" rx="8" fill="{t['surface']}" stroke="{t['border']}"/>
  <text x="396" y="278" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">Top-5 Ranked</text>

  <!-- Right: Selected Movie -> 5 Recommended Frames -->
  <g transform="translate(700, 44)">
    <rect x="0" y="0" width="452" height="252" rx="12" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.2"/>
    <text x="18" y="26" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['muted']}">SIMILARITY GRAPH NETWORK</text>

    <!-- Connections -->
    <line x1="120" y1="130" x2="290" y2="56" stroke="{t['amber']}" stroke-width="1.8" opacity="0.7"/>
    <line x1="120" y1="130" x2="290" y2="94" stroke="{t['rose']}" stroke-width="1.8" opacity="0.7"/>
    <line x1="120" y1="130" x2="290" y2="132" stroke="{t['violet']}" stroke-width="1.8" opacity="0.7"/>
    <line x1="120" y1="130" x2="290" y2="170" stroke="{t['amber']}" stroke-width="1.5" opacity="0.55"/>
    <line x1="120" y1="130" x2="290" y2="208" stroke="{t['rose']}" stroke-width="1.5" opacity="0.55"/>

    <circle r="3.5" fill="{t['amber']}">
      <animateMotion dur="2.6s" repeatCount="indefinite" path="M 120 130 L 290 56"/>
    </circle>
    <circle r="3.5" fill="{t['rose']}">
      <animateMotion dur="3.0s" repeatCount="indefinite" path="M 120 130 L 290 132"/>
    </circle>

    <!-- Central Selected Movie -->
    <rect x="24" y="96" width="118" height="68" rx="10" fill="{t['bg']}" stroke="{t['amber']}" stroke-width="2"/>
    <text x="83" y="124" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10.5" font-weight="700" fill="{t['amber']}">QUERY MOVIE</text>
    <text x="83" y="144" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="{t['text']}">Selected Film</text>

    <!-- 5 Recommended Frames -->
    <rect x="290" y="42" width="140" height="28" rx="6" fill="{t['bg']}" stroke="{t['amber']}"/><text x="302" y="60" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">#1 Top Match</text>
    <rect x="290" y="80" width="140" height="28" rx="6" fill="{t['bg']}" stroke="{t['rose']}"/><text x="302" y="98" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">#2 High Sim</text>
    <rect x="290" y="118" width="140" height="28" rx="6" fill="{t['bg']}" stroke="{t['violet']}"/><text x="302" y="136" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">#3 Related</text>
    <rect x="290" y="156" width="140" height="28" rx="6" fill="{t['bg']}" stroke="{t['border']}"/><text x="302" y="174" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">#4 Related</text>
    <rect x="290" y="194" width="140" height="28" rx="6" fill="{t['bg']}" stroke="{t['border']}"/><text x="302" y="212" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">#5 Related</text>
  </g>
</svg>'''
    return s


def build_architecture(t: dict) -> str:
    s = header(1200, 360, t, "Offline Preprocessing and Online Streamlit Architecture")
    s += f'''
  <text x="40" y="40" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['amber']}">SYSTEM ARCHITECTURE · OFFLINE TRAINING VS ONLINE INFERENCE</text>

  <!-- Offline Zone -->
  <rect x="40" y="58" width="1120" height="128" rx="12" fill="{t['surface']}" stroke="{t['amber']}" stroke-width="1.2"/>
  <text x="58" y="82" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['amber']}">OFFLINE PIPELINE (JUPYTER NOTEBOOK)</text>

  <rect x="58" y="98" width="190" height="68" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
  <text x="153" y="126" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['text']}">movies.csv</text>
  <text x="153" y="146" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">4,803 × 24</text>

  <line x1="248" y1="132" x2="288" y2="132" stroke="{t['amber']}" stroke-width="2" marker-end="url(#arrAmber)"/>

  <rect x="294" y="98" width="210" height="68" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
  <text x="399" y="126" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['text']}">Feature Engineering</text>
  <text x="399" y="146" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">fillna('') + concat 5</text>

  <line x1="504" y1="132" x2="544" y2="132" stroke="{t['amber']}" stroke-width="2" marker-end="url(#arrAmber)"/>

  <rect x="550" y="98" width="200" height="68" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
  <text x="650" y="126" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['text']}">TfidfVectorizer()</text>
  <text x="650" y="146" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">(4803, 17318) CSR</text>

  <line x1="750" y1="132" x2="790" y2="132" stroke="{t['amber']}" stroke-width="2" marker-end="url(#arrAmber)"/>

  <rect x="796" y="98" width="180" height="68" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
  <text x="886" y="126" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['text']}">cosine_similarity</text>
  <text x="886" y="146" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">(4803, 4803) float64</text>

  <line x1="976" y1="132" x2="1012" y2="132" stroke="{t['rose']}" stroke-width="2" marker-end="url(#arrRose)"/>

  <rect x="1018" y="98" width="124" height="68" rx="8" fill="{t['bg']}" stroke="{t['rose']}"/>
  <text x="1080" y="126" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11.5" font-weight="700" fill="{t['rose']}">Pickle Export</text>
  <text x="1080" y="146" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10.5" fill="{t['muted']}">movies &amp; sim</text>

  <!-- Online Zone -->
  <rect x="40" y="206" width="1120" height="128" rx="12" fill="{t['surface']}" stroke="{t['violet']}" stroke-width="1.2"/>
  <text x="58" y="230" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['violet']}">ONLINE APPLICATION (app.py · STREAMLIT)</text>

  <rect x="58" y="246" width="200" height="68" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
  <text x="158" y="274" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['text']}">User Movie Input</text>
  <text x="158" y="294" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">st.text_input()</text>

  <line x1="258" y1="280" x2="304" y2="280" stroke="{t['violet']}" stroke-width="2" marker-end="url(#arrViolet)"/>

  <rect x="310" y="246" width="220" height="68" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
  <text x="420" y="274" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['text']}">difflib Fuzzy Match</text>
  <text x="420" y="294" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">get_close_matches()[0]</text>

  <line x1="530" y1="280" x2="576" y2="280" stroke="{t['violet']}" stroke-width="2" marker-end="url(#arrViolet)"/>

  <rect x="582" y="246" width="240" height="68" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
  <text x="702" y="274" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['text']}">Similarity Lookup</text>
  <text x="702" y="294" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">sorted(enumerate)[1:6]</text>

  <line x1="822" y1="280" x2="868" y2="280" stroke="{t['rose']}" stroke-width="2" marker-end="url(#arrRose)"/>

  <rect x="874" y="246" width="268" height="68" rx="8" fill="{t['bg']}" stroke="{t['rose']}"/>
  <text x="1008" y="274" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['rose']}">Streamlit Output</text>
  <text x="1008" y="294" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">5 Recommended Titles</text>
</svg>'''
    return s


def build_ml_pipeline(t: dict) -> str:
    s = header(1200, 260, t, "Animated Machine Learning Pipeline")
    s += f'''
  <text x="40" y="40" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['rose']}">ANIMATED ML PIPELINE · METADATA TO TOP-5 RECOMMENDATIONS</text>

  <line x1="110" y1="140" x2="1090" y2="140" stroke="{t['border']}" stroke-width="3"/>
  <circle r="5" fill="{t['amber']}">
    <animateMotion dur="4s" repeatCount="indefinite" path="M 110 140 L 1090 140"/>
  </circle>

  <rect x="40" y="88" width="190" height="104" rx="10" fill="{t['surface']}" stroke="{t['amber']}"/>
  <text x="135" y="122" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['amber']}">1. Raw Dataset</text>
  <text x="135" y="146" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">4,803 movies</text>
  <text x="135" y="166" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">24 columns</text>

  <rect x="268" y="88" width="190" height="104" rx="10" fill="{t['surface']}" stroke="{t['rose']}"/>
  <text x="363" y="122" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['rose']}">2. Text Fusion</text>
  <text x="363" y="146" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">5 selected fields</text>
  <text x="363" y="166" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">fillna('')</text>

  <rect x="496" y="88" width="200" height="104" rx="10" fill="{t['surface']}" stroke="{t['violet']}"/>
  <text x="596" y="122" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['violet']}">3. TF-IDF Matrix</text>
  <text x="596" y="146" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">(4803, 17318)</text>
  <text x="596" y="166" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">124,266 nnz</text>

  <rect x="734" y="88" width="195" height="104" rx="10" fill="{t['surface']}" stroke="{t['amber']}"/>
  <text x="831" y="122" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['amber']}">4. Cosine Matrix</text>
  <text x="831" y="146" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">4,803 × 4,803</text>
  <text x="831" y="166" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">176.00 MB</text>

  <rect x="966" y="88" width="194" height="104" rx="10" fill="{t['surface']}" stroke="{t['rose']}"/>
  <text x="1063" y="122" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['rose']}">5. Top-5 Rank</text>
  <text x="1063" y="146" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">sorted[1:6]</text>
  <text x="1063" y="166" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">Streamlit UI</text>
</svg>'''
    return s


def build_feature_eng(t: dict) -> str:
    s = header(1200, 270, t, "Feature Engineering — 5-Field Metadata Combination")
    s += f'''
  <text x="40" y="40" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['amber']}">FEATURE ENGINEERING · REPRESENTATIVE RECORD: AVATAR (INDEX 0)</text>

  <rect x="40" y="68" width="208" height="90" rx="8" fill="{t['surface']}" stroke="{t['border']}"/>
  <text x="56" y="94" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['amber']}">genres</text>
  <text x="56" y="118" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">Action Adventure</text>
  <text x="56" y="136" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">Fantasy Sci-Fi</text>

  <rect x="268" y="68" width="208" height="90" rx="8" fill="{t['surface']}" stroke="{t['border']}"/>
  <text x="284" y="94" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['rose']}">keywords</text>
  <text x="284" y="118" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">culture clash future</text>
  <text x="284" y="136" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">space war colony</text>

  <rect x="496" y="68" width="208" height="90" rx="8" fill="{t['surface']}" stroke="{t['border']}"/>
  <text x="512" y="94" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['violet']}">tagline</text>
  <text x="512" y="118" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">Enter the World</text>
  <text x="512" y="136" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">of Pandora.</text>

  <rect x="724" y="68" width="208" height="90" rx="8" fill="{t['surface']}" stroke="{t['border']}"/>
  <text x="740" y="94" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['amber']}">cast</text>
  <text x="740" y="118" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">Sam Worthington</text>
  <text x="740" y="136" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">Zoe Saldana...</text>

  <rect x="952" y="68" width="208" height="90" rx="8" fill="{t['surface']}" stroke="{t['border']}"/>
  <text x="968" y="94" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['rose']}">director</text>
  <text x="968" y="118" font-family="ui-monospace, monospace" font-size="11" fill="{t['text']}">James Cameron</text>

  <rect x="40" y="182" width="1120" height="58" rx="8" fill="{t['surface']}" stroke="{t['violet']}" stroke-width="1.2"/>
  <text x="58" y="206" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['violet']}">combined_features[0]</text>
  <text x="58" y="226" font-family="ui-monospace, monospace" font-size="11.5" fill="{t['muted']}">"Action Adventure Fantasy Science Fiction culture clash future space war ... Enter the World of Pandora. Sam Worthington Zoe Saldana ... James Cameron"</text>
</svg>'''
    return s


def build_tfidf(t: dict) -> str:
    s = header(1200, 270, t, "TF-IDF Mathematical Foundation")
    s += f'''
  <text x="40" y="40" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['violet']}">TF-IDF WEIGHTING · MATHEMATICAL FORMULATION &amp; NOTEBOOK CONFIG</text>

  <rect x="40" y="68" width="360" height="164" rx="10" fill="{t['surface']}" stroke="{t['border']}"/>
  <text x="60" y="98" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['amber']}">1. Term Frequency &amp; IDF</text>
  <text x="60" y="130" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['text']}">TF(t, d) = count(t, d) / |d|</text>
  <text x="60" y="160" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['text']}">IDF(t) = ln((1 + N) / (1 + df(t))) + 1</text>
  <text x="60" y="190" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['rose']}">TF-IDF(t, d) = TF(t, d) × IDF(t)</text>

  <rect x="420" y="68" width="360" height="164" rx="10" fill="{t['surface']}" stroke="{t['border']}"/>
  <text x="440" y="98" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['rose']}">2. Illustrative Example (Not Model Output)</text>
  <text x="440" y="130" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">Common word ("action", df=1154):</text>
  <text x="440" y="150" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">  Lower IDF → moderate weight</text>
  <text x="440" y="180" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">Rare term ("pandora", df=1):</text>
  <text x="440" y="200" font-family="ui-monospace, monospace" font-size="12" fill="{t['amber']}">  High IDF → strong signal</text>

  <rect x="800" y="68" width="360" height="164" rx="10" fill="{t['surface']}" stroke="{t['violet']}"/>
  <text x="820" y="98" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['violet']}">3. Verified Notebook Output</text>
  <text x="820" y="130" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">TfidfVectorizer() (default)</text>
  <text x="820" y="156" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">Shape: (4803, 17318) CSR</text>
  <text x="820" y="182" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">Stored elements: 124,266</text>
  <text x="820" y="208" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">L2-normalized float64 rows</text>
</svg>'''
    return s


def build_cosine(t: dict) -> str:
    s = header(1200, 280, t, "Cosine Similarity Vector Geometry")
    s += f'''
  <text x="40" y="40" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['amber']}">COSINE SIMILARITY · GEOMETRIC INTERPRETATION</text>

  <!-- Vector Diagram -->
  <rect x="40" y="64" width="460" height="184" rx="10" fill="{t['surface']}" stroke="{t['border']}"/>
  <line x1="90" y1="216" x2="460" y2="216" stroke="{t['border']}" stroke-width="1.5"/>
  <line x1="90" y1="216" x2="90" y2="86" stroke="{t['border']}" stroke-width="1.5"/>
  <line x1="90" y1="216" x2="380" y2="106" stroke="{t['amber']}" stroke-width="2.5" marker-end="url(#arrAmber)"/>
  <line x1="90" y1="216" x2="420" y2="168" stroke="{t['rose']}" stroke-width="2.5" marker-end="url(#arrRose)"/>
  <path d="M 185 180 A 95 95 0 0 1 196 198" fill="none" stroke="{t['violet']}" stroke-width="2"/>
  <text x="208" y="192" font-family="ui-monospace, monospace" font-size="13" font-weight="700" fill="{t['violet']}">θ</text>
  <text x="386" y="104" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['amber']}">Movie A</text>
  <text x="424" y="172" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['rose']}">Movie B</text>

  <!-- Formula & Interpretation -->
  <rect x="524" y="64" width="636" height="184" rx="10" fill="{t['surface']}" stroke="{t['border']}"/>
  <text x="548" y="98" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['violet']}">FORMULA &amp; INTERPRETATION</text>
  <text x="548" y="132" font-family="ui-monospace, monospace" font-size="14" font-weight="700" fill="{t['text']}">cos(θ) = (A · B) / (||A|| ||B||)</text>
  <text x="548" y="166" font-family="ui-monospace, monospace" font-size="12" fill="{t['amber']}">• cos(θ) = 1.0  → Identical metadata direction (self-match)</text>
  <text x="548" y="192" font-family="ui-monospace, monospace" font-size="12" fill="{t['rose']}">• cos(θ) ∈ (0,1) → Shared genres, cast, keywords, director</text>
  <text x="548" y="218" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">• cos(θ) = 0.0  → Orthogonal (no overlapping TF-IDF terms)</text>
</svg>'''
    return s


def build_ranking(t: dict) -> str:
    s = header(1200, 280, t, "Recommendation Ranking Engine — The Dark Knight Rises")
    s += f'''
  <text x="40" y="40" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['rose']}">RECOMMENDATION RANKING · VERIFIED QUERY: "THE DARK KNIGHT RISES" (IDX 3)</text>
'''
    bars = [
        ("#1 Batman Begins", 0.5661, 480, t["amber"]),
        ("#2 The Dark Knight", 0.4739, 402, t["rose"]),
        ("#3 The Prestige", 0.2774, 235, t["violet"]),
        ("#4 Batman Returns", 0.2400, 204, t["amber"]),
        ("#5 Interstellar", 0.2064, 175, t["rose"]),
    ]
    for idx, (label, score, w, col) in enumerate(bars):
        y = 72 + idx * 38
        s += f'''
  <text x="40" y="{y + 18}" font-family="ui-monospace, monospace" font-size="12.5" font-weight="700" fill="{t['text']}">{label}</text>
  <rect x="260" y="{y}" width="520" height="24" rx="6" fill="{t['surface']}" stroke="{t['border']}"/>
  <rect x="260" y="{y}" width="{w}" height="24" rx="6" fill="{col}" opacity="0.88"/>
  <text x="{270 + w}" y="{y + 17}" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['text']}">{score:.4f}</text>
'''
    s += f'''
  <rect x="820" y="72" width="340" height="176" rx="10" fill="{t['surface']}" stroke="{t['border']}"/>
  <text x="840" y="102" font-family="ui-monospace, monospace" font-size="11.5" font-weight="700" fill="{t['amber']}">RANKING MECHANISM</text>
  <text x="840" y="130" font-family="ui-monospace, monospace" font-size="11.5" fill="{t['text']}">sorted(enumerate(sim[idx]),</text>
  <text x="840" y="148" font-family="ui-monospace, monospace" font-size="11.5" fill="{t['text']}">       reverse=True)[1:6]</text>
  <text x="840" y="182" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">Index [0] (self = 1.0) is</text>
  <text x="840" y="200" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">skipped via [1:6] slice.</text>
</svg>'''
    return s


def build_tech_stack(t: dict) -> str:
    s = header(1200, 240, t, "Technology Stack Ecosystem")
    s += f'''
  <text x="40" y="40" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['violet']}">TECHNOLOGY STACK · VERIFIED DEPENDENCIES</text>
'''
    cards = [
        ("DATA PROCESSING", "Pandas 2.1.4", "NumPy 1.26.2", t["amber"]),
        ("MACHINE LEARNING", "Scikit-learn 1.3.2", "TF-IDF &amp; Cosine", t["rose"]),
        ("APPLICATION UI", "Streamlit 1.29.0", "difflib (stdlib)", t["violet"]),
        ("PERSISTENCE", "Pickle (stdlib)", "movies.pkl / sim.pkl", t["amber"]),
        ("ENVIRONMENT", "Python 3.10+", "Jupyter Notebook", t["rose"]),
    ]
    for i, (cat, l1, l2, col) in enumerate(cards):
        x = 40 + i * 226
        s += f'''
  <rect x="{x}" y="68" width="210" height="136" rx="10" fill="{t['surface']}" stroke="{col}"/>
  <text x="{x + 16}" y="98" font-family="ui-monospace, monospace" font-size="10.5" font-weight="700" fill="{col}">{cat}</text>
  <text x="{x + 16}" y="134" font-family="system-ui, sans-serif" font-size="15" font-weight="700" fill="{t['text']}">{l1}</text>
  <text x="{x + 16}" y="160" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">{l2}</text>
'''
    s += "</svg>"
    return s


def build_analytics(t: dict) -> str:
    s = header(1200, 260, t, "Dataset Missing Values Analysis")
    s += f'''
  <text x="40" y="40" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['amber']}">DATASET ANALYTICS · MISSING VALUES IN SELECTED FEATURES (N = 4,803)</text>
'''
    rows = [
        ("tagline", 844, 520, t["rose"]),
        ("keywords", 412, 254, t["amber"]),
        ("cast", 43, 28, t["violet"]),
        ("director", 30, 20, t["amber"]),
        ("genres", 28, 18, t["violet"]),
    ]
    for idx, (col_name, count, w, col) in enumerate(rows):
        y = 70 + idx * 34
        s += f'''
  <text x="40" y="{y + 16}" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['text']}">{col_name}</text>
  <rect x="150" y="{y}" width="540" height="22" rx="5" fill="{t['surface']}" stroke="{t['border']}"/>
  <rect x="150" y="{y}" width="{w}" height="22" rx="5" fill="{col}"/>
  <text x="{162 + w}" y="{y + 15}" font-family="ui-monospace, monospace" font-size="11.5" fill="{t['text']}">{count} missing ({count/4803*100:.1f}%)</text>
'''
    s += f'''
  <rect x="760" y="70" width="400" height="156" rx="10" fill="{t['surface']}" stroke="{t['border']}"/>
  <text x="780" y="100" font-family="ui-monospace, monospace" font-size="11.5" font-weight="700" fill="{t['rose']}">IMPUTATION STRATEGY</text>
  <text x="780" y="130" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">df[feature].fillna('')</text>
  <text x="780" y="158" font-family="system-ui, sans-serif" font-size="12.5" fill="{t['muted']}">Prevents NaN propagation during</text>
  <text x="780" y="178" font-family="system-ui, sans-serif" font-size="12.5" fill="{t['muted']}">string concatenation &amp; TF-IDF.</text>
</svg>'''
    return s


def build_footer(t: dict) -> str:
    s = header(1200, 140, t, "Cinematic Intelligence Footer")
    s += f'''
  <text x="600" y="58" text-anchor="middle" font-family="system-ui, sans-serif" font-size="22" font-weight="800" fill="url(#cinGrad)">Movie Recommendation System</text>
  <text x="600" y="88" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['muted']}">Built by Shriram Narayanan · Content-Based ML · TF-IDF &amp; Cosine Similarity · Streamlit</text>
  <text x="600" y="112" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="{t['amber']}">github.com/Shriram0029/movie-recommendation-system</text>
</svg>'''
    return s


ASSETS = {
    "banners/hero": build_hero,
    "architecture/system-architecture": build_architecture,
    "workflows/ml-pipeline": build_ml_pipeline,
    "feature-engineering/feature-combination": build_feature_eng,
    "mathematics/tfidf-math": build_tfidf,
    "mathematics/cosine-similarity": build_cosine,
    "recommendation/ranking-engine": build_ranking,
    "technology/tech-stack": build_tech_stack,
    "analytics/dataset-similarity": build_analytics,
    "footer/closing-banner": build_footer,
}


def main() -> None:
    count = 0
    for rel, builder in ASSETS.items():
        for theme_name, palette in THEMES.items():
            svg = builder(palette)
            ET.fromstring(svg)
            out = ROOT / f"{rel}-{theme_name}.svg"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(svg, encoding="utf-8")
            count += 1
    print(f"Generated and XML-validated {count} SVGs under {ROOT}")


if __name__ == "__main__":
    main()
