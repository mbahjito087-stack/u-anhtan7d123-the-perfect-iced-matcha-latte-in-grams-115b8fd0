#!/usr/bin/env python3
"""Write the iced matcha latte recipe entry (1-500 chars)."""
import os

TEXT = """Iced Matcha Latte \u2014 4:50:160

4g ceremonial matcha
50g water, 75\u00b0C
160g cold whole milk
10g sugar
90g ice

1. Sift matcha into a bowl. Whisk with 15g water to a smooth paste.
2. Add the other 35g water; whisk fast in a W for 20 seconds, until glossy.
3. Stir sugar into milk; pour over ice in a glass.
4. Pour matcha slowly over a spoon onto the ice, so it layers. Stir to drink.

Tip: Keep water at 75\u00b0C, never boiling \u2014 hotter water makes matcha bitter and dull.
"""


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
