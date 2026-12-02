"""Offline video pipeline. Python 3.10+, FFmpeg and FFprobe; no network calls."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys

VERSION = '1.0.0'

def run(args):
    p = subprocess.run([str(x) for x in args], capture_output=True, text=True)
    if p.returncode:
        raise ValueError(p.stderr[-6000:])
    return p.stdout

def tool(name):
    value = os.environ.get(name.upper()) or shutil.which(name)
    if not value or not Path(value).is_file():
        raise ValueError(f'Missing {name}; install locally or set {name.upper()} to its executable')
    return value

def ff(*args):
    return run([tool('ffmpeg'), '-hide_banner', '-nostdin', '-n', *args])

def probe(path):
    return json.loads(run([tool('ffprobe'), '-v', 'error', '-show_streams', '-show_format', '-of', 'json', path]))

def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def write(path, data):
    Path(path).write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding='utf-8')

def local(root, value):
    if not isinstance(value, str) or not value or Path(value).is_absolute() or ':' in value:
        raise ValueError('Asset paths must be project-relative')
    p = (root / value).resolve()
    if not p.is_relative_to(root.resolve()) or not p.is_file():
        raise ValueError(f'Missing or escaping project asset: {value}')
    return p

def number(value, lo, hi):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not lo <= value <= hi:
        raise ValueError(f'Expected finite number in [{lo}, {hi}]')
    return value

def validate(path):
    path = Path(path).resolve(); root = path.parent; b = load(path)
    if b.get('version') != VERSION:
        raise ValueError('Storyboard version must be 1.0.0')
    for k in ('width', 'height'):
        n = number(b.get(k), 16, 3840)
        if int(n) != n or n % 2: raise ValueError('Dimensions must be even integers')
    number(b.get('fps'), 1, 60)
    scenes = b.get('scenes')
    if not isinstance(scenes, list) or not scenes or len(scenes) > 200: raise ValueError('Need 1..200 scenes')
    used = []
    for s in scenes:
        number(s.get('duration'), .1, 600)
        number(s.get('trim', 0), 0, 86400)
        if s.get('kind') not in ('image', 'video'): raise ValueError('Scene kind must be image or video')
        p = local(root, s.get('asset')); used.append(s['asset'])
        streams = probe(p)['streams']
        if not any(x['codec_type'] == 'video' for x in streams): raise ValueError('Visual asset has no video stream')
        if s['kind'] == 'video':
            duration = float(probe(p)['format']['duration'])
            if s.get('trim', 0) + s['duration'] > duration + .02: raise ValueError('Source clip too short')
    duration = sum(s['duration'] for s in scenes)
    if duration > 3600: raise ValueError('Maximum runtime is one hour')
    for k in ('voiceover', 'music'):
        if b.get(k):
            p = local(root, b[k]); used.append(b[k])
            if not any(x['codec_type'] == 'audio' for x in probe(p)['streams']): raise ValueError('Audio stream missing')
    if not b.get('voiceover'): raise ValueError('Provide licensed voiceover audio; TTS is not bundled')
    if float(probe(local(root, b['voiceover']))['format']['duration']) > duration + .05:
        raise ValueError('Voiceover exceeds timeline; revise storyboard rather than truncate speech')
    number(b.get('music_gain', .12), 0, 1)
    manifest = load(local(root, b.get('manifest')))
    records = manifest.get('assets', [])
    ids = [a.get('path') for a in records]
    if len(ids) != len(set(ids)): raise ValueError('Duplicate manifest path')
    for rel in set(used):
        matches = [a for a in records if a.get('path') == rel]
        if len(matches) != 1: raise ValueError(f'Unregistered asset: {rel}')
        a = matches[0]
        if a.get('commercial_use') is not True or not all(a.get(k) for k in ('creator', 'source', 'license', 'evidence', 'reviewed_on')):
            raise ValueError(f'Incomplete rights record: {rel}')
        actual = hashlib.sha256(local(root, rel).read_bytes()).hexdigest()
        if a.get('sha256') != actual: raise ValueError(f'Asset hash mismatch: {rel}')
        if a.get('attribution_required') is not False and not a.get('attribution'):
            raise ValueError(f'Attribution missing: {rel}')
    return b, root, duration

def dependencies():
    result = {'python': sys.version, 'version': VERSION}
    for name in ('ffmpeg', 'ffprobe'):
        result[name] = run([tool(name), '-version']).splitlines()[0]
    enc = run([tool('ffmpeg'), '-hide_banner', '-encoders'])
    if 'libx264' not in enc or ' aac ' not in enc: raise ValueError('Need libx264 and AAC encoders')
    filters = run([tool('ffmpeg'), '-hide_banner', '-filters'])
    for name in ('scale', 'pad', 'concat', 'amix', 'loudnorm', 'apad', 'alimiter'):
        if name not in filters: raise ValueError(f'Missing filter {name}')
    return result

def voiceover(source, output):
    """Normalize user-provided speech. Rights are checked by storyboard validation."""
    ff('-i', source, '-vn', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '48000', '-ac', '2', output)

def mix(b, root, duration, output):
    args = ['-i', local(root, b['voiceover'])]
    if b.get('music'):
        args += ['-stream_loop', '-1', '-i', local(root, b['music'])]
        graph = f'[0:a]apad,atrim=duration={duration}[v];[1:a]volume={b.get("music_gain", .12)},atrim=duration={duration}[m];[v][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[a]'
    else:
        graph = f'[0:a]apad,atrim=duration={duration},loudnorm=I=-16:TP=-1.5:LRA=11[a]'
    ff(*args, '-filter_complex', graph, '-map', '[a]', '-ar', '48000', '-ac', '2', output)

def qa(path, width, height, fps, duration):
    p = probe(path); streams = p['streams']
    v = next((s for s in streams if s['codec_type'] == 'video'), {})
    a = next((s for s in streams if s['codec_type'] == 'audio'), {})
    rate = v.get('avg_frame_rate', '0/1').split('/')
    actual_fps = float(rate[0]) / float(rate[1])
    checks = {'h264': v.get('codec_name') == 'h264', 'aac': a.get('codec_name') == 'aac',
              'dimensions': (v.get('width'), v.get('height')) == (width, height),
              'fps': abs(actual_fps - fps) < .01, 'pixel_format': v.get('pix_fmt') == 'yuv420p',
              'duration': abs(float(p['format']['duration']) - duration) <= max(.15, 2/fps),
              'sample_rate': a.get('sample_rate') == '48000'}
    run([tool('ffmpeg'), '-v', 'error', '-xerror', '-i', path, '-f', 'null', '-'])
    checks['full_decode'] = True
    analysis = run_stderr([tool('ffmpeg'), '-hide_banner', '-i', path, '-af', 'volumedetect', '-vn', '-f', 'null', '-'])
    checks['non_silent'] = 'mean_volume: -inf' not in analysis and 'mean_volume:' in analysis
    report = {'checks': checks, 'passed': all(checks.values()), 'metadata': p,
              'audio_analysis': analysis, 'manual_review_required': ['speech intelligibility', 'Thai shaping and typography', 'rights evidence', 'watermarks', 'black/frozen frames and scene meaning']}
    if not report['passed']: raise ValueError(json.dumps(report))
    return report

def run_stderr(args):
    p = subprocess.run([str(x) for x in args], capture_output=True, text=True)
    if p.returncode: raise ValueError(p.stderr[-6000:])
    return p.stderr

def render(storyboard, output):
    b, root, duration = validate(storyboard)
    output = Path(output).resolve()
    output.mkdir(parents=True, exist_ok=False)
    mix(b, root, duration, output / 'mixed.wav')
    args = []; graph = []; labels = []
    for i, s in enumerate(b['scenes']):
        if s['kind'] == 'image': args += ['-loop', '1']
        else: args += ['-ss', str(s.get('trim', 0))]
        args += ['-i', local(root, s['asset'])]
        graph.append(f'[{i}:v]scale={b["width"]}:{b["height"]}:force_original_aspect_ratio=decrease,pad={b["width"]}:{b["height"]}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={b["fps"]},trim=duration={s["duration"]},setpts=PTS-STARTPTS,format=yuv420p[v{i}]')
        labels.append(f'[v{i}]')
    graph.append(''.join(labels) + f'concat=n={len(labels)}:v=1:a=0[v]')
    args += ['-i', output / 'mixed.wav']
    ff(*args, '-filter_complex', ';'.join(graph), '-map', '[v]', '-map', f'{len(labels)}:a', '-t', str(duration), '-r', str(b['fps']), '-fps_mode', 'cfr', '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', output / 'final.mp4')
    report = qa(output / 'final.mp4', b['width'], b['height'], b['fps'], duration)
    write(output / 'qa.json', report)
    write(output / 'production-report.json', {'version': VERSION, 'additional_api_cost': 0, 'duration': duration, 'storyboard': str(Path(storyboard).resolve()), 'tts': 'user-provided audio', 'stock_acquisition': 'not performed', 'rights': 'manifest assertions require human evidence review'})
    return report

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)
    sub.add_parser('check')
    for name in ('validate', 'manifest', 'mix', 'render'):
        q = sub.add_parser(name); q.add_argument('storyboard')
        if name in ('mix', 'render'): q.add_argument('output')
    q = sub.add_parser('voiceover'); q.add_argument('source'); q.add_argument('output')
    q = sub.add_parser('qa'); q.add_argument('video'); q.add_argument('storyboard')
    a = p.parse_args()
    try:
        if a.command == 'check': result = dependencies()
        elif a.command == 'voiceover': voiceover(a.source, a.output); result = {'normalized': a.output}
        elif a.command == 'render': result = render(a.storyboard, a.output)
        else:
            b, root, duration = validate(a.storyboard)
            if a.command == 'qa': result = qa(a.video, b['width'], b['height'], b['fps'], duration)
            elif a.command == 'mix': mix(b, root, duration, a.output); result = {'mixed': a.output}
            elif a.command == 'manifest': result = load(local(root, b['manifest']))
            else: result = {'valid': True, 'duration': duration}
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (ValueError, KeyError, TypeError, OSError, StopIteration, ZeroDivisionError) as e:
        print(f'ERROR: {e}', file=sys.stderr); return 1
    return 0

if __name__ == '__main__':
    sys.exit(main())
