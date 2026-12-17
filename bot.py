import html, os, re, sys, urllib.parse, urllib.request

PAGE_URL = "https://egy.voxcinemas.com/movies/avengers-doomsday-infinity-vision"  # رابط صفحة الحجز
MOVIE_NAME = "Avengers: Doomsday (Infinity Vision)" 

def notify(message):
    url = f"https://api.telegram.org/bot{os.environ['BOT_TOKEN']}/sendMessage"
    data = urllib.parse.urlencode({"chat_id": os.environ["CHAT_ID"], "text": message})
    urllib.request.urlopen(url, data=data.encode(), timeout=30).close()


if os.environ.get("TEST") == "true":
    notify("البوت شغال ✅")
    sys.exit()

request = urllib.request.Request(PAGE_URL, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(request, timeout=30) as response:
    page = response.read().decode("utf-8", errors="replace")
page = re.sub(r"(?is)<(script|style).*?</\1>", " ", page)
page = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", page)).split())

if MOVIE_NAME.casefold() in page.casefold():
    notify(f"🎬 {MOVIE_NAME} ظهر على الموقع، الحق احجز:\n{PAGE_URL}")
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        output.write("found=true\n")
else:
    print("لسه")
