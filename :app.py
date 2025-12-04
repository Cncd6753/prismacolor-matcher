import streamlit as st
from PIL import Image
import numpy as np

# --- 1. THE PRISMACOLOR DATABASE ---
# A list of common Prismacolor Premier pencils with their approx hex codes
PRISMA_COLORS = [
    {"name": "Cream", "id": "PC 914", "hex": "#F4F1EA"},
    {"name": "Lemon Yellow", "id": "PC 915", "hex": "#FFF36D"},
    {"name": "Canary Yellow", "id": "PC 916", "hex": "#FFD900"},
    {"name": "Sunburst Yellow", "id": "PC 917", "hex": "#FDB900"},
    {"name": "Yellow Ochre", "id": "PC 942", "hex": "#D19C2F"},
    {"name": "Spanish Orange", "id": "PC 1003", "hex": "#E69C55"},
    {"name": "Goldenrod", "id": "PC 1034", "hex": "#D68A24"},
    {"name": "Orange", "id": "PC 918", "hex": "#F46717"},
    {"name": "Pale Vermilion", "id": "PC 921", "hex": "#FA4D28"},
    {"name": "Poppy Red", "id": "PC 922", "hex": "#E92A2E"},
    {"name": "Carmine Red", "id": "PC 926", "hex": "#C3232D"},
    {"name": "Crimson Red", "id": "PC 924", "hex": "#A2242F"},
    {"name": "Magenta", "id": "PC 930", "hex": "#A83657"},
    {"name": "Process Red", "id": "PC 994", "hex": "#C43063"},
    {"name": "Mulberry", "id": "PC 995", "hex": "#763353"},
    {"name": "Pink", "id": "PC 929", "hex": "#F59EB3"},
    {"name": "Blush Pink", "id": "PC 928", "hex": "#E98C95"},
    {"name": "Light Peach", "id": "PC 927", "hex": "#F6CDBC"},
    {"name": "Peach", "id": "PC 939", "hex": "#E5A986"},
    {"name": "Lilac", "id": "PC 956", "hex": "#B998C4"},
    {"name": "Violet", "id": "PC 932", "hex": "#53366D"},
    {"name": "Violet Blue", "id": "PC 933", "hex": "#383E7D"},
    {"name": "Ultramarine", "id": "PC 902", "hex": "#273D86"},
    {"name": "True Blue", "id": "PC 903", "hex": "#255698"},
    {"name": "Lt. Cerulean Blue", "id": "PC 904", "hex": "#6CC0E6"},
    {"name": "Indigo Blue", "id": "PC 901", "hex": "#293246"},
    {"name": "Cloud Blue", "id": "PC 1023", "hex": "#A3C4D9"},
    {"name": "Blue Slate", "id": "PC 1024", "hex": "#57778F"},
    {"name": "Peacock Blue", "id": "PC 1027", "hex": "#006C92"},
    {"name": "Aquamarine", "id": "PC 905", "hex": "#5CBDB2"},
    {"name": "Apple Green", "id": "PC 912", "hex": "#84BC60"},
    {"name": "True Green", "id": "PC 910", "hex": "#128943"},
    {"name": "Grass Green", "id": "PC 909", "hex": "#1F6335"},
    {"name": "Olive Green", "id": "PC 911", "hex": "#4F5929"},
    {"name": "Spring Green", "id": "PC 913", "hex": "#6CC278"},
    {"name": "Dark Green", "id": "PC 908", "hex": "#194334"},
    {"name": "Sepia", "id": "PC 948", "hex": "#4D4037"},
    {"name": "Sienna Brown", "id": "PC 945", "hex": "#884C32"},
    {"name": "Burnt Ochre", "id": "PC 943", "hex": "#A65F36"},
    {"name": "Dark Brown", "id": "PC 946", "hex": "#3E2F29"},
    {"name": "Black", "id": "PC 935", "hex": "#000000"},
    {"name": "White", "id": "PC 938", "hex": "#FFFFFF"},
    {"name": "Silver", "id": "PC 949", "hex": "#AFAFAF"},
    {"name": "Gold", "id": "PC 950", "hex": "#B28F3D"}
]

# --- 2. HELPER FUNCTIONS ---
def hex_to_rgb(hex_code):
    h = hex_code.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def get_closest_pencil(target_rgb):
    min_dist = float('inf')
    closest = None
    
    for pencil in PRISMA_COLORS:
        pencil_rgb = hex_to_rgb(pencil['hex'])
        # Simple Euclidean distance
        dist = np.sqrt(sum((t - p) ** 2 for t, p in zip(target_rgb, pencil_rgb)))
        if dist < min_dist:
            min_dist = dist
            closest = pencil
            
    return closest

# --- 3. THE APP INTERFACE ---
st.set_page_config(page_title="PrismaPalette", page_icon="✏️")

st.title("🎨 PrismaPalette")
st.write("Upload a reference photo, and we'll tell you which Prismacolor Premier pencils you need!")

uploaded_file = st.file_uploader("Choose an image...", type=['jpg', 'jpeg', 'png'])

if uploaded_file is not None:
    # Load and display image
    image = Image.open(uploaded_file).convert('RGB')
    st.image(image, caption='Your Reference Image', use_column_width=True)
    
    st.divider()
    st.subheader("🖍️ Recommended Palette")
    
    # Analyze image: Reduce to top 8 dominant colors
    # We use 'quantize' to find the dominant colors automatically
    small_img = image.resize((150, 150))
    result = small_img.quantize(colors=8, method=2)
    palette = result.getpalette()[:24] # Get RGB values (3 values * 8 colors)
    
    # Process each dominant color
    cols = st.columns(4)
    found_pencils = []
    
    for i in range(0, len(palette), 3):
        rgb = (palette[i], palette[i+1], palette[i+2])
        pencil = get_closest_pencil(rgb)
        
        # Avoid duplicates in display
        if pencil['id'] not in [p['id'] for p in found_pencils]:
            found_pencils.append(pencil)
            
            # Display in a nice card
            with cols[len(found_pencils) % 4]:
                st.color_picker("", pencil['hex'], disabled=True, key=f"cp_{i}")
                st.caption(f"**{pencil['name']}**")
                st.caption(f"`{pencil['id']}`")

    st.success(f"Found {len(found_pencils)} distinct Prismacolor pencils for your sketch!")
  
