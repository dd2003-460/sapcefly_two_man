# Space Game - Relativistic Space Explorer

A 2-player cooperative space exploration game featuring realistic physics including special and general relativity.

## Features

- **Relativistic Physics**: Experience time dilation and Doppler shifts at high speeds
- **Black Holes & Neutron Stars**: Navigate strong gravitational fields with Schwarzschild metrics
- **Cooperative Gameplay**: Two players connected by a chain, requiring coordination
- **God Mode**: Build custom solar systems with terrain generation
- **Adaptive Physics**: Variable time stepping for accuracy and performance

## Installation

### Requirements
- Python 3.10+
- Windows/Linux/macOS

### Setup
```bash
# Clone or download the project
cd space_game

# Install dependencies
pip install -r requirements.txt

# Run the game
python main.py
```

## Controls

### Player 1
- **W**: Forward thrust
- **A/D**: Rotate left/right
- **Shift**: Boost (high fuel consumption)

### Player 2
- **↑**: Forward thrust
- **←/→**: Rotate left/right
- **Right Ctrl**: Boost

### Shared Controls
- **Mouse**: Rotate camera (hold left button)
- **Scroll**: Zoom in/out
- **Tab**: Toggle 3D starmap
- **F1**: Toggle cheat menu
- **Esc**: Pause menu
- **+/-**: Adjust time flow speed (0.1x to 2.0x)
- **\**: Reset time flow to normal speed

## Game Modes

### Survival Mode
- Randomly generated solar system
- Avoid collisions at high speeds (>0.9c)
- Don't cross black hole event horizons
- Fuel slowly regenerates near planets

### God Mode
- Place celestial bodies with left click
- Remove with right click
- Edit properties with property panel
- Generate planetary terrain
- Save/load custom systems

## Physics Details

### Special Relativity
- Lorentz factor affects momentum and energy
- Visual redshift/blueshift at high speeds
- Time dilation displayed in HUD

### General Relativity (Schwarzschild Metric)
- Used for black holes and neutron stars
- Gravitational time dilation
- Event horizon at r = 2GM/c²

### Time Flow Control (NEW v2.0)
- **Dynamic time scaling**: Adjust game speed from 0.1x to 2.0x
- **Controls**: +/- keys to adjust, \ to reset
- **Physics aware**: All calculations scale with time
- **Use cases**: Debugging, slow-motion practice, accelerated testing

### Recent Fixes (v2.0)
✅ Camera now follows player center dynamically  
✅ Physics stability improved (reduced Schwarzschild force limits)  
✅ Rendering distance increased (far plane: 50k units)  
✅ Time flow control system implemented

### Difficulty Settings
Adjustable death speed threshold:
- Easy: 0.1c
- Normal: 0.4c
- Hard: 0.9c

## Development

### Project Structure
```
space_game/
├── core/          # Game engine
├── physics/       # Relativity & gravity
├── entities/      # Players & celestials
├── world/         # Generation & sandbox
├── render/        # OpenGL rendering
├── ui/            # HUD & menus
└── utils/         # Math & constants
```

### Running Tests
```bash
pytest tests/
```

### Building Executable
```bash
pyinstaller main.spec
```

## License
MIT License

## Credits
Developed with AI assistance (Claude + GitHub Copilot)