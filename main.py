"""Food List - a simple shopping list + recipe app (Kivy prototype).

Screens:
  menu          -> buttons to "Shopping List", "Recipes" and "Storage"
  shopping      -> current list; tap an item to remove it;
                   bottom buttons: "+ Ingredient", "+ Recipe" and
                   "Purchased" (moves the whole list into storage)
  storage       -> what you have at home; tap an item to remove it,
                   "+ Item" adds one by hand
  recipes       -> list of saved recipes (tap to edit) and a "New" button
  recipe_edit   -> recipe name + ingredients (with optional quantity), Save

Data is stored as JSON in the app's user_data_dir (works on desktop and Android).
"""

import json
import os

from kivy.app import App
from kivy.factory import Factory
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import ListProperty, StringProperty, NumericProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.screenmanager import ScreenManager, Screen, SlideTransition
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput


KV = """
#:import dp kivy.metrics.dp

<BigButton@Button>:
    size_hint_y: None
    height: dp(64)
    font_size: '20sp'

<ItemButton@Button>:
    size_hint_y: None
    height: dp(52)
    font_size: '18sp'
    halign: 'left'
    valign: 'middle'
    text_size: self.width - dp(24), None
    background_normal: ''
    background_color: 0.22, 0.24, 0.28, 1

<Header@Label>:
    size_hint_y: None
    height: dp(56)
    font_size: '24sp'
    bold: True

<MenuScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: dp(24)
        spacing: dp(16)
        Label:
            text: 'Food List'
            font_size: '36sp'
            bold: True
        BigButton:
            text: 'Shopping List'
            on_release: app.go('shopping')
        BigButton:
            text: 'Recipes'
            on_release: app.go('recipes')
        BigButton:
            text: 'Storage'
            on_release: app.go('storage')
        Widget:

<ShoppingScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: dp(12)
        spacing: dp(8)
        BoxLayout:
            size_hint_y: None
            height: dp(56)
            Button:
                text: '< Back'
                size_hint_x: None
                width: dp(90)
                on_release: app.go('menu', back=True)
            Header:
                text: 'Shopping List'
        Label:
            text: 'Tap an item to remove it'
            size_hint_y: None
            height: dp(24)
            color: 0.7, 0.7, 0.7, 1
        ScrollView:
            BoxLayout:
                id: items_box
                orientation: 'vertical'
                size_hint_y: None
                height: self.minimum_height
                spacing: dp(4)
        BoxLayout:
            size_hint_y: None
            height: dp(64)
            spacing: dp(8)
            BigButton:
                text: '+ Ingredient'
                on_release: root.open_add_item()
            BigButton:
                text: '+ Recipe'
                on_release: root.open_add_recipe()
        BigButton:
            id: purchased_btn
            text: 'Purchased'
            background_color: 0.3, 0.75, 0.4, 1
            on_release: root.purchase_all()

<StorageScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: dp(12)
        spacing: dp(8)
        BoxLayout:
            size_hint_y: None
            height: dp(56)
            Button:
                text: '< Back'
                size_hint_x: None
                width: dp(90)
                on_release: app.go('menu', back=True)
            Header:
                text: 'Storage'
        Label:
            text: 'Tap an item to remove it'
            size_hint_y: None
            height: dp(24)
            color: 0.7, 0.7, 0.7, 1
        ScrollView:
            BoxLayout:
                id: items_box
                orientation: 'vertical'
                size_hint_y: None
                height: self.minimum_height
                spacing: dp(4)
        BigButton:
            text: '+ Item'
            on_release: root.open_add_item()

<RecipesScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: dp(12)
        spacing: dp(8)
        BoxLayout:
            size_hint_y: None
            height: dp(56)
            Button:
                text: '< Back'
                size_hint_x: None
                width: dp(90)
                on_release: app.go('menu', back=True)
            Header:
                text: 'Recipes'
        Label:
            text: 'Tap a recipe to edit it'
            size_hint_y: None
            height: dp(24)
            color: 0.7, 0.7, 0.7, 1
        ScrollView:
            BoxLayout:
                id: recipes_box
                orientation: 'vertical'
                size_hint_y: None
                height: self.minimum_height
                spacing: dp(4)
        BigButton:
            text: 'New'
            on_release: root.new_recipe()

<RecipeEditScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: dp(12)
        spacing: dp(8)
        BoxLayout:
            size_hint_y: None
            height: dp(56)
            Button:
                text: '< Cancel'
                size_hint_x: None
                width: dp(100)
                on_release: app.go('recipes', back=True)
            Header:
                text: 'Edit Recipe' if root.recipe_index >= 0 else 'New Recipe'
        TextInput:
            id: name_input
            hint_text: 'Recipe name'
            multiline: False
            size_hint_y: None
            height: dp(48)
            font_size: '18sp'
        Label:
            text: 'Ingredients (tap one to remove it)'
            size_hint_y: None
            height: dp(28)
            color: 0.7, 0.7, 0.7, 1
        ScrollView:
            BoxLayout:
                id: ing_box
                orientation: 'vertical'
                size_hint_y: None
                height: self.minimum_height
                spacing: dp(4)
        BoxLayout:
            size_hint_y: None
            height: dp(48)
            spacing: dp(6)
            TextInput:
                id: ing_name
                hint_text: 'Ingredient'
                multiline: False
                font_size: '17sp'
                on_text_validate: root.add_ingredient()
            TextInput:
                id: ing_qty
                hint_text: 'Qty (optional)'
                multiline: False
                size_hint_x: 0.5
                font_size: '17sp'
                on_text_validate: root.add_ingredient()
            Button:
                text: 'Add'
                size_hint_x: None
                width: dp(70)
                on_release: root.add_ingredient()
        BoxLayout:
            size_hint_y: None
            height: dp(64)
            spacing: dp(8)
            BigButton:
                text: 'Delete'
                disabled: root.recipe_index < 0
                background_color: 0.8, 0.3, 0.3, 1
                size_hint_x: 0.4
                on_release: root.delete_recipe()
            BigButton:
                text: 'Save'
                on_release: root.save_recipe()
"""


def item_label(item):
    """Text for an ingredient/shopping entry: 'Carrots (3)' or 'Carrots'."""
    qty = (item.get("qty") or "").strip()
    return f"{item['name']}  ({qty})" if qty else item["name"]


def make_item_button(text, on_tap):
    """A full-width list entry; on_tap() runs when it is tapped."""
    btn = Factory.ItemButton(text=text)
    btn.bind(on_release=lambda *_: on_tap())
    return btn


class Storage:
    """Tiny JSON store: {'recipes': [...], 'shopping': [...], 'storage': [...]}"""

    def __init__(self, folder):
        self.path = os.path.join(folder, "food_list.json")
        self.data = {"recipes": [], "shopping": [], "storage": []}
        self.load()

    def load(self):
        if os.path.exists(self.path):
            try:
                with open(self.path, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                self.data["recipes"] = loaded.get("recipes", [])
                self.data["shopping"] = loaded.get("shopping", [])
                # Files saved before the Storage screen existed lack this key.
                self.data["storage"] = loaded.get("storage", [])
            except (OSError, ValueError):
                pass  # corrupt file: start fresh rather than crash

    def save(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        tmp = self.path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)
        os.replace(tmp, self.path)

    @property
    def recipes(self):
        return self.data["recipes"]

    @property
    def shopping(self):
        return self.data["shopping"]

    @property
    def storage(self):
        return self.data["storage"]

    def purchase_all(self):
        """Move everything on the shopping list into storage."""
        self.storage.extend(self.shopping)
        self.shopping.clear()
        self.save()


class MenuScreen(Screen):
    pass


class ItemListScreen(Screen):
    """A list of items: tap one to remove it, add more through a popup."""

    list_name = ""  # key in Storage.data
    empty_text = ""
    add_title = ""

    @property
    def items(self):
        return App.get_running_app().store.data[self.list_name]

    def on_pre_enter(self, *args):
        self.refresh()

    def refresh(self):
        box = self.ids.items_box
        box.clear_widgets()
        if not self.items:
            box.add_widget(Label(text=self.empty_text, size_hint_y=None,
                                 height=dp(52), color=(0.6, 0.6, 0.6, 1)))
        for i, item in enumerate(self.items):
            box.add_widget(make_item_button(item_label(item),
                                            lambda i=i: self.remove_item(i)))

    def remove_item(self, index):
        if 0 <= index < len(self.items):
            self.items.pop(index)
            App.get_running_app().store.save()
        self.refresh()

    def add_items(self, items):
        for it in items:
            self.items.append({"name": it["name"], "qty": it.get("qty", "")})
        App.get_running_app().store.save()
        self.refresh()

    def open_add_item(self):
        content = BoxLayout(orientation="vertical", spacing=dp(8), padding=dp(8))
        name = TextInput(hint_text="e.g. Carrots", multiline=False,
                         size_hint_y=None, height=dp(48), font_size="18sp")
        qty = TextInput(hint_text="Quantity (optional)", multiline=False,
                        size_hint_y=None, height=dp(48), font_size="18sp")
        buttons = BoxLayout(size_hint_y=None, height=dp(52), spacing=dp(8))
        cancel = Button(text="Cancel")
        add = Button(text="Add")
        buttons.add_widget(cancel)
        buttons.add_widget(add)
        content.add_widget(name)
        content.add_widget(qty)
        content.add_widget(buttons)
        popup = Popup(title=self.add_title, content=content,
                      size_hint=(0.9, None), height=dp(260), auto_dismiss=True)

        def do_add(*_):
            text = name.text.strip()
            if text:
                self.add_items([{"name": text, "qty": qty.text.strip()}])
                popup.dismiss()

        cancel.bind(on_release=popup.dismiss)
        add.bind(on_release=do_add)
        name.bind(on_text_validate=do_add)
        qty.bind(on_text_validate=do_add)
        popup.open()
        name.focus = True


class StorageScreen(ItemListScreen):
    list_name = "storage"
    empty_text = "Your storage is empty"
    add_title = "Add item to storage"


class ShoppingScreen(ItemListScreen):
    list_name = "shopping"
    empty_text = "Your list is empty"
    add_title = "Add ingredient"

    def refresh(self):
        super().refresh()
        self.ids.purchased_btn.disabled = not self.items

    def purchase_all(self):
        App.get_running_app().store.purchase_all()
        self.refresh()

    # --- "+ Recipe" popup ---
    def open_add_recipe(self):
        store = App.get_running_app().store
        content = BoxLayout(orientation="vertical", spacing=dp(8), padding=dp(8))
        scroll = ScrollView()
        box = BoxLayout(orientation="vertical", size_hint_y=None, spacing=dp(4))
        box.bind(minimum_height=box.setter("height"))
        scroll.add_widget(box)
        content.add_widget(scroll)
        cancel = Button(text="Cancel", size_hint_y=None, height=dp(52))
        content.add_widget(cancel)
        popup = Popup(title="Add all ingredients of a recipe", content=content,
                      size_hint=(0.9, 0.8))
        cancel.bind(on_release=popup.dismiss)

        if not store.recipes:
            box.add_widget(Label(text="No recipes yet.\nCreate one under Recipes.",
                                 size_hint_y=None, height=dp(80), halign="center"))
        for recipe in store.recipes:
            n = len(recipe.get("ingredients", []))

            def pick(recipe=recipe):
                self.add_items(recipe.get("ingredients", []))
                popup.dismiss()

            box.add_widget(make_item_button(
                f"{recipe['name']}  ({n} ingredient{'s' if n != 1 else ''})", pick))
        popup.open()


class RecipesScreen(Screen):
    def on_pre_enter(self, *args):
        self.refresh()

    def refresh(self):
        store = App.get_running_app().store
        box = self.ids.recipes_box
        box.clear_widgets()
        if not store.recipes:
            box.add_widget(Label(text="No recipes yet - tap New", size_hint_y=None,
                                 height=dp(52), color=(0.6, 0.6, 0.6, 1)))
        for i, recipe in enumerate(store.recipes):
            n = len(recipe.get("ingredients", []))
            box.add_widget(make_item_button(
                f"{recipe['name']}  ({n} ingredient{'s' if n != 1 else ''})",
                lambda i=i: self.edit_recipe(i)))

    def new_recipe(self):
        self.edit_recipe(-1)

    def edit_recipe(self, index):
        app = App.get_running_app()
        editor = app.sm.get_screen("recipe_edit")
        editor.load(index)
        app.go("recipe_edit")


class RecipeEditScreen(Screen):
    recipe_index = NumericProperty(-1)  # -1 = new recipe
    ingredients = ListProperty([])

    def load(self, index):
        store = App.get_running_app().store
        self.recipe_index = index
        if index >= 0:
            recipe = store.recipes[index]
            self.ids.name_input.text = recipe["name"]
            self.ingredients = [dict(it) for it in recipe.get("ingredients", [])]
        else:
            self.ids.name_input.text = ""
            self.ingredients = []
        self.ids.ing_name.text = ""
        self.ids.ing_qty.text = ""
        self.refresh()

    def refresh(self):
        box = self.ids.ing_box
        box.clear_widgets()
        if not self.ingredients:
            box.add_widget(Label(text="No ingredients yet", size_hint_y=None,
                                 height=dp(52), color=(0.6, 0.6, 0.6, 1)))
        for i, item in enumerate(self.ingredients):
            box.add_widget(make_item_button(item_label(item),
                                            lambda i=i: self.remove_ingredient(i)))

    def add_ingredient(self):
        name = self.ids.ing_name.text.strip()
        if not name:
            return
        self.ingredients.append({"name": name, "qty": self.ids.ing_qty.text.strip()})
        self.ids.ing_name.text = ""
        self.ids.ing_qty.text = ""
        self.refresh()
        self.ids.ing_name.focus = True

    def remove_ingredient(self, index):
        if 0 <= index < len(self.ingredients):
            self.ingredients.pop(index)
        self.refresh()

    def save_recipe(self):
        name = self.ids.name_input.text.strip()
        if not name:
            self.ids.name_input.hint_text = "Please enter a name first!"
            return
        # Also keep whatever is still typed in the ingredient field.
        if self.ids.ing_name.text.strip():
            self.add_ingredient()
        store = App.get_running_app().store
        recipe = {"name": name, "ingredients": list(self.ingredients)}
        if self.recipe_index >= 0:
            store.recipes[self.recipe_index] = recipe
        else:
            store.recipes.append(recipe)
        store.save()
        App.get_running_app().go("recipes", back=True)

    def delete_recipe(self):
        if self.recipe_index < 0:
            return
        store = App.get_running_app().store
        store.recipes.pop(self.recipe_index)
        store.save()
        App.get_running_app().go("recipes", back=True)


class FoodListApp(App):
    title = "Food List"

    def build(self):
        Builder.load_string(KV)
        self.store = Storage(self.user_data_dir)
        self.sm = ScreenManager()
        self.sm.add_widget(MenuScreen(name="menu"))
        self.sm.add_widget(ShoppingScreen(name="shopping"))
        self.sm.add_widget(StorageScreen(name="storage"))
        self.sm.add_widget(RecipesScreen(name="recipes"))
        self.sm.add_widget(RecipeEditScreen(name="recipe_edit"))
        from kivy.core.window import Window
        Window.bind(on_keyboard=self.on_key)
        return self.sm

    def go(self, name, back=False):
        self.sm.transition = SlideTransition(direction="right" if back else "left")
        self.sm.current = name

    def on_key(self, window, key, *args):
        # Android back button / Esc: go back instead of closing the app.
        if key == 27:
            current = self.sm.current
            if current == "recipe_edit":
                self.go("recipes", back=True)
                return True
            if current in ("shopping", "recipes", "storage"):
                self.go("menu", back=True)
                return True
        return False


if __name__ == "__main__":
    FoodListApp().run()
