# Round Socials – Brand Content Calendar

Monthly content planning for the brands managed by the team: research, calendars, tile mock-ups and the shared planning page.

## What is here

| Path | What it is |
|---|---|
| `Content_Planning_Dec_2026.xlsx` | The planning workbook: brands, competitors, findings, and one posts tab and one stories tab per account per month |
| `grids/index.html` | The planning page as a stand-alone file: month selector, profile-grid view and calendar view |
| `grids/content-grids.html` | The same page in the form published to Claude, where status, owners and comments are live |
| `grids/<brand>/` | Web-size tile mock-ups used by the page |
| `<brand>-tiles/` | Full-size 1080x1350 tile mock-ups and the script that makes them |
| `build_grid.py`, `grid_template.html` | Builds the page from the workbook |
| `brandlib.py`, `*_calendar.py`, `to_december.py` | Scripts that wrote the calendars into the workbook |

## Adding a month

1. Add tabs named `<Brand> <Mon> posts` and `<Brand> <Mon> stories` to the workbook (for example `Aurique Jan posts`), with the same columns as December.
2. Put that month's tile images in `grids/<brand>-YYYY-MM/` as `01.jpg` to `20.jpg`.
3. Run `uv run --with openpyxl python build_grid.py`. The month appears in the page's month selector.

## Notes

- Status, owner, due date and comments are stored by the Claude page, not in this repository.
- Tile scripts read the original client footage from local folders that are not part of this repository.
