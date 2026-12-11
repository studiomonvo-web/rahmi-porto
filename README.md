# Rahmi Vina Shafira â€” Portfolio

Unity Gameplay Programmer in Bandung, Indonesia (UTC+7). Open to remote
gameplay roles and contract work. The site leads with PRAHARA, a 3D action RPG,
then three case studies: PRAHARA, Alien Tag (shipped VR) and GEO NUA.

Static site, no build step. Open `index.html` or serve the folder with any
static file server.

## Sections

- **Selected work** â€” PRAHARA (combat, parry/i-frames, boss behaviour trees),
  Alien Tag (Meta Quest / SteamVR, shipped 2024), GEO NUA (technical lead,
  LPDP/Kemendikbud)
- **Also built** â€” Lectra, VR Chemistry Lab, Puzzlefun and earlier prototypes
- **3D animation** â€” Blender character/scene clips
- **2D character animation** â€” 36 front-view poses across five characters
  (boy Raka Ã—16, cat Milo / rabbit Lala / bear Bobo / fox Riko Ã—5 each), with
  character filter and click-to-enlarge. Rebuilt with `tools/rebuild-2d.py`
  (Pillow)
- **Experience / About** â€” gameplay-focused career history, skills and UPI
  collaboration
- **Contact** â€” email, GitHub (studiomonvo-web) and rÃ©sumÃ© download

## Media

- `media/prahara.jpg` â€” hero background
- `media/prahara-poster.jpg` â€” PRAHARA case-study key art
- `media/alien-tag.jpg` â€” Alien Tag store screenshot
- `media/map.jpg` â€” GEO NUA level map
- `media/Rahmi-Vina-Shafira-Resume.pdf` â€” public rÃ©sumÃ© (no phone number)

PRAHARA gameplay capture is not included yet. When a 60â€“90 second clip is
available, drop it at `media/prahara.mp4` and swap the PRAHARA case-study
`<img>` for a `<video>` with `poster="media/prahara-poster.jpg"`.

## RÃ©sumÃ©

`resume.html` is the printable source. To regenerate the PDF with Edge:

```powershell
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" `
  --headless=new --disable-gpu --no-pdf-header-footer `
  --print-to-pdf="media\Rahmi-Vina-Shafira-Resume.pdf" `
  "file:///.../resume.html"
```

## Git

Remote: `https://github.com/studiomonvo-web/rahmi-porto`

