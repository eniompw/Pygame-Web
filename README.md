# Pygame-Web

A minimal template and example for running Pygame applications seamlessly in the web browser using WebAssembly and [pygbag](https://pygame-web.github.io/).

## Overview

This project builds upon the foundations laid out in [eniompw/PyGame](https://github.com/eniompw/PyGame).

This repository demonstrates how to properly structure a Pygame project so it can be played both as a standard desktop application and within a web browser without locking up the page.

The key to preventing browser freezes is structuring your main entry point and game loop as an asynchronous coroutine using Python's `asyncio` library. Because the browser's JavaScript environment is single-threaded, using `await asyncio.sleep(0)` allows the browser time to process internal events and render frames correctly.

## Requirements

- Python 3.x
- Pygame
- Pygbag (for WebAssembly/browser support)

```bash
pip install pygame pygbag
```

## How to Play

### 🖥️ Desktop Player
Run the game locally like any standard Python script:
```bash
python main.py
```

### 🌐 Web Browser (WASM)
To compile and launch the application locally in your web browser:

1. Build the web package:
```bash
python -m pygbag --build .
```

2. Start a local HTTP server inside the build directory:
```bash
cd build/web && python -m http.server 8080
```
Open `http://localhost:8080` in your web browser. 

*Note: If testing remotely via GitHub Codespaces, you must ensure your forwarded port is set to **Public** in the IDE's Ports tab to avoid fetching/CORS issues.*

## Deployment
For permanent hosting (such as GitHub Pages or Vercel), simply generate the package using `pygbag --build .` and deploy the entire contents of the `build/web` directory as static files.

## Examples

- [Vibe-Tetris-Pygame-Web](https://github.com/eniompw/Vibe-Tetris-Pygame-Web) - An example of a game using this template.