import flet as ft
import requests

def main(page: ft.Page):
    # --- Window Settings ---
    page.title = "Modern Dashboard Pokédex"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 30
    page.window.width = 1050  
    page.window.height = 650
    page.bgcolor = "#0A0A0A" 

    # --- UI Elements Initialization ---
    poke_image = ft.Image(src="", width=250, height=250, visible=False) # type: ignore
    poke_name = ft.Text("AWAITING INPUT", size=40, weight=ft.FontWeight.W_900, color="white", font_family="monospace")
    poke_id = ft.Text("---", size=20, color="#00E5FF", weight=ft.FontWeight.BOLD, font_family="monospace")
    types_row = ft.Row(alignment=ft.MainAxisAlignment.CENTER, wrap=True)
    
    poke_desc = ft.Text("System standing by. Enter a target for analysis...", color="#39FF14", size=15, font_family="monospace", text_align=ft.TextAlign.CENTER)
    stats_column = ft.Column(spacing=15)

    # --- Helper: Stat Colors ---
    def get_stat_color(stat_name):
        colors = {
            "hp": "#00E676", "attack": "#FF003C", "defense": "#00E5FF", 
            "special-attack": "#FF9100", "special-defense": "#D500F9", "speed": "#FFEA00"
        }
        return colors.get(stat_name, "white")

    # --- Official Pokémon Type Colors ---
    def get_type_color(type_name):
        type_colors = {
            "normal": "#A8A878",
            "fire": "#F08030",
            "water": "#6890F0",
            "electric": "#F8D030",
            "grass": "#78C850",
            "ice": "#98D8D8",
            "fighting": "#C03028",
            "poison": "#A040A0",
            "ground": "#E0C068",
            "flying": "#A890F0",
            "psychic": "#F85888",
            "bug": "#A8B820",
            "rock": "#B8A038",
            "ghost": "#705898",
            "dragon": "#7038F8",
            "dark": "#705848",
            "steel": "#B8B8D0",
            "fairy": "#EE99AC"
        }
        # Returns the specific color, or a default cyan if the type is somehow missing
        return type_colors.get(type_name.lower(), "#00E5FF")

    # --- API Logic ---
    def fetch_pokemon(e=None):
        query = search_input.value.strip().lower()
        if not query:
            return

        # UI Loading State
        search_btn.content = ft.Text("", size=20)
        poke_image.visible = False
        poke_name.value = "PROCESSING..."
        poke_id.value = ""
        poke_desc.value = "DOWNLOADING FROM POKE-API..."
        types_row.controls.clear()
        stats_column.controls.clear()
        page.update()

        try:
            # 1st Call: Basic Stats and Image
            res_stats = requests.get(f"https://pokeapi.co/api/v2/pokemon/{query}")
            
            if res_stats.status_code == 404:
                poke_name.value = "NOT FOUND"
                poke_desc.value = "ERR 404: SUBJECT DOES NOT EXIST IN MAINFRAME."
            else:
                res_stats.raise_for_status()
                data = res_stats.json()

                name = data["name"].upper()
                p_id = data["id"]
                img_url = data["sprites"]["other"]["official-artwork"]["front_default"]
                
                poke_name.value = name
                poke_id.value = f"#{p_id:04d}"
                if img_url:
                    poke_image.src = img_url
                    poke_image.visible = True

                # Dynamic Type Colors Applied Here
                for t in data["types"]:
                    type_name = t["type"]["name"]
                    type_hex_color = get_type_color(type_name)
                    
                    types_row.controls.append(
                        ft.Container(
                            # Changed text color to white for better contrast against the colored badges
                            content=ft.Text(type_name.upper(), size=14, weight=ft.FontWeight.W_900, color="white", font_family="monospace"),
                            padding=ft.padding.symmetric(horizontal=15, vertical=8),
                            bgcolor=type_hex_color,
                            border_radius=5, 
                            # The shadow now glows in the same color as the type!
                            shadow=ft.BoxShadow(spread_radius=0, blur_radius=8, color=type_hex_color)
                        )
                    )

                target_stats = ["hp", "attack", "defense", "special-attack", "special-defense", "speed"]
                for stat in data["stats"]:
                    stat_name = stat["stat"]["name"]
                    if stat_name in target_stats:
                        base_stat = stat["base_stat"]
                        percentage = min(base_stat / 150.0, 1.0)
                        stat_color = get_stat_color(stat_name)
                        
                        display_name = stat_name.replace("special-", "SP. ").upper()
                        
                        stats_column.controls.append(
                            ft.Column([
                                ft.Row([
                                    ft.Text(display_name, size=13, weight=ft.FontWeight.BOLD, color="white", font_family="monospace"),
                                    ft.Text(str(base_stat), size=13, weight=ft.FontWeight.BOLD, color=stat_color, font_family="monospace")
                                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                ft.ProgressBar(value=percentage, color=stat_color, bgcolor="#1A1A20", height=8)
                            ], spacing=4)
                        )

                # 2nd Call: Description
                res_species = requests.get(f"https://pokeapi.co/api/v2/pokemon-species/{query}")
                if res_species.status_code == 200:
                    species_data = res_species.json()
                    for entry in species_data["flavor_text_entries"]:
                        if entry["language"]["name"] == "en":
                            clean_text = entry["flavor_text"].replace("\n", " ").replace("\f", " ")
                            poke_desc.value = clean_text
                            break
                else:
                    poke_desc.value = "DATA CORRUPTED. NO DESCRIPTION AVAILABLE."

        except Exception:
            poke_name.value = "SYS FAULT"
            poke_desc.value = "CRITICAL ERROR: NETWORK DISCONNECTED."

        search_btn.content = ft.Text("Search", size=20)
        page.update()

    # --- Dashboard Layout Assembly ---

    lcd_screen = ft.Container(
        content=poke_desc,
        bgcolor="#001500",
        padding=20,
        border_radius=10,
        border=ft.Border.all(1, "#39FF14"),
        shadow=ft.BoxShadow(spread_radius=0, blur_radius=5, color="#39FF14"),
        margin=ft.margin.only(top=15) 
    )

    # Left Panel
    left_panel = ft.Container(
        content=ft.Column(
            [
                ft.Container(
                    content=poke_image,
                    height=280, 
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#0A0A0E",
                    border_radius=15,
                    border=ft.Border.all(1, "#333340"),
                    shadow=ft.BoxShadow(spread_radius=0, blur_radius=30, color="#00E5FF", offset=ft.Offset(0, 0))
                ),
                ft.Container(height=10),
                poke_id,
                poke_name,
                types_row,
                lcd_screen 
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            scroll=ft.ScrollMode.AUTO 
        ),
        bgcolor="#15151A",
        padding=30,
        border_radius=20,
        expand=5, 
        border=ft.Border.all(2, "#2A2A35")
    )

    # Right Panel
    search_input = ft.TextField(
        label="Target Identification...", 
        expand=True, 
        border_radius=10,
        bgcolor="#111115",
        color="#00E5FF",
        border_color="#00E5FF",
        text_style=ft.TextStyle(font_family="monospace")
    )
    
    search_btn = ft.Container(
        content=ft.Text("Search", size=20),
        on_click=fetch_pokemon,
        padding=15,
        border_radius=10,
        ink=True,
        bgcolor="#17B5C6",
        shadow=ft.BoxShadow(spread_radius=1, blur_radius=10, color="#00E5FF")
    )

    top_lights = ft.Row([
        ft.Container(width=30, height=30, bgcolor="#00E5FF", border_radius=50, shadow=ft.BoxShadow(spread_radius=1, blur_radius=10, color="#00E5FF")),
        ft.Container(width=12, height=12, bgcolor="#FF003C", border_radius=50),
        ft.Container(width=12, height=12, bgcolor="#FFEA00", border_radius=50),
        ft.Container(width=12, height=12, bgcolor="#00E676", border_radius=50),
    ], spacing=10)

    right_panel = ft.Container(
        content=ft.Column(
            [
                top_lights,
                ft.Container(height=10),
                ft.Row([search_input, search_btn]),
                ft.Container(height=20),
                ft.Text("BASE METRICS", size=18, weight=ft.FontWeight.BOLD, color="white54", font_family="monospace"),
                stats_column
            ],
            scroll=ft.ScrollMode.AUTO
        ),
        bgcolor="#15151A",
        padding=30,
        border_radius=20,
        expand=5, 
        border=ft.Border.all(2, "#2A2A35")
    )

    # The Main Chassis 
    dashboard_chassis = ft.Container(
        content=ft.Row(
            [left_panel, right_panel], 
            spacing=30
        ),
        expand=True, 
        bgcolor="#CC0000", 
        padding=30,
        border_radius=30,
        border=ft.Border.all(4, "#FF4D4D"), 
        shadow=ft.BoxShadow(spread_radius=5, blur_radius=30, color="#550000", offset=ft.Offset(10, 10))
    )

    # --- Build Page ---
    page.add(dashboard_chassis)

if hasattr(ft, 'run'):
    ft.run(main)
else:
    ft.app(target=main)