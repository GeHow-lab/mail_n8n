"""Add English narration to the captioned demo without encoding video.

Python 3.9+ and FFmpeg. Use a new work directory for each render.
Default: macOS say, for private non-commercial evaluation only.
For Kokoro use sherpa-onnx 2.0.4 and --kokoro pointing at the extracted
kokoro-multi-lang-v1_0 model directory. No downloads at runtime.
"""
import argparse
from array import array
from fractions import Fraction
import json
from pathlib import Path
import re
import subprocess
import sys


RATE = 48000
MS = RATE // 1000


def timestamp(value):
    h, m, s, ms = map(int, re.fullmatch(r"(\d+):(\d\d):(\d\d),(\d{3})", value).groups())
    return ((h * 60 + m) * 60 + s) * RATE + ms * MS


def subtitles(path):
    cues = []
    for block in re.split(r"\n\s*\n", path.read_text(encoding="utf-8-sig").strip()):
        number, times, *lines = block.splitlines()
        start, end = map(timestamp, times.split(" --> "))
        if (int(number) != len(cues) + 1 or not lines or start >= end
                or (cues and start < cues[-1][1])):
            raise ValueError(f"Invalid subtitle {number}")
        cues.append((start, end, " ".join(lines)))
    if len(cues) != 11:
        raise ValueError("Expected the 11 subtitles of the demo")
    return cues


def spoken(text, neural):
    forms = {"20": "twenty", "19": "nineteen", "2": "two", "4": "four",
             "README": "read me", "E-011": "E zero one one", "home-goods": "home goods"}
    if not neural:
        forms.update({"AI": "A.I.", "FAQ": "F.A.Q."})
    for word, sound in forms.items():
        text = re.sub(r"\b" + re.escape(word) + r"\b", sound, text)
    return text.replace(" (", ", ").replace(")", "")


def kokoro(root, work, texts, debug):
    import sherpa_onnx as sherpa

    # This frontend silently skips out-of-vocabulary words. Supply missing
    # inflections and check every word before rendering any audio.
    source = (root / "lexicon-us-en.txt").read_text(encoding="utf-8")
    lex = dict(line.split(" ", 1) for line in source.splitlines() if " " in line)
    for word, stem, suffix in [
        ("emails", "email", "z"), ("arrived", "arrive", "d"),
        ("explains", "explain", "z"), ("processed", "process", "t"),
        ("gets", "get", "s"), ("reviewer's", "reviewer", "z"), ("one's", "one", "z"),
    ]:
        lex[word] = lex[stem] + " " + suffix
    # Stress the verb in "records the decision", spell FAQ, soften function words.
    lex.update({"records": "ɹ ɪ k ˈ ɔ ɹ d z", "faq": "ˌ ɛ f ˌ A k j ˈ u",
                "the": "ð ə", "a": "ə", "an": "ə n", "to": "t ə",
                "and": "ə n d", "of": "ə v", "for": "f ə ɹ"})
    words = set(re.findall(r"[\w'-]+", " ".join(texts).lower()))
    missing = words.difference(lex)
    if missing:
        raise ValueError(f"Missing pronunciations: {sorted(missing)}")
    dictionary = work / "pronunciation.txt"
    dictionary.write_text("".join(f"{w} {lex[w]}\n" for w in sorted(words)), encoding="utf-8")
    model = sherpa.OfflineTtsKokoroModelConfig(
        model=str(root / "model.onnx"), voices=str(root / "voices.bin"),
        tokens=str(root / "tokens.txt"), lexicon=str(dictionary),
        data_dir=str(root / "espeak-ng-data"), lang="en-us")
    config = sherpa.OfflineTtsModelConfig(kokoro=model, num_threads=3, debug=debug)
    return sherpa.OfflineTts(sherpa.OfflineTtsConfig(model=config))


def ffmpeg(exe, *args, data=None):
    return subprocess.run([exe, "-nostdin", "-hide_banner", "-nostats", "-n", *args],
                          input=data, stdout=subprocess.PIPE, check=True).stdout


def video_samples(exe, video):
    # Use presentation timestamps, including the last frame duration.
    rows = ffmpeg(exe, "-v", "error", "-i", video, "-map", "0:v:0", "-c", "copy",
                  "-f", "framehash", "-").decode().splitlines()
    unit = Fraction(next(row.split(":")[1].strip() for row in rows if row.startswith("#tb ")))
    packets = [row.split(",") for row in rows if not row.startswith("#")]
    if min(int(p[2]) for p in packets) != 0:
        raise ValueError("Expected video starting at zero")
    return round(max(int(p[2]) + int(p[3]) for p in packets) * unit * RATE)


def synthesize(args, engine, i, text):
    if engine is None:
        file = args.work / f"cue-{i:02}.aiff"
        rate = 184 if i == 8 else 162
        subprocess.run(["say", "-v", "Samantha", "-r", str(rate), "-o", file, text], check=True)
        source, data = ["-i", file], None
    else:
        # af_heart is speaker 3 in the v1.0 multi-language table.
        audio = engine.generate(text, sid=3, speed=1.02 if i == 8 else 1.0)
        data = array("f", audio.samples).tobytes()
        source = ["-f", "f32le", "-ar", str(audio.sample_rate), "-i", "-"]
    pcm = ffmpeg(args.ffmpeg, "-v", "error", *source, "-ar", str(RATE), "-ac", "1",
                 "-f", "s16le", "-", data=data)
    samples = array("h", pcm)
    # Keep quiet consonants. Shorten only the middle of long pauses below
    # -60 dBFS, leaving at least 155 ms on either side of each join.
    result = array("h")
    first = last = None
    for index, sample in enumerate(samples):
        if abs(sample) < 33:
            continue
        if first is None:
            first = max(0, index - 35 * MS)
        elif index - last > 500 * MS:
            result.extend(samples[first:last + 155 * MS])
            first = index - 155 * MS
        last = index
    if last is None:
        raise ValueError(f"Empty audio for cue {i}")
    result.extend(samples[first:last + 90 * MS])
    return result


def encode(args, track):
    raw = ("-f", "s16le", "-ar", str(RATE), "-ac", "1", "-i", "-")
    stereo = "pan=stereo|c0=c0|c1=c0"
    # One fixed gain over the whole programme. Limit transients at 4x
    # sample rate with headroom for AAC and compensate the limiter delay.
    measure = subprocess.run(
        [args.ffmpeg, "-hide_banner", "-nostats", *raw, "-af",
         stereo + ",loudnorm=I=-16:TP=-2:print_format=json", "-f", "null", "-"],
        input=track, stderr=subprocess.PIPE, check=True).stderr.decode()
    stats = json.loads(measure[measure.rindex("{"):measure.rindex("}") + 1])
    gain = -16 - float(stats["input_i"])
    filters = (f"{stereo},volume={gain:.3f}dB,aresample=192000,"
               "alimiter=limit=0.77:level=0:latency=1,aresample=48000")
    ffmpeg(args.ffmpeg, "-i", args.video, *raw, "-map", "0:v:0", "-map", "1:a:0",
           "-c:v", "copy", "-af", filters, "-c:a", "aac", "-b:a", "192k",
           "-metadata:s:a:0", "language=eng", "-movie_timescale", "1000",
           "-movflags", "+faststart", args.output, data=track)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("srt", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--work", required=True, type=Path, help="New directory for intermediate files")
    parser.add_argument("--ffmpeg", default="ffmpeg")
    parser.add_argument("--kokoro", type=Path, help="Use local Kokoro v1.0 instead of say")
    parser.add_argument("--debug", action="store_true", help="Log Kokoro word and phoneme matches")
    args = parser.parse_args()
    if sys.byteorder != "little":
        parser.error("Requires little-endian PCM")
    if args.output.exists():
        parser.error("Output already exists")
    cues = subtitles(args.srt)
    texts = [spoken(text, bool(args.kokoro)) for _, _, text in cues]
    total = video_samples(args.ffmpeg, args.video)
    args.work.mkdir(parents=True)
    engine = kokoro(args.kokoro, args.work, texts, args.debug) if args.kokoro else None
    track = array("h", [0]) * total
    for i, ((start, end, _), text) in enumerate(zip(cues, texts), 1):
        clip = synthesize(args, engine, i, text)
        at = start + 40 * MS
        stop = at + len(clip)
        limit = cues[i][0] if i < len(cues) else total
        if stop >= limit or (stop > end and i != 8):
            raise ValueError(f"Cue {i} exceeds its window at {stop / RATE:.3f}s")
        track[at:stop] = clip
        print(f"{i:02} {at/RATE:.3f}–{stop/RATE:.3f} {text}", flush=True)
    encode(args, track.tobytes())


if __name__ == "__main__":
    main()
