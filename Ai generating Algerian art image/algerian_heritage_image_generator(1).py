import requests
import base64
from PIL import Image
import io
import random

# Your Cloudflare credentials
CF_API_TOKEN = "cfut_zxh9zwSCpuqydMP7mYt0QLyXThiopKaqC5cOEmo23703ae6e"
CF_ACCOUNT_ID = "495164a0949e88bf158620ee35c42553"

# API endpoint for Flux on Cloudflare Workers AI
url = f"https://api.cloudflare.com/client/v4/accounts/{CF_ACCOUNT_ID}/ai/run/@cf/black-forest-labs/flux-1-schnell"

headers = {
    "Authorization": f"Bearer {CF_API_TOKEN}",
    "Content-Type": "application/json"
}

# =============================================================================
# ALGERIAN HERITAGE PROMPT SYSTEM
# =============================================================================

STYLE_TEMPLATES = {
    "algerian_heritage": (
        "Algerian cultural heritage design, {theme}, inspired by ancestral memory and timeless tradition. "
        "Not a literal scene, but a symbolic visual evocation: {symbols}. "
        "Authentic Algerian aesthetic: {patterns}, {colors}, {textures}. "
        "Nostalgic atmosphere connecting past and present. "
        "Artistic interpretation, not photographic representation."
    ),
    "musique": (
        "Musical heritage of Algeria, symbolic design evoking {keywords}. "
        "Visual motifs of traditional instruments as decorative elements, not literal depictions. "
        "Andalusian geometric borders, ceramic-inspired patterns, flowing calligraphic lines suggesting melody. "
        "Warm amber, deep indigo, terracotta palette. Memory of sound made visible."
    ),
    "design": (
        "Algerian design tradition, {keywords} reinterpreted through ancestral craft. "
        "Symbolic composition: {symbols}. Traditional patterns: {patterns}. "
        "Earth tones and Mediterranean blues. Heritage reimagined, not replicated. "
        "Visual language of memory."
    ),
    "mode": (
        "Algerian fashion heritage, {keywords} as cultural symbol. "
        "Not clothing photography, but textile-inspired visual: {symbols}. "
        "Traditional weaving patterns, embroidery motifs as abstract art. "
        "Saharan gold, coastal azure, mountain olive. "
        "Nostalgic elegance of ancestral dress traditions."
    ),
    "artisanat": (
        "Algerian craft legacy, {keywords} transformed into symbolic design. "
        "Artisan tools as decorative motifs: {symbols}. Traditional patterns: {patterns}. "
        "Tactile textures of clay, wool, copper. Warm earth palette. "
        "The memory of hands at work, preserved in visual form."
    )
}

ALGERIAN_SYMBOLS = {
    "musique": [
        "mandolin silhouette as decorative motif",
        "oud curves as flowing border design",
        "derbouka drum patterns as geometric circles",
        "Andalusian musical notation as abstract lines",
        "Chaabi rhythm visualized as repeating waves",
        "rai energy as dynamic starburst motifs",
        "berber flute as vertical ornamental element"
    ],
    "design": [
        "Casbah arch as framing element",
        "M'zab valley geometry as grid structure",
        "Saharan dunes as soft gradient backgrounds",
        "olive branch as repeating border",
        "palm frond as fan-shaped motif",
        "Atlas mountain silhouette as layered bands"
    ],
    "mode": [
        "haik draping as flowing abstract lines",
        "karakou embroidery patterns as central medallion",
        "burnous hood shape as curved frame",
        "traditional jewelry motifs as decorative corners",
        "textile tassels as hanging ornamental elements",
        "camel wool texture as soft background grain"
    ],
    "artisanat": [
        "pottery wheel curves as circular composition",
        "kabyle weaving loom as grid framework",
        "copper dinanderie hammer marks as texture",
        "berber carpet patterns as central field",
        "leather tooling stamps as border repetition",
        "glassblowing bubbles as translucent overlays"
    ]
}

ALGERIAN_PATTERNS = {
    "geometric": "Islamic geometric interlace, eight-pointed stars, hexagonal tiles, repeating arabesque",
    "berber": "Berber rug motifs, diamond shapes, zigzag protection symbols, hand of Fatima variations",
    "coastal": "Mediterranean wave patterns, fish scale motifs, coral branch repeats, shell spirals",
    "sahara": "Tuareg leather patterns, tent stripe geometry, sand dune curves, oasis palm grids",
    "urban": "Casbah plaster carvings, wrought iron grillwork, ceramic zellige fragments, painted ceiling rosettes"
}

ALGERIAN_COLORS = {
    "sahara": "terracotta, sand gold, burnt sienna, deep amber, desert rose",
    "coastal": "Mediterranean blue, sea foam, coral, pearl white, fishing boat red",
    "mountain": "olive green, cedar brown, snow white, wildflower violet, stone grey",
    "casbah": "indigo night, plaster white, copper patina, henna red, mint tea green",
    "heritage": "aged parchment, iron oxide, lapis lazuli, saffron, pomegranate"
}

ALGERIAN_TEXTURES = [
    "aged paper",
    "hand-woven textile",
    "sun-bleached clay",
    "oxidized copper",
    "polished zellige",
    "raw silk",
    "hand-hammered metal",
    "burnished leather"
]

KEYWORD_MAP = {
    "musique": ["mandolin", "oud", "derbouka", "Andalusian", "Chaabi", "rai", "berber"],
    "passé": ["Andalusian", "traditional", "ancestral", "berber"],
    "mémoire": ["Andalusian", "Chaabi", "traditional"],
    "tradition": ["berber", "traditional", "Andalusian"],
    "sahara": ["dunes", "camel", "Tuareg", "desert rose", "nomad"],
    "coast": ["Mediterranean", "fishing", "coral", "sea foam", "Algiers"],
    "mountain": ["Atlas", "cedar", "olive", "Kabyle", "snow peak"],
    "casbah": ["plaster", "zellige", "wrought iron", "indigo", "mint tea"]
}

HERITAGE_CLOSING = (
    "This is not a photograph or literal illustration, but a symbolic design piece "
    "that evokes the feeling of Algerian heritage. The viewer should sense ancestral memory, "
    "not see a specific scene. Abstract, decorative, emotionally resonant."
)


def build_algerian_prompt(style="musique", keywords=None, theme=None, 
                          symbol_count=3, pattern_type="geometric", 
                          color_palette="heritage", texture_count=2):
    """
    Build a rich Algerian heritage prompt from the template system.

    Args:
        style: One of "algerian_heritage", "musique", "design", "mode", "artisanat"
        keywords: List of keywords or None to auto-detect from keyword map
        theme: Optional theme override
        symbol_count: How many symbols to include (1-6)
        pattern_type: One of the ALGERIAN_PATTERNS keys
        color_palette: One of the ALGERIAN_COLORS keys
        texture_count: How many textures to include
    """

    # Auto-detect keywords if not provided
    if keywords is None:
        keywords = KEYWORD_MAP.get(style, ["traditional", "ancestral"])

    keywords_str = ", ".join(keywords) if isinstance(keywords, list) else keywords

    # Get symbols for the style
    symbols_list = ALGERIAN_SYMBOLS.get(style, ALGERIAN_SYMBOLS["design"])
    selected_symbols = random.sample(symbols_list, min(symbol_count, len(symbols_list)))
    symbols_str = ", ".join(selected_symbols)

    # Get patterns
    patterns_str = ALGERIAN_PATTERNS.get(pattern_type, ALGERIAN_PATTERNS["geometric"])

    # Get colors
    colors_str = ALGERIAN_COLORS.get(color_palette, ALGERIAN_COLORS["heritage"])

    # Get textures
    selected_textures = random.sample(ALGERIAN_TEXTURES, min(texture_count, len(ALGERIAN_TEXTURES)))
    textures_str = ", ".join(selected_textures)

    # Build the template
    template = STYLE_TEMPLATES.get(style, STYLE_TEMPLATES["algerian_heritage"])

    # Format the template
    prompt = template.format(
        theme=theme or keywords_str,
        keywords=keywords_str,
        symbols=symbols_str,
        patterns=patterns_str,
        colors=colors_str,
        textures=textures_str
    )

    # Add closing statement
    prompt += f" Symbols: {symbols_str}. Traditional patterns: {patterns_str}. "
    prompt += f"Colors: {colors_str}. Textures: {textures_str}. "
    prompt += HERITAGE_CLOSING

    return prompt


def generate_image(prompt, output_file="generated.png", seed=None):
    """
    Generate image using Flux via Cloudflare Workers AI
    """
    print(f"\n{'='*60}")
    print(f"Generating: {output_file}")
    print(f"{'='*60}")
    print(f"Prompt preview: {prompt[:200]}...")

    payload = {
        "prompt": prompt,
    }

    if seed is not None:
        payload["seed"] = seed

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=60)

        print(f"Status: {response.status_code}")

        if response.status_code != 200:
            print(f"Error body: {response.text[:1000]}")
            return None

        # Try to parse JSON
        try:
            result = response.json()
        except requests.exceptions.JSONDecodeError:
            print(f"JSON Decode Error - response was: {response.text[:500]}")
            return None

        if result.get("success"):
            image_b64 = result["result"]["image"]
            image_bytes = base64.b64decode(image_b64)
            image = Image.open(io.BytesIO(image_bytes))

            image.save(output_file)
            print(f"✓ Saved to: {output_file}")

            # Display in notebook
            try:
                from IPython.display import display
                display(image)
            except ImportError:
                pass

            return image
        else:
            print(f"API Error: {result.get('errors', result)}")
            return None

    except Exception as e:
        print(f"Request failed: {e}")
        return None


# =============================================================================
# EXAMPLE USAGE
# =============================================================================

if __name__ == "__main__":

    # Example 1: Musical heritage (like your example)
    prompt1 = build_algerian_prompt(
        style="musique",
        keywords=["passé", "mémoire", "Andalusian"],
        pattern_type="geometric",
        color_palette="heritage",
        symbol_count=3,
        texture_count=2
    )
    generate_image(prompt1, "algerian_musique.png", seed=42)

    # Example 2: Design / Architecture
    prompt2 = build_algerian_prompt(
        style="design",
        keywords=["Casbah", "M'zab", "ancestral"],
        pattern_type="urban",
        color_palette="casbah",
        symbol_count=3,
        texture_count=2
    )
    generate_image(prompt2, "algerian_design.png", seed=123)

    # Example 3: Fashion / Mode
    prompt3 = build_algerian_prompt(
        style="mode",
        keywords=["karakou", "haik", "burnous"],
        pattern_type="berber",
        color_palette="sahara",
        symbol_count=3,
        texture_count=2
    )
    generate_image(prompt3, "algerian_mode.png", seed=456)

    # Example 4: Artisanat / Crafts
    prompt4 = build_algerian_prompt(
        style="artisanat",
        keywords=["pottery", "weaving", "copper"],
        pattern_type="geometric",
        color_palette="heritage",
        symbol_count=3,
        texture_count=2
    )
    generate_image(prompt4, "algerian_artisanat.png", seed=789)

    # Example 5: General heritage with Sahara theme
    prompt5 = build_algerian_prompt(
        style="algerian_heritage",
        keywords=["Sahara", "dunes", "camel", "sunset"],
        theme="Saharan sunset and nomadic heritage",
        pattern_type="sahara",
        color_palette="sahara",
        symbol_count=3,
        texture_count=2
    )
    generate_image(prompt5, "algerian_sahara.png", seed=999)
