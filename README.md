# Space Invaders

Ett klassiskt Space Invaders-spel skapat i Python med Pygame.

## Installation

Installera pygame:
```bash
pip install -r requirements.txt
```

## Hur man spelar

Kör spelet:
```bash
python space_invaders.py
```

### Kontroller
- **Piltangenter vänster/höger**: Flytta rymdskeppet
- **Mellanslag**: Skjut (kan skjuta flera skott samtidigt)
- **R**: Starta om efter game over

### Mål
- Skjut ner alla aliens
- Hindra aliens från att nå botten av skärmen
- Få så många poäng som möjligt

## Features
- Flera skott samtidigt
- Rörliga aliens som går ner och byter riktning vid kanterna
- Poängsystem
- Game over när aliens når spelarens position
- Sprites som liknar originalet Space Invaders
