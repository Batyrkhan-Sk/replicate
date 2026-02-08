import os
from dotenv import load_dotenv
import replicate

load_dotenv()
os.environ["REPLICATE_API_TOKEN"] = os.getenv("REPLICATE_API_TOKEN")

input_data = {
    "prompt": "A dark surrealist anatomical heart illustration in a vintage engraving style for album cover with intricate cross-hatching and fine linework. Small human skulls are embedded directly into the heart tissue, while delicate dark flowers and thorny vines sprout from behind the organ. The piece features a moody, desaturated color palette of slate blue, charcoal, and deep indigo with fleshy pink highlights on the arteries. The background is atmospheric and textured with subtle ink splatters and a single wisp of smoke rising from the top, creating a macabre memento mori aesthetic.",
    "aspect_ratio": "3:2",
    "safety_filter_level": "block_medium_and_above"
}

output = replicate.run(
    "black-forest-labs/flux-1.1-pro",
    input=input_data
)

print(output)
