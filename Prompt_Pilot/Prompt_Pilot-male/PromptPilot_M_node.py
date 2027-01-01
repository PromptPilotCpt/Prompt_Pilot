import random
import re
import json
import os
import folder_paths
import comfy.sd


OPTIONS = {
    "genre_style": ["photorealistic", "cinematic", "fashion editorial", "film noir", "cyberpunk", "space opera", "retro-futurism", "mystical fantasy", "dark gothic", "anime", "digital painting", "vintage film"],

    "image_style": [
    "selfie",
    "mirror selfie",
    "smartphone photography",
    "candid photography",
    "vacation snapshots",
    "lifestyle photography",
    "travel photography",
    "street photography",
    "event photography",

    "professional DSLR photography",
    "professional photoshoot",
    "portrait photography",
    "studio portrait",
    "beauty campaign",
    "swimwear photoshoot",
    "boudoir photography",
    "glamour photography",
    "red carpet photography",
    "magazine cover",

    "cinematic photography",
    "flash photography",
    "high-contrast photography",
    "soft-focus photography",
    "black and white photography",

    "film photography",
    "35mm film aesthetic",
    "analog photography",
    "Polaroid photography",
    "vintage photography"],

    "camera_angle": [
    "eye level with subject",
    "point of view",
    "three-quarter view of subject",
    "profile view of subject",
    "side camera angle of the subject",
    "three-quarter view from behind of subject",
    "camera angle from behind the subject",

    "low camera angle of subject",
    "low camera angle of the side of subject",
    "worm's-eye view camera angle of subject",

    "high camera angle of subject",
    "high camera angle of the side of subject",
    "overhead camera angle of subject",

    "dutch camera angle of subject"],

    "composition": ["centered", "rule of thirds", "symmetrical", "leading lines", "frame within a frame", "negative space", "layered depth", "diagonal"],

    "depth_of_field": [
    # Shallow depth of field
    "shallow depth of field",
    "extremely shallow depth of field",
    "selective focus with a shallow depth of field",
    "razor-thin focal plane",
    "portrait-style shallow depth of field",

    # Deep depth of field
    "deep depth of field",
    "everything in sharp focus",
    "foreground, midground, and background all in focus",
    "edge-to-edge sharpness",
    "crisp environmental detail throughout the frame",

    # Bokeh effects
    "creamy circular bokeh",
    "large blurred bokeh circles",
    "dreamy luminous bokeh",
    "oval-shaped anamorphic bokeh",
    "swirly vintage lens bokeh",

    # Background blur
    "heavily blurred background",
    "smooth defocused background",
    "natural optical background blur",
    "cinematic background defocus",
    "background blur with recognizable environmental shapes",

    # Foreground blur
    "softly blurred foreground elements",
    "foreground objects framing the subject out of focus",
    "strong foreground defocus",
    "foreground bokeh framing the subject",
    "layered foreground blur",

    # Focus characteristics
    "tack-sharp focus on the subject",
    "precise focus on the eyes",
    "sharp focus on the face",
    "both subjects in sharp focus",
    "one subject sharply focused with the other softly blurred",

    # Focus transitions and cinematic effects
    "cinematic rack focus",
    "foreground-to-background focus transition",
    "background-to-foreground focus transition",
    "focus falloff toward the edges",
    "layered focus across multiple depth planes",

    # Lens and aperture characteristics
    "wide aperture optical rendering",
    "f/1.2 depth of field aesthetic",
    "f/2.8 depth of field aesthetic",
    "f/5.6 depth of field aesthetic",
    "f/8 deep focus aesthetic",

    # Anamorphic and cinematic optics
    "anamorphic oval bokeh",
    "cinematic anamorphic background blur",
    "horizontal anamorphic bokeh highlights",
    "vintage cinema lens bokeh",
    "organic cinematic focus falloff",

    # Macro and close-up depth of field
    "extreme macro shallow depth of field",
    "ultra-thin macro focal plane",
    "macro photography with creamy bokeh",
    "close-up selective focus",
    "sharp subject detail with heavily blurred surroundings",

    # Atmospheric and dreamy optical effects
    "soft atmospheric defocus",
    "dreamy optical diffusion",
    "glowing out-of-focus highlights",
    "gentle highlight bloom",
    "soft halation around bright background lights",

    # Natural photographic rendering
    "natural optical depth of field",
    "realistic photographic bokeh",
    "authentic lens blur",
    "physically realistic depth separation",
    "natural focus falloff"],

    "male_subject_framing": ["extreme close-up", "close-up portrait", "head and shoulders", "waist-up", "three-quarter length", "full body", "wide environmental shot"],

    "male_race_skin_tone": [
    "East Asian man with fair porcelain skin",
    "East Asian man with light beige skin",
    "East Asian man with medium golden skin",
    "Southeast Asian man with warm light tan skin",
    "Southeast Asian man with medium golden-brown skin",
    "South Asian man with light olive skin",
    "South Asian man with medium brown skin",
    "South Asian man with deep brown skin",
    "White European man with fair ivory skin",
    "White European man with light peach skin",
    "Mediterranean man with warm olive skin",
    "Latino man with light caramel skin",
    "Latino man with medium tan skin",
    "Latino man with warm golden-brown skin",
    "Middle Eastern man with light olive skin",
    "Middle Eastern man with medium olive skin",
    "Black African man with medium brown skin",
    "Black African man with rich dark brown skin",
    "African American man with warm caramel skin",
    "African American man with deep ebony skin",
    "Afro-Caribbean man with rich bronze skin",
    "Pacific Islander man with medium golden-brown skin",
    "Native American man with warm copper-brown skin",
    "Mixed-race man with light beige skin",
    "Mixed-race man with warm caramel skin",
    "Mixed-race man with medium golden-brown skin",
    "Mixed-race man with deep brown skin",
    "North African man with warm olive skin",
    "Central Asian man with light golden skin",
    "Indigenous South American man with medium copper-brown skin"],

    "male_body_type": [
    "slim body type",
    "skinny slender physique",
    "lean athletic build",
    "slender physique with narrow shoulders",
    "wiry athletic build",
    "toned muscular build",
    "athletic muscular physique",
    "well-defined muscular build",
    "heavily muscular physique",
    "bodybuilder physique",
    "broad-shouldered athletic build",
    "V-shaped muscular build",
    "stocky body type",
    "compact muscular build",
    "average natural build",
    "medium build with balanced proportions",
    "soft and rounded body type",
    "chubby body type",
    "heavyset body type",
    "large broad-framed body type"],

    "male_glasses": [
    "wearing thin black rectangular prescription glasses",
    "wearing round wire-frame glasses",
    "wearing classic square-frame eyeglasses",
    "wearing thin gold-rimmed glasses",
    "wearing silver metal-frame glasses",
    "wearing clear transparent-frame glasses",
    "wearing thick black acetate glasses",
    "wearing vintage tortoiseshell glasses",
    "wearing oversized square glasses",
    "wearing slim oval-frame glasses",
    "wearing modern geometric glasses",
    "wearing subtle rimless glasses",
    "wearing half-rim prescription glasses",
    "wearing classic wayfarer eyeglasses",
    "wearing black aviator sunglasses",
    "wearing classic pilot sunglasses",
    "wearing round retro sunglasses",
    "wearing sporty wraparound sunglasses",
    "wearing slim rectangular sunglasses",
    "wearing dark mirrored-lens sunglasses",
    "wearing chunky square black glasses",
    "wearing dark brown acetate glasses",
    "wearing brushed titanium frame glasses",
    "wearing vintage browline glasses",
    "wearing classic clubmaster glasses",
    "wearing translucent gray-frame glasses",
    "wearing matte black geometric glasses",
    "wearing dark tortoiseshell round glasses",
    "wearing oversized retro square glasses",
    "wearing thin bronze metal-frame glasses",
    "wearing polarized black sunglasses",
    "wearing mirrored blue-lens sunglasses",
    "wearing vintage aviator sunglasses",
    "wearing rectangular wayfarer sunglasses",
    "wearing matte black sports sunglasses",
    "wearing oversized square sunglasses",
    "wearing brown gradient-lens sunglasses",
    "wearing silver-frame aviator sunglasses",
    "wearing narrow futuristic sunglasses",
    "wearing retro amber-tinted sunglasses"],

    "male_facial_expression": [
    "neutral expression",
    "serious expression",
    "confident expression",
    "intense gaze",
    "mysterious expression",
    "focused expression",
    "determined expression",

    "gentle smile",
    "subtle smile",
    "closed-mouth smile",
    "open-mouth smile",
    "wide smile",
    "genuine laughter",
    "laughing",
    "bashful smile",

    "playful grin",
    "smirking",
    "flirty smile",
    "seductive expression",
    "pouting",
    "playful pout",
    "eyes closed sticking tongue out",
    "eyes looking up sticking tongue out",

    "thoughtful expression",
    "dreamy expression",
    "daydreaming",
    "curious expression",
    "sleepy expression",
    "exhausted expression",

    "surprised expression",
    "shocked expression",
    "astonished expression",
    "confused expression",
    "skeptical expression",
    "raised eyebrow",

    "angry expression",
    "annoyed expression",
    "frustrated expression",
    "furrowed brows",
    "screaming",

    "disappointed expression",
    "sad expression",
    "teary-eyed",
    "crying",
    "heartbroken expression",

    "worried expression",
    "anxious expression",
    "fearful expression",

    "shy expression",
    "embarrassed expression",
    "blushing",
    "innocent expression",
    "cute expression"],

    "male_subject_pose": [
    "standing upright with weight shifted onto one leg",
    "standing with feet slightly apart and arms relaxed at the sides",
    "standing with the body turned three-quarters toward the camera",
    "standing in a relaxed side profile",
    "standing with shoulders slightly angled and hips turned",
    "standing with one knee slightly bent and one hip shifted outward",
    "standing with both hands resting on the hips",
    "standing with arms loosely crossed over the chest",
    "standing with hands clasped loosely in front",
    "standing with both hands resting behind the back",
    "standing with one arm raised above the head",
    "standing with both arms lifted overhead",
    "standing with one hand resting behind the head",
    "standing with both hands gently touching the hair",
    "standing with the upper body slightly tilted to one side",
    "standing with the torso gently twisted and head turned toward the camera",
    "standing with one foot positioned slightly in front of the other",
    "standing with legs crossed casually at the ankles",
    "standing with arms relaxed and head tilted slightly to one side",
    "standing with one shoulder lowered and the opposite hip shifted outward",

    "sitting upright with legs crossed",
    "sitting with both legs extended diagonally to one side",
    "sitting cross-legged with hands resting on the knees",
    "sitting with one knee raised and the other leg folded",
    "sitting with both knees bent and legs positioned together",
    "sitting with legs comfortably extended forward",
    "sitting sideways with the torso turned toward the camera",
    "sitting with the upper body leaning slightly forward",
    "sitting with the upper body leaning slightly backward",
    "sitting with one hand resting on the thigh",
    "sitting with both hands resting loosely in the lap",
    "sitting with arms loosely wrapped around the knees",
    "sitting with legs crossed at the ankles",
    "sitting with the torso turned three-quarters toward the camera",
    "sitting with one leg folded beneath the body",

    "kneeling upright with both knees together",
    "kneeling with knees slightly apart and hands resting on the thighs",
    "kneeling with the torso angled slightly forward",
    "kneeling with the upper body turned three-quarters toward the camera",
    "kneeling with one leg positioned slightly forward",
    "kneeling with the torso upright and hands resting at the waist",
    "kneeling with hips resting back toward the heels",
    "kneeling with the upper body gently arched backward",
    "kneeling with one hand resting on the thigh",
    "kneeling with both hands resting on the hips",
    "kneeling with the legs tucked beneath the body",
    "kneeling with the torso turned sideways and head facing the camera",
    "kneeling with one knee raised and the opposite knee lowered",
    "kneeling with a slight forward lean and relaxed shoulders",
    "kneeling with hands resting on the floor and back naturally extended",

    "on all fours with hands directly beneath the shoulders",
    "on all fours with knees positioned beneath the hips",
    "on all fours with the back gently arched",
    "on all fours with a neutral spine and head turned toward the camera",
    "on all fours with the torso angled slightly sideways",
    "on all fours with one arm extended forward",
    "on all fours with one leg extended backward",
    "on all fours with the head lowered slightly",
    "on all fours with the upper body gently lowered",
    "on all fours with the hips shifted slightly to one side",

    "lying flat on the back with arms relaxed at the sides",
    "lying on the back with knees slightly bent",
    "lying on the back with one leg extended and the other bent",
    "lying on the back with both arms extended overhead",
    "lying on the back with arms resting loosely above the head",
    "lying on the side with both legs extended",
    "lying on the side with knees slightly bent",
    "lying on the side with one arm supporting the head",
    "lying on the stomach with the upper body slightly raised",
    "lying on the stomach with legs extended naturally",
    "lying on the stomach with knees bent and feet raised",
    "lying diagonally with the torso gently twisted",
    "lying on one side with the upper body supported by one forearm",
    "reclining with the upper body slightly elevated and legs extended",
    "lying on the back with one arm resting across the torso"],

    "male_hair_color": [
    # Natural blonde shades
    "platinum blonde hair",
    "icy blonde hair",
    "ash blonde hair",
    "light blonde hair",
    "golden blonde hair",
    "honey blonde hair",
    "strawberry blonde hair",
    "dirty blonde hair",
    "dark blonde hair",

    # Natural brown shades
    "light brown hair",
    "medium brown hair",
    "chestnut brown hair",
    "warm brown hair",
    "cool brown hair",
    "ash brown hair",
    "chocolate brown hair",
    "dark brown hair",
    "espresso brown hair",

    # Natural red shades
    "light auburn hair",
    "dark auburn hair",
    "copper red hair",
    "ginger red hair",
    "strawberry red hair",
    "deep burgundy red hair",
    "natural dark red hair",

    # Black shades
    "natural black hair",
    "jet black hair",
    "soft black hair",
    "blue-black hair",
    "dark brown-black hair",

    # Gray and white shades
    "silver gray hair",
    "steel gray hair",
    "smoky gray hair",
    "salt-and-pepper hair",
    "platinum silver hair",
    "natural white hair",

    # Fashion colors
    "pastel pink hair",
    "bright pink hair",
    "rose gold hair",
    "lavender hair",
    "pastel purple hair",
    "deep violet hair",
    "electric blue hair",
    "pastel blue hair",
    "teal hair",
    "turquoise hair",
    "emerald green hair",
    "pastel green hair",
    "bright orange hair",
    "coral hair",
    "vibrant magenta hair",

    # Multi-tone and color effects
    "blonde highlights",
    "caramel highlights",
    "honey highlights",
    "subtle brown highlights",
    "copper highlights",
    "silver highlights",
    "blonde balayage",
    "brown balayage",
    "ombre blonde hair",
    "ombre brown hair",
    "dark roots with blonde ends",
    "two-tone hair color",
    "split-dye hair color",
    "rainbow-colored hair"],

    "male_hairstyle": [
    "short straight hair with a clean side part",
    "classic short haircut with neatly tapered sides",
    "medium-length straight hair with a textured fringe",
    "short textured hair with a messy forward style",
    "slicked-back hair with a clean polished finish",
    "short hair with a natural brushed-up style",
    "medium-length hair with a relaxed middle part",
    "long straight hair with a center part",
    "shoulder-length straight hair with layered ends",
    "long straight hair with a relaxed natural texture",

    "short wavy hair with a textured finish",
    "medium-length wavy hair with a natural side part",
    "messy beach waves with natural volume",
    "medium-length tousled waves with a relaxed fringe",
    "long wavy hair with loose cascading layers",
    "curly medium-length hair with natural volume",
    "short tight curls with a tapered fade",
    "long natural curls with layered volume",
    "shoulder-length curly hair with a center part",
    "voluminous curls with a textured silhouette",

    "classic slicked-back undercut",
    "high fade with textured hair on top",
    "low fade with a short textured crop",
    "mid fade with a curly top",
    "skin fade with a brushed-up hairstyle",
    "taper fade with a side-swept fringe",
    "disconnected undercut with a long textured top",
    "burst fade with a curly mohawk",
    "high and tight military haircut",
    "classic crew cut with tapered sides",

    "modern pompadour with faded sides",
    "textured quiff with a natural finish",
    "short spiky hair with textured layers",
    "messy fringe haircut with tapered sides",
    "French crop with a blunt textured fringe",
    "Caesar haircut with short forward bangs",
    "modern mullet with textured layers",
    "shag haircut with medium-length layers",
    "wolf cut with tousled textured ends",
    "bro flow hairstyle with swept-back layers",

    "man bun with long hair pulled back",
    "messy top knot with loose strands",
    "half-up hairstyle with long flowing hair",
    "low ponytail with sleek pulled-back hair",
    "long hair tied into a relaxed bun",
    "shoulder-length hair with a loose half-up style",

    "short natural afro with rounded volume",
    "medium-length afro with defined curls",
    "high-top fade with natural textured curls",
    "short twisted hairstyle with a low fade",
    "medium-length two-strand twists",
    "long box braids pulled back",
    "cornrows with a clean geometric pattern",
    "short dreadlocks with a tapered fade",
    "long freeform dreadlocks",
    "shoulder-length locs with natural texture",

    "buzz cut with a clean hairline",
    "ultra-short military buzz cut",
    "bald head with a clean-shaven finish",
    "short shaved sides with a textured crown",
    "medium-length layered haircut with feathered ends"],

    "male_everyday_attire": [
    "casual blue jeans and a basic t-shirt",
    "straight-leg jeans and a crewneck sweater",
    "dark denim jeans and a casual button-up shirt",
    "relaxed-fit jeans and a hoodie",
    "slim-fit jeans and a polo shirt",
    "distressed jeans and a graphic tee",
    "cargo pants and a basic t-shirt",
    "casual chinos and a short-sleeved shirt",
    "denim shorts and a relaxed t-shirt",
    "linen shorts and a lightweight button-up shirt",

    "joggers and a crewneck sweatshirt",
    "comfortable sweatpants and a relaxed hoodie",
    "matching casual tracksuit",
    "athletic shorts and a basic tank top",
    "relaxed lounge pants and a fitted t-shirt",
    "comfortable knit pants and a casual sweater",
    "oversized sweatshirt and relaxed joggers",
    "casual fleece pants and a zip-up hoodie",
    "matching cotton lounge set",
    "relaxed athletic pants and a long-sleeved shirt",

    "casual short-sleeved button-up shirt and jeans",
    "classic polo shirt and chino pants",
    "striped t-shirt and straight-leg jeans",
    "basic white t-shirt and black jeans",
    "long-sleeved henley shirt and casual trousers",
    "casual flannel shirt and denim jeans",
    "sleeveless tank top and relaxed shorts",
    "linen shirt and lightweight trousers",
    "crewneck t-shirt and cargo shorts",
    "casual sweater and dark denim jeans",

    "oversized hoodie and relaxed jeans",
    "denim jacket layered over a basic t-shirt",
    "casual bomber jacket and straight-leg pants",
    "flannel overshirt and a fitted t-shirt",
    "lightweight zip-up jacket and casual trousers",
    "crewneck sweatshirt and denim jeans",
    "casual leather jacket and relaxed pants",
    "knitted cardigan and a basic shirt",
    "hooded sweatshirt and cargo pants",
    "casual utility jacket and straight-leg jeans",

    "simple black t-shirt and tailored casual trousers",
    "white button-down shirt and relaxed chinos",
    "ribbed knit sweater and dark denim",
    "casual mock-neck top and straight-leg pants",
    "fitted long-sleeved shirt and casual jeans",
    "neutral-toned t-shirt and relaxed trousers",
    "basic henley shirt and dark jeans",
    "short-sleeved knit polo and tailored pants",
    "casual overshirt and neutral-colored trousers",
    "minimalist everyday outfit with simple layers",

    "summer outfit with a lightweight shirt and shorts",
    "spring outfit with jeans and a casual jacket",
    "autumn outfit with a sweater and boots",
    "winter outfit with a warm sweater and trousers",
    "layered casual outfit with a jacket",
    "minimalist neutral-toned everyday outfit",
    "relaxed streetwear outfit with sneakers",
    "sporty casual outfit with athletic shoes",
    "classic casual outfit with denim",
    "comfortable everyday outfit with simple layers"],

    "male_fancy_casual_attire": [
    "elegant tailored blazer paired with a fitted crewneck shirt and trousers",
    "sophisticated button-down shirt paired with tailored ankle-length pants",
    "luxurious cashmere sweater paired with tailored trousers",
    "chic fitted knit polo paired with slim tailored pants",
    "elegant mock-neck sweater paired with tailored trousers",
    "stylish blazer paired with a fitted turtleneck and dark jeans",
    "sophisticated linen shirt paired with tailored trousers",
    "luxurious silk-blend shirt paired with fitted black pants",
    "elegant cardigan paired with a crisp button-down shirt",
    "refined monochrome outfit with a fitted top and tailored trousers",

    "dark-wash jeans paired with a structured blazer",
    "white button-down shirt paired with fitted black trousers",
    "black turtleneck paired with tailored cigarette-style trousers",
    "sophisticated cropped jacket paired with slim-fit trousers",
    "luxurious satin shirt paired with dark denim jeans",
    "monochromatic outfit with a fitted shirt and wide-leg trousers",
    "V-neck cashmere sweater paired with tailored ankle pants",
    "fitted polo shirt paired with high-quality dark denim",
    "longline blazer paired with a fitted shirt and slim trousers",
    "textured knit top paired with tailored pleated trousers",

    "elegant wide-leg trousers paired with a fitted knit shirt",
    "cream-colored casual suit with a relaxed tailored fit",
    "black blazer paired with a simple fitted t-shirt and dark jeans",
    "matching knit polo and tailored trouser set",
    "cropped tailored trousers paired with a luxurious cashmere sweater",
    "tweed jacket paired with dark tailored jeans",
    "high-waisted tailored trousers paired with a fitted shirt",
    "tailored vest paired with matching wide-leg trousers",
    "linen blazer paired with a fitted neutral-colored shirt",
    "luxurious soft-knit two-piece outfit with a relaxed silhouette",

    "dark denim jeans paired with an elegant fitted button-down shirt",
    "black jeans paired with a silky button-down shirt",
    "high-quality jeans paired with a fitted cashmere sweater",
    "straight-leg jeans paired with a structured jacket",
    "cream-colored shirt paired with tailored dark denim",
    "leather jacket paired with a fitted shirt and elegant trousers",
    "tailored blazer paired with dark denim and leather boots",
    "boat-neck knit shirt paired with tailored trousers",
    "long-sleeved knit polo paired with tailored pants",
    "fitted button-down shirt paired with dark flared trousers",

    "romantic pastel-colored shirt paired with tailored cream trousers",
    "champagne-colored satin shirt paired with black ankle pants",
    "burgundy knit polo paired with tailored beige trousers",
    "monochromatic beige outfit with layered luxury knitwear",
    "navy blazer paired with a white fitted shirt and tailored pants",
    "soft pastel knit shirt paired with understated accessories",
    "chocolate brown knit sweater paired with tailored trousers",
    "ivory sweater paired with elegant dark trousers",
    "black fitted shirt paired with high-waisted pleated trousers",
    "neutral-toned outfit with tailored trousers and a refined button-down shirt"],

    "male_fancy_attire": [
    "elegant black tailored tuxedo with a fitted silhouette",
    "luxurious black velvet dinner jacket with satin lapels",
    "classic three-piece black suit with a structured waistcoat",
    "sleek midnight-blue tuxedo with a fitted jacket",
    "elegant double-breasted formal suit with wide lapels",
    "tailored charcoal-gray suit with a crisp white dress shirt",
    "luxurious black suit with a sophisticated slim silhouette",
    "classic white dinner jacket paired with black formal trousers",
    "elegant peak-lapel tuxedo with a satin bow tie",
    "sophisticated dark formal suit with a tailored waist",

    "luxurious red carpet tuxedo with intricate detailing",
    "black velvet tuxedo with subtle embroidered accents",
    "formal suit with shimmering metallic thread detailing",
    "elegant burgundy velvet dinner jacket",
    "luxurious champagne-colored formal suit",
    "black tuxedo with crystal-embellished lapels",
    "silver-gray formal suit with a fitted silhouette",
    "ornate formal jacket with intricate embroidery",
    "midnight-blue tuxedo with luxurious satin detailing",
    "elegant black suit with decorative metallic buttons",

    "sophisticated tailored three-piece suit",
    "classic black single-breasted suit",
    "slim-fit charcoal formal suit",
    "elegant double-breasted navy suit",
    "luxurious cream-colored formal suit",
    "tailored white suit with a fitted waistcoat",
    "sophisticated gray suit with a black dress shirt",
    "classic pinstripe suit with tailored trousers",
    "elegant brown formal suit with a matching waistcoat",
    "modern minimalist formal suit with a clean silhouette",

    "luxurious silk dress shirt paired with tailored formal trousers",
    "elegant black dress shirt with fitted formal pants",
    "white formal shirt paired with a black waistcoat",
    "satin button-down shirt paired with tailored black trousers",
    "high-neck formal shirt paired with a fitted dinner jacket",
    "elegant mandarin-collar formal shirt with tailored pants",
    "luxurious velvet blazer paired with formal trousers",
    "sophisticated formal waistcoat paired with a crisp dress shirt",
    "elegant monochrome formal outfit with satin detailing",
    "tailored formal jumpsuit with a structured silhouette",

    "classic white tuxedo with elegant black satin lapels",
    "luxurious burgundy dinner jacket with black formal trousers",
    "sophisticated emerald green velvet tuxedo",
    "elegant cream dinner jacket with tailored black pants",
    "dramatic black tuxedo with a sculptural lapel design",
    "luxurious navy velvet suit with a fitted silhouette",
    "elegant champagne-colored suit with subtle detailing",
    "classic black formal suit with a long tailored coat",
    "sophisticated high-neck formal suit with a minimalist design",
    "luxurious floor-length formal overcoat paired with a tailored suit"],

    "male_club_attire": [
    "sleek black fitted shirt paired with tailored slim-fit trousers",
    "luxurious satin button-down shirt with dark fitted jeans",
    "fitted black t-shirt paired with tailored leather-look pants",
    "open-collar silk shirt paired with fitted black trousers",
    "black mesh-panel shirt layered over a fitted undershirt",
    "fitted long-sleeved shirt with subtle metallic detailing",
    "sleek mock-neck shirt paired with tailored dark trousers",
    "velvet button-down shirt with a fitted silhouette",
    "metallic black shirt paired with slim tailored pants",
    "luxurious fitted shirt with a sophisticated open collar",

    "black leather jacket paired with a fitted shirt and dark jeans",
    "satin cowl-style shirt paired with tailored trousers",
    "fitted shirt with an asymmetrical neckline",
    "elegant sleeveless shirt paired with fitted black pants",
    "lace-detail black shirt with tailored trousers",
    "fitted mesh-panel shirt with subtle embellishments",
    "sparkling metallic-detail shirt paired with dark trousers",
    "luxurious velvet shirt with a square-cut neckline",
    "elegant wrap-style shirt with a defined waist",
    "fitted long-sleeve shirt with subtle cutout detailing",

    "matching satin shirt and high-waisted tailored trousers",
    "elegant fitted shirt paired with wide-leg trousers",
    "fitted black shirt with tailored leather-look pants",
    "sparkling metallic shirt with tailored high-waisted trousers",
    "black sleeveless shirt paired with elegant wide-leg pants",
    "sleek one-shoulder-inspired asymmetric top with fitted trousers",
    "satin button-down shirt with matching tailored pants",
    "metallic fitted shirt with high-waisted flared trousers",
    "elegant long-sleeve fitted shirt with matching pants",
    "chic matching two-piece set with a structured shirt and tailored trousers",

    "fitted black shirt with tailored slim trousers",
    "black leather-look trousers with an elegant fitted shirt",
    "sparkling metallic trousers paired with a simple black shirt",
    "high-waisted fitted trousers with an open-collar shirt",
    "elegant satin trousers paired with a fitted cropped jacket",
    "asymmetrical tailored trousers paired with a fitted shirt",
    "velvet trousers paired with a long-sleeved fitted shirt",
    "metallic pleated trousers paired with a sleek black top",
    "textured tailored trousers paired with a sophisticated shirt",
    "fitted black trousers paired with an elegant satin shirt",

    "sleek black tailored jumpsuit with a defined waist",
    "elegant wide-leg jumpsuit with a plunging V-neckline",
    "one-shoulder-inspired fitted jumpsuit with a flowing silhouette",
    "sparkling metallic jumpsuit with tailored detailing",
    "velvet evening jumpsuit with an elegant fitted bodice",
    "black high-neck jumpsuit with wide-leg trousers",
    "satin wrap-front jumpsuit with a sophisticated silhouette",
    "elegant fitted jumpsuit with a structured waist",
    "glamorous sequin jumpsuit with a tailored silhouette",
    "sophisticated monochrome jumpsuit with subtle embellishments"],

    "male_athleticwear": [
    "matching fitted athletic t-shirt and compression shorts set",
    "fitted sleeveless racerback tank with athletic shorts",
    "lightweight athletic tank top with matching gym shorts",
    "high-performance compression shirt with fitted training shorts",
    "fitted athletic t-shirt with matching compression leggings",
    "ribbed athletic tank top with high-performance training shorts",
    "minimalist gym outfit with a fitted shirt and athletic joggers",
    "longline athletic t-shirt with matching training shorts",
    "sleeveless athletic top with seamless compression shorts",
    "open-back athletic training shirt with fitted gym shorts",
    "cross-back athletic tank with matching training shorts",
    "zip-front athletic jacket with matching joggers",
    "fitted workout shirt with high-performance training pants",
    "cropped athletic training shirt with compression shorts",
    "matching black athletic shirt and tapered joggers",
    "fitted sleeveless gym bodysuit with a sporty neckline",
    "quarter-zip athletic pullover with matching training shorts",
    "fitted compression top with high-waisted athletic pants",
    "fitted tennis polo with athletic shorts",
    "sleek one-piece athletic bodysuit with a streamlined design",
    "athletic hoodie with matching gym shorts",
    "white fitted athletic shirt with matching compression shorts",
    "minimalist black athletic tank with fitted training shorts",
    "fitted running shirt with lightweight athletic shorts",
    "sleeveless zip-up training top with matching compression shorts",
    "pastel-colored athletic set with a supportive fitted shirt",
    "fitted athletic shirt with compression leggings",
    "oversized athletic sweatshirt with fitted gym shorts",
    "thin-strap athletic tank with matching training shorts",
    "matching athletic two-piece set with a fitted shirt and shorts",
    "fitted square-neck athletic shirt with matching training shorts",
    "sleeveless athletic polo with tailored tennis shorts",
    "open-back workout tank with seamless athletic joggers",
    "scoop-neck athletic tank with matching compression shorts",
    "fitted long-sleeve athletic shirt with compression pants",
    "blue ribbed athletic shirt with matching training shorts",
    "zip-front compression shirt with fitted gym shorts",
    "athletic sleeveless shirt with matching fitted yoga pants",
    "white fitted tennis shirt with athletic shorts",
    "fitted mesh-panel workout top with high-performance training pants",
    "longline athletic shirt with matching tapered joggers",
    "sleeveless high-neck athletic bodysuit with a fitted waist",
    "V-neck workout shirt with matching ribbed compression shorts",
    "fitted athletic jacket layered over a matching training shirt"],

    "male_swimwear": [
    "classic black fitted swim trunks",
    "elegant tailored swim shorts with a clean silhouette",
    "mid-length swim shorts with a drawstring waist",
    "short athletic swim trunks with a fitted design",
    "longer board shorts with a relaxed silhouette",
    "classic navy blue swim trunks with contrasting trim",
    "black swim shorts with subtle side detailing",
    "minimalist white swim shorts with a tailored fit",
    "retro-inspired striped swim trunks",
    "luxurious designer swim shorts with a fitted waistband",

    "high-performance fitted swim jammers",
    "classic athletic swim briefs",
    "streamlined competitive swimming trunks",
    "fitted black swim briefs with a minimalist design",
    "sporty compression swim shorts",
    "navy blue athletic swim jammers",
    "racing swim trunks with a streamlined silhouette",
    "color-blocked athletic swim shorts",
    "fitted swim shorts with contrasting side panels",
    "sport-inspired swimwear with a streamlined fit",

    "matching patterned swim shorts and lightweight beach shirt",
    "tailored swim trunks paired with an open linen shirt",
    "luxurious swim shorts paired with a lightweight resort shirt",
    "classic board shorts paired with a casual tank top",
    "striped swim trunks paired with a white linen shirt",
    "floral-print swim shorts paired with a relaxed button-down shirt",
    "minimalist black swim trunks paired with a lightweight shirt",
    "tropical-print swim shorts with a coordinating beach shirt",
    "elegant swim shorts paired with a lightweight resort cardigan",
    "matching designer swim shorts and short-sleeved beach shirt",

    "elegant white linen beach shirt worn open over swim trunks",
    "lightweight cotton beach shirt paired with swim shorts",
    "flowing resort shirt with tailored swim trunks",
    "oversized striped beach shirt paired with classic swimwear",
    "lightweight linen beach trousers with a relaxed shirt",
    "luxurious resort kaftan-style shirt with coordinating swim shorts",
    "open-front beach shirt with tailored swim trunks",
    "lightweight beach cover-up with embroidered detailing",
    "classic resort outfit with a linen shirt and swim shorts",
    "relaxed tropical beach outfit with coordinating swimwear",

    "elegant black swim trunks with subtle metallic hardware",
    "champagne-colored swim shorts with tailored detailing",
    "soft pastel blue swim shorts with a minimalist design",
    "deep burgundy swim trunks with a fitted waistband",
    "sage green swim shorts with a clean silhouette",
    "luxurious navy swim trunks with elegant contrast trim",
    "terracotta swim shorts with a relaxed fit",
    "cream-colored swim trunks with a ribbed texture",
    "royal blue swim shorts with a sophisticated silhouette",
    "black-and-white striped retro swim trunks"],

    "male_hippie_festival_outfit": [
    "high-waisted flared bell-bottom pants with a colorful psychedelic print and fitted crochet shirt",
    "tie-dye bell-bottom trousers with a fitted sleeveless top",
    "rainbow tie-dye flared pants with a fitted tank top",
    "psychedelic swirl-print trousers with a matching open shirt",
    "colorful patchwork bell-bottom pants with a crochet vest",
    "bohemian floral shirt with flared trousers and layered necklaces",
    "fitted paisley shirt with high-waisted floral bell-bottom pants",
    "earth-tone paisley trousers with a matching fitted shirt",
    "colorful crochet shirt with matching flared pants",
    "festival two-piece outfit with a strappy shirt and psychedelic bell-bottom trousers",

    "purple and orange psychedelic swirl bell-bottom pants with a matching shirt",
    "brown paisley shirt with a relaxed neckline and floral flare trousers",
    "rainbow tie-dye flare pants with a matching open-back-inspired festival shirt",
    "psychedelic butterfly-print bell-bottom trousers with a matching tank top",
    "white crochet shirt with long fringe detailing and printed hippie flare pants",
    "psychedelic swirl-print shirt with matching high-waisted bell-bottom trousers",
    "sheer printed mesh shirt layered over a fitted tank with flare pants",
    "deep purple sheer mesh shirt with a matching fitted undershirt and flared trousers",
    "fitted floral mesh shirt with an open neckline and metallic festival pants",

    "cream crochet two-piece outfit with a fitted shirt and matching flared pants",
    "bohemian lace-up shirt with high-waisted paisley bell-bottom pants",
    "off-the-shoulder-inspired crochet shirt with denim flares and layered necklaces",
    "plunging festival shirt with psychedelic print flared pants and bohemian jewelry",
    "fitted lace-up suede vest with high-waisted floral bell-bottom trousers",
    "long-sleeved sheer crochet shirt layered over a fitted tank with hippie flare pants",
    "multicolored striped crochet outfit with a fitted shirt and matching flared pants",
    "sheer floral crochet shirt with a fitted undershirt and flared denim jeans",
    "fitted turquoise crochet shirt with high-waisted brown suede flared pants",
    "plunging lace-up festival shirt with colorful patchwork bell-bottom trousers",

    "sheer crochet bell-sleeve shirt with matching crochet trousers",
    "sheer floral lace shirt layered over a fitted undershirt",
    "sheer mesh festival shirt with colorful embroidered flowers and denim shorts",
    "sheer bell-sleeve mesh shirt with embroidered detailing and fitted shorts",
    "black fishnet long-sleeve shirt layered over a fitted tank",
    "iridescent mesh shirt with matching psychedelic print flare pants",
    "asymmetrical sheer mesh shirt with a fitted undershirt and printed trousers",
    "black fishnet bell-sleeve shirt with high-waisted faux leather flares",
    "multicolored crochet shirt with sheer mesh sleeves and metallic festival pants",
    "holographic festival shirt with flared trousers and layered silver chains",

    "black strappy festival shirt with sheer mesh overlay sleeves and metallic pants",
    "metallic silver mesh shirt with geometric detailing and black festival shorts",
    "asymmetrical one-shoulder mesh shirt with a fitted undershirt and psychedelic trousers",
    "sheer crystal-embellished fishnet shirt with a fitted tank and holographic flared pants",
    "color-blocked mesh shirt with fitted festival trousers and metallic accessories",
    "fitted abstract-print mesh shirt with an open back and matching festival pants",
    "neon floral mesh shirt with side cutouts and matching flare trousers",
    "fitted holographic festival shirt with geometric mesh panels and flared sleeves",
    "colorful abstract-print mesh shirt with matching trousers and layered body chains",

    "plunging crochet shirt with high-waisted flared hippie pants",
    "black crochet shirt with fringe detailing and high-waisted flared trousers",
    "cream lace-up crochet shirt with flared bell sleeves and a plunging neckline",
    "70s-inspired floral bell-bottom jumpsuit with a plunging neckline and flared sleeves",

    "fitted crochet festival shirt with an open back and fringe detailing",
    "fitted paisley print festival shirt with a plunging neckline",
    "rainbow striped crochet shirt with an open back and tassel fringe",
    "fitted tie-dye festival shirt with a relaxed open neckline",
    "bohemian floral lace shirt with bell sleeves and a plunging neckline",
    "fitted bohemian paisley shirt with crochet detailing and flared sleeves",
    "colorful patchwork crochet outfit with an open neckline and modern fringe detailing",
    "colorful floral festival outfit with a plunging neckline and flared sleeves",

    "colorful crochet shirt with distressed denim shorts and a braided waist belt",
    "bohemian fringe suede vest over a fitted shirt with distressed denim shorts",
    "white crochet shirt with distressed denim cutoffs and a fringe kimono",
    "brown suede fringe vest with a fitted tank and high-waisted denim bell-bottoms",
    "bohemian patchwork denim bell-bottoms with a fitted shirt and suede fringe vest",
    "multicolored crochet shirt with fringe trim and matching high-waisted festival shorts"],

    "male_sports_outfit": [
    # Winter sports
    "wearing a professional ski jacket, insulated ski pants, ski goggles and winter gloves",
    "wearing a snowboarding jacket, baggy snow pants and snowboard goggles",
    "wearing a professional alpine ski racing suit and racing helmet",
    "wearing a winter fleece jacket, thermal pants and snow boots",
    "wearing a cross-country skiing suit with lightweight gloves and ski equipment",

    # Team sports
    "wearing a professional football jersey, athletic shorts, long socks and cleats",
    "wearing an American football uniform with shoulder pads, jersey and helmet",
    "wearing a baseball jersey, baseball pants, cap and cleats",
    "wearing a professional softball uniform with athletic pants and baseball cap",
    "wearing a basketball jersey, basketball shorts and high-top sneakers",
    "wearing a volleyball jersey, athletic shorts and knee pads",
    "wearing a soccer uniform with a fitted jersey, shorts and soccer cleats",
    "wearing a rugby jersey, athletic shorts and cleats",
    "wearing a field hockey uniform with a jersey, shorts and protective shin guards",

    # Racket sports
    "wearing a tennis polo shirt, athletic shorts and court shoes",
    "wearing a sleeveless tennis shirt, athletic shorts and tennis visor",
    "wearing a professional tennis outfit with a fitted athletic shirt and shorts",
    "wearing a badminton athletic shirt, shorts and indoor court shoes",
    "wearing a pickleball athletic outfit with a sports shirt and court shorts",

    # Cycling and racing
    "wearing a professional road cycling skinsuit, cycling helmet and sunglasses",
    "wearing a mountain biking jersey, padded cycling shorts and full-face helmet",
    "wearing a BMX racing jersey, protective pants and racing helmet",
    "wearing a professional triathlon racing suit and running shoes",
    "wearing a motocross racing suit, protective boots and full-face helmet",

    # Outdoor adventure
    "wearing a rock climbing athletic shirt, climbing pants and climbing harness",
    "wearing a mountaineering jacket, insulated pants and hiking boots",
    "wearing a hiking outfit with a moisture-wicking shirt, cargo pants and trail shoes",
    "wearing a trail running outfit with running shorts and a lightweight performance shirt",
    "wearing a camping outfit with an outdoor fleece, hiking pants and hiking boots",
    "wearing a professional equestrian riding outfit with riding breeches, boots and helmet",

    # Water sports
    "wearing a professional surfing wetsuit",
    "wearing a competitive swimming jammer swimsuit and swim cap",
    "wearing professional swimming briefs and swimming goggles",
    "wearing a kayaking outfit with a waterproof jacket and personal flotation vest",
    "wearing a scuba diving wetsuit with diving equipment",
    "wearing a stand-up paddleboarding outfit with athletic swimwear and flotation vest",

    # Fitness and athletics
    "wearing a matching athletic compression shirt and workout shorts",
    "wearing a fitted workout tank top and athletic shorts",
    "wearing a professional track and field racing uniform",
    "wearing a marathon running outfit with running shorts and a lightweight shirt",
    "wearing a boxing sports outfit with boxing shorts, gloves and hand wraps",
    "wearing a martial arts uniform with a colored belt",
    "wearing a professional gymnastics outfit",
    "wearing a professional wrestling singlet",
    "wearing a weightlifting outfit with a fitted tank top and athletic shorts",
    "wearing a golf polo shirt, golf trousers and golf shoes",
    "wearing a professional rowing outfit with a fitted rowing suit",
    "wearing a figure skating outfit with skating tights and figure skates"],

    "male_winter_outfit": [
    # Casual winter outfits
    "crewneck sweater with jeans",
    "hoodie with relaxed-fit trousers",
    "flannel shirt layered over a thermal top",
    "turtleneck sweater with dark denim",
    "quarter-zip sweater with chinos",
    "oversized knit sweater with straight-leg jeans",
    "long-sleeve henley with corduroy pants",
    "fleece pullover with casual trousers",
    "thermal shirt with relaxed-fit jeans",
    "cardigan layered over a basic shirt",

    # Coats and jackets
    "classic wool overcoat with tailored trousers",
    "puffer jacket with jeans",
    "quilted winter jacket with a sweater",
    "long padded parka with casual clothing",
    "wool pea coat with dark denim",
    "shearling-lined jacket with jeans",
    "leather jacket layered over a knit sweater",
    "double-breasted winter coat with a scarf",
    "hooded insulated jacket with casual pants",
    "waxed cotton jacket layered over knitwear",

    # Knitwear and layered outfits
    "cable-knit sweater with chinos",
    "ribbed turtleneck with wool trousers",
    "chunky cardigan over a collared shirt",
    "knitted vest layered over a long-sleeve shirt",
    "cashmere sweater with tailored pants",
    "crewneck sweater over a button-down shirt",
    "layered hoodie under a wool coat",
    "high-neck sweater with corduroy trousers",
    "textured knit sweater with dark jeans",
    "matching knit sweater and scarf combination",

    # Dressy winter outfits
    "tailored wool coat with a dress shirt",
    "wool blazer with a turtleneck and trousers",
    "dark overcoat with a button-down shirt",
    "monochrome winter outfit with tailored layers",
    "three-piece suit with a long winter coat",
    "knit polo with tailored wool trousers",
    "structured blazer with a fine-knit sweater",
    "formal overcoat with leather dress shoes",
    "turtleneck with a tailored suit",
    "smart-casual coat with chinos and boots",

    # Winter accessories and footwear
    "winter outfit with a chunky knit scarf",
    "winter outfit with a wool beanie",
    "winter outfit with leather gloves",
    "winter outfit with a plaid scarf",
    "winter outfit with lace-up leather boots",
    "winter outfit with suede Chelsea boots",
    "winter outfit with insulated casual boots",
    "winter outfit with a knitted hat and gloves",
    "winter outfit with a wool flat cap",
    "winter outfit with a leather belt and matching boots"],

    "male_outfit_coverage": ["modest", "standard", "revealing"],

    "activities": [
    # Everyday activities
    "drinking a cup of coffee",
    "drinking tea while relaxing",
    "reading a book",
    "watching television on a couch",
    "listening to music with headphones",
    "cooking a meal in the kitchen",
    "baking something in the kitchen",
    "eating a meal at a restaurant",
    "sitting at a cafe with a laptop",
    "writing in a personal journal",

    # Entertainment and hobbies
    "playing video games",
    "playing cards",
    "playing chess against a computer",
    "watching a movie",
    "painting on a canvas",
    "drawing in a sketchbook",
    "photographing scenery with a camera",
    "playing a musical instrument",
    "practicing guitar",
    "working on a puzzle",

    # Sports and fitness
    "skiing down a snowy mountain",
    "snowboarding down a ski slope",
    "playing golf on a golf course",
    "practicing basketball shots",
    "playing tennis against a practice wall",
    "playing tennis",
    "jogging along a park trail",
    "cycling along a scenic road",
    "swimming in a pool",
    "practicing yoga",
    "lifting weights at a gym",

    # Outdoor activities
    "walking a dog",
    "hiking along a mountain trail",
    "fishing",
    "camping in a forest",
    "sitting beside a campfire",
    "kayaking across a lake",
    "paddleboarding on calm water",
    "exploring a nature trail",
    "watching a sunset outdoors",
    "gardening in a backyard",

    # Travel and exploration
    "walking through a city street",
    "exploring a local farmers market",
    "visiting an art museum",
    "sightseeing in a foreign city",
    "shopping at a clothing store",
    "driving along a scenic coastal road",
    "relaxing on a beach",
    "exploring a botanical garden",
    "riding a bicycle through the countryside",
    "sitting on a park bench people-watching"],

    "location": [
    "modern minimalist apartment",
    "luxury designer penthouse",
    "floor-to-ceiling window apartment",
    "industrial loft apartment",
    "modern glass-walled living room",
    "bohemian-style living room",
    "living room",
    "bedroom",
    "luxury bedroom",
    "sunlit bedroom with sheer curtains",
    "cozy bohemian bedroom",
    "modern kitchen",
    "luxury bathroom",
    "minimalist bathroom with freestanding bathtub",
    "marble shower room",
    "walk-in closet",
    "luxury walk-in wardrobe",
    "modern dressing room with vanity mirrors",
    "home office",
    "modern staircase with glass railings",
    "grand staircase",
    "marble hallway",
    "private balcony",
    "private courtyard",
    "modern outdoor patio",
    "stone courtyard with climbing vines",
    "luxury apartment rooftop garden",
    "sunroom filled with tropical plants",
    "indoor botanical garden",
    "greenhouse",

    "luxury hotel room",
    "luxury hotel suite with panoramic windows",
    "hotel lobby",
    "boutique hotel rooftop",
    "luxury hotel infinity pool",
    "restaurant interior",
    "cozy café",
    "library interior",
    "museum interior",
    "art gallery",
    "luxury spa",
    "ballroom",
    "outdoor wedding venue",
    "minimalist photography studio",
    "industrial warehouse studio",

    "rooftop terrace",
    "urban rooftop",
    "luxury rooftop lounge",
    "rooftop swimming pool",
    "downtown skyline",
    "city street",
    "cobblestone European street",
    "neon-lit city alley",
    "modern city pedestrian plaza",
    "urban graffiti-covered wall",
    "outdoor music festival grounds",
    "bohemian desert music festival",
    "colorful festival campsite",
    "open-air concert venue",
    "woodland music festival",
    "fairy-lit garden at night",

    "beach",
    "sunny beach",
    "tropical beach",
    "palm tree-lined beach",
    "secluded tropical cove",
    "private beach cabana",
    "beachfront villa",
    "tropical resort",
    "tropical island bungalow",
    "overwater villa",
    "oceanfront infinity pool",
    "rocky ocean coastline",
    "coastal cliff overlooking the ocean",
    "seaside promenade",
    "sunset beach boardwalk",
    "Mediterranean seaside village",
    "Greek island coastal terrace",
    "Italian coastal villa",
    "waterfront marina",
    "yacht deck",
    "private sailboat deck",
    "private jet cabin",

    "swimming pool",
    "luxury swimming pool",
    "waterfall",
    "lakeside dock",
    "riverbank",
    "mountain lake",
    "mountain summit",
    "snow-covered mountain",
    "ski resort",
    "mountain cabin",
    "mountain cabin with wood burning fireplace",
    "countryside farmhouse",
    "rustic barn",
    "vineyard",
    "rolling green hills",
    "open countryside road",
    "lavender field",
    "sunflower field",
    "wildflower meadow",
    "flower garden",
    "Japanese garden",

    "forest clearing",
    "enchanted forest pathway",
    "woodland cottage",
    "camping campsite",
    "rustic European courtyard",
    "desert landscape",
    "desert canyon",
    "red rock desert landscape",
    "desert oasis",
    "sand dunes at sunset",
    "cactus garden",

    "gym",
    "private luxury gym",
    "modern fitness studio",
    "luxury wellness retreat",
    "luxury outdoor spa",
    "tropical garden retreat",

    "modern minimalist interior",
    "luxurious contemporary mansion",
    "architectural glass house",
    "luxury countryside estate",
    "secluded mountain retreat",
    "luxury beachfront estate",
    "private island resort",
    "scenic coastal overlook",
    "romantic garden pathway",
    "woodland garden at sunset"],

    "lighting_source": [
    "strong studio lighting",
    "strong dramatic studio lighting",
    "professional studio softbox lighting",
    "ring light beauty illumination",
    "dramatic cinematic spotlight",
    "dramatic cinematic rim lighting",

    "strong daylight",
    "soft natural window light",
    "diffused overcast daylight",
    "warm golden-hour sunlight",
    "dramatic sunset backlighting",

    "warm candlelight illumination",
    "flickering fireplace glow",
    "golden chandelier lighting",
    "soft bedside lamp illumination",

    "cool blue moonlight",
    "urban streetlamp lighting",
    "neon pink and electric blue lighting",
    "purple and cyan cyberpunk glow",
    "colorful nightclub LED lighting",

    "bioluminescent magical glow",
    "ethereal fantasy golden illumination",
    "holographic futuristic lighting"],

    "lighting_quality": [
    "soft diffused illumination",
    "soft frontal illumination",
    "soft wraparound lighting",
    "subtle fill lighting",
    "bright high-key lighting",
    "glowing ambient illumination",

    "hard directional lighting",
    "dramatic side lighting",
    "dramatic rim lighting",
    "strong backlighting",
    "silhouette lighting",
    "split-face dramatic lighting",
    "chiaroscuro light and shadow",
    "cinematic low-key lighting",
    "high-contrast editorial lighting",

    "Rembrandt portrait lighting",
    "butterfly beauty lighting",

    "volumetric light beams",
    "dappled filtered lighting",
    "cinematic atmospheric lighting"],

    "time_of_day": ["dawn", "morning", "midday", "afternoon", "golden hour", "blue hour", "night", "sunset", "sunrise"],

    "weather": [
    "clear",
    "sunny",
    "partly sunny",
    "partly cloudy",
    "cloudy",
    "overcast",
    "dramatic clouds",
    "dark skies",

    "warm",
    "mild",
    "hot",
    "scorching",
    "humid",
    "tropical",
    "dry heat",
    "heat haze",

    "cool",
    "crisp",
    "cold",
    "frosty",
    "icy",
    "freezing",
    "dew-covered",

    "breezy",
    "windy",
    "gusty winds",

    "drizzle",
    "light rain",
    "heavy rain",
    "freezing rain",
    "thunderstorm",
    "lightning storm",
    "storm",
    "monsoon",
    "sleet",
    "hail",

    "light snowfall",
    "snow",
    "heavy snowfall",
    "blizzard",

    "fog",
    "misty",
    "morning mist",
    "hazy",
    "smoky haze",
    "smoggy",

    "dusty",
    "sandstorm",

    "rainbow"],

}

COVERAGE = {
    "modest": "clothing with full coverage",
    "standard": "everyday coverage",
    "revealing": "revealing clothing showing a lot of skin"
}

CREATIVITY = {
    "none": (0.0, "Do not add anything to the idea."),
    "low": (0.4, "Stay close to the idea. Add only necessary visual detail."),
    "medium": (0.7, "Add fitting detail to the setting, materials and mood."),
    "high": (1.0, "Invent vivid, unexpected details while keeping the idea and selections."),
    "wild": (1.25, "Take bold, surprising creative liberties while keeping the selections."),
}


SYSTEM = (
    "You write prompts for the MOSS or KREA2 image model. Reply with one paragraph of 25 to 500 words of concrete visual description, and nothing else."
    "The selected subject pose is mandatory and has priority over generic scene descriptions. Do not invent or substitute a different body position."
    "If a kneeling pose is selected, the subject must be kneeling. "
    "Never describe the subject as standing unless a standing pose is selected."
    "Never describe a person under the age of 18, minors and never name real people. "
    "Follow every listed selection."
)

BLOCKED = re.compile(
    r"\b(child(ren)?|kids?|minors?|underage|teen(age[rd]?)?s?|preteens?|toddlers?|loli\w*|shota\w*|"
    r"school ?(girl|boy)s?|little (girl|boy)s?|young (girl|boy)s?|([1-9]|1[0-7])[ -]?(years?[ -]old|yo))\b",
    re.IGNORECASE
)


class PromptPilot_M:

    @classmethod
    def INPUT_TYPES(cls):

        # Find available text encoders
        text_encoders = folder_paths.get_filename_list("text_encoders")

        # Available ComfyUI CLIP types
        clip_types = [
            name.lower()
            for name in comfy.sd.CLIPType.__members__
        ]

        required = {
            "text_encoder": (text_encoders,),
            "type": (clip_types,),

            "idea": (
                "STRING",
                {
                    "multiline": True,
                    "default": ""
                }
            ),
        }

        for name, values in OPTIONS.items():
            required[name] = (["none", "random"] + values,)

        required["creative_randomness"] = (
            list(CREATIVITY),
            {"default": "medium"}
        )

        required["max_length"] = (
            "INT",
            {
                "default": 320,
                "min": 64,
                "max": 1024
            }
        )

        required["seed"] = (
            "INT",
            {
                "default": 0,
                "min": 0,
                "max": 0xffffffffffffffff,
                "control_after_generate": True
            }
        )

        return {"required": required,
                "hidden": {"unique_id": "UNIQUE_ID", "extra_pnginfo": "EXTRA_PNGINFO"}}

    RETURN_TYPES = ("STRING", "STRING", "STRING")
    RETURN_NAMES = ("enhanced_prompt", "selections_used", "promptpilot_metadata")

    FUNCTION = "enhance"
    CATEGORY = "MOSS/prompt"

    def enhance(
        self,
        text_encoder,
        type,
        idea,
        creative_randomness,
        max_length,
        seed,
        unique_id=None,
        extra_pnginfo=None,
        **choices
    ):

        # Load selected ComfyUI text encoder
        clip = comfy.sd.load_clip(
            ckpt_paths=[
                folder_paths.get_full_path_or_raise(
                    "text_encoders",
                    text_encoder
                )
            ],
            embedding_directory=folder_paths.get_folder_paths("embeddings"),
            clip_type=comfy.sd.CLIPType[type.upper()]
        )

        if BLOCKED.search(idea):
            raise ValueError("This node does not accept minors.")

        rng = random.Random(seed)

        picked = []
        resolved_choices = {}

        for name, values in OPTIONS.items():

            value = choices.get(name, "none")

            if value == "random":
                value = rng.choice(values)

            # Store the resolved dropdown value, including the actual
            # choice made when the user selected "random".
            resolved_choices[name] = value

            if value != "none":

                if name == "outfit_coverage":
                    value = COVERAGE[value]

                picked.append(
                    f"{name.replace('_', ' ')}: {value}"
                )

        selections = "\n".join(picked)

        temperature, direction = CREATIVITY[creative_randomness]

        request = f"Idea: {idea}\n{selections}\n{direction}"

        # NOTE:
        # Standard ComfyUI CLIP does not support these MOSS generation
        # methods. A compatible generation backend is still required.
        tokens = clip.tokenize(
            request,
            skip_template=False,
            min_length=1,
            thinking=False,
            system_prompt=SYSTEM
        )

        ids = clip.generate(
            tokens,
            do_sample=True,
            max_length=max_length,
            temperature=temperature,
            top_k=64,
            top_p=0.95,
            min_p=0.05,
            repetition_penalty=1.05,
            seed=seed
        )

        text = clip.decode(ids)

        text = re.sub(
            r"<think>.*?</think>",
            "",
            text,
            flags=re.S
        )

        text = re.sub(
            r"\bdynamic(ally)?\b[ ,]*",
            "",
            text,
            flags=re.I
        )

        text = text.replace("<|im_end|>", "").strip()

        if not text:
            raise RuntimeError(
                "No text generated. Check your selected text encoder."
            )

        checked = re.sub(
            r"\b(naked eye|naked flame|nude (heels|lipstick|tones?)|minor (details?|imperfections?))\b",
            "",
            text,
            flags=re.I
        )

        hit = BLOCKED.search(checked)

        if hit:
            raise ValueError(
                f"The output was blocked by the word '{hit.group(0)}'. "
                "Change the seed or the idea."
            )

        # Store the outputs in the workflow that gets embedded in the image.
        workflow = (extra_pnginfo or {}).get("workflow", {})
        nodes = list(workflow.get("nodes", []))
        for graph in workflow.get("definitions", {}).get("subgraphs", []):
            nodes += graph.get("nodes", [])
        for node in nodes:
            if str(node.get("id")) == str(unique_id).split(":")[-1] and node.get("type") == "PromptPilot_M":
                node.setdefault("properties", {}).update(
                    {"Prompt_Pilot_M": text, "moss_selections_used": selections})

        metadata = {
            "format": "PromptPilot_M",
            "version": 1,
            "text_encoder": text_encoder,
            "type": type,
            "idea": idea,
            "creative_randomness": creative_randomness,
            "max_length": max_length,
            "seed": seed,
            "choices": resolved_choices,
            "enhanced_prompt": text,
            "selections_used": selections,
        }
        metadata_json = json.dumps(metadata, ensure_ascii=False)

        return {
            "ui": {
                "text": [text, selections, metadata_json]
            },
            "result": (text, selections, metadata_json)
        }


class PromptPilotSaveImage:
    """Save PNG images with PromptPilot selections in a tEXt metadata chunk."""

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "images": ("IMAGE",),
                "promptpilot_metadata": ("STRING", {"multiline": True}),
                "filename_prefix": ("STRING", {"default": "PromptPilot"}),
            },
            "hidden": {"prompt": "PROMPT", "extra_pnginfo": "EXTRA_PNGINFO"},
        }

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("images",)
    FUNCTION = "save_images"
    OUTPUT_NODE = True
    CATEGORY = "MOSS/prompt"

    def save_images(self, images, promptpilot_metadata, filename_prefix="PromptPilot",
                    prompt=None, extra_pnginfo=None):
        import numpy as np
        from PIL import Image, PngImagePlugin

        try:
            metadata = json.loads(promptpilot_metadata)
        except Exception as exc:
            raise ValueError("PromptPilot metadata is missing or invalid. Connect the promptpilot_metadata output.") from exc

        output_dir = folder_paths.get_output_directory()
        safe_prefix = re.sub(r"[^a-zA-Z0-9_./-]+", "_", str(filename_prefix)).strip("./") or "PromptPilot"
        full_output_folder, filename, counter, subfolder, _ = folder_paths.get_save_image_path(
            safe_prefix, output_dir, images.shape[2], images.shape[1]
        )
        os.makedirs(full_output_folder, exist_ok=True)

        results = []
        for batch_number, image in enumerate(images):
            array = (image.detach().cpu().numpy() * 255.0).clip(0, 255).astype(np.uint8)
            pil_image = Image.fromarray(array)
            pnginfo = PngImagePlugin.PngInfo()
            if prompt is not None:
                pnginfo.add_text("prompt", json.dumps(prompt))
            for key, value in (extra_pnginfo or {}).items():
                pnginfo.add_text(key, json.dumps(value))
            pnginfo.add_text("PromptPilot", json.dumps(metadata, ensure_ascii=False))
            pnginfo.add_text("PromptPilot Selections", metadata.get("selections_used", ""))
            pnginfo.add_text("Prompt", metadata.get("enhanced_prompt", ""))

            file = f"{filename}_{counter:05}_.png"
            path = os.path.join(full_output_folder, file)
            pil_image.save(path, format="PNG", pnginfo=pnginfo, optimize=True)
            results.append({"filename": file, "subfolder": subfolder, "type": "output"})
            counter += 1

        return {"ui": {"images": results}, "result": (images,)}


NODE_CLASS_MAPPINGS = {
    "PromptPilot_M": PromptPilot_M,
    "PromptPilot_M_SaveImage": PromptPilotSaveImage
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "PromptPilot_M": "Prompt Pilot M",
    "PromptPilot_M_SaveImage": "PromptPilot_M Save Image"
}

# Frontend extension that draws visible section headings in the ComfyUI node.
WEB_DIRECTORY = "./web"
