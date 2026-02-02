# Fluora Light Integration for Home Assistant (Enhanced)

An advanced Home Assistant integration for the **Fluora Magical LED Houseplant**. This integration uses a **Hybrid API model** to combine high-speed UDP control for lighting with a robust HTTP API for advanced features.

![Fluora Banner](https://img.shields.io/badge/Home%20Assistant-Integration-blue)
![Version](https://img.shields.io/badge/version-2.0.0-green)

## ✨ Features

This "Enhanced" version goes beyond simple on/off control, exposing nearly every internal parameter of the Fluora plant to Home Assistant.

### 💡 Core Lighting (UDP)
* **Power Control**: Ultra-fast toggling.
* **Brightness**: Smooth 0-255 dimming.
* **Color/Hue**: Direct manual color selection.

### 🎭 Advanced Controls (HTTP API)
* **Animation Selector**: Choose from all 16+ built-in animations (Rainbow, LeafSwirl, Pulse, etc.).
* **Performance Sliders**: Fine-tune **Speed**, **Size**, and **Color** parameters for the active animation.
* **Audio Reactivity**: Adjust **Gain**, **Attack**, and **Release** for music-synced modes (♪).
* **Palette Control**: Slide through Hue and Saturation ranges.
* **System Toggles**:
    * Enable/Disable the **Light Sensor**.
    * Toggle **Schedules** (On/Off events) directly from the dashboard.
    * Toggle **Notifications** (visual light confirmation).
* **Maintenance**: One-click **Reboot** and **Firmware Update** buttons.

## 🚀 Installation

### 1. Manual Installation
1.  Download this repository as a ZIP.
2.  Copy the `fluora_light` folder into your Home Assistant `custom_components` directory.
3.  Restart Home Assistant.

### 2. HACS (Coming Soon)
* Add this URL as a custom repository in HACS.

## ⚙️ Configuration

1.  Navigate to **Settings > Devices & Services**.
2.  Click **Add Integration** and search for **Fluora Light**.
3.  Enter the **IP Address** of your Fluora plant (ensure it has a static IP in your router).
4.  All entities (Light, Select, Numbers, Switches, and Buttons) will be automatically grouped under one device.

## 🛠️ Technical Overview

This integration uses a split-communication architecture:
* **Coordinator (UDP)**: Handles high-frequency updates and basic light state via `light.py`.
* **API Helper (HTTP)**: Provides RESTful control over deep system parameters via `api.py`.
* **Entities**: Leverages `select`, `number`, `switch`, and `button` platforms for a comprehensive UI.

---
*Disclaimer: This is a community-developed integration and is not officially affiliated with Fluora.*
