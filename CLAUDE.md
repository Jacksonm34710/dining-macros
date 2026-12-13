# Dining Macros

Website for UF students that ranks dining hall items by protein per calorie
and builds meals with running macro totals. Version 1 has no login.

## Stack
Python and Streamlit. Menus saved as JSON in data/. Hosted on Streamlit Community Cloud.

## Files
- fetch_menu.py: pulls menus from the API and saves them to data/
- ranking.py: protein per calorie, filters, meal totals
- app.py: the Streamlit page
- tests/: tests for ranking.py

## Data source (confirmed Dec 13, 2026)
Dine on Campus JSON API at apiv4.dineoncampus.com, found in the browser Network tab.
- The Food Hall @ Gator Corner location ID: 62a8c2b8a9f13a0de3af64c4
- periods request: /locations/{location_id}/periods/?date=YYYY-MM-DD
  returns the meals (Breakfast, Lunch, Dinner) with IDs
- menu request: menu?date=YYYY-MM-DD&period={period_id}
  (paste the full URL from the Network tab here)
- JSON shape: period -> categories (stations) -> items -> nutrients
- Each nutrient is {name, value, uom, valueNumeric}. Find by name, not position.
- Some values have symbols ("2+") or are missing ("-"). Handle both.
- Dining halls are closed until 1/10/27, so develop against past dates like 2026-12-01.

## Decisions
- No accounts or stored user data in v1
- Plan in servings, using each item's listed portion
- Fetch each menu once per day and save it, never on page load
- Show a disclaimer: menu data can be wrong, not for allergy decisions
- Never commit API keys or secrets

## How to work with me
- I am a first-year computer engineering student and want to learn.
  Explain the reasoning before changing code.
- If you find a bug, point it out and explain why it breaks. Do not
  rewrite my code unless I ask.
- Plan before editing. Make small changes I can read in one sitting.
- Explain terms directly. No analogies. No em dashes.
- Keep it simple. Skip features I did not ask for.

## Status
Next step: write fetch_menu.py. Fetch one past date and one meal, then print
each item's name, portion, calories, and protein.