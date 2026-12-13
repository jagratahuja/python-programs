# Program G202 (Save the Balloon)

## Description

Control a balloon with the mouse and avoid flying and ground obstacles.

## Project Components

- Configure the balloon, obstacles and scene.
- Draw the scene and handle mouse input.
- Animate the bird.
- Update positions and check collisions.

## Concepts Practiced

- Pygame Zero
- Mouse events
- Movement
- Collisions

## Dependencies

- Python packages `pgzero`.
- Use the project folder as the working directory and start it with `python Code.py`. Put authorized sprite files in `images/` with the expected names.

## Supporting Files

- Supply authorized copies of background.png, balloon.png, bird-up.png, bird-down.png, house.png and tree.png under images/. The local graphics had no verified redistribution terms.

## Known Limitations

- The boundary game-over flag can be cleared by the collision branch, and tree movement reuses the house position. These behaviors were preserved.
