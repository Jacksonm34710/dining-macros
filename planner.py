"""Do the math for the meal planner: servings, totals, and what is left.

Run fetch_menu.py first, because this file uses data/clean_menu.json.

Work through the steps in order. For each step:
1. Replace "pass" with your code.
2. Uncomment that step's lines in main().
3. Run the file and check the result before moving on.
"""

from fetch_menu import NUTRIENTS, OUTPUT_PATH, load_menu


# STEP 1
def scale_item(food, servings):
    """Return a new dictionary with the food's nutrients for that many servings."""
    # food is one dictionary from clean_menu.json. servings is a number, like 2.
    #
    # Make a new dictionary with "name", "portion", "station", and "servings".
    # Then loop through NUTRIENTS and add each one, multiplied by servings.
    # If a nutrient is None, keep it None. None * 2 raises a TypeError.
    #
    # Do not change food itself. The menu must keep its one-serving values.
    scaled = {
        "name": food["name"],
        "portion": food["portion"],
        "station": food["station"],
        "servings": servings,
    }
    for nutrient_name in NUTRIENTS:
        value = food[nutrient_name]
        if value is None:
            scaled[nutrient_name] = None
        else:
            scaled[nutrient_name] = value * servings
    return scaled


# STEP 2
def add_totals(foods):
    """Return a dictionary with the total of each nutrient."""
    # foods is a list of dictionaries returned by scale_item.
    #
    # Make an empty dictionary for the totals.
    # Outer loop: go through each name in NUTRIENTS. Start its total at 0.
    # Inner loop: go through each food and add its value, skipping None.
    # After the inner loop, store the total in the dictionary.
    totals = {}
    for nutrient_name in NUTRIENTS:
        total = 0
        for food in foods:
            value = food[nutrient_name]
            if value is not None:
                total += value
        totals[nutrient_name] = total
    return totals


# STEP 3
def get_remaining(targets, totals):
    """Return how much of each target is left."""
    # targets looks like {"Calories": 2200, "Protein (g)": 160}.
    # Users may not set a target for every nutrient, so loop through targets,
    # not NUTRIENTS.
    #
    # For each name: remaining = target - total.
    # A negative result means the user went over. Keep it negative.
    remaining = {}
    for name in targets:
        remaining[name] = targets[name] - totals[name]
    return remaining


def main():
    """Run the steps in order, using two foods from the saved menu."""
    print("Planner is running. Start with Step 1.")
    foods = load_menu(OUTPUT_PATH)

    # Step 1: should print 740.0 44.0, then 370.0
    # The 370.0 shows that the original food did not change.
    tostada = scale_item(foods[0], 2)
    print(tostada["Calories"], tostada["Protein (g)"])
    print(foods[0]["Calories"])

    # Step 2: should print 850.0 46.0
    rice = scale_item(foods[1], 1)
    totals = add_totals([tostada, rice])
    print(totals["Calories"], totals["Protein (g)"])

    # Step 3: should print {'Calories': 1350.0, 'Protein (g)': 114.0}
    targets = {"Calories": 2200, "Protein (g)": 160}
    print(get_remaining(targets, totals))


# Run main() only when this file is run directly, not when it is imported.
if __name__ == "__main__":
    main()
