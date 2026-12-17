"""One continuous licensed recording per cut. Keep full recordings in the private local cache."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

SRC = Path(__file__).resolve().parent
MASTERS = SRC.parents[4] / '.local/calorie-genius/music/mixkit'
TRACKS = json.loads((SRC / 'music-sources.json').read_text())
# Asset key and excerpt in-point (seconds). Leave a few milliseconds before the attack.
CUES = {
    18: ('winter-wind', 10.22),
    19: ('walking-in-the-park', 10.26),
    20: ('rebecca', 10.42),
    21: ('winter-wind', 24.00),
    22: ('rebecca', 57.38),
    23: ('walking-in-the-park', 24.38),
    24: ('rebecca', 24.24),
    25: ('walking-in-the-park', 33.44),
    26: ('rebecca', 33.40),
    27: ('winter-wind', 45.40),
    28: ('walking-in-the-park', 3.20),
    29: ('winter-wind', 57.44),
    30: ('rebecca', 45.38),
    32: ('walking-in-the-park', 45.20),
}


def recording(key):
    path = MASTERS / (key + '.mp3')
    if not path.exists():
        raise FileNotFoundError(f'Run python3 {SRC / "soundtrack.py"} --fetch to restore licensed audio.')
    if hashlib.sha256(path.read_bytes()).hexdigest() != TRACKS[key]['sha256']:
        raise ValueError(f'Recording differs from the licensed master for {key}')
    return path


def make_soundtrack(output, seconds, post):
    key, start = CUES[post]
    base = ['ffmpeg', '-hide_banner', '-nostats', '-ss', str(start), '-i', str(recording(key)), '-t', str(seconds)]
    fade = f'atrim=duration={seconds},afade=t=in:d=0.07,afade=t=out:st={seconds - .65}:d=0.65'
    scan = subprocess.run(base + ['-af', fade + ',loudnorm=print_format=json', '-f', 'null', '-'],
                          capture_output=True, text=True, check=True)
    stats = json.loads(re.search(r'\{[^{}]+"target_offset"[^{}]+\}', scan.stderr).group())
    # Constant gain retains the recording's internal dynamics and leaves headroom for AAC.
    gain = min(-16.5 - float(stats['input_i']), -1.6 - float(stats['input_tp']))
    subprocess.run(base + ['-loglevel', 'error', '-af', fade + f',volume={gain:.2f}dB',
                           '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', '-y', str(output)], check=True)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Restore registered Mixkit masters into the local production cache.')
    parser.add_argument('--fetch', action='store_true', required=True)
    parser.parse_args()
    MASTERS.mkdir(parents=True, exist_ok=True)
    for key, info in TRACKS.items():
        dest = MASTERS / (key + '.mp3')
        if dest.exists():
            recording(key)
            continue
        data = subprocess.check_output(['curl', '-fLsS', '-A', 'Mozilla/5.0', info['download']])
        if hashlib.sha256(data).hexdigest() != info['sha256']:
            raise ValueError(f'Check the updated catalog recording and license for {key}')
        dest.write_bytes(data)
