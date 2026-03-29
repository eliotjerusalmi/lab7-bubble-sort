import random
import sys
import pygame

# Window settings
WIDTH = 1000
HEIGHT = 600
FPS = 60

# Colors
BACKGROUND = (20, 20, 20)
BAR_COLOR = (0, 200, 255)
COMPARE_COLOR = (255, 215, 0)
SORTED_COLOR = (0, 220, 120)
TEXT_COLOR = (240, 240, 240)

# Array settings
ARRAY_SIZE = 40
MIN_VALUE = 10
MAX_VALUE = 500
DELAY_MS = 40


def draw_array(screen, font, arr, comparing_indices=None, sorted_indices=None, pass_num=0, total_passes=0):
    if comparing_indices is None:
        comparing_indices = set()
    if sorted_indices is None:
        sorted_indices = set()

    screen.fill(BACKGROUND)

    bar_width = WIDTH // len(arr)
    max_height = max(arr)

    for i, value in enumerate(arr):
        x = i * bar_width
        bar_height = int((value / max_height) * (HEIGHT - 100))
        y = HEIGHT - bar_height - 40

        color = BAR_COLOR
        if i in sorted_indices:
            color = SORTED_COLOR
        elif i in comparing_indices:
            color = COMPARE_COLOR

        pygame.draw.rect(screen, color, (x + 2, y, bar_width - 4, bar_height))

    title = font.render("Bubble Sort Visualization (Pygame)", True, TEXT_COLOR)
    info = font.render(f"Pass: {pass_num}/{total_passes}", True, TEXT_COLOR)
    instruction = font.render("Press R to restart | Press ESC or close window to quit", True, TEXT_COLOR)

    screen.blit(title, (20, 10))
    screen.blit(info, (20, 40))
    screen.blit(instruction, (20, HEIGHT - 30))

    pygame.display.flip()


def handle_quit_events():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            pygame.quit()
            sys.exit()


def bubble_sort_visualized(screen, font, arr):
    n = len(arr)
    sorted_indices = set()
    total_passes = n
    pass_num = 0

    for i in range(n):
        swapped = False
        pass_num += 1

        for j in range(0, n - i - 1):
            handle_quit_events()

            sorted_indices = set(range(n - i, n))
            draw_array(
                screen,
                font,
                arr,
                comparing_indices={j, j + 1},
                sorted_indices=sorted_indices,
                pass_num=pass_num,
                total_passes=total_passes,
            )
            pygame.time.delay(DELAY_MS)

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

                draw_array(
                    screen,
                    font,
                    arr,
                    comparing_indices={j, j + 1},
                    sorted_indices=sorted_indices,
                    pass_num=pass_num,
                    total_passes=total_passes,
                )
                pygame.time.delay(DELAY_MS)

        if not swapped:
            break

    sorted_indices = set(range(n))
    draw_array(
        screen,
        font,
        arr,
        comparing_indices=set(),
        sorted_indices=sorted_indices,
        pass_num=pass_num,
        total_passes=pass_num,
    )


def generate_array():
    return [random.randint(MIN_VALUE, MAX_VALUE) for _ in range(ARRAY_SIZE)]


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Bubble Sort Visualization")
    font = pygame.font.SysFont("arial", 24)
    clock = pygame.time.Clock()

    arr = generate_array()
    bubble_sort_visualized(screen, font, arr)

    while True:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                if event.key == pygame.K_r:
                    arr = generate_array()
                    bubble_sort_visualized(screen, font, arr)


if __name__ == "__main__":
    main()