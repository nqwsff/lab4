import json, math, os, random
from datetime import datetime
from colorama import Fore, init
import emoji, pendulum, pyfiglet, qrcode, requests
from rich import print as rprint
from slugify import slugify
from tabulate import tabulate
from faker import Faker

init(autoreset=True)

# 5 вбудованих
f_math = lambda a, b: math.hypot(a, b)
f_rand = lambda lst: random.choice(lst)
f_time = lambda: datetime.now().strftime("%H:%M:%S")
f_os = lambda: os.cpu_count()
f_json = lambda d: json.dumps(d, ensure_ascii=False)

# 10 зовнішніх
f_req = lambda u: requests.get(u, timeout=3).status_code
f_rich = lambda t: rprint(f"[bold cyan]{t}[/bold cyan]")
f_col = lambda t: Fore.GREEN + t
f_fake = lambda: Faker("uk_UA").name()
f_emo = lambda t: emoji.emojize(f":fire: {t}", language="alias")
f_fig = lambda t: pyfiglet.figlet_format(t, font="mini")
f_tab = lambda r: tabulate(r, tablefmt="plain")
f_qr = lambda d: "\n".join("".join("#" if c else " " for c in row) for row in qrcode.make(d).modules)
f_slug = lambda t: slugify(t)
f_pend = lambda: pendulum.now("Europe/Kyiv").to_date_string()


def main():
    print(f_fig("LAB 4"))
    print(f_col(f_emo("OK")))
    f_rich("Rich працює")
    print(f_time(), f_pend(), "CPU:", f_os(), "Hypot:", f_math(3, 4), "Pick:", f_rand(["A", "B"]))
    print("Slug:", f_slug("Привіт Світ"), "| Fake:", f_fake(), "| JSON:", f_json({"ok": 1}))
    try:
        print("HTTP:", f_req("https://httpbin.org/status/200"))
    except Exception as e:
        print("HTTP err:", e)
    print(f_tab([["in", 5], ["ext", 10]]))
    print(f_qr("lab4"))


if __name__ == "__main__":
    main()
