import random
import re
import json
import os
import numpy as np
from PIL import Image
from PIL.PngImagePlugin import PngInfo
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

    "male_female_interaction_pose": [
    # Standing interactions
    "standing face-to-face while holding hands",
    "standing side by side with their hands gently intertwined",
    "standing face-to-face with arms wrapped around each other",
    "standing in a warm embrace",
    "standing with the male gently hugging the female from behind",
    "standing with the female hugging the male from behind",
    "standing with their foreheads gently touching",
    "standing with their noses almost touching",
    "standing with the male resting one hand on the female's shoulder",
    "standing with the female resting one hand on the male's chest",
    "standing with their arms linked together",
    "standing with the male holding the female's hand and raising it slightly",
    "standing with the female resting her head against the male's shoulder",
    "standing with the male resting his head against the female's head",
    "standing with both subjects holding each other's waist",
    "standing cheek to cheek while embracing",
    "standing with their arms loosely around each other's shoulders",
    "standing with their arms wrapped around each other's backs",
    "standing while gently swaying together in an embrace",
    "standing face-to-face while sharing a gentle kiss",

    # Walking interactions
    "walking side by side while holding hands",
    "walking with their arms linked together",
    "walking with the male's arm around the female's shoulders",
    "walking with the female's arm around the male's waist",
    "walking while leaning gently against each other",
    "walking hand in hand with their arms swinging naturally",
    "walking while looking affectionately at each other",
    "walking with the male holding the female's hand from behind",
    "walking with their shoulders touching",
    "walking while the female rests her head against the male's shoulder",

    # Sitting interactions
    "sitting side by side while holding hands",
    "sitting close together with their shoulders touching",
    "sitting face-to-face with their knees gently touching",
    "sitting with the female resting her head on the male's shoulder",
    "sitting with the male resting his head on the female's shoulder",
    "sitting with the male's arm wrapped around the female's shoulders",
    "sitting with the female's arm wrapped around the male's shoulders",
    "sitting with both subjects holding hands in their laps",
    "sitting with the female leaning against the male's chest",
    "sitting with the male leaning against the female's shoulder",
    "sitting with their arms comfortably wrapped around each other",
    "sitting with their legs gently touching",
    "sitting side by side with their heads leaning together",
    "sitting face-to-face while holding both hands",
    "sitting with the female seated sideways on the male's lap",
    "sitting with the male seated sideways on the female's lap",
    "sitting together on a bench with the male's arm around the female",
    "sitting together while embracing",
    "sitting close together while sharing a gentle kiss",
    "sitting with their foreheads touching",

    # Hugging interactions
    "sharing a close face-to-face hug",
    "sharing a gentle side hug",
    "sharing a full-body standing embrace",
    "hugging with both arms wrapped around each other",
    "hugging with the female's arms around the male's neck",
    "hugging with the male's arms around the female's shoulders",
    "hugging with the female's arms around the male's waist",
    "hugging with the male's arms around the female's waist",
    "the male gently embracing the female from behind",
    "the female gently embracing the male from behind",
    "hugging while resting their heads against each other",
    "hugging with their cheeks pressed gently together",
    "hugging while looking toward the camera",
    "hugging while looking into each other's eyes",
    "hugging while gently swaying together",
    "sharing a warm reunion embrace",

    # Kissing and affectionate interactions
    "sharing a gentle kiss on the lips",
    "sharing a soft forehead kiss",
    "the male gently kissing the female's forehead",
    "the female gently kissing the male's forehead",
    "sharing a gentle kiss on the cheek",
    "the male kissing the female's cheek",
    "the female kissing the male's cheek",
    "sharing a gentle nose-to-nose touch",
    "sharing a gentle kiss while holding hands",
    "sharing a forehead kiss while embracing",
    "standing close with their foreheads touching",
    "looking into each other's eyes while holding hands",
    "the male gently brushing the female's hair away from her face",
    "the female gently brushing the male's hair away from his face",
    "the male gently cupping the female's cheek",
    "the female gently cupping the male's cheek",

    # Playful interactions
    "holding hands while playfully spinning together",
    "the male gently lifting the female during a hug",
    "the female playfully leaning against the male",
    "the male playfully leaning against the female",
    "standing back to back with their arms linked",
    "standing side by side with arms around each other's waists",
    "playfully touching noses",
    "playfully bumping shoulders",
    "holding hands while facing each other",
    "the male offering his hand to the female",
    "the female pulling the male gently by the hand",
    "sharing a playful side hug",
    "sitting together while playfully leaning into each other",
    "the male carrying the female in a bridal-style pose",
    "the female giving the male a playful piggyback ride",

    # Reclining and lying-down interactions
    "lying side by side while holding hands",
    "lying on their backs with their heads close together",
    "lying on their sides facing each other",
    "lying side by side with their arms around each other",
    "lying with the female resting her head on the male's chest",
    "lying with the male resting his head on the female's shoulder",
    "reclining together with their shoulders touching",
    "lying face-to-face while holding hands",
    "lying side by side with their heads resting together",
    "reclining together while embracing",
    "lying on their sides while gently hugging",
    "resting together with their foreheads touching"],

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


class PromptPilot:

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

            # Preserve the actual selected value for PNG metadata and restore.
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
            if str(node.get("id")) == str(unique_id).split(":")[-1] and node.get("type") == "PromptPilot":
                node.setdefault("properties", {}).update(
                    {"Prompt_Pilot": text, "moss_selections_used": selections})

        metadata = {
            "format": "PromptPilot",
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
                # The third value is deliberately not displayed in the JS UI.
                # It remains available as a backend output for the save node.
                "text": [text, selections, metadata_json]
            },
            "result": (text, selections, metadata_json)
        }


class PromptPilotSaveImage:
    """Save images with PromptPilot selections embedded in PNG text metadata."""

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "images": ("IMAGE",),
                "promptpilot_metadata": ("STRING", {"default": "", "multiline": True}),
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
        try:
            metadata = json.loads(promptpilot_metadata) if promptpilot_metadata else {}
        except (TypeError, json.JSONDecodeError):
            metadata = {"format": "PromptPilot", "version": 1,
                        "raw_metadata": str(promptpilot_metadata)}

        pnginfo = PngInfo()
        if prompt is not None:
            pnginfo.add_text("prompt", json.dumps(prompt))
        for key, value in (extra_pnginfo or {}).items():
            pnginfo.add_text(key, json.dumps(value))
        pnginfo.add_text("PromptPilot", json.dumps(metadata, ensure_ascii=True))
        if metadata.get("selections_used"):
            pnginfo.add_itxt("PromptPilot Selections", str(metadata["selections_used"]))
        if metadata.get("enhanced_prompt"):
            pnginfo.add_itxt("Prompt", str(metadata["enhanced_prompt"]))

        full_output_folder, filename, counter, subfolder, _ = folder_paths.get_save_image_path(
            filename_prefix, folder_paths.get_output_directory(),
            images.shape[2], images.shape[1]
        )

        results = []
        for image in images:
            image_np = (image.cpu().numpy() * 255.0).clip(0, 255).astype(np.uint8)
            pil_image = Image.fromarray(image_np)
            file_name = f"{filename}_{counter:05}_.png"
            pil_image.save(os.path.join(full_output_folder, file_name), pnginfo=pnginfo)
            results.append({"filename": file_name, "subfolder": subfolder, "type": "output"})
            counter += 1

        return {"ui": {"images": results}, "result": (images,)}


NODE_CLASS_MAPPINGS = {
    "PromptPilot": PromptPilot,
    "PromptPilot_SaveImage": PromptPilotSaveImage,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "PromptPilot": "Prompt Pilot",
    "PromptPilot_SaveImage": "PromptPilot Save Image"
}

# Frontend extension that draws visible section headings in the ComfyUI node.
WEB_DIRECTORY = "./web"
