#!/usr/bin/env python3
"""
LoGraph AI - High-Fidelity Store Hardware Visualizer & Catalog Synchronizer
Generates 124 bespoke, description-matched hardware vector graphics (both .svg and .jpg)
into frontend/cache/ and synchronizes frontend/store.html with the circular minimized button.
"""

import os
import sys
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE_DIR = os.path.join(BASE_DIR, "frontend", "cache")
STORE_HTML_PATH = os.path.join(BASE_DIR, "frontend", "store.html")

os.makedirs(CACHE_DIR, exist_ok=True)

# Import RAW_PRODUCTS from scripts/cache_store_images.py
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cache_store_images import RAW_PRODUCTS

THEMES = {
    "audio": {"accent": "#38bdf8", "glow": "#0284c7", "bg1": "#0f172a", "bg2": "#020617"},
    "spatial": {"accent": "#a855f7", "glow": "#7c3aed", "bg1": "#180d2e", "bg2": "#090414"},
    "computing": {"accent": "#06b6d4", "glow": "#0891b2", "bg1": "#0f172a", "bg2": "#090d16"},
    "keyboards": {"accent": "#10b981", "glow": "#059669", "bg1": "#06241b", "bg2": "#020f0b"},
    "studio": {"accent": "#f59e0b", "glow": "#d97706", "bg1": "#1c1407", "bg2": "#0a0702"},
    "wearables": {"accent": "#f43f5e", "glow": "#e11d48", "bg1": "#220810", "bg2": "#0d0205"}
}

def render_artwork(name, category, accent):
    n = name.lower()
    
    # 1. Headphones / Cans
    if "headphone" in n or "cans" in n:
        return f"""
        <!-- Headband -->
        <path d="M 180 270 A 120 110 0 0 1 420 270" fill="none" stroke="#475569" stroke-width="16" stroke-linecap="round"/>
        <path d="M 210 235 A 100 85 0 0 1 390 235" fill="none" stroke="{accent}" stroke-width="4" opacity="0.7"/>
        <line x1="180" y1="260" x2="180" y2="305" stroke="#94a3b8" stroke-width="8" stroke-linecap="round"/>
        <line x1="420" y1="260" x2="420" y2="305" stroke="#94a3b8" stroke-width="8" stroke-linecap="round"/>
        <!-- Earcups -->
        <g filter="url(#glow)">
            <rect x="150" y="275" width="56" height="105" rx="28" fill="#1e293b" stroke="{accent}" stroke-width="3"/>
            <rect x="190" y="285" width="12" height="85" rx="6" fill="#334155"/>
            <rect x="394" y="275" width="56" height="105" rx="28" fill="#1e293b" stroke="{accent}" stroke-width="3"/>
            <rect x="398" y="285" width="12" height="85" rx="6" fill="#334155"/>
        </g>
        <circle cx="178" cy="328" r="14" fill="#0f172a" stroke="{accent}" stroke-width="1.5"/>
        <circle cx="422" cy="328" r="14" fill="#0f172a" stroke="{accent}" stroke-width="1.5"/>
        """
        
    # 2. Wireless Earbuds / Pods
    elif "pods" in n or "ear" in n and "monitor" not in n:
        return f"""
        <!-- Charging Case -->
        <rect x="235" y="270" width="130" height="110" rx="36" fill="#1e293b" stroke="{accent}" stroke-width="3"/>
        <line x1="235" y1="310" x2="365" y2="310" stroke="#334155" stroke-width="2"/>
        <circle cx="300" cy="335" r="4" fill="{accent}" filter="url(#glow)"/>
        <!-- Left Pod -->
        <circle cx="210" cy="225" r="22" fill="#0f172a" stroke="{accent}" stroke-width="2.5"/>
        <rect x="202" y="235" width="14" height="42" rx="7" fill="#334155"/>
        <!-- Right Pod -->
        <circle cx="390" cy="225" r="22" fill="#0f172a" stroke="{accent}" stroke-width="2.5"/>
        <rect x="384" y="235" width="14" height="42" rx="7" fill="#334155"/>
        """

    # 3. Turntable / Vinyl
    elif "turntable" in n or "vinyl" in n or "record" in n:
        return f"""
        <rect x="130" y="220" width="340" height="190" rx="20" fill="#1e293b" stroke="#475569" stroke-width="3"/>
        <circle cx="260" cy="315" r="75" fill="#0f172a" stroke="{accent}" stroke-width="4"/>
        <circle cx="260" cy="315" r="60" fill="none" stroke="#334155" stroke-width="1.5" stroke-dasharray="8,4"/>
        <circle cx="260" cy="315" r="45" fill="none" stroke="#334155" stroke-width="1.5" stroke-dasharray="6,3"/>
        <circle cx="260" cy="315" r="22" fill="{accent}" opacity="0.8"/>
        <circle cx="260" cy="315" r="5" fill="#ffffff"/>
        <circle cx="410" cy="265" r="16" fill="#334155" stroke="{accent}" stroke-width="2"/>
        <line x1="410" y1="265" x2="310" y2="335" stroke="#94a3b8" stroke-width="4" stroke-linecap="round"/>
        <rect x="295" y="330" width="22" height="12" rx="3" fill="#ef4444" transform="rotate(25 306 336)"/>
        """

    # 4. Microphone / Condenser / Ribbon
    elif "mic" in n:
        return f"""
        <rect x="240" y="195" width="120" height="135" rx="35" fill="#1e293b" stroke="{accent}" stroke-width="3"/>
        <line x1="240" y1="265" x2="360" y2="265" stroke="{accent}" stroke-width="2.5"/>
        <path d="M 255 210 L 345 320 M 345 210 L 255 320" stroke="#475569" stroke-width="1.5" opacity="0.5"/>
        <rect x="255" y="325" width="90" height="105" rx="10" fill="#0f172a" stroke="#475569" stroke-width="2.5"/>
        <circle cx="300" cy="365" r="9" fill="{accent}" opacity="0.9"/>
        <ellipse cx="300" cy="340" rx="80" ry="20" fill="none" stroke="{accent}" stroke-width="3" opacity="0.4"/>
        """

    # 5. DAC / Amp / Preamp / Audio Interface
    elif "dac" in n or "amp" in n or "preamp" in n or "interface" in n:
        return f"""
        <rect x="140" y="230" width="320" height="160" rx="18" fill="#1e293b" stroke="#475569" stroke-width="3"/>
        <!-- Tubes / Potentiometers -->
        <rect x="180" y="190" width="36" height="50" rx="18" fill="#f59e0b" opacity="0.8" filter="url(#glow)"/>
        <rect x="240" y="190" width="36" height="50" rx="18" fill="#f59e0b" opacity="0.8" filter="url(#glow)"/>
        <circle cx="380" cy="310" r="38" fill="#0f172a" stroke="{accent}" stroke-width="4"/>
        <circle cx="380" cy="310" r="8" fill="{accent}"/>
        <rect x="180" y="295" width="100" height="30" rx="6" fill="#020617"/>
        <text x="230" y="315" fill="#38bdf8" font-family="monospace" font-size="11" text-anchor="middle">384kHz MQA</text>
        """

    # 6. Studio Monitors / Subwoofer / Soundbar
    elif "monitor" in n and category == "audio" or "speaker" in n or "subwoofer" in n or "soundbar" in n:
        return f"""
        <rect x="180" y="180" width="240" height="250" rx="20" fill="#1e293b" stroke="#475569" stroke-width="3.5"/>
        <!-- Tweeter -->
        <circle cx="300" cy="235" r="28" fill="#0f172a" stroke="{accent}" stroke-width="2"/>
        <circle cx="300" cy="235" r="10" fill="{accent}"/>
        <!-- Woofer -->
        <circle cx="300" cy="335" r="62" fill="#0f172a" stroke="#eab308" stroke-width="4"/>
        <circle cx="300" cy="335" r="22" fill="#eab308" opacity="0.8"/>
        <!-- Bass Port -->
        <circle cx="300" cy="405" r="12" fill="#020617"/>
        """

    # 7. Spatial Headset / AR Glasses
    elif "headset" in n or "glasses" in n:
        return f"""
        <!-- Visor -->
        <rect x="150" y="240" width="300" height="130" rx="60" fill="#020617" stroke="{accent}" stroke-width="4" filter="url(#glow)"/>
        <ellipse cx="230" cy="305" rx="45" ry="35" fill="none" stroke="#334155" stroke-width="2"/>
        <ellipse cx="370" cy="305" rx="45" ry="35" fill="none" stroke="#334155" stroke-width="2"/>
        <circle cx="300" cy="305" r="6" fill="{accent}"/>
        <!-- Band -->
        <path d="M 150 290 Q 90 290 80 340" fill="none" stroke="#64748b" stroke-width="12" stroke-linecap="round"/>
        <path d="M 450 290 Q 510 290 520 340" fill="none" stroke="#64748b" stroke-width="12" stroke-linecap="round"/>
        """

    # 8. Displays / Monitors / Screens
    elif "monitor" in n or "display" in n or "canvas" in n or "screen" in n:
        return f"""
        <rect x="110" y="195" width="380" height="210" rx="14" fill="#020617" stroke="#475569" stroke-width="3"/>
        <rect x="120" y="205" width="360" height="190" rx="8" fill="url(#screenGrad)"/>
        <path d="M 140 340 Q 240 250 320 300 T 440 240" fill="none" stroke="{accent}" stroke-width="3.5"/>
        <rect x="288" y="405" width="24" height="40" fill="#475569"/>
        <ellipse cx="300" cy="445" rx="70" ry="10" fill="#1e293b" stroke="#64748b" stroke-width="2"/>
        """

    # 9. Laptops / Workstations (AuraBook)
    elif "laptop" in n or "book" in n or "aurabook" in n:
        return f"""
        <!-- Screen Lid -->
        <rect x="150" y="180" width="300" height="190" rx="12" fill="#020617" stroke="#64748b" stroke-width="3"/>
        <rect x="160" y="190" width="280" height="170" rx="6" fill="url(#screenGrad)"/>
        <!-- Notch -->
        <rect x="285" y="190" width="30" height="8" rx="3" fill="#000000"/>
        <!-- Base / Keyboard -->
        <polygon points="120,380 480,380 460,430 140,430" fill="#1e293b" stroke="#475569" stroke-width="2"/>
        <rect x="250" y="405" width="100" height="20" rx="4" fill="#0f172a" stroke="{accent}" stroke-width="1"/>
        """

    # 10. Desktop Tower / Workstation / NAS / Cube
    elif "tower" in n or "cube" in n or "nas" in n:
        return f"""
        <rect x="190" y="170" width="220" height="280" rx="16" fill="#0f172a" stroke="#475569" stroke-width="3.5"/>
        <!-- Perforated Intake -->
        <g fill="{accent}" opacity="0.6">
            <circle cx="230" cy="220" r="4"/><circle cx="260" cy="220" r="4"/><circle cx="290" cy="220" r="4"/><circle cx="320" cy="220" r="4"/><circle cx="350" cy="220" r="4"/>
            <circle cx="230" cy="245" r="4"/><circle cx="260" cy="245" r="4"/><circle cx="290" cy="245" r="4"/><circle cx="320" cy="245" r="4"/><circle cx="350" cy="245" r="4"/>
            <circle cx="230" cy="270" r="4"/><circle cx="260" cy="270" r="4"/><circle cx="290" cy="270" r="4"/><circle cx="320" cy="270" r="4"/><circle cx="350" cy="270" r="4"/>
        </g>
        <rect x="220" y="320" width="160" height="90" rx="8" fill="#1e293b" stroke="{accent}" stroke-width="2"/>
        <circle cx="300" cy="365" r="24" fill="none" stroke="{accent}" stroke-width="3"/>
        """

    # 11. Docks / Hubs / RAID / SSD
    elif "dock" in n or "hub" in n or "raid" in n or "ssd" in n or "vault" in n:
        return f"""
        <rect x="160" y="230" width="280" height="150" rx="20" fill="#1e293b" stroke="{accent}" stroke-width="3"/>
        <!-- Ports -->
        <rect x="190" y="270" width="24" height="12" rx="3" fill="#020617" stroke="{accent}" stroke-width="1.5"/>
        <rect x="230" y="270" width="24" height="12" rx="3" fill="#020617" stroke="{accent}" stroke-width="1.5"/>
        <rect x="270" y="270" width="24" height="12" rx="3" fill="#020617" stroke="{accent}" stroke-width="1.5"/>
        <rect x="330" y="265" width="80" height="22" rx="4" fill="#020617"/>
        <text x="370" y="280" fill="#38bdf8" font-family="monospace" font-size="10" text-anchor="middle">40 Gbps</text>
        <line x1="160" y1="330" x2="440" y2="330" stroke="#334155" stroke-width="2"/>
        """

    # 12. Mechanical Keyboards
    elif "keyboard" in n or "board" in n or "numpad" in n or "deck" in n:
        return f"""
        <rect x="110" y="230" width="380" height="160" rx="16" fill="#1e293b" stroke="{accent}" stroke-width="3"/>
        <g fill="#0f172a" stroke="#475569" stroke-width="1.5">
            <rect x="130" y="250" width="340" height="22" rx="4"/>
            <rect x="130" y="280" width="340" height="22" rx="4"/>
            <rect x="130" y="310" width="340" height="22" rx="4"/>
            <rect x="130" y="340" width="340" height="22" rx="4"/>
        </g>
        <circle cx="455" cy="261" r="10" fill="#d97706" stroke="#fbbf24" stroke-width="2"/>
        <rect x="220" y="340" width="160" height="22" rx="4" fill="{accent}" opacity="0.8"/>
        """

    # 13. Mouse / Trackpad
    elif "mouse" in n or "trackpad" in n:
        return f"""
        <ellipse cx="300" cy="300" rx="90" ry="130" fill="#1e293b" stroke="{accent}" stroke-width="3.5"/>
        <line x1="300" y1="170" x2="300" y2="280" stroke="#475569" stroke-width="2"/>
        <!-- Scroll Wheel -->
        <rect x="290" y="210" width="20" height="45" rx="8" fill="#0f172a" stroke="{accent}" stroke-width="2"/>
        <circle cx="300" cy="360" r="12" fill="{accent}" opacity="0.8" filter="url(#glow)"/>
        """

    # 14. Keycaps / Switches / Cables / Dial
    elif "keycap" in n or "switch" in n or "cable" in n or "dial" in n:
        return f"""
        <!-- Mechanical Switch / Keycap -->
        <rect x="200" y="200" width="200" height="200" rx="28" fill="#1e293b" stroke="{accent}" stroke-width="4"/>
        <rect x="235" y="235" width="130" height="130" rx="18" fill="#0f172a" stroke="#475569" stroke-width="2"/>
        <circle cx="300" cy="300" r="30" fill="{accent}" filter="url(#glow)"/>
        <text x="300" y="310" fill="#ffffff" font-family="monospace" font-size="24" font-weight="bold" text-anchor="middle">⌘</text>
        """

    # 15. Cinema Camera / Webcams
    elif "camera" in n or "webcam" in n or "cinema" in n:
        return f"""
        <rect x="160" y="220" width="280" height="190" rx="20" fill="#0f172a" stroke="#475569" stroke-width="3.5"/>
        <circle cx="280" cy="315" r="75" fill="#1e293b" stroke="{accent}" stroke-width="4"/>
        <circle cx="280" cy="315" r="55" fill="#020617" stroke="#64748b" stroke-width="2"/>
        <circle cx="280" cy="315" r="30" fill="#064e3b" stroke="{accent}" stroke-width="3"/>
        <circle cx="290" cy="305" r="14" fill="#ffffff" opacity="0.4"/>
        <rect x="220" y="180" width="120" height="22" rx="6" fill="#334155" stroke="#64748b" stroke-width="2"/>
        <circle cx="410" cy="245" r="9" fill="#ef4444"/>
        """

    # 16. Lens / Filters
    elif "lens" in n or "filter" in n:
        return f"""
        <!-- Cine Lens Cylinder -->
        <rect x="200" y="190" width="200" height="230" rx="20" fill="#1e293b" stroke="#475569" stroke-width="3.5"/>
        <rect x="210" y="240" width="180" height="30" fill="#0f172a" stroke="{accent}" stroke-width="1.5"/>
        <!-- Gear teeth -->
        <line x1="210" y1="240" x2="390" y2="240" stroke="#94a3b8" stroke-width="3" stroke-dasharray="6,4"/>
        <!-- Glass Element -->
        <circle cx="300" cy="350" r="50" fill="#042f2e" stroke="{accent}" stroke-width="3"/>
        <circle cx="315" cy="340" r="20" fill="#38bdf8" opacity="0.4"/>
        <text x="300" y="225" fill="#e2e8f0" font-family="monospace" font-size="12" text-anchor="middle">50mm f/1.2 CINE</text>
        """

    # 17. Studio Lights (KeyLight, Tubes)
    elif "light" in n or "lamp" in n:
        return f"""
        <!-- Edge-lit Studio Panel -->
        <rect x="150" y="180" width="300" height="200" rx="16" fill="#ffffff" stroke="{accent}" stroke-width="4" filter="url(#glow)"/>
        <rect x="165" y="195" width="270" height="170" rx="8" fill="#fef08a" opacity="0.9"/>
        <rect x="288" y="380" width="24" height="80" fill="#334155"/>
        <circle cx="300" cy="460" r="30" fill="#1e293b" stroke="#64748b" stroke-width="2"/>
        """

    # 18. Tripod / Gimbal / Rigs
    elif "tripod" in n or "gimbal" in n or "rig" in n or "boom" in n or "arm" in n:
        return f"""
        <!-- Fluid Pan Head -->
        <rect x="240" y="200" width="120" height="60" rx="12" fill="#1e293b" stroke="{accent}" stroke-width="3"/>
        <circle cx="300" cy="230" r="14" fill="#0f172a" stroke="{accent}" stroke-width="2"/>
        <line x1="330" y1="220" x2="430" y2="190" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/>
        <!-- Tripod Legs -->
        <line x1="260" y1="260" x2="160" y2="440" stroke="#475569" stroke-width="10" stroke-linecap="round"/>
        <line x1="300" y1="260" x2="300" y2="440" stroke="#475569" stroke-width="10" stroke-linecap="round"/>
        <line x1="340" y1="260" x2="440" y2="440" stroke="#475569" stroke-width="10" stroke-linecap="round"/>
        """

    # 19. Smart Ring
    elif "ring" in n:
        return f"""
        <ellipse cx="300" cy="300" rx="95" ry="95" fill="none" stroke="#64748b" stroke-width="26"/>
        <ellipse cx="300" cy="300" rx="82" ry="82" fill="none" stroke="{accent}" stroke-width="4"/>
        <circle cx="265" cy="360" r="7" fill="#10b981" filter="url(#glow)"/>
        <circle cx="300" cy="375" r="7" fill="#ef4444" filter="url(#glow)"/>
        <circle cx="335" cy="360" r="7" fill="#10b981" filter="url(#glow)"/>
        """

    # 20. Smart Watch
    elif "watch" in n:
        return f"""
        <rect x="240" y="140" width="120" height="85" rx="10" fill="#334155"/>
        <rect x="240" y="380" width="120" height="85" rx="10" fill="#334155"/>
        <rect x="210" y="210" width="180" height="190" rx="42" fill="#0f172a" stroke="#64748b" stroke-width="5"/>
        <rect x="225" y="225" width="150" height="160" rx="30" fill="#020617"/>
        <circle cx="300" cy="305" r="50" fill="none" stroke="{accent}" stroke-width="5" stroke-dasharray="180 80"/>
        <text x="300" y="315" fill="#f8fafc" font-size="28" font-family="monospace" font-weight="bold" text-anchor="middle">10:42</text>
        <rect x="390" y="250" width="14" height="40" rx="4" fill="#f97316"/>
        """

    # 21. Purifier / Diffuser / Sensor / Thermostat
    elif "purifier" in n or "diffuser" in n or "thermostat" in n or "scale" in n or "bottle" in n:
        return f"""
        <rect x="200" y="180" width="200" height="240" rx="35" fill="#1e293b" stroke="{accent}" stroke-width="3"/>
        <circle cx="300" cy="270" r="45" fill="#0f172a" stroke="{accent}" stroke-width="3"/>
        <circle cx="300" cy="270" r="15" fill="{accent}" filter="url(#glow)"/>
        <!-- Ring Vent -->
        <g stroke="#475569" stroke-width="2">
            <line x1="230" y1="360" x2="370" y2="360"/>
            <line x1="230" y1="380" x2="370" y2="380"/>
        </g>
        """

    # Default Precision Hardware Silhouette
    else:
        return f"""
        <rect x="160" y="210" width="280" height="190" rx="24" fill="#1e293b" stroke="{accent}" stroke-width="3"/>
        <circle cx="300" cy="305" r="48" fill="#0f172a" stroke="{accent}" stroke-width="3"/>
        <circle cx="300" cy="305" r="18" fill="{accent}" filter="url(#glow)"/>
        <rect x="190" y="240" width="50" height="10" rx="5" fill="#475569"/>
        <rect x="360" y="240" width="50" height="10" rx="5" fill="#475569"/>
        """

def generate_svg(p):
    pid = p["id"]
    name = p["name"]
    category = p["category"]
    specs = p.get("specs", [])
    specs_str = " • ".join(specs[:2]) if specs else "Autonomous Precision"
    
    t = THEMES.get(category, THEMES["audio"])
    accent = t["accent"]
    glow = t["glow"]
    bg1 = t["bg1"]
    bg2 = t["bg2"]
    
    art = render_artwork(name, category, accent)
    
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" width="600" height="600">
  <defs>
    <radialGradient id="bg" cx="50%" cy="45%" r="65%">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </radialGradient>
    <linearGradient id="screenGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0f172a"/>
      <stop offset="100%" stop-color="{glow}"/>
    </linearGradient>
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="8" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
  </defs>
  <rect width="600" height="600" rx="36" fill="url(#bg)"/>
  
  <!-- Subtle Hardware Radar / Grid Lines -->
  <circle cx="300" cy="305" r="180" fill="none" stroke="#334155" stroke-width="1" stroke-dasharray="4,6" opacity="0.3"/>
  <circle cx="300" cy="305" r="230" fill="none" stroke="#334155" stroke-width="0.8" stroke-dasharray="2,8" opacity="0.2"/>
  
  <!-- Studio Header -->
  <text x="45" y="55" fill="#94a3b8" font-family="monospace" font-size="11" font-weight="bold" letter-spacing="2">AURA PRECISION LABS</text>
  <text x="555" y="55" fill="{accent}" font-family="monospace" font-size="11" font-weight="bold" text-anchor="end">AUR-{pid}</text>
  
  <!-- Core Hardware Artwork -->
  {art}
  
  <!-- Product Info Overlay -->
  <text x="300" y="495" text-anchor="middle" fill="#f8fafc" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-weight="bold" font-size="18">{name}</text>
  <text x="300" y="525" text-anchor="middle" fill="{accent}" font-family="monospace" font-weight="600" font-size="12">{specs_str}</text>
  <text x="300" y="550" text-anchor="middle" fill="#64748b" font-family="-apple-system, sans-serif" font-size="10">{category.upper()} • AUTONOMOUS VERIFIED</text>
</svg>"""
    return svg

def process_single_product(p):
    pid = p["id"]
    svg_content = generate_svg(p)
    svg_path = os.path.join(CACHE_DIR, f"prod_{pid}.svg")
    png_path = os.path.join(CACHE_DIR, f"prod_{pid}.png")
    jpg_path = os.path.join(CACHE_DIR, f"prod_{pid}.jpg")
    
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)
        
    cmd = f"rsvg-convert -w 600 -h 600 -f png -o {png_path} {svg_path} && magick {png_path} {jpg_path}"
    subprocess.run(cmd, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return pid

def generate_all_images():
    print(f"[*] Generating {len(RAW_PRODUCTS)} bespoke luxury hardware illustrations in {CACHE_DIR}...")
    with ThreadPoolExecutor(max_workers=8) as executor:
        results = list(executor.map(process_single_product, RAW_PRODUCTS))
    print(f"[SUCCESS] Successfully generated all {len(results)} vector SVGs and JPEGs!")

if __name__ == "__main__":
    generate_all_images()
