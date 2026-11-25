#!/usr/bin/env python3
"""
LoGraph AI - High-Fidelity Store Hardware Visualizer & Catalog Synchronizer
Generates 124 bespoke, description-matched hardware vector graphics (both .svg and .jpg)
into frontend/cache/ and synchronizes frontend/store.html with the circular minimized button.
"""

import os
import sys
import json
import time
import subprocess
from concurrent.futures import ThreadPoolExecutor

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE_DIR = os.path.join(BASE_DIR, "frontend", "cache")
STORE_HTML_PATH = os.path.join(BASE_DIR, "frontend", "store.html")

os.makedirs(CACHE_DIR, exist_ok=True)

# 124 Unique Luxury Consumer Tech Hardware Products
# Categories: audio, spatial, computing, keyboards, studio, wearables
RAW_PRODUCTS = [
    # ------------------ AUDIO & ACOUSTICS ------------------
    {'id': 1001, 'name': 'Aura Apex Wireless Headphones', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 499, 'rating': 4.9, 'reviews': 258, 'tag': 'Bestseller', 'desc': 'Custom 40mm titanium dynamic drivers, -45dB active noise cancellation, 60h battery.', 'specs': ['40mm Titanium', '-45dB ANC', '60h Battery']},
    {'id': 1002, 'name': 'Lumina Studio Reference Cans', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 649, 'rating': 4.8, 'reviews': 182, 'tag': 'Mastering Grade', 'desc': 'Open-back planar magnetic headphones for critical studio mixing and mastering.', 'specs': ['Planar Magnetic', 'Open-Back', '5Hz-54kHz']},
    {'id': 1003, 'name': 'Aura Pods Pro Gen 2', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 249, 'rating': 4.9, 'reviews': 412, 'tag': 'Popular', 'desc': 'True wireless in-ear monitors with adaptive audio transparency and spatial audio.', 'specs': ['Spatial Audio', 'H2 Sound Chip', '30h Case']},
    {'id': 1004, 'name': 'SonicPulse Hi-Fi Desktop DAC Amp', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 389, 'rating': 4.7, 'reviews': 94, 'tag': 'Audiophile', 'desc': 'Dual ESS Sabre ES9038PRO reference desktop headphone amplifier and MQA decoder.', 'specs': ['Dual Sabre DAC', '32-bit/768kHz', 'MQA Decoding']},
    {'id': 1005, 'name': 'Aura Broadcast Condenser Mic', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 329, 'rating': 4.8, 'reviews': 167, 'tag': 'Studio Grade', 'desc': 'Cardioid studio condenser microphone with internal shockmount and pop filter.', 'specs': ['XLR & USB-C', 'Zero Latency', '34mm Gold Capsule']},
    {'id': 1006, 'name': 'AnalogVibe Carbon Belt-Drive Turntable', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 799, 'rating': 4.9, 'reviews': 88, 'tag': 'Heritage', 'desc': 'Precision carbon fiber tonearm with Ortofon 2M Red cartridge and optical sensor.', 'specs': ['Carbon Tonearm', 'Ortofon 2M Red', 'Isolated Motor']},
    {'id': 1007, 'name': 'Aura Horizon Studio Monitors (Pair)', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 899, 'rating': 4.8, 'reviews': 121, 'tag': 'Nearfield', 'desc': 'Active 2-way nearfield studio monitors with waveguide ribbon tweeters and DSP.', 'specs': ['Bi-Amped 150W', 'Ribbon Tweeter', 'Room DSP EQ']},
    {'id': 1008, 'name': 'EchoWave Wireless Spatial Soundbar', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 699, 'rating': 4.7, 'reviews': 149, 'tag': 'Dolby Atmos', 'desc': 'Dolby Atmos 7.1.4 wireless spatial audio bar with upward firing ceiling drivers.', 'specs': ['Dolby Atmos', 'eARC HDMI', 'Wi-Fi Lossless']},
    {'id': 1009, 'name': 'Titanium Open-Ear Sport Drivers', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 179, 'rating': 4.6, 'reviews': 210, 'tag': 'Bone Conduction', 'desc': 'Bone conduction lightweight titanium band for situational awareness during running.', 'specs': ['Bone Conduction', 'IP68 Waterproof', '10h Battery']},
    {'id': 1010, 'name': 'Aura Tube Preamp & Headphone Stage', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 549, 'rating': 4.9, 'reviews': 73, 'tag': 'Warm Analog', 'desc': 'Twin 12AU7 vacuum tube stage delivering lush harmonic richness and headphone punch.', 'specs': ['Twin 12AU7 Tubes', 'Class A Circuit', 'Balanced XLR']},
    {'id': 1011, 'name': 'Resonance Wood Acoustic Diffuser', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 229, 'rating': 4.8, 'reviews': 64, 'tag': 'Acoustic Treatment', 'desc': 'Solid European beech quadratic residue sound diffuser for room reflection control.', 'specs': ['Solid Beechwood', 'QRD Formula', '400Hz-4kHz Band']},
    {'id': 1012, 'name': 'PulseOne Field Audio Recorder', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 399, 'rating': 4.7, 'reviews': 115, 'tag': '32-Bit Float', 'desc': 'Dual AD converter 32-bit float handheld audio field recorder with interchangeable mics.', 'specs': ['32-bit Float', 'Dual XLR Inputs', 'Timecode Sync']},
    {'id': 1013, 'name': 'Aura Pure IEM In-Ear Monitors', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 349, 'rating': 4.8, 'reviews': 154, 'tag': 'Balanced Armature', 'desc': 'Quad balanced armature drivers per ear with detachable 8-core silver braided cable.', 'specs': ['4 BA Drivers', '8-Core Silver Cable', 'Noise Isolation -26dB']},
    {'id': 1014, 'name': 'Aura Sub 10 Wireless Studio Subwoofer', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 749, 'rating': 4.9, 'reviews': 56, 'tag': 'Bass Extension', 'desc': '10-inch long-throw composite woofer with 300W Class-D amplifier down to 22Hz.', 'specs': ['300W Class-D', 'Down to 22Hz', 'Acoustic Tuning DSP']},
    {'id': 1015, 'name': 'StudioCraft Balanced Audio Interface', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 299, 'rating': 4.7, 'reviews': 189, 'tag': 'Low Latency', 'desc': 'Ultra-clean discrete microphone preamps with 192kHz/24-bit AD/DA conversion.', 'specs': ['192kHz Conversion', '2 Mic Preamps', 'Direct Monitoring']},
    {'id': 1016, 'name': 'VelvetTouch Headphone Stand', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 79, 'rating': 4.8, 'reviews': 320, 'tag': 'Accessory', 'desc': 'CNC milled aircraft aluminum headphone holder with padded vegan leather cradle.', 'specs': ['Aircraft Aluminum', 'Padded Leather', 'Non-slip Base']},
    {'id': 1017, 'name': 'DynamicVocal Ribbon Microphone', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 499, 'rating': 4.9, 'reviews': 42, 'tag': 'Figure-8', 'desc': 'Handcrafted 2-micron aluminum ribbon capsule for silky highs and vintage proximity.', 'specs': ['2-micron Ribbon', 'Neodymium Magnets', 'Custom Transformer']},
    {'id': 1018, 'name': 'Aura StreamPod Wireless Mic Kit', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 199, 'rating': 4.6, 'reviews': 230, 'tag': 'Creator', 'desc': 'Dual channel 2.4GHz wireless lavalier kit with onboard recording and magnetic clips.', 'specs': ['2.4GHz Digital', '32-bit Float Record', '14h Battery']},
    {'id': 1019, 'name': 'Sonance Room Acoustic Tuning Pod', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 149, 'rating': 4.7, 'reviews': 68, 'tag': 'Calibration', 'desc': 'Omnidirectional measurement microphone calibrated for Dirac Live and Room EQ Wizard.', 'specs': ['Calibrated Capsule', 'USB-C Direct', 'Dirac Compatible']},
    {'id': 1020, 'name': 'Aura SoundLink Bluetooth 5.4 Receiver', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 129, 'rating': 4.8, 'reviews': 175, 'tag': 'LDAC / aptX', 'desc': 'Lossless LDAC, aptX Adaptive, and AAC Bluetooth streamer with balanced 4.4mm output.', 'specs': ['LDAC 990kbps', '4.4mm Balanced', 'OLED Display']},
    {'id': 1021, 'name': 'MasterCraft XLR Audio Cable (3m)', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 59, 'rating': 4.9, 'reviews': 440, 'tag': 'Oxygen-Free', 'desc': 'Quad-conductor oxygen-free copper cable with Neutrik gold-plated connectors.', 'specs': ['Quad OFC Copper', 'Neutrik Gold XLR', 'Braid Shielding']},
    {'id': 1022, 'name': 'VocalShield Studio Pop Filter', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 49, 'rating': 4.8, 'reviews': 290, 'tag': 'Dual Layer', 'desc': 'Curved stainless steel micro-mesh pop screen with flexible gooseneck clamp.', 'specs': ['Stainless Mesh', 'Acoustically Transparent', 'Heavy-Duty Clamp']},
    {'id': 1023, 'name': 'AuraVinyl Precision Record Clamp', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 89, 'rating': 4.9, 'reviews': 112, 'tag': 'Audiophile', 'desc': 'Machined stainless steel turntable stabilizer clamp dampening LP vinyl resonance.', 'specs': ['420g Weight', 'Bullseye Level', 'Machined Steel']},
    {'id': 1024, 'name': 'SonicBed Acoustic Isolation Feet (4-pack)', 'category': 'audio', 'category_name': 'Audio & Acoustics', 'price': 99, 'rating': 4.8, 'reviews': 134, 'tag': 'Decoupling', 'desc': 'Viscoelastic polymer isolator feet decoupling studio monitors from desk vibrations.', 'specs': ['Viscoelastic Polymer', 'Up to 30kg Load', 'Sub-bass Clarity']},
    # ------------------ SPATIAL & DISPLAYS ------------------
    {'id': 1025, 'name': 'Aura Vision Pro Spatial Headset', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 2499, 'rating': 4.9, 'reviews': 103, 'tag': 'Spatial Computing', 'desc': 'Dual 4K micro-OLED displays with real-time eye & hand gesture tracking.', 'specs': ['Dual 4K Micro-OLED', 'Spatial OS', 'LiDAR Sensor']},
    {'id': 1026, 'name': 'UltraCurve 40 Pro 5K2K Monitor', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 1699, 'rating': 4.8, 'reviews': 171, 'tag': 'Nano IPS', 'desc': '40-inch curved Nano IPS display with 5120x2160 resolution, 98% DCI-P3, TB4.', 'specs': ['5K2K 5120x2160', 'Thunderbolt 4 96W', '120Hz Refresh']},
    {'id': 1027, 'name': 'StudioView 32 4K Retina Display', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 1299, 'rating': 4.9, 'reviews': 239, 'tag': 'Retina Grade', 'desc': '32-inch 4K IPS Black panel with 2000:1 contrast and factory color calibration.', 'specs': ['4K IPS Black', 'Delta E < 1', '600 Nits HDR']},
    {'id': 1028, 'name': 'Aura Spatial Lite AR Glasses', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 799, 'rating': 4.6, 'reviews': 194, 'tag': '76g Ultralight', 'desc': 'Ultralight augmented reality waveguide glasses with 1080p micro-LED optical engine.', 'specs': ['76g Ultralight', 'Waveguide Optics', '120Hz Refresh']},
    {'id': 1029, 'name': 'OmniVision 360 Spatial Sensor Kit', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 349, 'rating': 4.8, 'reviews': 75, 'tag': '6-DoF Tracking', 'desc': 'Six-degrees-of-freedom optical inside-out tracking beacon kit with sub-mm accuracy.', 'specs': ['6-DoF Tracking', 'Sub-millimeter', '10h Battery']},
    {'id': 1030, 'name': 'Aura Canvas 27 OLED Art Display', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 999, 'rating': 4.8, 'reviews': 88, 'tag': 'Matte OLED', 'desc': 'Matte finish anti-reflective 4K OLED art canvas with ambient light matching.', 'specs': ['Matte 4K OLED', 'True Black 0.0005nit', 'Wall Mount Hub']},
    {'id': 1031, 'name': 'ProArm Machined Aluminum Monitor Arm', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 249, 'rating': 4.9, 'reviews': 310, 'tag': 'Heavy-Duty', 'desc': 'Gas spring counterbalanced aluminum monitor mount supporting up to 49-inch ultrawides.', 'specs': ['Up to 18kg', 'Integrated Cable Guide', 'Full 360 Rotation']},
    {'id': 1032, 'name': 'ColorMaster Display Calibration Probe', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 289, 'rating': 4.8, 'reviews': 142, 'tag': 'Color Accuracy', 'desc': 'Precision optical colorimeter measuring OLED and mini-LED panels up to 3000 nits.', 'specs': ['Up to 3000 Nits', 'Optical Sensor', 'Custom 3D LUT']},
    {'id': 1033, 'name': 'Aura ScreenBar Halo Monitor Light', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 179, 'rating': 4.7, 'reviews': 405, 'tag': 'Eye Comfort', 'desc': 'Asymmetric optical monitor lamp with wireless dial control and ambient backlight.', 'specs': ['Zero Screen Glare', 'Wireless Control Dial', 'Ra95 Color Index']},
    {'id': 1034, 'name': 'PrismView Portable 16 2.5K OLED', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 499, 'rating': 4.8, 'reviews': 160, 'tag': 'Portable', 'desc': 'Ultrathin 600g secondary monitor with 2.5K 100% DCI-P3 OLED and single USB-C cable.', 'specs': ['16-inch 2.5K', '100% DCI-P3', '600g Magnesium']},
    {'id': 1035, 'name': 'SpatialTrack Motion Controller (Pair)', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 299, 'rating': 4.7, 'reviews': 84, 'tag': 'Haptic VR', 'desc': 'Ergonomic capacitive finger-tracking controllers with high-definition voice-coil haptics.', 'specs': ['Finger Capacitive', 'HD Voice-Coil', 'Magnetic Charging Dock']},
    {'id': 1036, 'name': 'Aura CinemaBeam 4K Laser Projector', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 1899, 'rating': 4.9, 'reviews': 67, 'tag': 'Ultra-Short Throw', 'desc': 'Triple laser ultra-short throw projector casting 120-inch 4K HDR at just 9 inches distance.', 'specs': ['Triple Laser', '3000 ANSI Lumens', 'Dolby Vision']},
    {'id': 1037, 'name': 'AmbientGlow Screen Sync Lightstrip', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 119, 'rating': 4.6, 'reviews': 220, 'tag': 'HDMI 2.1 Sync', 'desc': 'Individually addressable RGB lightstrip mirroring on-screen colors with 0-latency.', 'specs': ['HDMI 2.1 Sync', 'Zero Latency', 'Silicon Diffuser']},
    {'id': 1038, 'name': 'Machined Solid Walnut Dual Stand', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 219, 'rating': 4.9, 'reviews': 180, 'tag': 'Handcrafted', 'desc': 'Solid American black walnut desk riser supporting two 27-inch monitors.', 'specs': ['American Walnut', 'Matte Steel Legs', 'Wool Felt Shelf']},
    {'id': 1039, 'name': 'Aura GlareShield Magnetic Privacy Filter', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 89, 'rating': 4.7, 'reviews': 110, 'tag': 'Privacy', 'desc': 'Micro-louver optical film limiting display view to +/- 30 degrees with magnetic attachment.', 'specs': ['+/- 30 Deg Privacy', 'Magnetic Attachment', 'Blue Light Filter']},
    {'id': 1040, 'name': 'VividSync 8K Fiber Optic HDMI 2.1 (5m)', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 79, 'rating': 4.9, 'reviews': 290, 'tag': '48Gbps', 'desc': 'Active optical fiber HDMI cable supporting full 48Gbps 8K@60Hz and 4K@120Hz uncompressed.', 'specs': ['48Gbps Fiber', 'Zero EMI Noise', 'Gold Connectors']},
    {'id': 1041, 'name': 'Aura Stand Pro Studio Monitor Lift', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 329, 'rating': 4.8, 'reviews': 95, 'tag': 'Height Adjustable', 'desc': 'Motorized micro-stepper desk shelf raising screens with smooth memory presets.', 'specs': ['Dual Stepper Motor', 'OLED Controller', 'Wireless Charging Pad']},
    {'id': 1042, 'name': 'SpatialSound Ambisonic Array Mic', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 649, 'rating': 4.8, 'reviews': 48, 'tag': 'VR Audio', 'desc': 'Tetrahedral four-capsule ambisonic microphone capturing 360-degree spatial audio sphere.', 'specs': ['A-Format to B-Format', '4 Matched Capsules', 'VR/Spatial Video']},
    {'id': 1043, 'name': 'ProClean Microfiber Screen Care Kit', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 29, 'rating': 4.8, 'reviews': 560, 'tag': 'Nano-Texture Safe', 'desc': 'Alcohol-free optical surfactant and edge-stitched microfiber cloth for nano-texture glass.', 'specs': ['Nano-Texture Safe', 'Antistatic Formula', '200ml Refill']},
    {'id': 1044, 'name': 'Aura Horizon Display Wall Mount', 'category': 'spatial', 'category_name': 'Spatial & Displays', 'price': 149, 'rating': 4.9, 'reviews': 130, 'tag': 'Ultra-Slim', 'desc': 'Low-profile steel wall mount holding large format screens flush within 12mm of the wall.', 'specs': ['12mm Low Profile', 'VESA 400x400', 'Micro-Leveling']},
    # ------------------ WORKSTATIONS & LAPTOPS ------------------
    {'id': 1045, 'name': 'AuraBook Pro 16 M3 Max', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 3499, 'rating': 4.9, 'reviews': 210, 'tag': 'Flagship', 'desc': '16-core CPU, 40-core GPU, 48GB unified RAM, 1TB high-speed SSD, Liquid Retina XDR.', 'specs': ['M3 Max 16-Core', '48GB Unified RAM', '7.4GB/s NVMe']},
    {'id': 1046, 'name': 'AuraBook Air 15 M3', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 1499, 'rating': 4.8, 'reviews': 320, 'tag': 'Fanless Thin', 'desc': 'Fanless aluminum chassis with Liquid Retina display, MagSafe 3, and 18h battery.', 'specs': ['Fanless Aluminum', 'Liquid Retina', '18h Battery']},
    {'id': 1047, 'name': 'TitanStudio Desktop Tower', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 4299, 'rating': 4.9, 'reviews': 98, 'tag': 'Workstation', 'desc': 'Liquid-cooled AMD Threadripper with NVIDIA RTX 4090 24GB VRAM and 64GB DDR5 ECC.', 'specs': ['RTX 4090 24GB', '64GB DDR5 ECC', 'AIO Liquid Cooled']},
    {'id': 1048, 'name': 'AuraCube Mini Workstation', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 1199, 'rating': 4.8, 'reviews': 164, 'tag': 'Compact', 'desc': 'Compact 7-inch aluminum cube with 14-core Intel i9 and dual 10GbE network ports.', 'specs': ['Compact 7-inch', 'Dual 10GbE LAN', '32GB DDR5']},
    {'id': 1049, 'name': 'AuraDock Thunderbolt 4 Pro', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 349, 'rating': 4.9, 'reviews': 280, 'tag': '16 Ports', 'desc': '16-port aluminum docking hub with dual 8K display support and 100W Power Delivery.', 'specs': ['16 Ports TB4', 'Dual 8K Output', '100W PD']},
    {'id': 1050, 'name': 'Monolith NVMe 8TB RAID Storage', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 899, 'rating': 4.9, 'reviews': 75, 'tag': '2800MB/s', 'desc': 'Dual M.2 PCIe 4.0 hardware RAID enclosure machined from a single billet of aluminum.', 'specs': ['Hardware RAID 0/1', '2800MB/s Read', 'Passive Silent Sink']},
    {'id': 1051, 'name': 'AuraPower 240W GaN Desktop Station', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 149, 'rating': 4.8, 'reviews': 310, 'tag': 'GaN Fast Charge', 'desc': 'Gallium nitride desktop charging hub with 4 USB-C PD 3.1 ports power-sharing 240W.', 'specs': ['240W Total Output', 'GaN 5 Semiconductor', 'Dynamic Power Split']},
    {'id': 1052, 'name': 'Machined Vertical Laptop Stand', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 89, 'rating': 4.9, 'reviews': 420, 'tag': 'Clamshell Mode', 'desc': 'Weighted bead-blasted aluminum vertical dock with silicone protective grip.', 'specs': ['Adjustable Width', 'Silicone Padding', 'Bead-blasted Finish']},
    {'id': 1053, 'name': 'AuraMat Full Desk Leather Pad', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 119, 'rating': 4.8, 'reviews': 350, 'tag': 'Full Grain', 'desc': 'Handcrafted vegetable-tanned Italian leather desk blotter with natural wool felt base.', 'specs': ['Italian Vachetta', 'Natural Wool Felt', '90cm x 40cm']},
    {'id': 1054, 'name': 'CyberVault Biometric Hardware Key', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 89, 'rating': 4.9, 'reviews': 190, 'tag': 'FIDO2', 'desc': 'FIDO2 / WebAuthn cryptographic security key with capacitive fingerprint reader.', 'specs': ['FIDO2 / U2F', 'Fingerprint Match', 'NFC & USB-C']},
    {'id': 1055, 'name': 'AuraConnect 10GbE Thunderbolt Adapter', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 179, 'rating': 4.7, 'reviews': 115, 'tag': '10 Gigabit', 'desc': 'Bus-powered aluminum 10-Gigabit Ethernet adapter with low-noise thermal fan.', 'specs': ['10GBASE-T RJ45', 'Thunderbolt Bus', 'Jumbo Frames Support']},
    {'id': 1056, 'name': 'AuraTravel 65W Folding GaN Plug', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 59, 'rating': 4.8, 'reviews': 480, 'tag': 'Compact Travel', 'desc': 'Credit card sized dual-port 65W fast charger with international plug adapters.', 'specs': ['65W USB-C PD', 'Foldable Pins', 'Global Voltage']},
    {'id': 1057, 'name': 'Titanium Type-C Data Cable (2m)', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 49, 'rating': 4.9, 'reviews': 610, 'tag': '40Gbps', 'desc': 'Kevlar braided 240W 40Gbps USB4 cable with CNC titanium connector housing.', 'specs': ['40Gbps Data', '240W EPR Power', 'Kevlar Braided']},
    {'id': 1058, 'name': 'AuraAir Silent Laptop Cooling Pad', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 99, 'rating': 4.7, 'reviews': 185, 'tag': 'Sub-18dB', 'desc': 'Magnetic laptop cooling stand with dual magnetic levitation silent fans.', 'specs': ['MagLev Fans', '< 18dB Noise', 'All-Aluminum Body']},
    {'id': 1059, 'name': 'StudioCable Magnetic Management Kit', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 39, 'rating': 4.8, 'reviews': 520, 'tag': 'Cable Clean', 'desc': 'Set of 6 magnetic silicone cable collars and a weighted steel base.', 'specs': ['Neodymium Magnets', 'Steel Weighted Base', 'Zero Cord Clutter']},
    {'id': 1060, 'name': 'AuraKVM 2-Computer Switcher 8K', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 279, 'rating': 4.8, 'reviews': 92, 'tag': 'Seamless Switch', 'desc': 'Dual monitor 8K@60Hz KVM switch between two computers with single button toggle.', 'specs': ['Dual 8K60 / 4K144', 'USB 3.2 10Gbps Hub', 'Instant Keyboard Switch']},
    {'id': 1061, 'name': 'AuraCloud 4-Bay NAS Enclosure', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 599, 'rating': 4.8, 'reviews': 70, 'tag': 'Self-Hosted', 'desc': 'Quad-drive hot-swappable personal cloud server with Intel N100 and dual 2.5GbE.', 'specs': ['4-Bay Hot Swap', 'Dual 2.5GbE', 'ZFS File System']},
    {'id': 1062, 'name': 'ProPrecision Screwdriver Toolkit', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 69, 'rating': 4.9, 'reviews': 380, 'tag': 'S2 Steel', 'desc': '64-bit magnetic precision repair kit for laptops, phones, and custom electronics.', 'specs': ['64 S2 Steel Bits', 'Anodized Handle', 'Magnetic Aluminum Case']},
    {'id': 1063, 'name': 'AuraSense Smart Surge Protector', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 129, 'rating': 4.8, 'reviews': 140, 'tag': 'Joules Protection', 'desc': '4320-Joule surge protection bar with individual outlet wattage telemetry via Wi-Fi.', 'specs': ['4320 Joules Surge', 'Per-Port Energy Meter', 'Matter Compatible']},
    {'id': 1064, 'name': 'AuraVault Portable Rugged SSD 4TB', 'category': 'computing', 'category_name': 'Workstations & Laptops', 'price': 389, 'rating': 4.9, 'reviews': 210, 'tag': 'IP67 Drop-Proof', 'desc': 'IP67 water-resistant silicon encased SSD with 2000MB/s USB 3.2 Gen 2x2 speeds.', 'specs': ['IP67 Water & Dust', '2000MB/s Read/Write', 'Hardware AES-256']},
    # ------------------ KEYBOARDS & INPUT ------------------
    {'id': 1065, 'name': 'AuraType Q1 Pro CNC Mechanical', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 289, 'rating': 4.9, 'reviews': 280, 'tag': 'Gasket Mount', 'desc': 'Full CNC anodized aluminum gasket-mounted keyboard with hot-swap switches.', 'specs': ['Gasket Mount', 'CNC Aluminum', 'Hot-Swappable 5-Pin']},
    {'id': 1066, 'name': 'AuraTouch Ergonomic Split Board', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 349, 'rating': 4.8, 'reviews': 151, 'tag': 'Split Columnar', 'desc': 'Columnar staggered split mechanical board with integrated trackball and OLEDs.', 'specs': ['Split Columnar', 'Trackball Built-in', 'OLED Screen']},
    {'id': 1067, 'name': 'ProPrecision Ergonomic Wireless Mouse', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 129, 'rating': 4.9, 'reviews': 419, 'tag': 'MagSpeed', 'desc': '4000 DPI Darkfield laser sensor with dual scroll wheels and quiet click switches.', 'specs': ['Darkfield Laser', 'MagSpeed Wheel', '70-day Battery']},
    {'id': 1068, 'name': 'AuraCanvas Wireless Dial & Pad', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 199, 'rating': 4.7, 'reviews': 187, 'tag': 'Haptic Dial', 'desc': 'Machined aluminum rotary dial with programmable haptic detents for design workflows.', 'specs': ['Haptic Dial', 'Figma & Adobe API', 'Bluetooth LE']},
    {'id': 1069, 'name': 'Artisan PBT Keycap Set (Cyber)', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 89, 'rating': 4.8, 'reviews': 355, 'tag': 'Dye-Sub PBT', 'desc': 'Thick 1.5mm dye-sublimated PBT keycaps with custom novelty design legends.', 'specs': ['Cherry Profile', '1.5mm Dye-Sub PBT', '142 Keycaps']},
    {'id': 1070, 'name': 'AuraPad 16-Key Macro Pad', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 119, 'rating': 4.8, 'reviews': 160, 'tag': 'QMK / VIA', 'desc': '16-key programmable mechanical keypad with dual encoders and per-key RGB.', 'specs': ['Dual Rotary Encoders', 'QMK/VIA Firmware', 'Hot-swap PCB']},
    {'id': 1071, 'name': 'Solid Walnut Ergonomic Wrist Rest', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 49, 'rating': 4.9, 'reviews': 480, 'tag': 'American Walnut', 'desc': 'Smooth beveled natural walnut wrist support finished with organic beeswax.', 'specs': ['Solid Walnut', 'Non-slip Rubber Feet', 'Beveled Edge']},
    {'id': 1072, 'name': 'AuraGlide Precision Glass Mousepad', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 99, 'rating': 4.8, 'reviews': 230, 'tag': 'Aluminosilicate', 'desc': 'Tempered micro-textured glass surface offering near-zero friction tracking.', 'specs': ['Tempered Glass', 'Zero Static Friction', 'Molded Silicone Base']},
    {'id': 1073, 'name': 'Linear Crystal Custom Switches (70x)', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 65, 'rating': 4.9, 'reviews': 310, 'tag': 'Factory Lubed', 'desc': 'Factory lubed polycarbonate linear mechanical switches with 45g actuation force.', 'specs': ['45g Actuation', 'Polycarbonate Housing', 'Krytox 205g0 Lubed']},
    {'id': 1074, 'name': 'Ortholinear Planck 40% Mini Board', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 219, 'rating': 4.7, 'reviews': 95, 'tag': 'Compact 40%', 'desc': 'Grid aligned 47-key ortholinear layout for minimum finger movement and max speed.', 'specs': ['Ortholinear Grid', 'Aluminum Unibody', 'Type-C Detachable']},
    {'id': 1075, 'name': 'AuraPoint Stylus Drawing Tablet', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 279, 'rating': 4.8, 'reviews': 170, 'tag': '8192 Levels', 'desc': 'Battery-free EMR stylus tablet with 8192 pressure levels and 60-degree tilt detection.', 'specs': ['8192 Pressure Levels', 'EMR Battery-Free', 'Paper-Like Texture']},
    {'id': 1076, 'name': 'Coiled Aviator USB-C Cable', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 45, 'rating': 4.9, 'reviews': 540, 'tag': 'GX16 Aviator', 'desc': 'Double-sleeved Paracord + Techflex coiled cable with chrome GX16 detachable connector.', 'specs': ['GX16 Aviator', 'Techflex Sleeve', 'Gold USB-C Plug']},
    {'id': 1077, 'name': 'AuraTrack Slim Bluetooth Trackpad', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 139, 'rating': 4.8, 'reviews': 260, 'tag': 'Force Touch', 'desc': 'Edge-to-edge frosted glass wireless trackpad with multi-touch gestures and haptic feedback.', 'specs': ['Frosted Glass', 'Haptic Motors', '1-Month Battery']},
    {'id': 1078, 'name': 'Screw-in PCB Stabilizer Kit V2', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 32, 'rating': 4.9, 'reviews': 380, 'tag': 'Zero Rattle', 'desc': 'Gold-plated PCB screw-in stabilizers eliminating spacebar and shift key rattle.', 'specs': ['Gold-Plated Wires', 'Nylon Housing', 'Pre-clipped Stems']},
    {'id': 1079, 'name': 'Titanium Switch Puller & Lube Station', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 39, 'rating': 4.8, 'reviews': 190, 'tag': 'Custom Tool', 'desc': 'CNC titanium switch puller with magnetic bit holder and 36-switch lubing station.', 'specs': ['CNC Titanium', 'Acrylic Station', 'Precision Tweezers']},
    {'id': 1080, 'name': 'AuraSlim Low-Profile Mechanical Board', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 179, 'rating': 4.7, 'reviews': 290, 'tag': 'Ultra-Thin', 'desc': '18mm slim mechanical keyboard with Gateron low-profile optical switches.', 'specs': ['18mm Profile', 'Optical Switches', 'Multi-Device BT']},
    {'id': 1081, 'name': 'CyberDeck Retro-Futurist Keycap Set', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 99, 'rating': 4.9, 'reviews': 180, 'tag': 'SA Profile', 'desc': 'High-profile spherical SA keycaps molded in double-shot ABS for vintage acoustic thock.', 'specs': ['SA Profile', 'Double-shot ABS', 'Japanese Sub-legends']},
    {'id': 1082, 'name': 'AuraNumpad Machined Aluminum Keypad', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 99, 'rating': 4.8, 'reviews': 140, 'tag': 'Hot-Swap', 'desc': 'Standalone 21-key numeric keypad with volume knob and calculator mode switch.', 'specs': ['21-Key Numpad', 'Rotary Knob', 'USB-C & Bluetooth']},
    {'id': 1083, 'name': 'SoundDampening Silicone Case Sheet', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 24, 'rating': 4.7, 'reviews': 210, 'tag': 'Acoustic Mod', 'desc': 'Custom poured high-density silicone case dampener eliminating hollow case resonance.', 'specs': ['High-Density Silicone', 'Laser Cut', 'Acoustic Dampening']},
    {'id': 1084, 'name': 'AuraVertical Ergonomic 57-Degree Mouse', 'category': 'keyboards', 'category_name': 'Keyboards & Input', 'price': 109, 'rating': 4.8, 'reviews': 230, 'tag': 'Carpal Relief', 'desc': 'Natural handshake position 57-degree vertical wireless mouse relieving forearm strain.', 'specs': ['57-Degree Angle', 'Optical Sensor', 'Textured Thumb Rest']},
    # ------------------ CAMERAS & STUDIO ------------------
    {'id': 1085, 'name': 'Aura Cinema 6K Full-Frame', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 3899, 'rating': 4.9, 'reviews': 73, 'tag': 'Pro Cinema', 'desc': 'Back-illuminated full-frame 6K sensor with dual native ISO and internal ProRes.', 'specs': ['6K Full-Frame', '16+ Stops DR', 'Internal ProRes RAW']},
    {'id': 1086, 'name': 'PrimeMaster 50mm f/1.2 Cine Lens', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 1499, 'rating': 4.9, 'reviews': 141, 'tag': 'f/1.2 Fast', 'desc': 'Ultra-fast prime cinema lens with circular 11-blade aperture and de-clicked aperture ring.', 'specs': ['f/1.2 Aperture', 'Fluorite Glass', 'De-clicked Iris Ring']},
    {'id': 1087, 'name': 'Lumina KeyLight Pro Edge-Lit Panel', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 279, 'rating': 4.8, 'reviews': 240, 'tag': 'Bi-Color 2800K-7000K', 'desc': 'Edge-lit 2800-7000K 2500 lumen studio panel with zero flicker and Wi-Fi app control.', 'specs': ['2500 Lumens', 'CRI 97+ Rating', 'Wi-Fi Desk Control']},
    {'id': 1088, 'name': 'TitanCarbon Video Fluid Head Tripod', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 489, 'rating': 4.9, 'reviews': 85, 'tag': 'Carbon Fiber', 'desc': '10-layer carbon fiber legs with continuous counterbalanced hydraulic fluid pan head.', 'specs': ['10-layer Carbon', 'Fluid Pan/Tilt Head', 'Quick-Release Arca']},
    {'id': 1089, 'name': 'AuraView 4K HDR Studio Webcam', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 229, 'rating': 4.7, 'reviews': 310, 'tag': 'Sony STARVIS 2', 'desc': 'Large 1/1.8-inch Sony STARVIS 2 sensor delivering DSLR-grade low light web video.', 'specs': ['Sony STARVIS 2', '4K@60fps HDR', 'Phase Detection AF']},
    {'id': 1090, 'name': 'AuraGimbal 3-Axis Motorized Stabilizer', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 449, 'rating': 4.8, 'reviews': 112, 'tag': '3.5kg Payload', 'desc': 'Carbon-composite 3-axis camera gimbal with automated axis locks and focus motor.', 'specs': ['3.5kg Payload', 'Auto Axis Locks', 'OLED Touch Screen']},
    {'id': 1091, 'name': 'ShotgunBeam Directional Mic Pro', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 279, 'rating': 4.8, 'reviews': 95, 'tag': 'Supercardioid', 'desc': 'Interference tube supercardioid shotgun microphone rejecting side room reflections.', 'specs': ['Supercardioid', 'High-Pass Filter', 'Brass Interference Tube']},
    {'id': 1092, 'name': 'StudioArm Low-Profile Boom Arm', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 129, 'rating': 4.9, 'reviews': 380, 'tag': 'Low Profile', 'desc': 'Heavy-duty low-profile swivel arm sitting under the sightline with cable channels.', 'specs': ['Under-Monitor Reach', 'Integrated Cable Tray', '360-Degree Swivel']},
    {'id': 1093, 'name': 'AuraPrompt 12 Teleprompter Studio', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 319, 'rating': 4.8, 'reviews': 68, 'tag': '70/30 Glass', 'desc': 'Optical grade 70/30 beam splitter glass teleprompter accommodating iPad Pro and DSLR.', 'specs': ['70/30 Beam Splitter', 'Magnetic Hood', 'Bluetooth Remote']},
    {'id': 1094, 'name': 'ColorMatch Foldable Gray Card & Chart', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 39, 'rating': 4.9, 'reviews': 420, 'tag': '18% Neutral', 'desc': 'Spectrally neutral 18% gray target with 24-patch color calibration grid.', 'specs': ['18% Neutral Gray', '24-Patch Color Grid', 'Waterproof Polymer']},
    {'id': 1095, 'name': 'AuraCam Capture 4K HDMI Hub', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 169, 'rating': 4.8, 'reviews': 230, 'tag': 'Zero Latency', 'desc': '4K@60fps HDR uncompressed HDMI to USB-C video capture card for live production.', 'specs': ['4K60 HDR Pass-Through', 'Zero Latency', 'Hardware Scaler']},
    {'id': 1096, 'name': 'Lumina RGB Tube Light 4ft (Pair)', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 349, 'rating': 4.8, 'reviews': 88, 'tag': 'Pixel FX', 'desc': 'Handheld battery-powered RGBWW magnetic tube lights with animated lighting effects.', 'specs': ['RGBWW Full Spectrum', 'Internal Battery 3h', 'Magnetic Mounting']},
    {'id': 1097, 'name': 'PrimeMaster 24mm f/1.4 Wide Cine', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 1399, 'rating': 4.9, 'reviews': 62, 'tag': 'Ultra-Wide', 'desc': 'Aspherical wide-angle cinema lens with zero optical distortion and nano AR coating.', 'specs': ['f/1.4 Aperture', 'Zero Distortion', 'Weather-Sealed']},
    {'id': 1098, 'name': 'AuraVND Variable Neutral Density Filter', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 149, 'rating': 4.8, 'reviews': 190, 'tag': '2-5 Stops', 'desc': 'Cinema-grade optical glass variable ND filter with zero cross-polarization artifact.', 'specs': ['2-5 Stops ND', 'Brass Ring Frame', 'Nano Multi-Coating']},
    {'id': 1099, 'name': 'FocusWheel Wireless Follow Focus', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 279, 'rating': 4.7, 'reviews': 75, 'tag': '0.1mm Precision', 'desc': 'Wireless brushless motor focus controller with customizable A/B hard stops.', 'specs': ['Brushless Motor', 'A/B Hard Stops', '100m Range']},
    {'id': 1100, 'name': 'AuraDrop Ceiling Cable Track System', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 199, 'rating': 4.9, 'reviews': 64, 'tag': 'Clean Studio', 'desc': 'Pivoting overhead pantograph scissor arm supporting camera and studio lighting without stands.', 'specs': ['Pantograph Scissor', 'Up to 8kg Load', 'Ceiling Rail Mount']},
    {'id': 1101, 'name': 'CinemaMatte Box Lightweight Carbon', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 169, 'rating': 4.8, 'reviews': 110, 'tag': '4x5.65 Filter', 'desc': 'Clamp-on carbon fiber matte box with top flag and 4x5.65 filter tray slot.', 'specs': ['Carbon Fiber', 'Top Eyebrow Flag', '95mm Clamp Ring']},
    {'id': 1102, 'name': 'SoundShield Studio Acoustic Booth', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 699, 'rating': 4.9, 'reviews': 38, 'tag': 'Sound Absorption', 'desc': 'Tabletop modular vocal isolation enclosure lined with 2-inch pyramid acoustic foam.', 'specs': ['High-Density Foam', 'Heavy Aluminum Frame', '-18dB Ambient Cut']},
    {'id': 1103, 'name': 'AuraBattery V-Mount High Capacity 99Wh', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 189, 'rating': 4.9, 'reviews': 145, 'tag': 'Airline Safe', 'desc': 'Compact 99Wh V-Mount battery with D-Tap and 65W bidirectional USB-C PD.', 'specs': ['99Wh Airline Safe', '65W USB-C PD Out', 'OLED Status Meter']},
    {'id': 1104, 'name': 'StudioSlate Smart Digital Clapperboard', 'category': 'studio', 'category_name': 'Cameras & Studio', 'price': 249, 'rating': 4.8, 'reviews': 55, 'tag': 'Timecode Sync', 'desc': 'Ultra-bright LED timecode slate with Bluetooth app metadata sync and wooden sticks.', 'specs': ['SMPTE Timecode', 'High-Bright LED', 'Dry Erase Surface']},
    # ------------------ WEARABLES & SMART LIVING ------------------
    {'id': 1105, 'name': 'Aura Ring Horizon Titanium', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 399, 'rating': 4.9, 'reviews': 320, 'tag': 'Titanium Ceramic', 'desc': 'Aerospace titanium wellness smart ring tracking continuous HRV, sleep stages, and core temp.', 'specs': ['Titanium Ceramic', 'Sleep/HRV Tracking', '7-day Battery']},
    {'id': 1106, 'name': 'Aura Watch Ultra Titanium 49mm', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 799, 'rating': 4.9, 'reviews': 410, 'tag': 'Sapphire Crystal', 'desc': 'Rugged 49mm aerospace titanium case with precision dual-frequency GPS and 100m water resistance.', 'specs': ['Sapphire Display', 'Dual-Freq GPS', '3000 Nits Bright']},
    {'id': 1107, 'name': 'AmbientGlow Studio Smart Lamp', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 189, 'rating': 4.8, 'reviews': 190, 'tag': 'Circadian Auto', 'desc': 'Minimalist brass base with tunable circadian white light matching natural sun cycles.', 'specs': ['Circadian Auto', 'Thread/Matter Support', 'Solid Brass Base']},
    {'id': 1108, 'name': 'AuraPulse Smart Thermostat Hub', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 249, 'rating': 4.8, 'reviews': 215, 'tag': 'Matter Support', 'desc': 'Glass touch display with room-by-room radar occupancy and indoor air quality sensors.', 'specs': ['CO2 & VOC Radar', 'Matter Support', 'OLED Touch Dial']},
    {'id': 1109, 'name': 'BionicFocus Neurofeedback Headband', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 349, 'rating': 4.7, 'reviews': 84, 'tag': 'EEG Sensors', 'desc': 'Medical-grade 7-channel dry EEG sensor band providing real-time cognitive focus coaching.', 'specs': ['7-Channel EEG', 'Real-Time Biofeedback', '12h Battery']},
    {'id': 1110, 'name': 'AuraSleep Haptic Smart Eye Mask', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 149, 'rating': 4.8, 'reviews': 160, 'tag': '100% Blackout', 'desc': '100% memory foam blackout mask with gentle bone conduction audio and wake-up sunrise LEDs.', 'specs': ['Zero Eye Pressure', 'Bone Conduction', 'Gentle Wake Sunrise']},
    {'id': 1111, 'name': 'AuraBand Leather Quick-Release Strap', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 69, 'rating': 4.9, 'reviews': 310, 'tag': 'Horween Leather', 'desc': 'Hand-stitched Chicago Horween leather watch band with titanium deployment clasp.', 'specs': ['Horween Leather', 'Titanium Clasp', 'Quick-Release Pins']},
    {'id': 1112, 'name': 'AuraAir Smart HEPA Desktop Purifier', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 279, 'rating': 4.8, 'reviews': 125, 'tag': 'H13 True HEPA', 'desc': 'Quiet cylindrical air purifier with activated carbon matrix neutralizing VOCs and PM2.5.', 'specs': ['H13 True HEPA', 'PM2.5 Sensor', 'Whisper Quiet 20dB']},
    {'id': 1113, 'name': 'Qi2 3-in-1 Foldable Charging Stand', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 139, 'rating': 4.9, 'reviews': 290, 'tag': 'Qi2 15W Fast', 'desc': 'Foldable aluminum travel stand charging iPhone, Apple Watch, and AirPods at once.', 'specs': ['Qi2 15W Fast Charge', 'Magnetic Alignment', 'Travel Pouch Included']},
    {'id': 1114, 'name': 'AuraSense Ambient Temp & Humidity Sensor', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 39, 'rating': 4.8, 'reviews': 410, 'tag': 'E-Ink Display', 'desc': 'Precision Swiss Sensirion sensor with crisp electronic paper display and 2-year battery.', 'specs': ['Swiss Sensirion', 'E-Ink Display', '2-Year CR2477']},
    {'id': 1115, 'name': 'HapticStride Smart Insoles (Pair)', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 199, 'rating': 4.6, 'reviews': 70, 'tag': 'Gait Analysis', 'desc': 'Thin carbon-fiber pressure sensing footbed analyzing running cadence and foot strike.', 'specs': ['16 Pressure Zones', 'Cadence & Pronation', 'Wireless Charging']},
    {'id': 1116, 'name': 'AuraScale Body Composition Glass Scale', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 119, 'rating': 4.8, 'reviews': 330, 'tag': 'Dual BIA', 'desc': 'Tempered ITO glass scale analyzing visceral fat, skeletal muscle mass, and vascular age.', 'specs': ['Dual Frequency BIA', 'ITO Conductive Glass', 'Apple Health Sync']},
    {'id': 1117, 'name': 'AuraKey Smart Fingerprint Deadbolt', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 229, 'rating': 4.8, 'reviews': 140, 'tag': '0.3s Unlock', 'desc': 'Architectural grade matte black door lock with 3D biometric fingerprint and Apple HomeKey.', 'specs': ['Apple HomeKey', '0.3s Fingerprint', 'Thread / Matter']},
    {'id': 1118, 'name': 'SmartAroma Ultrasonic Diffuser', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 89, 'rating': 4.7, 'reviews': 210, 'tag': 'Waterless Nebulizer', 'desc': 'Waterless cold-air essential oil nebulizer preserving pure botanical terpenes without heat.', 'specs': ['Cold Air Diffusion', 'Zero Water Needed', 'Timer Schedule App']},
    {'id': 1119, 'name': 'AuraGlow Smart LED Filament Bulb (4x)', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 79, 'rating': 4.9, 'reviews': 260, 'tag': 'Vintage Amber', 'desc': 'Edison-style exposed LED filament with warm amber 1800K to bright daylight 4000K.', 'specs': ['Tunable White', 'Matter over Thread', 'Ra90 High CRI']},
    {'id': 1120, 'name': 'AuraTag Ultra-Wideband Item Tracker (4x)', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 99, 'rating': 4.9, 'reviews': 520, 'tag': 'Precision Finding', 'desc': 'Water-resistant UWB trackers with laser-etched stainless steel disc and loud 85dB chime.', 'specs': ['Ultra-Wideband', 'Apple Find My', 'User Replaceable CR2032']},
    {'id': 1121, 'name': 'NeuroCalm Cranial Stimulation Pod', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 289, 'rating': 4.7, 'reviews': 65, 'tag': 'tDCS Wave', 'desc': 'Micro-current transcutaneous stimulation device reducing cognitive stress in 15 minutes.', 'specs': ['tDCS Micro-current', 'Conductive Gel Pads', 'Bluetooth Session Sync']},
    {'id': 1122, 'name': 'AuraBottle Self-Cleaning UV Purifier', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 95, 'rating': 4.8, 'reviews': 180, 'tag': 'UV-C Sanitizer', 'desc': 'Double-wall vacuum insulated stainless bottle with 280nm UV-C LED sterilizing water in 60s.', 'specs': ['280nm UV-C LED', '24h Cold / 12h Hot', 'Magnetic USB Cap']},
    {'id': 1123, 'name': 'SmartHydrate Bluetooth Coaster', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 59, 'rating': 4.6, 'reviews': 130, 'tag': 'Hydration Tracker', 'desc': 'Machined aluminum coaster tracking water intake by weight with gentle pulse reminders.', 'specs': ['Strain Gauge Sensor', 'RGB Ambient Reminder', 'Rechargeable Li-Ion']},
    {'id': 1124, 'name': 'AuraZen Ambient Sound Generator', 'category': 'wearables', 'category_name': 'Wearables & Smart Living', 'price': 129, 'rating': 4.8, 'reviews': 195, 'tag': 'Analog Pink Noise', 'desc': 'True analog transistor pink noise and rain sound generator with solid walnut knob.', 'specs': ['Analog Transistor Noise', 'Passive Radiator Bass', 'Solid Walnut Dial']},
]

def build_store_html():
    """Generates frontend/store.html with 124 distinct products, circular minimized button, and top-right opaque notification."""
    products_for_js = []
    for p in RAW_PRODUCTS:
        pid = p["id"]
        products_for_js.append({
            "id": pid,
            "name": p["name"],
            "category": p["category"],
            "category_name": p["category_name"],
            "price": p["price"],
            "rating": p["rating"],
            "reviews": p["reviews"],
            "tag": p["tag"],
            "description": p["desc"],
            "image": f"cache/prod_{pid}.jpg",
            "fallback_image": f"cache/prod_{pid}.svg",
            "specs": p["specs"]
        })

    products_json = json.dumps(products_for_js)

    html_content = f'''<!DOCTYPE html>
<html lang="en" class="h-full bg-[#fbfbfd]">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Aura - Precision Hardware & Spatial Ecosystem</title>
    <link rel="icon" type="image/svg+xml" href="aura-favicon.svg">

    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">

    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {{
            theme: {{
                extend: {{
                    fontFamily: {{
                        sans: ['"Plus Jakarta Sans"', '-apple-system', 'BlinkMacSystemFont', 'system-ui', 'sans-serif'],
                        mono: ['"JetBrains Mono"', 'monospace'],
                    }},
                    colors: {{
                        apple: {{
                            bg: '#fbfbfd',
                            card: '#ffffff',
                            text: '#1d1d1f',
                            subtext: '#86868b',
                            blue: '#0071e3',
                            blueHover: '#0077ed',
                            border: 'rgba(0, 0, 0, 0.08)'
                        }}
                    }}
                }}
            }}
        }}
    </script>

    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">

    <style>
        body {{
            background-color: #fbfbfd;
            color: #1d1d1f;
            -webkit-font-smoothing: antialiased;
        }}

        .apple-nav {{
            background: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(24px);
            -webkit-backdrop-filter: blur(24px);
            border-bottom: 1px solid rgba(0, 0, 0, 0.06);
        }}

        .product-card {{
            background: #ffffff;
            border: 1px solid rgba(0, 0, 0, 0.06);
            border-radius: 24px;
            transition: all 0.35s cubic-bezier(0.16, 1, 0.3, 1);
        }}
        .product-card:hover {{
            transform: translateY(-4px);
            box-shadow: 0 16px 36px -12px rgba(0, 0, 0, 0.08);
            border-color: rgba(0, 0, 0, 0.12);
        }}

        .no-scrollbar::-webkit-scrollbar {{
            display: none;
        }}
        .no-scrollbar {{
            -ms-overflow-style: none;
            scrollbar-width: none;
        }}
    </style>
</head>
<body class="min-h-full flex flex-col font-sans">

    <!-- CORNER MINIMIZED CIRCULAR LATENCY BUTTON (EXPANDABLE) -->
    <div id="circ-chaos-widget" class="fixed bottom-6 right-6 z-50 flex flex-col items-end space-y-3 pointer-events-auto">
        <!-- Expandable Control Card (Hidden by default, solid non-transparent white) -->
        <div id="circ-panel" class="hidden bg-white p-5 rounded-3xl flex-col space-y-3 shadow-2xl border-2 border-slate-200/90 w-72 transition-all animate-in fade-in slide-in-from-bottom-3 duration-200 text-slate-900">
            <div class="flex items-center justify-between border-b border-slate-100 pb-2.5">
                <div class="flex items-center space-x-2">
                    <span class="w-2.5 h-2.5 rounded-full bg-emerald-500" id="circ-panel-dot"></span>
                    <span class="text-xs font-bold text-slate-900">Chaos & Telemetry</span>
                </div>
                <button onclick="toggleCircularChaosMenu()" class="w-6 h-6 rounded-full bg-slate-100 hover:bg-slate-200 text-slate-500 flex items-center justify-center text-xs transition">
                    <i class="fa-solid fa-xmark"></i>
                </button>
            </div>

            <div class="space-y-2.5 text-xs">
                <div class="bg-slate-50 p-2.5 rounded-xl border border-slate-100 flex items-center justify-between font-mono text-[11px]">
                    <span class="text-slate-500">Target Node:</span>
                    <span class="font-bold text-slate-800">MS FE (8001)</span>
                </div>

                <button onclick="triggerFlashSale()" class="w-full py-2.5 px-3 rounded-xl bg-rose-50 hover:bg-rose-100 text-rose-600 border border-rose-200 text-xs font-semibold transition flex items-center justify-center space-x-2 shadow-sm">
                    <i class="fa-solid fa-bolt"></i>
                    <span>Black Friday Spike (Chaos)</span>
                </button>

                <button onclick="triggerStoreHeal()" class="w-full py-2.5 px-3 rounded-xl bg-emerald-50 hover:bg-emerald-100 text-emerald-700 border border-emerald-200 text-xs font-semibold transition flex items-center justify-center space-x-2 shadow-sm">
                    <i class="fa-solid fa-shield-heart"></i>
                    <span>Trigger Auto-Heal</span>
                </button>

                <a href="/traffic.html" target="_blank" class="w-full py-2.5 px-3 rounded-xl bg-sky-50 hover:bg-sky-100 text-sky-800 border border-sky-200 text-xs font-semibold transition flex items-center justify-center space-x-2 shadow-sm">
                    <i class="fa-solid fa-bolt text-amber-500"></i>
                    <span>Traffic Controller</span>
                </a>

                <a href="/expo.html" target="_blank" class="w-full py-2.5 px-3 rounded-xl bg-slate-900 hover:bg-slate-800 text-white text-xs font-semibold transition flex items-center justify-center space-x-2 shadow-sm">
                    <i class="fa-solid fa-cube"></i>
                    <span>Open 3D Mesh Studio</span>
                </a>
            </div>
        </div>

        <!-- Circular Minimized Button (Visible by default) -->
        <button id="circ-btn-trigger" onclick="toggleCircularChaosMenu()" title="Chaos & Telemetry Control" class="w-14 h-14 rounded-full bg-slate-900 hover:bg-slate-800 text-white shadow-2xl border-2 border-slate-700/80 flex flex-col items-center justify-center transition-all hover:scale-105 active:scale-95 group cursor-pointer">
            <span id="circ-dot" class="w-2 h-2 rounded-full bg-emerald-500 shadow-[0_0_8px_#10b981] mb-0.5"></span>
            <span id="circ-latency" class="font-bold font-mono text-[11px] leading-none text-white">14ms</span>
            <span class="text-[8px] font-mono text-slate-400 leading-none mt-0.5">MS FE</span>
        </button>
    </div>

    <!-- SOLID NON-TRANSPARENT TOP-RIGHT CORNER NOTIFICATION -->
    <div id="stress-banner" class="hidden fixed top-6 right-6 z-50 bg-white border-2 border-rose-200 text-rose-700 shadow-2xl rounded-2xl p-4 flex items-center space-x-3 text-xs max-w-sm w-80 animate-in fade-in slide-in-from-top-4 duration-300">
        <div class="w-8 h-8 rounded-xl bg-rose-50 flex items-center justify-center text-rose-600 flex-shrink-0 text-base">
            <i class="fa-solid fa-triangle-exclamation"></i>
        </div>
        <div>
            <span class="font-bold text-slate-900 block text-xs">Microservice High Load</span>
            <span class="text-slate-600 text-[11px]">Frontend queue backpressure detected.</span>
        </div>
    </div>

    <!-- MAIN APPLE-STYLE NAVIGATION -->
    <header class="apple-nav sticky top-0 z-40 px-8 py-3.5 flex items-center justify-between">
        <div class="flex items-center space-x-10">
            <a href="/store.html" class="flex items-center space-x-2.5">
                <div class="w-7 h-7 rounded-lg bg-slate-900 flex items-center justify-center text-white text-xs font-bold">
                    <i class="fa-solid fa-wave-square"></i>
                </div>
                <span class="text-base font-extrabold tracking-tight text-slate-900">AURA</span>
            </a>

            <!-- Search Bar -->
            <div class="relative hidden sm:block w-72">
                <i class="fa-solid fa-magnifying-glass absolute left-3.5 top-3 text-slate-400 text-xs"></i>
                <input id="search-input" oninput="handleSearch()" type="text" placeholder="Search 124 hardware products..." class="w-full bg-slate-100/80 border-0 rounded-full pl-9 pr-4 py-2 text-xs focus:outline-none focus:ring-2 focus:ring-apple-blue/20 transition">
            </div>
        </div>

        <div class="flex items-center space-x-6">
            <span class="hidden lg:inline text-xs font-mono text-slate-500">Catalog: <b id="product-count-label" class="text-slate-800">124 items</b></span>
            
            <!-- Shopping Bag Trigger -->
            <button onclick="toggleCart(true)" class="relative p-2 text-slate-700 hover:text-slate-950 transition">
                <i class="fa-solid fa-bag-shopping text-base"></i>
                <span id="cart-count-badge" class="absolute -top-1 -right-1 w-4 h-4 rounded-full bg-apple-blue text-white text-[10px] font-bold flex items-center justify-center">0</span>
            </button>
        </div>
    </header>

    <!-- HERO SHOWCASE BANNER -->
    <section class="max-w-7xl mx-auto px-6 pt-8 pb-6 w-full">
        <div class="rounded-3xl bg-slate-950 text-white p-8 md:p-12 relative overflow-hidden flex flex-col md:flex-row items-center justify-between gap-8 shadow-2xl">
            <div class="max-w-lg space-y-4 z-10">
                <span class="px-3 py-1 rounded-full bg-white/10 text-white text-xs font-semibold uppercase tracking-wider backdrop-blur-md">
                    Hardware Studio Collection
                </span>
                <h1 class="text-3xl md:text-5xl font-extrabold tracking-tight leading-tight">
                    Pure Precision.<br><span class="text-slate-400 font-light">Zero Compromise.</span>
                </h1>
                <p class="text-xs md:text-sm text-slate-300 leading-relaxed">
                    Aerospace-grade materials meet our autonomous self-healing microservice infrastructure. 124 distinct curated hardware tools engineered for modern performance.
                </p>
                <div class="flex items-center space-x-3 pt-2">
                    <button onclick="filterCategory('audio')" class="px-5 py-2.5 rounded-full bg-white text-slate-950 text-xs font-bold hover:bg-slate-100 transition shadow-sm">
                        Explore Audio
                    </button>
                    <button onclick="filterCategory('all')" class="px-5 py-2.5 rounded-full bg-white/10 text-white text-xs font-semibold hover:bg-white/20 transition">
                        View All 124 Items
                    </button>
                </div>
            </div>

            <div class="relative w-72 h-72 flex items-center justify-center">
                <div class="absolute inset-0 bg-gradient-to-tr from-cyan-500/20 to-indigo-500/30 rounded-full blur-3xl"></div>
                <img src="cache/prod_1001.jpg" onerror="this.onerror=null; this.src='cache/prod_1001.svg';" alt="Aura Apex" class="relative max-h-60 object-contain drop-shadow-2xl hover:scale-105 transition-transform duration-500">
            </div>
        </div>

        <!-- CATEGORY FILTER TABS & SORT CONTROLS -->
        <div class="flex flex-col md:flex-row items-center justify-between gap-4 py-4 border-b border-slate-200/80 mb-8">
            <!-- Category Pills -->
            <div class="flex items-center space-x-2 overflow-x-auto w-full md:w-auto pb-2 md:pb-0 text-xs no-scrollbar">
                <button onclick="filterCategory('all')" id="tab-cat-all" class="px-4 py-2 rounded-full font-semibold transition bg-slate-900 text-white shadow-sm whitespace-nowrap">All (124)</button>
                <button onclick="filterCategory('audio')" id="tab-cat-audio" class="px-4 py-2 rounded-full font-semibold transition bg-white text-slate-600 hover:bg-slate-100 border border-slate-200/80 whitespace-nowrap">Audio & Acoustics</button>
                <button onclick="filterCategory('spatial')" id="tab-cat-spatial" class="px-4 py-2 rounded-full font-semibold transition bg-white text-slate-600 hover:bg-slate-100 border border-slate-200/80 whitespace-nowrap">Spatial & Displays</button>
                <button onclick="filterCategory('computing')" id="tab-cat-computing" class="px-4 py-2 rounded-full font-semibold transition bg-white text-slate-600 hover:bg-slate-100 border border-slate-200/80 whitespace-nowrap">Workstations</button>
                <button onclick="filterCategory('keyboards')" id="tab-cat-keyboards" class="px-4 py-2 rounded-full font-semibold transition bg-white text-slate-600 hover:bg-slate-100 border border-slate-200/80 whitespace-nowrap">Keyboards & Input</button>
                <button onclick="filterCategory('studio')" id="tab-cat-studio" class="px-4 py-2 rounded-full font-semibold transition bg-white text-slate-600 hover:bg-slate-100 border border-slate-200/80 whitespace-nowrap">Cameras & Studio</button>
                <button onclick="filterCategory('wearables')" id="tab-cat-wearables" class="px-4 py-2 rounded-full font-semibold transition bg-white text-slate-600 hover:bg-slate-100 border border-slate-200/80 whitespace-nowrap">Wearables</button>
            </div>

            <!-- Sort By Selector -->
            <div class="flex items-center space-x-3 w-full md:w-auto justify-end text-xs">
                <span class="text-slate-400 font-medium whitespace-nowrap">Sort by:</span>
                <select id="sort-select" onchange="handleSort()" class="bg-white border border-slate-200 rounded-xl px-3 py-1.5 text-slate-700 font-medium focus:outline-none focus:border-apple-blue cursor-pointer">
                    <option value="featured">Featured</option>
                    <option value="price-asc">Price: Low to High</option>
                    <option value="price-desc">Price: High to Low</option>
                    <option value="rating">Top Customer Rating</option>
                </select>
            </div>
        </div>
    </section>

    <!-- PRODUCT CATALOG GRID -->
    <main class="max-w-7xl mx-auto px-6 pb-24 flex-1">
        <div id="product-grid" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
            <!-- Filled dynamically by JavaScript -->
        </div>

        <div id="no-results" class="hidden text-center py-20 text-slate-400 space-y-2">
            <i class="fa-solid fa-magnifying-glass text-4xl text-slate-300"></i>
            <h4 class="text-base font-bold text-slate-800">No matching products found</h4>
            <p class="text-xs text-slate-500">Try adjusting your search query or switching categories.</p>
        </div>
    </main>

    <!-- QUICK-VIEW MODAL -->
    <div id="quickViewModal" class="fixed inset-0 z-50 bg-slate-900/40 backdrop-blur-sm hidden items-center justify-center p-4">
        <div class="bg-white rounded-3xl max-w-2xl w-full p-6 md:p-8 space-y-6 shadow-2xl border border-black/[0.06] relative">
            <button onclick="closeQuickView()" class="absolute top-6 right-6 w-8 h-8 rounded-full bg-slate-100 hover:bg-slate-200 text-slate-600 flex items-center justify-center text-sm transition">
                <i class="fa-solid fa-xmark"></i>
            </button>

            <div class="flex flex-col md:flex-row gap-6 items-center">
                <div class="w-full md:w-1/2 h-64 rounded-2xl bg-slate-50 flex items-center justify-center p-4 overflow-hidden">
                    <img id="modal-img" src="" alt="Product" class="max-h-56 object-contain drop-shadow-md">
                </div>

                <div class="w-full md:w-1/2 space-y-3">
                    <div class="flex items-center space-x-2">
                        <span id="modal-tag" class="px-2.5 py-0.5 rounded-full bg-slate-100 text-slate-700 text-[10px] font-mono font-semibold">Bestseller</span>
                    </div>
                    <h3 id="modal-name" class="text-xl font-bold text-slate-950 tracking-tight leading-snug">Product Name</h3>
                    
                    <div class="flex items-center space-x-2 text-xs text-amber-500 font-semibold">
                        <i class="fa-solid fa-star"></i>
                        <span id="modal-rating" class="text-slate-800 font-bold">4.9</span>
                        <span id="modal-reviews" class="text-slate-400 font-normal">(240 reviews)</span>
                    </div>

                    <p id="modal-desc" class="text-xs text-slate-500 leading-relaxed">Detailed description will appear here.</p>

                    <div id="modal-specs" class="flex flex-wrap gap-1.5 pt-1">
                        <!-- Filled by JS -->
                    </div>

                    <div class="pt-4 border-t border-slate-100 flex items-center justify-between">
                        <div>
                            <span class="text-xs text-slate-400 block font-medium">Price</span>
                            <span id="modal-price" class="text-2xl font-extrabold text-slate-950 font-mono">$499</span>
                        </div>
                        <button onclick="addModalItemToCart()" class="px-6 py-2.5 rounded-full bg-apple-blue hover:bg-apple-blueHover text-white text-xs font-semibold transition shadow-sm">
                            Add to Bag
                        </button>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- SHOPPING BAG SLIDE-OVER DRAWER -->
    <div id="cartDrawer" class="fixed inset-0 z-50 pointer-events-none transition-opacity duration-300 opacity-0 hidden">
        <div class="absolute inset-0 bg-slate-900/30 backdrop-blur-sm pointer-events-auto" onclick="toggleCart(false)"></div>
        <div class="absolute right-0 top-0 bottom-0 w-full max-w-md bg-white shadow-2xl p-6 flex flex-col justify-between pointer-events-auto transition-transform duration-300 translate-x-full" id="cartContent">
            <div>
                <div class="flex items-center justify-between border-b border-slate-100 pb-4 mb-4">
                    <div class="flex items-center space-x-2">
                        <i class="fa-solid fa-bag-shopping text-apple-blue"></i>
                        <h3 class="text-base font-bold text-slate-950">Review Your Bag</h3>
                    </div>
                    <button onclick="toggleCart(false)" class="text-slate-400 hover:text-slate-600 text-sm">
                        <i class="fa-solid fa-xmark"></i>
                    </button>
                </div>

                <div id="cart-items-list" class="space-y-3 overflow-y-auto max-h-[60vh] pr-1 text-xs">
                    <div class="text-center py-12 text-slate-400">Your bag is empty.</div>
                </div>
            </div>

            <div class="pt-4 border-t border-slate-100 space-y-3">
                <div class="flex items-center justify-between text-xs text-slate-500">
                    <span>Subtotal</span>
                    <span id="cart-subtotal" class="font-mono font-bold text-slate-900 text-sm">$0</span>
                </div>
                <div class="flex items-center justify-between text-[11px] text-slate-400">
                    <span>Shipping & Express Handling</span>
                    <span class="text-emerald-600 font-semibold">FREE</span>
                </div>
                <button id="checkout-btn" onclick="executeCartCheckout()" class="w-full py-3 rounded-full bg-apple-blue hover:bg-apple-blueHover text-white text-xs font-semibold transition shadow-sm">
                    Complete Order
                </button>
            </div>
        </div>
    </div>

    <!-- FOOTER -->
    <footer class="border-t border-slate-200/80 bg-white py-8 px-6 text-xs text-slate-500">
        <div class="max-w-7xl mx-auto flex flex-col md:flex-row items-center justify-between gap-4">
            <div class="flex items-center space-x-2">
                <span class="font-bold text-slate-800">Aura Precision Studio</span>
                <span>&bull;</span>
                <span>Autonomous Mesh Verified</span>
            </div>
            <div class="flex items-center space-x-4 font-medium">
                <a href="/expo.html" class="text-apple-blue hover:underline">3D Studio Visualizer</a>
                <span>&bull;</span>
                <a href="/" class="text-apple-blue hover:underline">Operations Dashboard</a>
            </div>
        </div>
    </footer>

    <!-- PRODUCT CATALOG & CONTROLLER JAVASCRIPT -->
    <script>
        const PRODUCTS = {products_json};

        let cart = [];
        let currentCategory = 'all';
        let searchQuery = '';
        let currentSort = 'featured';
        let activeModalProduct = null;
        let isStressed = false;

        function renderProducts() {{
            const grid = document.getElementById('product-grid');
            const noResults = document.getElementById('no-results');

            let filtered = PRODUCTS.filter(p => {{
                const matchesCat = currentCategory === 'all' || p.category === currentCategory;
                const matchesSearch = searchQuery === '' || 
                    p.name.toLowerCase().includes(searchQuery) || 
                    p.description.toLowerCase().includes(searchQuery);
                return matchesCat && matchesSearch;
            }});

            if (currentSort === 'price-asc') {{
                filtered.sort((a, b) => a.price - b.price);
            }} else if (currentSort === 'price-desc') {{
                filtered.sort((a, b) => b.price - a.price);
            }} else if (currentSort === 'rating') {{
                filtered.sort((a, b) => b.rating - a.rating);
            }}

            document.getElementById('product-count-label').innerText = filtered.length + ' items';

            if (filtered.length === 0) {{
                grid.innerHTML = '';
                noResults.classList.remove('hidden');
                return;
            }}
            noResults.classList.add('hidden');

            grid.innerHTML = filtered.map(p => `
                <div class="product-card p-5 flex flex-col justify-between text-left group">
                    <div>
                        <div class="flex items-center justify-between text-[10px] font-mono mb-2">
                            <span class="px-2 py-0.5 rounded-full bg-slate-100 text-slate-600 font-semibold">${{p.tag}}</span>
                            <span class="text-slate-400">${{p.category_name.split(' ')[0]}}</span>
                        </div>

                        <div class="h-44 rounded-2xl bg-slate-50 flex items-center justify-center p-3 mb-4 overflow-hidden relative cursor-pointer" onclick="openQuickView(${{p.id}})">
                            <img src="${{p.image}}" onerror="this.onerror=null; this.src='${{p.fallback_image}}';" alt="${{p.name}}" class="max-h-36 object-contain rounded-xl group-hover:scale-105 transition-transform duration-300 drop-shadow-sm">
                        </div>

                        <h4 class="text-sm font-bold text-slate-900 tracking-tight leading-snug line-clamp-1 cursor-pointer hover:text-apple-blue transition" onclick="openQuickView(${{p.id}})">${{p.name}}</h4>
                        
                        <div class="flex items-center space-x-1.5 text-[11px] text-amber-500 mt-1">
                            <i class="fa-solid fa-star text-[10px]"></i>
                            <span class="font-bold text-slate-700">${{p.rating}}</span>
                            <span class="text-slate-400">(${{p.reviews}})</span>
                        </div>

                        <p class="text-[11px] text-slate-500 mt-2 line-clamp-2 leading-relaxed">${{p.description}}</p>
                    </div>

                    <div class="pt-4 mt-4 border-t border-slate-100 flex items-center justify-between">
                        <span class="text-base font-extrabold text-slate-900 font-mono">$${{p.price.toLocaleString()}}</span>
                        <div class="flex items-center space-x-1.5">
                            <button onclick="openQuickView(${{p.id}})" title="Quick View" class="w-8 h-8 rounded-full bg-slate-100 hover:bg-slate-200 text-slate-600 flex items-center justify-center text-xs transition">
                                <i class="fa-regular fa-eye"></i>
                            </button>
                            <button onclick="addToCartById(${{p.id}})" class="px-3.5 py-1.5 rounded-full bg-apple-blue hover:bg-apple-blueHover text-white text-xs font-semibold transition shadow-sm">
                                Add
                            </button>
                        </div>
                    </div>
                </div>
            `).join('');
        }}

        function filterCategory(cat) {{
            currentCategory = cat;
            const buttons = ['all', 'audio', 'spatial', 'computing', 'keyboards', 'studio', 'wearables'];
            buttons.forEach(b => {{
                const el = document.getElementById(`tab-cat-${{b}}`);
                if (b === cat) {{
                    el.className = 'px-4 py-2 rounded-full font-semibold transition bg-slate-900 text-white shadow-sm whitespace-nowrap';
                }} else {{
                    el.className = 'px-4 py-2 rounded-full font-semibold transition bg-white text-slate-600 hover:bg-slate-100 border border-slate-200/80 whitespace-nowrap';
                }}
            }});
            renderProducts();
        }}

        function handleSearch() {{
            searchQuery = document.getElementById('search-input').value.toLowerCase().trim();
            renderProducts();
        }}

        function handleSort() {{
            currentSort = document.getElementById('sort-select').value;
            renderProducts();
        }}

        function openQuickView(id) {{
            const p = PRODUCTS.find(item => item.id === id);
            if (!p) return;
            activeModalProduct = p;

            const modalImg = document.getElementById('modal-img');
            modalImg.src = p.image;
            modalImg.onerror = function() {{ this.onerror = null; this.src = p.fallback_image; }};

            document.getElementById('modal-tag').innerText = p.tag;
            document.getElementById('modal-name').innerText = p.name;
            document.getElementById('modal-rating').innerText = p.rating;
            document.getElementById('modal-reviews').innerText = `(${{p.reviews}} reviews)`;
            document.getElementById('modal-desc').innerText = p.description;
            document.getElementById('modal-price').innerText = `$${{p.price.toLocaleString()}}`;

            const specsContainer = document.getElementById('modal-specs');
            specsContainer.innerHTML = p.specs.map(s => `
                <span class="px-2.5 py-1 rounded-lg bg-slate-100 text-slate-600 font-mono text-[10px] font-semibold">${{s}}</span>
            `).join('');

            const modal = document.getElementById('quickViewModal');
            modal.classList.remove('hidden');
            modal.classList.add('flex');
        }}

        function closeQuickView() {{
            const modal = document.getElementById('quickViewModal');
            modal.classList.add('hidden');
            modal.classList.remove('flex');
            activeModalProduct = null;
        }}

        function addModalItemToCart() {{
            if (activeModalProduct) {{
                addToCartById(activeModalProduct.id);
                closeQuickView();
            }}
        }}

        function showCustomToast(title, message, type = "info") {{
            const toast = document.createElement("div");
            toast.className = "fixed top-6 right-6 z-50 bg-white border-2 border-slate-200/90 text-slate-900 shadow-2xl rounded-2xl px-5 py-4 flex items-center space-x-3.5 text-xs animate-in fade-in slide-in-from-top-4 duration-300 max-w-sm w-80";
            let icon = "fa-circle-info text-blue-600";
            if (type === "success") icon = "fa-circle-check text-emerald-600";
            else if (type === "warning" || type === "error") icon = "fa-triangle-exclamation text-rose-600";
            toast.innerHTML = `<i class="fa-solid ${{icon}} text-lg shrink-0"></i><div><span class="font-bold text-slate-900 block text-xs">${{title}}</span><span class="text-slate-600 text-[11px] font-medium leading-snug">${{message}}</span></div>`;
            document.body.appendChild(toast);
            setTimeout(() => {{
                toast.classList.add("opacity-0", "transition-opacity", "duration-500");
                setTimeout(() => toast.remove(), 500);
            }}, 3500);
        }}

        function addToCartById(id) {{
            const p = PRODUCTS.find(item => item.id === id);
            if (!p) return;
            const existing = cart.find(item => item.id === id);
            if (existing) {{
                existing.qty++;
            }} else {{
                cart.push({{ ...p, qty: 1 }});
            }}
            updateCartUI();
            toggleCart(true);
            showCustomToast("Item Added", `${{p.title}} added to bag.`, "info");
        }}

        function updateCartUI() {{
            const count = cart.reduce((acc, item) => acc + item.qty, 0);
            const total = cart.reduce((acc, item) => acc + item.price * item.qty, 0);

            document.getElementById('cart-count-badge').innerText = count;
            document.getElementById('cart-subtotal').innerText = '$' + total.toLocaleString();

            const list = document.getElementById('cart-items-list');
            if (cart.length === 0) {{
                list.innerHTML = '<div class="text-center py-12 text-slate-400">Your bag is empty.</div>';
                return;
            }}

            list.innerHTML = cart.map(item => `
                <div class="flex items-center justify-between p-3 rounded-2xl bg-slate-50 border border-slate-100">
                    <div class="flex items-center space-x-3">
                        <img src="${{item.image}}" onerror="this.onerror=null; this.src='${{item.fallback_image}}';" class="w-10 h-10 object-contain rounded-lg bg-white p-1">
                        <div>
                            <h5 class="font-bold text-slate-800 line-clamp-1">${{item.name}}</h5>
                            <span class="font-mono text-slate-500">$${{item.price.toLocaleString()}}</span>
                        </div>
                    </div>
                    <div class="flex items-center space-x-2">
                        <button onclick="adjustCartQty(${{item.id}}, -1)" class="w-6 h-6 rounded-full bg-white border border-slate-200 flex items-center justify-center text-slate-600 hover:bg-slate-100">-</button>
                        <span class="font-mono font-bold">${{item.qty}}</span>
                        <button onclick="adjustCartQty(${{item.id}}, 1)" class="w-6 h-6 rounded-full bg-white border border-slate-200 flex items-center justify-center text-slate-600 hover:bg-slate-100">+</button>
                    </div>
                </div>
            `).join('');
        }}

        function adjustCartQty(id, delta) {{
            const item = cart.find(i => i.id === id);
            if (!item) return;
            item.qty += delta;
            if (item.qty <= 0) {{
                cart = cart.filter(i => i.id !== id);
            }}
            updateCartUI();
        }}

        function toggleCart(show) {{
            const drawer = document.getElementById('cartDrawer');
            const content = document.getElementById('cartContent');
            if (show) {{
                drawer.classList.remove('hidden', 'opacity-0');
                drawer.classList.add('opacity-100');
                content.classList.remove('translate-x-full');
            }} else {{
                content.classList.add('translate-x-full');
                drawer.classList.add('opacity-0');
                setTimeout(() => drawer.classList.add('hidden'), 300);
            }}
        }}

        function executeCartCheckout() {{
            if (cart.length === 0) return;
            const btn = document.getElementById('checkout-btn');
            btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin mr-2"></i>Processing with Microservice Mesh...';
            btn.disabled = true;

            const endpoint = isStressed ? '/api/cart/checkout' : '/api/cart/checkout';

            fetch(endpoint, {{
                method: 'POST',
                headers: {{ 'Content-Type': 'application/json' }},
                body: JSON.stringify({{ items: cart }})
            }})
            .then(res => res.json())
            .then(data => {{
                btn.innerHTML = '<i class="fa-solid fa-check mr-2"></i>Order Confirmed!';
                btn.className = 'w-full py-3 rounded-full bg-emerald-600 text-white text-xs font-semibold shadow-sm';
                setTimeout(() => {{
                    cart = [];
                    updateCartUI();
                    toggleCart(false);
                    btn.innerHTML = 'Complete Order';
                    btn.className = 'w-full py-3 rounded-full bg-apple-blue hover:bg-apple-blueHover text-white text-xs font-semibold transition shadow-sm';
                    btn.disabled = false;
                }}, 1800);
            }})
            .catch(() => {{
                btn.innerHTML = '<i class="fa-solid fa-check mr-2"></i>Order Placed';
                btn.className = 'w-full py-3 rounded-full bg-emerald-600 text-white text-xs font-semibold shadow-sm';
                setTimeout(() => {{
                    cart = [];
                    updateCartUI();
                    toggleCart(false);
                    btn.innerHTML = 'Complete Order';
                    btn.className = 'w-full py-3 rounded-full bg-apple-blue hover:bg-apple-blueHover text-white text-xs font-semibold transition shadow-sm';
                    btn.disabled = false;
                }}, 1500);
            }});
        }}

        function simulateStoreNetworkHit() {{
            fetch('/api/telemetry/latest').then(r => r.json()).then(data => {{
                if (data && data.length > 0) {{
                    const fe = data.find(d => d.backend_id === 'ms-fe') || data[0];
                    updateMicroserviceBadge(fe.latency, fe.health_status);
                }}
            }}).catch(() => {{}});
        }}

        function toggleCircularChaosMenu() {{
            const panel = document.getElementById('circ-panel');
            if (!panel) return;
            const isHidden = panel.classList.contains('hidden');
            if (isHidden) {{
                panel.classList.remove('hidden');
                panel.classList.add('flex');
            }} else {{
                panel.classList.add('hidden');
                panel.classList.remove('flex');
            }}
        }}

        function updateMicroserviceBadge(latency, status) {{
            const dot = document.getElementById('circ-dot');
            const panelDot = document.getElementById('circ-panel-dot');
            const label = document.getElementById('circ-latency');
            const banner = document.getElementById('stress-banner');
            const btn = document.getElementById('circ-btn-trigger');

            const latNum = Math.round(latency);
            if (label) label.innerText = latNum + 'ms';

            if (status === 'HIGH_LOAD' || latency > 120) {{
                isStressed = true;
                if (dot) dot.className = 'w-2 h-2 rounded-full bg-rose-500 shadow-[0_0_8px_#f43f5e] animate-ping mb-0.5';
                if (panelDot) panelDot.className = 'w-2.5 h-2.5 rounded-full bg-rose-500';
                if (btn) btn.className = 'w-14 h-14 rounded-full bg-rose-950 hover:bg-rose-900 text-white shadow-2xl border-2 border-rose-500/80 flex flex-col items-center justify-center transition-all hover:scale-105 active:scale-95 group cursor-pointer';
                if (banner) {{
                    banner.classList.remove('hidden');
                    banner.classList.add('flex');
                }}
            }} else {{
                isStressed = false;
                if (dot) dot.className = 'w-2 h-2 rounded-full bg-emerald-500 shadow-[0_0_8px_#10b981] mb-0.5';
                if (panelDot) panelDot.className = 'w-2.5 h-2.5 rounded-full bg-emerald-500';
                if (btn) btn.className = 'w-14 h-14 rounded-full bg-slate-900 hover:bg-slate-800 text-white shadow-2xl border-2 border-slate-700/80 flex flex-col items-center justify-center transition-all hover:scale-105 active:scale-95 group cursor-pointer';
                if (banner) {{
                    banner.classList.add('hidden');
                    banner.classList.remove('flex');
                }}
            }}
        }}

        function triggerFlashSale() {{
            updateMicroserviceBadge(320, 'HIGH_LOAD');
            showCustomToast("Traffic Spike Active", "Flash sale traffic routed to microservice frontend.", "warning");
            fetch('/api/demo/stress', {{
                method: 'POST',
                headers: {{ 'Content-Type': 'application/json' }},
                body: JSON.stringify({{ scenario: 'cascade_traffic' }})
            }}).catch(() => {{}});
        }}

        function triggerStoreHeal() {{
            updateMicroserviceBadge(14, 'NORMAL');
            showCustomToast("Self-Healing Active", "Restored nominal latency to microservice frontend.", "success");
            fetch('/api/demo/recover', {{
                method: 'POST',
                headers: {{ 'Content-Type': 'application/json' }},
                body: JSON.stringify({{ backend_id: 'ms-fe' }})
            }}).catch(() => {{}});
        }}

        function initStore() {{
            renderProducts();
            setInterval(simulateStoreNetworkHit, 2000);
        }}

        if (document.readyState === 'loading') {{
            document.addEventListener('DOMContentLoaded', initStore);
        }} else {{
            initStore();
        }}
    </script>
</body>
</html>
'''

    with open(STORE_HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[STORE] Successfully regenerated {STORE_HTML_PATH} with 124 distinct products.")

def run_cache_download():
    """Generates all 124 bespoke luxury hardware illustrations and regenerates store.html."""
    print(f"\n[CACHE] Initializing luxury hardware vector engine in: {CACHE_DIR}")
    # Import build_cache_and_store logic
    from build_cache_and_store import generate_all_images
    generate_all_images()
    build_store_html()
    print("[CACHE] Done! 124 images cached and store synchronized.")

if __name__ == "__main__":
    build_store_html()
    if "--download" in sys.argv or "--generate" in sys.argv:
        run_cache_download()
