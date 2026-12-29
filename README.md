# Food List (prototype)

A Kivy shopping-list app with recipes.

- **Menu**: go to *Shopping List* or *Recipes*.
- **Recipes**: list of saved recipes. *New* creates one; tap a recipe to edit or delete it.
  In the editor, type an ingredient and an optional quantity, press *Add* (or Enter),
  tap an ingredient to remove it, then *Save* .
- **Shopping List**: tap an item to remove it. *+ Ingredient* adds a single item,
  *+ Recipe* adds all ingredients of a chosen recipe.
- Back button / Esc goes back a screen.

Data is saved to `food_list.json` in the app's `user_data_dir`.

## Run on desktop
    pip install kivy
    python main.py

## Build for Android
    buildozer android debug          # APK ends up in bin/
    buildozer android debug deploy run
