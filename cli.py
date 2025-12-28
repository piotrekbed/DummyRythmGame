import argparse
from pathlib import Path

def load_arguments():
    parser = argparse.ArgumentParser(
        description="Simple rythmic game"
    )
    parser.add_argument(
        "-m", "--music",
        required=True,
        help="Load soundtrack"
    )
    args = parser.parse_args()
    music_path=Path(args.music)
    if not music_path.exists():
        parser.error(f"Plik nie istnieje: {music_path}")
    
    return args
