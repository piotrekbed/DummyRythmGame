import pygame

def draw_waveform(screen, samples, offset):
    width, height = screen.get_size()
    center = height // 2

    points = []
    for x in range(width):
        i = offset + x * 200
        if i < len(samples):
            y = center + samples[i] / 32768 * center
            points.append((x, int(y)))

    if len(points) > 1:
        pygame.draw.lines(screen, (0, 255, 0), False, points, 2)