import pygame
import numpy as np
def draw_waveform(screen, samples, offset):
    width, height = screen.get_size()
    center = height // 2

    samples_per_pixel = 200
    points = []

    for x in range(width):
        i = (offset + x * samples_per_pixel) % len(samples)
        segment = samples[i:i+samples_per_pixel]

        if len(segment) > 0:
            value = np.sqrt(np.mean(segment.astype(float)**2))
            y = center - value / 32768 * center
            points.append((x, int(y)))
            #if x%400==0:
            #  pygame.draw.circle(screen, (255, 0, 0), (x,int(y)-11), 10)
    if len(points) > 1:
        pygame.draw.lines(screen, (0, 255, 0), False, points, 2)
