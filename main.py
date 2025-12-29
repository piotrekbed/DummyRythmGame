import pygame
import wave
import numpy as np

from cli import load_arguments
from audio import init_audio
from visual import draw_waveform

def main():
    args = load_arguments()

    pygame.init()
    screen = pygame.display.set_mode((800, 400))
    clock = pygame.time.Clock()

    start_time = init_audio(args.music)

    # wczytaj audio do analizy
    wf = wave.open(args.music, "rb")
    samples = np.frombuffer(
        wf.readframes(wf.getnframes()),
        dtype=np.int16
    )

    sample_rate = wf.getframerate()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        elapsed = pygame.time.get_ticks() / 1000
        offset = int(elapsed * sample_rate)  % len(samples)

        screen.fill((0, 0, 0))
        draw_waveform(screen, samples, offset)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()