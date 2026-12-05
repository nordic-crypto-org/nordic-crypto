# Nordic Crypto issue #9 — newsreel

Presenter: fictional anchor **Anders Fjell** (`anchor-v1.jpg`: grey-haired man, navy suit, teal tie, teal/gold studio).
Opens with "Good morning, I'm Anders Fjell, and this is Nordic Crypto." and an Anders Fjell lower third.
Signs off with "I'm Anders Fjell. See you next week."
Title card: **Nordic Crypto #9**. Sign-off card: **The Nordic Crypto team**.

Voice for this cut: edge-tts `nb-NO-FinnNeural` at `+22%` for the whole read (one voice).
Anders is on camera for the open, the headlines, every story, the close and the sign-off.
`newsletter/anchor_talkinghead.py` renders a full-head portrait from `anchor-v1.jpg` and that
voice (SadTalker: expression, blink and a small head move, Poisson-blended onto the studio
plate). It is not a mouth rectangle on a frozen still. `render.py` plays that clip. If the
clip is missing, or the face does not move, the build exits.

Brand: **Nordic Crypto**. Facts are only those in `newsletter/published/009/issue.html`.
Other outlets' logos only on that story's `Source:` chip, unchanged, at most 10% of the frame width.
Never on `thumbnail.png`, the title card, the intro or the outro.

```bash
python3 -m pip install -r requirements.txt
python3 tts.py
SADTALKER=/path/to/SadTalker python3 ../../../newsletter/anchor_talkinghead.py
python3 timeline.py
python3 audio.py --style news --timeline build/timeline.json --mix build/mix.wav
bash render_all.sh
bash concat.sh build/timeline.json build build/mix.wav build/nordic-crypto-9-newsreel.mp4
python3 render.py thumb
```
