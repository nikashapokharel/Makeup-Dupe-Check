# Makeup-Dupe-Check

Check whether a new makeup shade is too similar to one you already own.

## Features
- Compares shades using CIEDE2000 color difference
- Finds the closest shade in your stash
- Answers "near dupe", "similar" or "different"

## Setup
```bash
git clone https://github.com/nikashapokharel/Makeup-Dupe-Check
cd Makeup-Dupe-Check
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage
Create `my_stash.txt` with one hex code per line, then run:

```bash
python -m dupe_check "#C4627A"
# Closest you own: #D06751 (different)
```

## Tests
```bash
python -m pytest
```

## Limitations
Lighting and cameras change how shades look, and the verdict cutoffs are rough estimates.

## Next
- Pick colors from a swatch photo
- A web app that works on a phone