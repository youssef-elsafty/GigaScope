# GigaScope

[![tests](https://github.com/youssef-elsafty/GigaScope/actions/workflows/tests.yml/badge.svg)](https://github.com/youssef-elsafty/GigaScope/actions/workflows/tests.yml)

Explore huge space images in the browser, zooming from the full picture down to fine detail without downloading the whole file.

Built by a team for the **NASA International Space Apps Challenge 2025**. My part was the backend with Django and Django REST Framework.

**Live viewer:** https://youssef-elsafty.github.io/GigaScope/

[![Carina Nebula in the GigaScope viewer](docs/viewer.jpg)](https://youssef-elsafty.github.io/GigaScope/)

## How it works

1. `process_images.py` cuts each large image into a pyramid of small tiles (the Deep Zoom Image format).
2. `generate_data.py` lists the results in `data.json`.
3. The Django API returns that list at `/api/images/`.
4. OpenSeadragon loads only the tiles for the area on screen, so very large images stay fast.

## API

`GET /api/images/`

```json
[
    {
        "title": "Carina Nebula by ESO",
        "url": "deepzoom_output/Carina_Nebula_by_ESO.dzi"
    }
]
```

The API is read-only and accepts requests from any origin.

## Run it locally

The image tiles (about 260 MB) are stored with [Git LFS](https://git-lfs.com). Install it before cloning, otherwise the images stay empty.

```bash
git lfs install
git clone https://github.com/youssef-elsafty/GigaScope.git
cd GigaScope
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```

- API: http://127.0.0.1:8000/api/images/
- Test viewer: open `api_test.html` while the server is running

To try only the viewer, run `python -m http.server 8080` and open http://localhost:8080.

## Tests

```bash
python manage.py test
```

## Configuration

| Variable | Purpose | Default |
|---|---|---|
| `SECRET_KEY` | Django secret key | random on every start |
| `DEBUG` | Development mode; also serves the tiles | `True` |
| `ALLOWED_HOSTS` | Comma separated host names | `*` |

Set all three in production, and serve `deepzoom_output/` from a static host.

## Project structure

```
api/                 REST API and tests
dzi_project/         Django settings and URLs
deepzoom_output/     image tiles
process_images.py    image -> tiles
generate_data.py     tiles -> data.json
index.html           viewer
```

## Image credits

The images come from NASA, ESA, Hubble, Webb and ESO, as named in each title.
