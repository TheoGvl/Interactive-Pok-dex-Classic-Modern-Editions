import flet as ft
import requests

def main(page: ft.Page):
    # --- Window Settings ---
    page.title = "Real Pokédex"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 20
    page.window.width = 450
    page.window.height = 800
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.bgcolor = "#121212" # Dark background behind the Pokedex

    # --- Pokédex UI Components ---
    
    # Top indicator lights
    top_lights = ft.Row([
        ft.Container(width=60, height=60, bgcolor="blue400", border_radius=50, border=ft.Border.all(4, "white")),
        ft.Container(width=15, height=15, bgcolor="red400", border_radius=50, border=ft.Border.all(1, "black")),
        ft.Container(width=15, height=15, bgcolor="yellow400", border_radius=50, border=ft.Border.all(1, "black")),
        ft.Container(width=15, height=15, bgcolor="green400", border_radius=50, border=ft.Border.all(1, "black")),
    ], alignment=ft.MainAxisAlignment.START, spacing=15)

    # Main screen elements
    poke_image = ft.Image(src="", width=150, height=150, visible=False)
    poke_name = ft.Text("AWAITING INPUT...", size=22, weight=ft.FontWeight.BOLD, color="white")
    poke_id = ft.Text("", size=16, color="white54", weight=ft.FontWeight.BOLD)
    types_row = ft.Row(alignment=ft.MainAxisAlignment.CENTER)
    
    # The Physical Pokedex Screen with the image, name, ID, and types
    screen_box = ft.Container(
        content=ft.Column([
            ft.Row([poke_id, poke_name], alignment=ft.MainAxisAlignment.CENTER),
            ft.Container(
                content=poke_image,
                bgcolor="#222224",
                border_radius=10,
                padding=20,
                alignment=ft.Alignment(0, 0),
                height=200
            ),
            types_row
        ], spacing=10),
        bgcolor="#DEDEDE",
        padding=20,
        # The classic angled cut on the bottom left corner of the Pokedex screen
        border_radius=ft.border_radius.only(top_left=10, top_right=10, bottom_left=40, bottom_right=10),
        border=ft.Border.all(2, "black")
    )

    # Green LCD Screen for the description
    poke_desc = ft.Text("Enter a Pokémon name or ID to begin search.", color="#003300", size=14, weight=ft.FontWeight.W_500)
    lcd_screen = ft.Container(
        content=poke_desc,
        bgcolor="#51AE5E", # Retro Green LCD
        padding=15,
        border_radius=10,
        border=ft.Border.all(2, "black")
    )

    # Stats column
    stats_column = ft.Column(spacing=10)

    # --- Helper Function for Stat Colors ---
    def get_stat_color(stat_name):
        colors = {"hp": "green400", "attack": "red400", "defense": "blue400", "speed": "yellow400"}
        return colors.get(stat_name, "white")

    # --- API Logic ---
    def fetch_pokemon(e=None):
        query = search_input.value.strip().lower()
        if not query:
            return

        # UI Loading State
        search_btn.content = ft.Text("⏳", size=20)
        poke_image.visible = False
        poke_name.value = "SEARCHING..."
        poke_id.value = ""
        poke_desc.value = "Connecting to PokeAPI..."
        types_row.controls.clear()
        stats_column.controls.clear()
        page.update()

        try:
            # 1st Call: Basic Stats and Image
            res_stats = requests.get(f"https://pokeapi.co/api/v2/pokemon/{query}")
            
            if res_stats.status_code == 404:
                poke_name.value = "NOT FOUND"
                poke_desc.value = "ERROR 404: The requested Pokémon does not exist in the database."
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

                for t in data["types"]:
                    types_row.controls.append(
                        ft.Container(
                            content=ft.Text(t["type"]["name"].upper(), size=12, weight=ft.FontWeight.BOLD, color="white"),
                            padding=ft.padding.symmetric(horizontal=10, vertical=5),
                            bgcolor="#444444",
                            border_radius=15,
                            border=ft.Border.all(1, "black")
                        )
                    )

                target_stats = ["hp", "attack", "defense", "speed"]
                for stat in data["stats"]:
                    stat_name = stat["stat"]["name"]
                    if stat_name in target_stats:
                        base_stat = stat["base_stat"]
                        percentage = min(base_stat / 150.0, 1.0)
                        
                        stats_column.controls.append(
                            ft.Column([
                                ft.Row([
                                    ft.Text(stat_name.upper(), size=12, weight=ft.FontWeight.BOLD, color="white"),
                                    ft.Text(str(base_stat), size=12, weight=ft.FontWeight.BOLD, color="white")
                                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                ft.ProgressBar(value=percentage, color=get_stat_color(stat_name), bgcolor="black", height=8)
                            ], spacing=2)
                        )

                # 2nd Call: Description 
                res_species = requests.get(f"https://pokeapi.co/api/v2/pokemon-species/{query}")
                if res_species.status_code == 200:
                    species_data = res_species.json()
                    # Look for the first English description
                    for entry in species_data["flavor_text_entries"]:
                        if entry["language"]["name"] == "en":
                            # PokeAPI returns hidden \n and \f characters, so we clean them
                            clean_text = entry["flavor_text"].replace("\n", " ").replace("\f", " ")
                            poke_desc.value = clean_text
                            break
                else:
                    poke_desc.value = "Description data not available for this Pokémon."

        except Exception:
            poke_name.value = "SYS ERROR"
            poke_desc.value = "A network error occurred. Please check your connection."

        search_btn.content = ft.Text("Search", size=20)
        page.update()

    # --- Controls ---
    search_input = ft.TextField(
        label="Enter Name or ID...", 
        expand=True, 
        border_radius=10,
        bgcolor="white",
        color="black"
    )
    
    search_btn = ft.Container(
        content=ft.Text("Search", size=20),
        on_click=fetch_pokemon,
        padding=15,
        border_radius=10,
        ink=True,
        bgcolor="blue400",
        border=ft.Border.all(2, "black"),
        alignment=ft.Alignment(0, 0)
    )

    search_row = ft.Row([search_input, search_btn], alignment=ft.MainAxisAlignment.CENTER)

    # --- The Main Red Body of the Pokédex ---
    pokedex_body = ft.Container(
        content=ft.Column([
            top_lights,
            ft.Divider(color="black", height=20, thickness=2),
            screen_box,
            ft.Container(height=10), # Spacing
            lcd_screen,
            ft.Container(height=10), # Spacing
            stats_column,
            ft.Container(height=10), # Spacing
            search_row
        ]),
        bgcolor="#CC0000", # Classic Nintendo Red
        padding=25,
        border_radius=20,
        border=ft.Border.all(4, "black"), # Heavy black border
        width=400,
        # Add some shadow for a 3D depth effect
        shadow=ft.BoxShadow(spread_radius=1, blur_radius=15, color="black", offset=ft.Offset(5, 5))
    )

    # --- Build Page ---
    page.add(pokedex_body)

if hasattr(ft, 'run'):
    ft.run(main)
else:
    ft.app(target=main)