"""Read a dining hall menu, keep the useful parts, and save them to data/.

Work through the steps in order. For each step:
1. Replace "pass" with your code.
2. Uncomment that step's lines in main().
3. Run the file and check the result before moving on.
"""

import json

MENU_PATH = "data/sample_menu.json"
OUTPUT_PATH = "data/clean_menu.json"

# These names must match the menu exactly.
NUTRIENTS = [
    "Calories",
    "Protein (g)",
    "Total Carbohydrates (g)",
    "Total Fat (g)",
    "Dietary Fiber (g)",
    "Sugar (g)",
    "Sodium (mg)",
]


# STEP 1
def load_menu(path):
    """Open the JSON file at path and return it as a dictionary."""
    # Use "with open(...)" and json.load.
    # Use return, not print, so other functions can use the menu.
    with open(path, encoding="utf-8") as file:
        menu = json.load(file)
    return menu


# STEP 2
def print_items(menu):
    """Print the name and portion of every item."""
    # The categories are in menu["period"]["categories"].
    # Outer loop: go through each category.
    # Inner loop: go through each item in that category's "items" list.
    # Check: 95 lines, and the first is "Beef Tostada 1 each".
    for category in menu["period"]["categories"]:
        for item in category["items"]:
            print(item["name"], item["portion"])


# STEP 3
def parse_number(text):
    """Turn nutrient text into a float, or None if the value is missing."""
    # "370"  -> 370.0
    # "460+" -> 460.0   (remove the "+" before using float)
    # "-"    -> None    (None means unknown, which is different from 0)
    if text == "-":
        return None
    cleaned = text.replace("+", "")
    return float(cleaned)


# STEP 4
def get_nutrient(item, name):
    """Return one nutrient from an item as a number, or None if not found."""
    # Loop through item["nutrients"]. Each nutrient is a dictionary.
    # When nutrient["name"] == name, pass its "valueNumeric" to parse_number
    # and return the result.
    # If the loop ends without a match, return None.
    #
    # Special case: when "value" starts with "less than", return 0.0.
    # The menu gives "less than 1 gram" a valueNumeric of "1", which is too high.
    for nutrient in item["nutrients"]:
        if nutrient["name"] == name:
            if nutrient["value"].startswith("less than"):
                return 0.0
            return parse_number(nutrient["valueNumeric"])
    return None


# STEP 5
def build_items(menu):
    """Return a list with one small dictionary per item."""
    # Start with an empty list. Use the same two loops as Step 2.
    # For each item, make a dictionary with these keys:
    #   "name", "portion", "station" (the category's name),
    #   and one key for each name in NUTRIENTS, filled using get_nutrient.
    # Append each dictionary to the list, then return the list after the loops.
    items = []
    for category in menu["period"]["categories"]:
        for item in category["items"]:
            food = {
                "name": item["name"],
                "portion": item["portion"],
                "station": category["name"],
            }
            for nutrient_name in NUTRIENTS:
                food[nutrient_name] = get_nutrient(item, nutrient_name)
            items.append(food)
    return items


# STEP 6
def save_items(items, path):
    """Save the list of items to a JSON file."""
    # Use "with open(...)" in write mode ("w") and json.dump.
    # Adding indent=2 to json.dump makes the file easier to read.
    with open(path, "w", encoding="utf-8") as file:
        json.dump(items, file, indent=2)


# STEP 7 (LATER): download menus from the site.
# Wait for permission from UF dining. The site blocks scripts right now.


def main():
    """Run the steps in order."""
    print("Framework is running. Start with Step 1.")

    # Step 1: should print Lunch
    menu = load_menu(MENU_PATH)
    print(menu["period"]["name"])

    # Step 2: should print 95 items
    # print_items(menu)

    # Step 3: should print 370.0 460.0 None
    print(parse_number("370"), parse_number("460+"), parse_number("-"))

    # Step 4: should print 22.0
    first_item = menu["period"]["categories"][0]["items"][0]
    print(get_nutrient(first_item, "Protein (g)"))

    # Step 5: should print 95, then the Beef Tostada dictionary
    items = build_items(menu)
    print(len(items))
    print(items[0])

    # Step 6: should create data/clean_menu.json
    save_items(items, OUTPUT_PATH)


# Run main() only when this file is run directly, not when it is imported.
if __name__ == "__main__":
    main()
