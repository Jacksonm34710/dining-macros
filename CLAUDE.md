# Chomp Track

The site's name is Chomp Track. The repository and folder are still named
dining-macros. No logo yet: use the name as plain text.

Website for UF students that shows the day's dining hall menu and helps them
plan what to eat to hit their macro targets. Users enter targets, add foods with
servings, and see their totals and what is left. Ranking foods by protein per
calorie is an optional extra, not the main goal. Version 1 has no login.

## Stack
Python back end. HTML, CSS, and JavaScript front end. Menus saved as JSON in data/.
Not chosen yet: the Python web framework (Flask is likely) and the host.
A custom domain is planned. Streamlit is no longer the plan.

## Files
- fetch_menu.py: loads a raw menu, keeps the useful parts, saves them to data/
  (live download comes later, see Data source)
- planner.py: scale_item, add_totals, get_remaining
- ranking.py (optional, after the planner works): sort foods by protein per calorie
- app.py: the web server that sends pages and runs planner.py (not started)
- Front end files (not started): HTML, CSS, and JavaScript
- tests/: tests for planner.py, and ranking.py if it gets built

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
- The site blocks scripts (403 from Cloudflare). Do not disguise the script as a
  browser. Emailed dining@bsd.ufl.edu for permission on Dec 13, 2026, no reply yet.
- Until then, use menus saved by hand from the browser: data/sample_menu.json is
  Gator Corner, Lunch, 2026-12-01. Breakfast and Dinner still need to be saved.

## Decisions
- No accounts or stored user data in v1
- Users pick their own foods in v1. The program does not build a plan for them.
- Plan in servings, using each item's listed portion
- Track seven nutrients: calories, protein, carbs, fat, fiber, sugar, sodium
- Missing values are None, not 0. "less than 1 gram" counts as 0.
- Some foods have 0 calories, so ranking must not divide by 0
- Keep menu data out of Git until UF gives permission
- Start with Gator Corner. Broward comes later, using the same functions.
- Fetch each menu once per day and save it, never on page load
- Show a disclaimer: menu data can be wrong, not for allergy decisions
- Never commit API keys or secrets
- I write the Python: fetch_menu.py, planner.py, and the tests. Claude builds the
  front end and explains it in short sections. Start it after planner.py works.
- Keep the math in planner.py. The JavaScript only shows results and sends clicks.

## How to work with me
- I am a first-year computer engineering student and want to learn.
  Explain the reasoning before changing code.
- If you find a bug, point it out and explain why it breaks. Do not
  rewrite my code unless I ask.
- Plan before editing. Make small changes I can read in one sitting.
- Explain terms directly. No analogies. No em dashes.
- Keep it simple. Skip features I did not ask for.

## Status
Done: fetch_menu.py turns the saved lunch menu into data/clean_menu.json.
Next step: fill in the planner.py framework, starting with scale_item, which
multiplies a food's nutrients by the number of servings.