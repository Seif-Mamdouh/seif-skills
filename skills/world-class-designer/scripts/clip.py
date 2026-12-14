"""Generate transition N of the chain: frame<N-1>.png -> clipN.mp4 + frameN.png.

python3 clip.py N --dir OUT --prompt pN.txt --style style.txt [--retake]

frameN.png is the real last frame of the clip, returned by the model. It seeds clip N+1, so the
cut between clips is seamless. One paid call. --retake moves the current clipN.mp4 and frameN.png
to OUT/rejected/ and generates again.

The body below fits bytedance/seedance-2.5/image-to-video; for another model, read its schema
(references/fal.md) and change the body. The model must be able to return its last frame.
"""
import argparse
import json
import os

import fal

a = argparse.ArgumentParser()
a.add_argument('n', type=int)
a.add_argument('--dir', required=True, help='film directory with frame<N-1>.png')
a.add_argument('--prompt', required=True, help='text file: the motion from state N-1 to state N')
a.add_argument('--style', help='text file: the style suffix shared by all clips')
a.add_argument('--retake', action='store_true')
a.add_argument('--model', default='bytedance/seedance-2.5/image-to-video')
a.add_argument('--duration', default='5')
a.add_argument('--resolution', default='720p')
a = a.parse_args()

seed = os.path.join(a.dir, 'frame%d.png' % (a.n - 1))
clip = os.path.join(a.dir, 'clip%d.mp4' % a.n)
last = os.path.join(a.dir, 'frame%d.png' % a.n)
if not os.path.exists(seed):
    raise SystemExit('Missing %s. Generate the earlier step first.' % seed)
if os.path.exists(clip):
    if not a.retake:
        raise SystemExit(clip + ' exists. Use --retake to replace it.')
    rej = os.path.join(a.dir, 'rejected')
    os.makedirs(rej, exist_ok=True)
    take = 1 + len([f for f in os.listdir(rej) if f.startswith('clip%d_take' % a.n)])
    os.rename(clip, os.path.join(rej, 'clip%d_take%d.mp4' % (a.n, take)))
    if os.path.exists(last):
        os.rename(last, os.path.join(rej, 'frame%d_take%d.png' % (a.n, take)))

with open(a.prompt) as f:
    prompt = f.read().strip()
if a.style:
    with open(a.style) as f:
        prompt += ' ' + f.read().strip()

r = fal.run(a.model, {
    'prompt': prompt,
    'image_url': fal.datauri(seed),
    'resolution': a.resolution,
    'duration': a.duration,
    'generate_audio': False,
    'return_last_frame': True,
    'codec': 'H264',
})
print(json.dumps({k: v for k, v in r.items() if k not in ('video', 'last_frame')})[:300])
fal.fetch(r['video']['url'], clip)
fal.fetch(r['last_frame']['url'], last)
