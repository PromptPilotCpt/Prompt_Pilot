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

    "female_subject_framing": ["extreme close-up", "close-up portrait", "head and shoulders", "waist-up", "three-quarter length", "full body", "wide environmental shot"],

    "female_race_skin_tone": [
    "East Asian woman with fair porcelain skin",
    "East Asian woman with light beige skin",
    "East Asian woman with medium golden skin",
    "Southeast Asian woman with warm light tan skin",
    "Southeast Asian woman with medium golden-brown skin",
    "South Asian woman with light olive skin",
    "South Asian woman with medium brown skin",
    "South Asian woman with deep brown skin",
    "White European woman with fair ivory skin",
    "White European woman with light peach skin",
    "Mediterranean woman with warm olive skin",
    "Latina woman with light caramel skin",
    "Latina woman with medium tan skin",
    "Latina woman with warm golden-brown skin",
    "Middle Eastern woman with light olive skin",
    "Middle Eastern woman with medium olive skin",
    "Black African woman with medium brown skin",
    "Black African woman with rich dark brown skin",
    "African American woman with warm caramel skin",
    "African American woman with deep ebony skin",
    "Afro-Caribbean woman with rich bronze skin",
    "Pacific Islander woman with medium golden-brown skin",
    "Native American woman with warm copper-brown skin",
    "Mixed-race woman with light beige skin",
    "Mixed-race woman with warm caramel skin",
    "Mixed-race woman with medium golden-brown skin",
    "Mixed-race woman with deep brown skin",
    "North African woman with warm olive skin",
    "Central Asian woman with light golden skin",
    "Indigenous South American woman with medium copper-brown skin"],

    "female_body_type": [
    "slim body type",
    "skinny slender physique",
    "lean athletic build",
    "slender physique with narrow shoulders",
    "petite body frame",
    "toned athletic build",
    "athletic muscular physique",
    "well-defined muscular build",
    "strong athletic physique",
    "curvy body type",
    "hourglass body shape",
    "pear-shaped body type",
    "rectangle body shape",
    "broad-shouldered athletic build",
    "average natural build",
    "medium build with balanced proportions",
    "soft and rounded body type",
    "chubby body type",
    "heavyset body type",
    "full-figured body type"],

    "female_glasses": [
    "wearing thin black rectangular prescription glasses",
    "wearing round wire-frame glasses",
    "wearing oversized round eyeglasses",
    "wearing thin gold-rimmed glasses",
    "wearing silver metal-frame glasses",
    "wearing clear transparent-frame glasses",
    "wearing thick black cat-eye glasses",
    "wearing vintage tortoiseshell glasses",
    "wearing oversized square glasses",
    "wearing delicate oval-frame glasses",
    "wearing modern geometric glasses",
    "wearing subtle rimless glasses",
    "wearing half-rim prescription glasses",
    "wearing classic wayfarer eyeglasses",
    "wearing oversized black sunglasses",
    "wearing aviator sunglasses",
    "wearing round retro sunglasses",
    "wearing oversized cat-eye sunglasses",
    "wearing slim rectangular sunglasses",
    "wearing gradient-lens fashion sunglasses",
    "wearing translucent pink-frame glasses",
    "wearing pastel-colored acetate glasses",
    "wearing champagne-gold wire-frame glasses",
    "wearing oversized butterfly-frame glasses",
    "wearing vintage 1970s oversized glasses",
    "wearing narrow oval retro glasses",
    "wearing burgundy acetate glasses",
    "wearing dark brown tortoiseshell eyeglasses",
    "wearing chunky square acetate glasses",
    "wearing delicate rimless oval glasses",
    "wearing oversized white-frame sunglasses",
    "wearing brown gradient-lens sunglasses",
    "wearing vintage round-lens sunglasses",
    "wearing fashionable shield sunglasses",
    "wearing narrow cat-eye sunglasses",
    "wearing translucent-frame sunglasses",
    "wearing oversized square-lens sunglasses",
    "wearing gold-frame aviator sunglasses",
    "wearing colored tinted-lens sunglasses",
    "wearing retro oversized hexagonal sunglasses"],

    "female_facial_expression": [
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

    "female_subject_pose": [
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

    "hair_color": [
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

    "female_hairstyle": [
    "long straight hair with a center part",
    "long straight hair with wispy bangs",
    "extra-long straight hair with feathered layers and curtain bangs",
    "waist-length straight hair with subtle feathered layers",
    "long straight hair with subtle waves at the ends and a deep side part",

    "long wavy hair with soft cascading curls",
    "loose beach waves with natural volume",
    "long beach waves with subtle blonde highlights",
    "waist-length wavy hair with soft face-framing layers",
    "extra-long layered hair with loose flowing waves and a center part",
    "extra-long mermaid waves with a glossy finish",
    "long tousled waves with a zigzag middle part",
    "long bohemian waves with small accent braids throughout",
    "long crimped hair with textured volume and a middle part",
    "long wavy hair with curtain bangs and feathered layers",
    "long wavy hair with two small braided front sections",
    "long layered hair with soft flipped-out ends",
    "long butterfly layers with voluminous blowout curls",
    "long butterfly haircut with bouncy curled ends",
    "long layered hair with voluminous 90s-inspired blowout waves",
    "long shag haircut with wispy bangs and tousled waves",

    "long voluminous curls",
    "waist-length loose curls with a deep side part",
    "long voluminous curls with a deep side part and face-framing layers",
    "waist-length spiral curls with a natural middle part",

    "high ponytail with sleek pulled-back hair",
    "sleek low ponytail with a center part",
    "half-up half-down hairstyle with loose waves",
    "half-up ponytail with long cascading beach waves",
    "high half-up bun with long wavy hair flowing down the back",

    "messy high bun with loose face-framing strands",
    "low elegant bun with a middle part",

    "double braided pigtails",
    "loose French braid over one shoulder",
    "high braided ponytail",
    "intricate fantasy braid with decorative hair accessories",
    "long fishtail braid draped over one shoulder",
    "loose double Dutch braids transitioning into long flowing waves",
    "long waterfall braid woven through soft cascading curls",
    "loose side braid with long textured strands and face-framing pieces",
    "long messy fishtail braids with loose strands around the face",
    "long bohemian bubble braids with loose wavy strands",
    "long festival braids mixed with loose flowing mermaid waves",
    "long crimped beach waves with a half-up twisted crown",

    "shoulder-length blunt bob",
    "messy shoulder-length bob",
    "jaw-length bob with soft feathered layers",
    "wavy bob with soft textured ends",
    "short layered bob with flipped-out ends",
    "short stacked bob with graduated layers",
    "angled bob with longer front pieces",
    "asymmetrical bob with a deep side part",
    "short curly bob with rounded volume",
    "short Italian bob with voluminous rounded ends",
    "chin-length French bob with blunt bangs",
    "short blunt bob with a center part",
    "messy French bob with tousled waves",
    "ear-length bob with tucked-behind-ear styling",
    "short shaggy bob with piecey bangs",

    "short pixie cut with soft textured layers",
    "classic cropped pixie with side-swept bangs",
    "long pixie cut with wispy fringe",
    "short messy pixie with choppy layers",
    "short bixie haircut with layered volume",
    "ultra-short pixie with closely cropped sides",
    "soft rounded pixie with longer crown layers",
    "short curly pixie with natural textured volume",

    "short shag haircut with wispy curtain bangs",
    "short wolf cut with choppy textured layers",
    "short tapered crop with a textured fringe",
    "textured crop with a choppy micro fringe"],

    "female_everyday_attire": [
    "casual jeans and a t-shirt",
    "straight-leg jeans and a sweater",
    "skinny jeans and a casual blouse",
    "wide-leg jeans and a fitted top",
    "mom jeans and a tucked-in shirt",
    "denim jeans and a button-up shirt",
    "relaxed jeans and a hoodie",
    "denim shorts and a casual top",
    "casual shorts and a t-shirt",
    "linen shorts and a lightweight blouse",

    "leggings and an oversized sweatshirt",
    "leggings and a casual t-shirt",
    "joggers and a crewneck sweatshirt",
    "sweatpants and a relaxed hoodie",
    "matching lounge set",
    "comfortable knit pants and a sweater",
    "casual cargo pants and a basic tee",
    "relaxed-fit trousers and a tucked-in top",
    "wide-leg pants and a tank top",
    "corduroy pants and a long-sleeve shirt",

    "casual sundress",
    "floral day dress",
    "simple cotton dress",
    "knit sweater dress",
    "shirt dress with sneakers",
    "denim dress",
    "casual midi dress",
    "striped summer dress",
    "long-sleeve casual dress",
    "tiered cotton dress",

    "oversized sweater and jeans",
    "cardigan and a basic top",
    "denim jacket and a casual outfit",
    "zip-up hoodie and joggers",
    "crewneck sweatshirt and jeans",
    "flannel shirt and denim jeans",
    "lightweight jacket and casual trousers",
    "bomber jacket and relaxed pants",
    "hooded sweatshirt and cargo pants",
    "knitted cardigan and wide-leg trousers",

    "basic t-shirt and casual trousers",
    "striped shirt and jeans",
    "button-down shirt and straight-leg pants",
    "long-sleeve top and denim jeans",
    "simple blouse and casual pants",
    "graphic tee and relaxed jeans",
    "polo shirt and chinos",
    "ribbed sweater and denim pants",
    "sleeveless top and linen trousers",
    "casual tunic and leggings",

    "summer outfit with a lightweight blouse and shorts",
    "spring outfit with jeans and a cardigan",
    "autumn outfit with a sweater and boots",
    "winter outfit with a warm sweater and trousers",
    "layered casual outfit with a jacket",
    "minimalist neutral-toned outfit",
    "relaxed bohemian everyday outfit",
    "sporty casual outfit with sneakers",
    "classic casual outfit with denim",
    "comfortable everyday outfit with simple layers"],

    "female_fancy_casual_attire": [
    "elegant tailored blazer paired with a fitted camisole and high-waisted trousers",
    "chic satin blouse paired with tailored ankle-length pants",
    "sophisticated wrap dress with a flattering waistline",
    "luxurious cashmere sweater paired with tailored wide-leg trousers",
    "elegant midi dress with a fitted silhouette and delicate accessories",
    "stylish off-the-shoulder knit top paired with fitted jeans",
    "chic silk blouse tucked into high-waisted straight-leg trousers",
    "elegant fitted cardigan paired with a satin midi skirt",
    "sophisticated sleeveless top paired with tailored palazzo pants",
    "luxurious ribbed knit dress with a flattering silhouette",

    "stylish dark-wash skinny jeans paired with a tailored blazer",
    "elegant white blouse paired with high-waisted black trousers",
    "chic fitted turtleneck paired with tailored cigarette pants",
    "sophisticated cropped jacket paired with a flowing midi skirt",
    "luxurious satin button-down shirt paired with dark denim jeans",
    "elegant monochrome outfit with a fitted top and wide-leg trousers",
    "stylish V-neck sweater paired with tailored ankle pants",
    "chic wrap blouse paired with high-waisted flared jeans",
    "sophisticated longline blazer paired with a fitted top and slim trousers",
    "elegant knit top paired with a pleated midi skirt",

    "feminine floral midi dress with a fitted waist and flowing skirt",
    "chic sleeveless sundress with a sophisticated neckline",
    "elegant button-front shirt dress with a defined waist",
    "stylish ribbed midi dress with a square neckline",
    "sophisticated belted shirt dress with rolled sleeves",
    "luxurious satin slip dress layered with a tailored blazer",
    "elegant long-sleeved wrap dress with a knee-length hem",
    "chic pleated midi dress with delicate detailing",
    "stylish fitted sweater dress with knee-high boots",
    "romantic chiffon blouse paired with a flowing midi skirt",

    "elegant wide-leg trousers paired with a fitted sleeveless blouse",
    "sophisticated cream-colored pantsuit with a relaxed tailored fit",
    "chic black blazer paired with a silk camisole and straight-leg jeans",
    "stylish matching knit top and tailored trouser set",
    "elegant cropped trousers paired with a luxurious cashmere sweater",
    "sophisticated tweed jacket paired with dark tailored jeans",
    "chic high-waisted trousers paired with an elegant square-neck top",
    "stylish tailored vest paired with matching wide-leg pants",
    "elegant linen blazer paired with a fitted neutral top and trousers",
    "luxurious soft-knit two-piece outfit with a relaxed silhouette",

    "chic dark denim jeans paired with an elegant off-the-shoulder top",
    "sophisticated black jeans paired with a silky button-down blouse",
    "elegant high-waisted jeans paired with a fitted cashmere sweater",
    "stylish straight-leg jeans paired with a structured cropped jacket",
    "luxurious cream blouse paired with tailored dark denim",
    "chic leather jacket paired with a fitted top and elegant trousers",
    "sophisticated denim outfit with a tailored blazer and pointed heels",
    "elegant boat-neck top paired with high-waisted wide-leg jeans",
    "stylish long-sleeved knit top paired with a satin midi skirt",
    "chic fitted blouse paired with dark flared jeans and elegant heels",

    "romantic pastel blouse paired with tailored cream trousers",
    "elegant champagne-colored satin blouse paired with black ankle pants",
    "sophisticated burgundy knit top paired with tailored beige trousers",
    "chic monochromatic beige outfit with layered luxury knitwear",
    "stylish navy blazer paired with a white fitted top and tailored pants",
    "elegant soft pink midi dress with understated accessories",
    "luxurious chocolate brown knit dress with a fitted waist",
    "sophisticated ivory sweater paired with a flowing satin skirt",
    "chic black fitted top paired with a high-waisted pleated midi skirt",
    "elegant neutral-toned outfit with tailored trousers and a refined blouse"],

    "female_fancy_attire": [
    "elegant floor-length black evening gown with a fitted silhouette",
    "luxurious satin evening dress with a draped neckline",
    "classic off-the-shoulder evening gown with a flowing skirt",
    "elegant strapless gown with a structured bodice",
    "sleek one-shoulder formal dress with a floor-length hem",
    "deep V-neck evening gown with delicate detailing",
    "fitted mermaid gown with a dramatic flowing train",
    "elegant high-slit evening gown with a flowing silhouette",
    "floor-length velvet gown with a sophisticated neckline",
    "champagne-colored silk gown with delicate draping",

    "luxurious red carpet gown with intricate embellishments",
    "sparkling sequined evening dress with a fitted silhouette",
    "crystal-embellished formal gown with a flowing skirt",
    "metallic gold evening dress with elegant ruching",
    "silver beaded gown with a glamorous fitted silhouette",
    "glittering evening gown with delicate embroidered details",
    "luxurious feather-trimmed cocktail dress",
    "elegant dress with shimmering lace overlays",
    "satin gown with pearl embellishments",
    "ornate evening gown with intricate floral embroidery",

    "sophisticated knee-length cocktail dress with a fitted waist",
    "little black dress with an elegant sweetheart neckline",
    "luxurious satin mini dress with delicate straps",
    "tailored off-the-shoulder cocktail dress",
    "elegant long-sleeved fitted cocktail dress",
    "structured corset-style cocktail dress with a flowing skirt",
    "chic one-shoulder mini dress with a draped silhouette",
    "velvet cocktail dress with a square neckline",
    "elegant lace cocktail dress with sheer sleeves",
    "satin wrap dress with a sophisticated silhouette",

    "elegant tailored women's pantsuit with a fitted blazer",
    "luxurious white trouser suit with a satin blouse",
    "black formal pantsuit with wide-leg trousers",
    "sophisticated monochrome suit with a tailored waist",
    "elegant tuxedo-inspired outfit with satin lapels",
    "wide-leg formal trousers paired with a fitted evening top",
    "luxurious silk blouse with tailored high-waisted trousers",
    "elegant matching skirt suit with a fitted jacket",
    "sophisticated velvet blazer paired with tailored trousers",
    "formal jumpsuit with a defined waist and wide-leg silhouette",

    "romantic off-the-shoulder gown with delicate floral detailing",
    "flowing chiffon evening dress with layered fabric",
    "elegant empire-waist gown with soft draping",
    "luxurious lace gown with a delicate fitted bodice",
    "soft pastel evening gown with a flowing silhouette",
    "elegant halter-neck gown with an open back",
    "sophisticated high-neck evening gown with long sleeves",
    "dramatic black gown with a sculptural neckline",
    "champagne satin dress with an elegant cowl back",
    "luxurious floor-length gown with a dramatic cape detail"],

    "female_club_attire": [
    "sleek black mini dress with a fitted silhouette and square neckline",
    "elegant satin mini dress with delicate spaghetti straps",
    "bodycon mini dress with a sweetheart neckline and ruched detailing",
    "off-the-shoulder black mini dress with long fitted sleeves",
    "one-shoulder fitted mini dress with an asymmetrical neckline",
    "plunging V-neck mini dress with elegant draped detailing",
    "strapless mini dress with a structured corset-style bodice",
    "long-sleeved velvet mini dress with a fitted waist",
    "shimmering metallic mini dress with a sleek silhouette",
    "glittering sequin mini dress with a sophisticated neckline",

    "sleek black bodycon dress with an elegant open back",
    "satin cowl-neck mini dress with a draped silhouette",
    "ruched mini dress with an asymmetrical hemline",
    "elegant halter-neck mini dress with a fitted silhouette",
    "lace-trimmed satin dress with delicate straps",
    "fitted mesh-panel mini dress with subtle embellishments",
    "sparkling rhinestone-embellished cocktail dress",
    "luxurious velvet bodycon dress with a square neckline",
    "elegant wrap-style mini dress with a defined waist",
    "fitted long-sleeve mini dress with subtle cutout detailing",

    "matching satin crop top and high-waisted tailored trousers",
    "elegant corset-style top paired with wide-leg trousers",
    "fitted off-the-shoulder top with high-waisted leather-look pants",
    "sparkling halter top with tailored high-waisted trousers",
    "black lace bodysuit paired with elegant wide-leg pants",
    "sleek one-shoulder top with fitted high-waisted trousers",
    "satin bustier top with matching tailored pants",
    "metallic fitted crop top with high-waisted flared trousers",
    "elegant long-sleeve crop top with matching fitted pants",
    "chic matching two-piece set with a structured top and tailored trousers",

    "fitted satin corset top with a high-waisted mini skirt",
    "black leather-look mini skirt with an elegant fitted blouse",
    "sparkling sequin mini skirt with a simple satin top",
    "high-waisted fitted mini skirt with an off-the-shoulder top",
    "elegant satin midi skirt with a fitted cropped blouse",
    "asymmetrical mini skirt with a one-shoulder fitted top",
    "velvet mini skirt with a long-sleeved fitted top",
    "metallic pleated mini skirt with a sleek black top",
    "lace mini skirt with a matching sophisticated blouse",
    "high-waisted tailored shorts with an elegant satin top",

    "sleek black tailored jumpsuit with a defined waist",
    "elegant wide-leg jumpsuit with a plunging V-neckline",
    "one-shoulder fitted jumpsuit with a flowing wide-leg silhouette",
    "sparkling metallic jumpsuit with tailored detailing",
    "velvet evening jumpsuit with an elegant fitted bodice",
    "black halter-neck jumpsuit with wide-leg trousers",
    "satin wrap-front jumpsuit with a sophisticated silhouette",
    "elegant off-the-shoulder jumpsuit with a fitted waist",
    "glamorous sequin jumpsuit with a tailored silhouette",
    "sophisticated monochrome jumpsuit with subtle embellishments"],

    "female_athleticwear": [
    "matching seamless sports bra and high-waisted booty shorts set",
    "fitted cropped racerback tank with scrunch-back leggings",
    "plunging scoop-neck sports bra with matching cheeky gym shorts",
    "high-waisted compression leggings with a cropped fitted tank",
    "strappy-back sports bra with matching sculpting biker shorts",
    "ribbed athletic crop top with high-cut fitted yoga shorts",
    "minimalist fitted gym set with a scoop-neck bra and contour leggings",
    "longline sports bra with matching high-waisted booty shorts",
    "halter-neck athletic crop top with seamless compression shorts",
    "open-back workout tank with fitted high-waisted leggings",
    "cross-back sports bra with matching scrunch-bum shorts",
    "zip-front cropped athletic jacket with matching leggings",
    "off-the-shoulder fitted workout top with high-waisted yoga pants",
    "cropped racerback athletic tank with cheeky compression shorts",
    "pastel pink matching sports bra and flared yoga leggings",
    "tight sleeveless gym bodysuit with a flattering scoop neckline",
    "cropped quarter-zip athletic pullover with matching biker shorts",
    "strappy cutout sports bra with high-waisted seamless leggings",
    "fitted tennis crop top with a pleated athletic mini skirt",
    "sleek one-piece athletic bodysuit with a low-back design",
    "cropped fitted hoodie with matching high-waisted gym shorts",
    "white ribbed sports bra with matching contour leggings",
    "minimalist black athletic crop top with high-cut booty shorts",
    "fitted yoga tank with flared leggings and a flattering waistband",
    "sleeveless cropped zip-up top with matching compression shorts",
    "pastel lavender seamless gym set with a supportive sports bra and booty shorts",
    "fitted athletic crop top with a built-in bra and scrunch leggings",
    "oversized cropped sweatshirt with fitted biker shorts",
    "thin-strap sports bra with matching high-waisted sculpting shorts",
    "matching athletic two-piece set with a plunging neckline and cheeky shorts",
    "fitted square-neck sports bra with matching high-waisted contour shorts",
    "cropped sleeveless athletic polo with a pleated tennis skirt",
    "thin-strap open-back workout top with seamless flared leggings",
    "scoop-back cropped tank with matching scrunch-bum biker shorts",
    "fitted long-sleeve athletic crop top with thumbholes and compression leggings",
    "pastel blue ribbed sports bra with matching high-cut gym shorts",
    "zip-front sculpting sports bra with high-waisted seamless booty shorts",
    "cropped athletic halter top with matching fitted yoga pants",
    "white fitted tennis dress with built-in shorts and an open back",
    "strappy cross-front sports bra with matching sculpting biker shorts",
    "fitted cropped mesh-panel workout top with high-waisted leggings",
    "soft pink longline sports bra with matching flared yoga pants",
    "sleeveless high-neck athletic bodysuit with a fitted waist and cheeky shorts",
    "cropped V-neck workout top with matching ribbed compression shorts",
    "fitted athletic shrug over a matching sports bra with high-waisted leggings"],

    "female_swimwear": [
    "classic black one-piece swimsuit with a square neckline",
    "elegant one-piece swimsuit with a sweetheart neckline",
    "high-neck one-piece swimsuit with subtle ruching",
    "long-sleeved one-piece swimsuit with a sleek silhouette",
    "elegant one-piece swimsuit with a modest V-neckline",
    "belted one-piece swimsuit with a defined waist",
    "retro-inspired one-piece swimsuit with a sweetheart neckline",
    "scoop-neck one-piece swimsuit with wide shoulder straps",
    "wrap-front one-piece swimsuit with elegant draping",
    "ribbed one-piece swimsuit with a sophisticated silhouette",
    "one-piece swimsuit with a delicate floral print",
    "halter-neck one-piece swimsuit with moderate back coverage",
    "elegant one-piece swimsuit with subtle side ruching",
    "high-neck swimsuit with decorative back detailing",
    "navy blue one-piece swimsuit with contrasting trim",

    "high-waisted bikini with a supportive square-neck top",
    "classic high-waisted bikini with a matching scoop-neck top",
    "elegant halter bikini with high-waisted bottoms",
    "retro-inspired bikini with a structured top and high-waisted bottoms",
    "black bikini with a supportive balconette-style top",
    "white ribbed bikini with a matching high-waisted bottom",
    "satin bikini with a structured top and elegant detailing",
    "floral-print bikini with a matching high-waisted bottom",
    "ruched bikini with a supportive sweetheart neckline",
    "one-shoulder bikini with coordinating high-waisted bottoms",
    "wide-strap bikini with a modest scoop neckline",
    "elegant bandeau bikini with matching high-waisted bottoms",
    "pastel-colored bikini with a structured top",
    "polka-dot bikini with a vintage-inspired silhouette",
    "emerald green bikini with subtle gold accents",
    "navy blue bikini with white contrast piping",
    "crochet bikini with a lined structured top",
    "striped bikini with a classic nautical design",
    "floral halter bikini with coordinating swim bottoms",

    "matching tankini set with a flowing swim top",
    "elegant tankini with a ruched waist and full-coverage bottoms",
    "longline tankini with a square neckline",
    "high-neck tankini with coordinating swim shorts",
    "floral-print tankini with a flowing silhouette",
    "ruffled tankini top with matching high-waisted bottoms",
    "elegant swim dress with a fitted inner swimsuit",
    "retro swim dress with a flared skirt",
    "short-sleeved swim dress with a defined waist",
    "long-sleeved swim dress with a modest neckline",

    "elegant white crochet beach cover-up over a one-piece swimsuit",
    "flowing chiffon beach cover-up over a classic swimsuit",
    "sheer long-sleeved beach tunic over a matching swimsuit",
    "floor-length lightweight beach kaftan with decorative embroidery",
    "elegant linen beach shirt worn open over swimwear",
    "flowing maxi beach dress with a relaxed silhouette",
    "white lace beach cover-up with three-quarter sleeves",
    "lightweight kimono cover-up with delicate floral detailing",
    "high-slit chiffon beach cover-up over a one-piece swimsuit",
    "matching sarong tied over a classic one-piece swimsuit",
    "elegant silk beach wrap over a high-waisted bikini",
    "crochet maxi beach cover-up over a matching swimsuit",
    "oversized striped beach shirt over a classic bikini",
    "flowing resort kaftan with a coordinating swimsuit",
    "lightweight cotton beach tunic with embroidered detailing",

    "elegant black swimsuit with subtle gold hardware",
    "champagne-colored swimsuit with delicate ruching",
    "soft pastel pink swimsuit with a sweetheart neckline",
    "deep burgundy one-piece with a sculpted waist",
    "sage green swimsuit with a square neckline",
    "luxurious navy swimsuit with elegant gold accents",
    "terracotta one-piece with a wrap-style front",
    "cream-colored ribbed swimsuit with wide straps",
    "royal blue one-piece with a sophisticated silhouette",
    "black-and-white striped retro swimsuit"],

    "female_hippie/festival_outfit": [
    "high-waisted flared bell-bottom leggings with a colorful psychedelic floral print and matching fitted crop top",
    "high-waisted tie-dye bell-bottom stretch leggings with a tiny halter crop top",
    "rainbow tie-dye flared leggings with a fitted spaghetti-strap crop top",
    "high-waisted psychedelic swirl-print flare leggings with a matching bandeau top",
    "colorful patchwork bell-bottom pants with a tiny crochet halter top",
    "bohemian floral wrap crop top with flared leggings and layered waist chains",
    "fitted paisley print crop top with high-waisted floral bell-bottom leggings",
    "earth-tone paisley flare leggings with a matching fitted crop top and layered necklaces",
    "fitted rainbow crochet crop top with matching high-waisted flared pants",
    "colorful festival two-piece set with a strappy crop top and matching psychedelic bell-bottom leggings",
    "high-waisted purple and orange psychedelic swirl bell-bottom leggings with a matching halter crop top",
    "fitted brown paisley crop top with low-cut neckline and high-waisted floral flare leggings",
    "high-waisted rainbow tie-dye flare leggings with a matching strappy backless crop top",
    "skin-tight psychedelic butterfly print bell-bottom leggings with a matching cropped tank top",
    "white crochet lace crop top with long fringe detailing and high-waisted printed hippie flare pants",
    "fitted psychedelic swirl-print crop top with matching high-waisted bell-bottom leggings",
    "sheer butterfly-print mesh long-sleeve top with a matching bralette and high-waisted flare leggings",
    "deep purple sheer mesh crop top with a matching bralette and high-waisted flared leggings",
    "fitted floral mesh bodysuit with a plunging neckline and open back, paired with metallic shorts",

    "cream crochet two-piece outfit with a fitted halter top and matching flared pants",
    "bohemian lace-up crop top with high-waisted paisley bell-bottom pants",
    "off-the-shoulder crochet crop top with high-waisted denim flares and layered necklaces",
    "plunging halter crop top with psychedelic print flared pants and layered bohemian jewelry",
    "fitted lace-up suede crop top with high-waisted floral bell-bottom leggings",
    "long-sleeve sheer crochet top with a matching bralette and high-waisted hippie flare leggings",
    "multicolored striped crochet two-piece outfit with a fitted halter top and matching flared pants",
    "sheer floral crochet long-sleeve top with a fitted bralette and high-waisted flared denim jeans",
    "fitted turquoise crochet halter top with high-waisted brown suede flared pants",
    "plunging lace-up halter bodysuit with colorful patchwork bell-bottom leggings",
    "colorful crochet halter crop top with metallic high-waisted flared pants",
    "iridescent crochet two-piece outfit with a fitted halter top and matching flared pants",
    "fitted rainbow crochet crop top with matching flared pants and delicate waist chains",

    "sheer crochet bell-sleeve crop top with a matching crochet mini skirt and high-waisted shorts underneath",
    "sheer floral lace bell-sleeve top with a matching bralette and high-waisted flared pants",
    "sheer mesh festival top with colorful embroidered flowers, a fitted bralette, and denim shorts",
    "sheer bell-sleeve mesh crop top with embroidered flowers, a matching bralette, and high-waisted shorts",
    "sheer black fishnet long-sleeve crop top layered over a fitted black bralette with high-waisted flared leggings",
    "iridescent mesh halter crop top with matching high-waisted psychedelic print flare pants",
    "asymmetrical sheer mesh crop top with a matching bralette and high-waisted printed leggings",
    "black fishnet bell-sleeve top layered over a fitted bandeau with high-waisted faux leather flares",
    "multicolored crochet bralette with sheer mesh sleeves and metallic festival shorts",
    "holographic halter crop top with high-waisted flared leggings and layered silver body chains",
    "sheer ombre mesh maxi top over a fitted two-piece outfit with flared pants",
    "black strappy crop top with sheer fishnet overlay sleeves and high-waisted metallic pants",
    "metallic silver mesh bodysuit with geometric cutouts and high-waisted black festival shorts",
    "asymmetrical one-shoulder mesh top with a fitted bralette and high-waisted psychedelic leggings",
    "sheer crystal-embellished fishnet top with a fitted bandeau and holographic flared leggings",
    "color-blocked mesh halter top with high-waisted fitted festival pants and metallic accessories",
    "fitted abstract-print mesh bodysuit with an open back and matching festival shorts",
    "neon floral mesh bodysuit with side cutouts and high-waisted matching flare leggings",
    "fitted holographic festival bodysuit with geometric mesh panels and flared sleeves",
    "colorful abstract-print mesh crop top with high-waisted matching leggings and layered body chains",
    "black lace-up halter top with sheer mesh panels and high-waisted psychedelic bell-bottoms",
    "multicolored fishnet long-sleeve bodysuit layered over a fitted bralette and matching festival shorts",
    "neon gradient mesh bodysuit with asymmetric cutouts and matching high-waisted leggings",
    "sheer white crochet bell-sleeve top with a fitted bralette and metallic silver flare pants",
    "black fishnet crop top with silver star embellishments, a matching bralette, and high-waisted flares",

    "plunging crochet halter bodysuit with high-waisted flared hippie pants",
    "black crochet bodysuit with fringe detailing and high-waisted flared pants",
    "cream lace-up crochet bodysuit with flared bell sleeves and a plunging neckline",
    "70s-inspired floral bell-bottom jumpsuit with a plunging neckline and flared sleeves",

    "fitted crochet mini dress with an open back, scalloped edges, and fringe detailing",
    "fitted paisley print mini dress with spaghetti straps and a plunging neckline",
    "rainbow striped crochet mini dress with an open back and tassel fringe",
    "fitted tie-dye mini dress with spaghetti straps and a low open back",
    "bohemian floral lace mini dress with bell sleeves and a plunging neckline",
    "fitted bohemian paisley mini dress with crochet detailing, flared sleeves, and an open back",
    "colorful patchwork crochet mini dress with an open back and modern fringe detailing",
    "colorful floral festival romper with a plunging neckline, open back, and flared sleeves",

    "colorful crochet halter crop top with distressed denim micro shorts and a braided waist belt",
    "bohemian fringe suede vest over a fitted crop top with distressed denim shorts",
    "white crochet off-the-shoulder top with distressed denim cutoffs and a fringe kimono",
    "brown suede fringe vest with a lace bralette and high-waisted denim bell-bottoms",
    "bohemian patchwork denim bell-bottoms with a fitted lace bralette and suede fringe vest",
    "multicolored crochet halter top with fringe trim and matching high-waisted festival shorts"],

    "female_sports_outfit": [
    # Winter sports
    "wearing a fitted ski jacket, insulated ski pants, ski goggles and winter gloves",
    "wearing a colorful snowboarding jacket, baggy snow pants and snowboard goggles",
    "wearing a professional alpine ski racing suit and racing helmet",
    "wearing a winter fleece jacket, thermal leggings and snow boots",
    "wearing a cross-country skiing suit with lightweight gloves and ski equipment",

    # Team sports
    "wearing a professional football jersey, athletic shorts, long socks and cleats",
    "wearing an American football uniform with shoulder pads, jersey and helmet",
    "wearing a baseball jersey, baseball pants, cap and cleats",
    "wearing a softball uniform with athletic pants and a baseball-style cap",
    "wearing a basketball jersey, basketball shorts and high-top sneakers",
    "wearing a volleyball jersey, athletic shorts and knee pads",
    "wearing a soccer uniform with a fitted jersey, shorts and soccer cleats",
    "wearing a rugby jersey, athletic shorts and cleats",
    "wearing a field hockey uniform with a jersey, shorts and protective shin guards",

    # Racket sports
    "wearing a tennis polo shirt, tennis skirt and court shoes",
    "wearing a sleeveless tennis top, athletic skirt and tennis visor",
    "wearing a professional tennis dress and court shoes",
    "wearing a badminton athletic shirt, shorts and indoor court shoes",
    "wearing a pickleball athletic outfit with a sports top, skirt and court shoes",

    # Cycling and racing
    "wearing a professional road cycling skinsuit, cycling helmet and sunglasses",
    "wearing a mountain biking jersey, padded cycling shorts and full-face helmet",
    "wearing a BMX racing jersey, protective pants and racing helmet",
    "wearing a professional triathlon racing suit and running shoes",
    "wearing a motocross racing suit, protective boots and full-face helmet",

    # Outdoor adventure
    "wearing a rock climbing tank top, climbing pants and climbing harness",
    "wearing a mountaineering jacket, insulated pants and hiking boots",
    "wearing a hiking outfit with a moisture-wicking shirt, cargo pants and trail shoes",
    "wearing a trail running outfit with running shorts and a lightweight performance top",
    "wearing a camping outfit with an outdoor fleece, hiking pants and hiking boots",
    "wearing a professional equestrian riding outfit with riding breeches, boots and helmet",

    # Water sports
    "wearing a professional surfing wetsuit",
    "wearing a colorful one-piece competitive swimming swimsuit and swim cap",
    "wearing a two-piece athletic competition swimsuit",
    "wearing a kayaking outfit with a waterproof jacket and personal flotation vest",
    "wearing a scuba diving wetsuit with diving equipment",
    "wearing a stand-up paddleboarding outfit with athletic swimwear and flotation vest",

    # Fitness and athletics
    "wearing a matching sports bra and athletic leggings",
    "wearing a fitted workout tank top and athletic shorts",
    "wearing a professional track and field racing uniform",
    "wearing a marathon running outfit with running shorts and a lightweight shirt",
    "wearing a boxing sports outfit with boxing shorts, gloves and hand wraps",
    "wearing a martial arts uniform with a colored belt",
    "wearing a gymnastics leotard",
    "wearing a professional wrestling singlet",
    "wearing a weightlifting outfit with a fitted tank top and athletic shorts",
    "wearing a yoga outfit with a fitted athletic top and stretch leggings",
    "wearing a golf polo shirt, golf skirt and golf shoes",
    "wearing a professional rowing outfit with a fitted rowing suit",
    "wearing a figure skating dress with skating tights and figure skates"],

    "female_winter_outfit": [
    # Casual winter outfits
    "oversized knit sweater with jeans",
    "turtleneck sweater with fitted trousers",
    "hoodie with straight-leg jeans",
    "chunky cardigan with leggings",
    "long-sleeve top with corduroy pants",
    "knit sweater with a denim skirt and tights",
    "flannel shirt layered over a basic top",
    "sweater dress with warm tights",
    "fleece pullover with casual pants",
    "thermal top with relaxed-fit jeans",

    # Coats and jackets
    "long wool overcoat with a scarf",
    "classic trench coat with a warm sweater",
    "puffer jacket with jeans",
    "quilted winter jacket with knitwear",
    "faux fur coat with casual trousers",
    "belted wool coat with a turtleneck",
    "cropped puffer jacket with high-waisted pants",
    "long padded parka with winter accessories",
    "shearling-lined jacket with denim",
    "double-breasted winter coat with boots",

    # Knitwear and layered outfits
    "cable-knit sweater with wide-leg trousers",
    "ribbed turtleneck with a wool skirt",
    "layered cardigan over a collared shirt",
    "chunky knit sweater with a long skirt",
    "cashmere sweater with tailored pants",
    "knitted vest layered over a long-sleeve shirt",
    "matching knit sweater and skirt set",
    "longline cardigan with a simple winter outfit",
    "high-neck sweater with a pleated skirt",
    "layered thermal top under a wool sweater",

    # Dressy winter outfits
    "tailored wool coat with dress pants",
    "long-sleeve midi dress with a winter coat",
    "knit dress with knee-high boots",
    "turtleneck with a tailored blazer and trousers",
    "wool blazer with a pleated skirt and tights",
    "monochrome winter outfit with a long coat",
    "satin blouse layered under a warm coat",
    "fitted sweater with tailored wide-leg pants",
    "structured coat with a scarf and leather boots",
    "matching wool coat and scarf ensemble",

    # Winter accessories and footwear
    "winter outfit with a chunky knit scarf",
    "winter outfit with a knitted beanie",
    "winter outfit with leather gloves",
    "winter outfit with earmuffs and a wool coat",
    "winter outfit with knee-high leather boots",
    "winter outfit with ankle boots and thick socks",
    "winter outfit with suede boots",
    "winter outfit with a knitted hat and mittens",
    "winter outfit with a plaid scarf",
    "winter outfit with a layered shawl"],

    "female_outfit_coverage": ["modest", "standard", "revealing"],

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


class PromptPilot_F:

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
            if str(node.get("id")) == str(unique_id).split(":")[-1] and node.get("type") == "PromptPilot_F":
                node.setdefault("properties", {}).update(
                    {"Prompt_Pilot_F": text, "moss_selections_used": selections})

        metadata = {
            "format": "PromptPilot_F",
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
    "PromptPilot_F": PromptPilot_F,
    "PromptPilot_F_SaveImage": PromptPilotSaveImage
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "PromptPilot_F": "Prompt Pilot F",
    "PromptPilot_F_SaveImage": "PromptPilot_F Save Image"
}

# Frontend extension that draws visible section headings in the ComfyUI node.
WEB_DIRECTORY = "./web"
