# Weather Search Web Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a local web page where a user enters a location, fetches today's hourly Open-Meteo temperature forecast, and sees a Matplotlib graph in the page.

**Architecture:** Keep weather API and plotting logic in `weather_temperature_plot.py`. Add a small Flask app in `app.py` that serves the page and a JSON endpoint. The browser submits a location, receives location metadata plus a base64 PNG graph, and renders it without a page reload.

**Tech Stack:** Python, Flask, Matplotlib, Open-Meteo Forecast API, Open-Meteo Geocoding API, vanilla HTML/CSS/JavaScript.

---

### Task 1: Weather Helpers

**Files:**
- Modify: `weather_temperature_plot.py`
- Test: `test_weather_temperature_plot.py`

- [ ] Add tests for geocoding URL generation, first-result selection, and PNG bytes generation.
- [ ] Run `uv run --with matplotlib python -m unittest test_weather_temperature_plot.py` and verify the new tests fail before implementation.
- [ ] Implement `build_geocoding_url`, `parse_location_result`, `plot_temperature_png`, and `format_location_label`.
- [ ] Run the same test command and verify it passes.

### Task 2: Flask App API

**Files:**
- Create: `app.py`
- Create: `test_app.py`

- [ ] Add Flask tests for the index page, missing location validation, and successful weather API JSON using mocked helper functions.
- [ ] Run `uv run --with flask --with matplotlib python -m unittest test_app.py` and verify it fails before implementation.
- [ ] Implement `create_app`, `/`, and `/api/weather`.
- [ ] Run app tests and verify they pass.

### Task 3: Web Page Assets

**Files:**
- Create: `templates/index.html`
- Create: `static/styles.css`

- [ ] Add a search form, loading state, error state, summary area, and graph image area.
- [ ] Use JavaScript `fetch('/api/weather?location=...')` to update the graph.
- [ ] Keep visual style focused and readable for repeated weather lookups.

### Task 4: End-to-End Verification

**Files:**
- Verify: all files above

- [ ] Run all unit tests with Flask and Matplotlib installed through `uv`.
- [ ] Start the Flask server with `uv run --with flask --with matplotlib python app.py`.
- [ ] Confirm the local URL responds and provide it to the user.
