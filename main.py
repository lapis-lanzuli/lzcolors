import colorsys, time, sys, random, string


def truecolor(string, color: tuple[int, int, int]) -> str:
    processed = str(string)
    r, g, b = color
    return f"\033[38;2;{r};{g};{b}m{processed}\033[39m"


print("color type? ([n]ormal, [d]esaturated)")

ct = input("> ").strip().lower()

if ct not in ["n", "d"]:
    print("invalid color type, exiting")
    sys.exit(1)

print("color value? (integer, 0-100)")

cv = input("> ").strip().lower()

try:
    cv = int(cv)
except ValueError:
    print("invalid integer, exiting")
    sys.exit(1)

if cv < 0 or cv > 100:
    print("integer not in range 1-100, exiting")
    sys.exit(1)

cs = 100 if ct == "n" else 50
chsl = (272, cs, cv)

import colorsys


def hsl_to_rgb(hsl):
    h, s, l = hsl
    r, g, b = colorsys.hls_to_rgb(h / 360, l / 100, s / 100)

    return tuple(round(c * 255) for c in (r, g, b))


def hsl_to_hex(hsl):
    return "#{:02x}{:02x}{:02x}".format(*hsl_to_rgb(hsl))


crgb = hsl_to_rgb(chsl)
chex = hsl_to_hex(chsl)
ctest = truecolor("█" * 5, crgb)

print()
print(ctest)
print(ctest)
print(ctest)
print()

print(f"color name: 272{ct}{cv}")
print(f"hsl({chsl[0]}, {chsl[1]}%, {chsl[2]}%)")
print(f"rgb{crgb}")
print(f"{chex}")
