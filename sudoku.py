import pygame


WINDOW_SIZE = 600
GRID_SIZE = 540
CELL_SIZE = GRID_SIZE // 9
MARGIN = (WINDOW_SIZE - GRID_SIZE) // 2


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
    pygame.display.set_caption("Sudoku")
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((255, 255, 255))
        for index in range(10):
            position = MARGIN + index * CELL_SIZE
            width = 4 if index % 3 == 0 else 1
            pygame.draw.line(
                screen,
                (40, 40, 40),
                (position, MARGIN),
                (position, MARGIN + GRID_SIZE),
                width,
            )
            pygame.draw.line(
                screen,
                (40, 40, 40),
                (MARGIN, position),
                (MARGIN + GRID_SIZE, position),
                width,
            )

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()


if __name__ == "__main__":
    main()
