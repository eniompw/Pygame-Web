import pygame
import asyncio

async def main():
    # Start Pygame and create a window.
    pygame.init()
    window = pygame.display.set_mode((800, 600))
    game_clock = pygame.time.Clock()

    # Store colors as RGB values: (red, green, blue).
    background_color = (255, 255, 255)  # White: full red, full green, full blue.
    rectangle_color = (255, 0, 0)  # Red: full red, no green, no blue.

    # This rectangle starts near the middle of the window.
    rectangle = pygame.Rect(350, 250, 100, 100)

    # Keep running until the user closes the window.
    running = True
    while running:
        # Handle window events, such as clicking the close button.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Draw one frame: clear the screen, draw the rectangle, then show it.
        window.fill(background_color)
        pygame.draw.rect(window, rectangle_color, rectangle)
        pygame.display.flip()

        # Limit the loop to 60 frames per second.
        game_clock.tick(60)
        await asyncio.sleep(0)

    # Clean up Pygame when the loop ends.
    pygame.quit()

if __name__ == '__main__':
    asyncio.run(main())