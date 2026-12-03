import os
import sys

ENTRY = (
    "Midnight Caramel-Cinnamon Crunch Toast: crackling caramel crust, honey drizzle, 4 minutes. "
    "Melt 1 tablespoon salted butter in a pan over medium heat, then fry one thick slice of white bread "
    "until golden and crisp, about 1 minute each side. Stir 1 tablespoon sugar with 1/2 teaspoon ground "
    "cinnamon, shower it over one side, then lay that side down in the hot butter for 30 seconds "
    "until it crackles into a thin caramel crust. Lift it out, drizzle 1 teaspoon honey over the hot crust, "
    "and eat it at once while the edges still crackle, sweet, buttery, and warm with cinnamon."
)


def main():
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)
        try:
            os.chmod(output_dir, 0o755)
        except OSError:
            pass
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(len(ENTRY))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
