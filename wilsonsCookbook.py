import json

from bs4 import BeautifulSoup

COMMON_INGREDIENTS = [
    "corn",
    "olives",
    "celery",
    "ginger",
    "pork",
    "kidneys",
    "water-cress",
    "butter",
    "asparagus",
    "milk",
    "flour",
    "salt",
    "sugar",
    "paprika",
    "parsley",
    "eggs",
    "egg",
    "yeast",
    "cream",
    "molasses",
    "rice",
    "stock",
    "onion",
    "carrot",
    "peas",
    "water",
    "oil",
    "herb",
    "herbs",
    "beef",
    "chicken",
    "jelly",
    "cucumber",
    "potato",
    "potatoes",
    "ham",
    "pepper",
    "oats",
    "tomato",
    "chicken",
    "mushroom",
    "mushrooms",
    "bread",
    "cayenne",
    "cheese",
]


def find_ingredients(instructions):
    found = set()
    for i in instructions:
        instr_lower = i.lower()
        for ingredient in COMMON_INGREDIENTS:
            if ingredient in instr_lower:
                found.add(ingredient)
    return list(found)


with open(
    "./data/CookBook.html",
    "r",
    encoding="utf-8",
) as f:
    soup = BeautifulSoup(f, "lxml")

recipes = []

current = None

for tag in soup.find_all(["h5", "p", "div"]):
    if tag.name == "h5":
        if current:
            recipes.append(current)

        current = {
            "title": tag.get_text(strip=True),
            "ingredients": [],
            "instructions": [],
        }
    elif current:
        if tag.name == "div" and "poem" in tag.get("class", []):
            for p in tag.find_all("p"):
                current["ingredients"].append(p.get_text(strip=True))
        elif tag.name == "p":
            text = tag.get_text(strip=True)

            if text:
                current["instructions"].append(text)

if current:
    recipes.append(current)

for r in recipes:
    if not r["ingredients"]:  # empty ingredients
        r["ingredients"] = find_ingredients(r["instructions"])

with open("./logs/wilsonsCookbook.json", "w", encoding="utf-8") as f:
    json.dump(recipes, f, ensure_ascii=False, indent=2)

# for r in range(0, len(recipes)):
#     print(f"TITLE::::::: {recipes[r]['title']}")
#     print(f"INGREDIENTS::::::: {recipes[r]['ingredients']}")
#     print(f"INSTRUCTIONS::::::: {recipes[r]['instructions']}")
