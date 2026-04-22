# Interactive Pokédex: Classic & Modern Editions

A dual-interface desktop application built with Python and Flet. This project demonstrates how the exact same data source can be utilized to create two vastly different user experiences: a nostalgic, retro handheld device and a sleek, ultra-modern command center. 

Powered entirely by the open-source [PokeAPI](https://pokeapi.co/).

## Features Across Both Versions

* **Real-Time Data Fetching:** Instantly downloads stats, official artwork, and flavor text for any Pokémon using its name or ID.
* **Keyless Architecture:** No API keys, accounts, or authentication required.
* **Smart UI Updates:** Handles loading states, 404 Not Found errors, and network disconnects gracefully without crashing.
* **Bulletproof Flet Code:** Fully compatible with Flet 0.80+ strict typing, utilizing smart native routing to bypass Pylance/VS Code attribute errors.

---

## Version 1: The Classic Kanto Edition

A tribute to the original 90s handheld design. 
* **Vertical Layout:** Mimics the form factor of a physical device.
* **Retro Aesthetics:** Features the iconic Nintendo Red chassis, glowing top indicator lights, and a recessed screen.
* **LCD Terminal:** Uses a retro green "LCD" text container to display the Pokémon's flavor text/history.
* **Core Metrics:** Displays HP, Attack, Defense, and Speed using dynamic progress bars.

## Version 2: The Modern Command Dashboard

A wide-format, ultra-modern laboratory dashboard built for desktop displays.
* **Side-by-Side UI:** Splits the visual identity image, types from the technical metrics and controls for a cleaner workflow.
* **Dynamic Type Badges:** The Pokémon types automatically change their background and neon shadow colors based on the official Pokémon type color palette.
* **Expanded Analytics:** Takes advantage of the wider screen to display all 6 base metrics, including Special Attack and Special Defense.
* **Cyberpunk Touches:** Dark mode, monospace fonts, deep shadows, and cyan holographic glows around the main image chamber.

---

## Privacy & Data Security

This application is built with an architecture that prioritizes user privacy and security:

* **Zero Tracking:** The app does not collect, store, or transmit any personal data, local files, or geolocation data. 
* **Anonymous Requests:** The only information sent over the network is the strict HTTP request basically the Pokémon name/ID to the public PokeAPI servers.
* **Safe to Share:** Because it relies entirely on public endpoints without embedded credentials, you can safely share this source code or host it publicly without any risk of exposing private information or incurring API usage costs.

## Prerequisites

Ensure you have **Python 3.8+** installed on your system. 

You will need the Flet UI framework and the `requests` library to handle HTTP networking:

```bash
pip install flet requests
```
