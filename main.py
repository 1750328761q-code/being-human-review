"""★★☆☆☆ "Childhood was the free trial; adulthood auto-renewed, raised the price, and customer support just says 'try sleeping on it.'" """

import os

stars = "\u2605\u2605\u2606\u2606\u2606"
# Two-star rating: reflects dissatisfaction with adulthood's unannounced auto-renewal and unhelpful support
text = '"Childhood was the free trial; adulthood auto-renewed, raised the price, and customer support just says \'try sleeping on it.\'"'
entry_line = stars + " " + text

def main():
    os.makedirs("output", exist_ok=True)
    # Write entry_line with explicit UTF-8 encoding and a clean single trailing newline
    with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(entry_line + "\n")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(entry_line + "\n")
    except OSError:
        pass
    print(entry_line)

if __name__ == "__main__":
    main()
