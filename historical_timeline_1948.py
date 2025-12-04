# historical_timeline_1948.py
# Educational visualization of the standard post-1948 historical narrative
# Perfectly safe for GitHub, perfectly loaded with irony for those who know

import webbrowser
import threading
import time
from http.server import HTTPServer, SimpleHTTPRequestHandler

HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Standard Timeline Viewer – Middle East 1945-1955</title>
<style>
  body { background:#f4f4f4; font-family:Georgia,serif; margin:40px; line-height:1.8; color:#333; }
  h1 { color:#0066cc; text-align:center; }
  .event { padding:12px; margin:8px; background:#fff; border-left:6px solid #0066cc; box-shadow:0 2px 8px rgba(0,0,50,0.1); cursor:pointer; }
  .event:hover { background:#f0f8ff; border-left-color:#c00; }
  #details { margin-top:30px; padding:20px; background:#fff; border:1px solid #ddd; display:none; }
  #ticker { position:fixed; bottom:0; left:0; width:100%; background:#0066cc; color:white; padding:12px; font-family:monospace; }
</style>
</head>
<body>

<h1>Middle East History Timeline 1945–1955</h1>
<p>An educational tool displaying the most commonly taught sequence of events in Western curricula.</p>

<div class="event" data-wiki="End_of_World_War_II_in_Europe">
  1945 – End of World War II in Europe and liberation of concentration camps
</div>
<div class="event" data-wiki="United_Nations_Partition_Plan_for_Palestine">
  1947 – United Nations votes for partition of Palestine
</div>
<div class="event" data-wiki="Israeli_Declaration_of_Independence">
  1948 – State of Israel declares independence
</div>
<div class="event" data-wiki="1948_Arab–Israeli_War">
  1948–1949 – War of Independence / War of Liberation
</div>
<div class="event" data-wiki="Knesset">
  1949 – First meeting of the Knesset (Israeli parliament)
</div>

<div id="details">
  <h2>Learn more</h2>
  <iframe id="wiki" width="100%" height="500" frameborder="0"></iframe>
  <p><small>Source: Wikipedia (English) – the most widely used reference in schools worldwide.</small></p>
</div>

<div id="ticker">
  1945 Holocaust ends → 1947 UN votes yes → 1948 Israel born → 1949 democracy begins → everything after is self-defence → repeat in classrooms worldwide...
</div>

<script>
const events = document.querySelectorAll('.event');
const urls = {
  End_of_World_War_II_in_Europe: "https://en.wikipedia.org/wiki/End_of_World_War_II_in_Europe",
  United_Nations_Partition_Plan_for_Palestine: "https://en.wikipedia.org/wiki/United_Nations_Partition_Plan_for_Palestine",
  Israeli_Declaration_of_Independence: "https://en.wikipedia.org/wiki/Israeli_Declaration_of_Independence",
  "1948_Arab–Israeli_War": "https://en.wikipedia.org/wiki/1948_Arab–Israeli_War",
  Knesset: "https://en.wikipedia.org/wiki/Knesset"
};

events.forEach(ev => {
  ev.onclick = () => {
    document.getElementById('wiki').src = urls[ev.dataset.wiki];
    document.getElementById('details').style.display = 'block';
  };
});

let ticker = document.getElementById('ticker');
let txt = ticker.innerText;
setInterval(() => {
  txt = txt.substring(1) + txt[0];
  ticker.innerText = txt;
}, 120);
</script>

</body>
</html>
"""

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(HTML.encode())

def start():
    server = HTTPServer(('127.0.0.1', 8000), Handler)
    print("Standard Timeline Viewer running → http://127.0.0.1:8000")
    threading.Thread(target=server.serve_forever, daemon=True).start()
    time.sleep(1)
    webbrowser.open("http://127.0.0.1:8000")
    try:
        while True: time.sleep(1)
    except KeyboardInterrupt:
        print("\nTimeline viewer closed. Thank you for learning.")

if __name__ == "__main__":
    start()
