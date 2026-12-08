"""Helpers over `uiautomator dump` XML of the RustDesk Flutter app.

  ui.py list <xml>                    one line per node, for the logs
  ui.py find <xml> <regex>            center "x y" of the first node whose text/desc matches
  ui.py bottom <xml> <index>          center of the index-th button of the remote page's bottom bar
  ui.py edit <xml> [<index>]          center of the index-th EditText
  ui.py vd <xml>                      "count plus_x plus_y" of the Virtual display dialog's "- n +" row
"""
import re
import sys
import xml.etree.ElementTree as ET


def nodes(path):
    out = []
    for n in ET.parse(path).iter("node"):
        m = re.match(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]", n.get("bounds", ""))
        if not m:
            continue
        x0, y0, x1, y1 = map(int, m.groups())
        out.append({
            "text": n.get("text", ""),
            "desc": n.get("content-desc", ""),
            "cls": n.get("class", ""),
            "click": n.get("clickable") == "true",
            "enabled": n.get("enabled") == "true",
            "b": (x0, y0, x1, y1),
        })
    return out


def label(n):
    return (n["text"] or n["desc"]).strip()


def center(n):
    x0, y0, x1, y1 = n["b"]
    return (x0 + x1) // 2, (y0 + y1) // 2


def main():
    cmd, path = sys.argv[1], sys.argv[2]
    ns = nodes(path)
    if cmd == "list":
        for n in ns:
            print(f'{n["b"]} click={int(n["click"])} en={int(n["enabled"])} {n["cls"].split(".")[-1]} '
                  f'"{label(n)}"')
        return 0
    if cmd == "find":
        rx = re.compile(sys.argv[3], re.S)
        for n in ns:
            if rx.search(n["text"]) or rx.search(n["desc"]):
                print(*center(n))
                return 0
        return 1
    if cmd == "edit":
        idx = int(sys.argv[3]) if len(sys.argv) > 3 else 0
        eds = [n for n in ns if n["cls"].endswith("EditText")]
        if len(eds) > idx:
            print(*center(eds[idx]))
            return 0
        return 1
    if cmd == "bottom":
        idx = int(sys.argv[3])
        screen_h = max(n["b"][3] for n in ns)
        bar = [n for n in ns if n["click"] and n["b"][1] > screen_h * 0.82 and not label(n)]
        bar.sort(key=lambda n: n["b"][0])
        if len(bar) > idx:
            print(*center(bar[idx]))
            return 0
        return 1
    if cmd == "vd":
        # The dialog row is TextButton(-), Text(count), TextButton(+): the count is a lone digit
        # and "+" is the nearest node to its right on the same line.
        for n in ns:
            if re.fullmatch(r"[0-4]", label(n)):
                cx, cy = center(n)
                right = [m for m in ns if m is not n and m["b"][0] >= n["b"][2] - 2
                         and m["b"][1] <= cy <= m["b"][3] and not label(m)]
                right.sort(key=lambda m: m["b"][0])
                if right:
                    px, py = center(right[0])
                    print(label(n), px, py, int(right[0]["enabled"]))
                    return 0
        return 1
    return 2


if __name__ == "__main__":
    sys.exit(main())
