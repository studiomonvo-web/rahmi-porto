# Rahmi Vina Shafira — Portfolio

Unity Gameplay Programmer in Bandung, Indonesia (UTC+7). Open to remote
gameplay roles and contract work. The site leads with PRAHARA, a 3D action RPG,
then three case studies: PRAHARA, Alien Tag (shipped VR) and GEO NUA.

Static site, no build step. Open `index.html` or serve the folder with any
static file server.

## Sections

- **Selected work** — PRAHARA (combat, parry/i-frames, boss behaviour trees),
  Alien Tag (Meta Quest / SteamVR, shipped 2024), GEO NUA (technical lead,
  LPDP/Kemendikbud)
- **Also built** — Lectra, VR Chemistry Lab, Puzzlefun and earlier prototypes
- **3D animation** — Blender character/scene clips
- **2D character animation** — 36 front-view poses across five characters
  (boy Raka ×16, cat Milo / rabbit Lala / bear Bobo / fox Riko ×5 each), with
  character filter and click-to-enlarge. Rebuilt with `tools/rebuild-2d.py`
  (Pillow)
- **Experience / About** — gameplay-focused career history, skills and UPI
  collaboration
- **Contact** — email, GitHub (studiomonvo-web) and resume download

## Media

- `media/prahara.jpg` — hero background
- `media/prahara-poster.jpg` — PRAHARA video poster
- `media/portal.mp4` — PRAHARA gameplay clip (40s, 960×440)
- `media/alien-tag.jpg` — Alien Tag store screenshot
- `media/map.jpg` — GEO NUA level map
- `media/Rahmi-Vina-Shafira-Resume.pdf` — public resume (no phone number)

PRAHARA gameplay currently uses `media/portal.mp4`. When a longer capture is
ready, drop it at `media/prahara.mp4` and update the `<source>` in the PRAHARA
case study.

## Resume

`resume.html` is the printable source. To regenerate the PDF with Edge:

```powershell
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" `
  --headless=new --disable-gpu --no-pdf-header-footer `
  --print-to-pdf="media\Rahmi-Vina-Shafira-Resume.pdf" `
  "file:///.../resume.html"
```

## Git

Remote: `https://github.com/studiomonvo-web/rahmi-porto`
