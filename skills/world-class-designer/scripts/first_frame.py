"""Make frame0.png: an image model redraws your own reference render of state 0.

python3 first_frame.py --ref ref.png --prompt p0.txt --dir OUT [--model ...] [--aspect 9:16]

One paid call. The body below fits google/nano-banana-3/edit; for another model, read its schema
(references/fal.md) and change the body.
"""
import argparse
import json
import os

import fal

a = argparse.ArgumentParser()
a.add_argument('--ref', required=True, help='your render of state 0, with no type on it')
a.add_argument('--prompt', required=True, help='text file with the redraw prompt')
a.add_argument('--dir', required=True, help='film directory; frame0.png goes here')
a.add_argument('--model', default='google/nano-banana-3/edit')
a.add_argument('--aspect', default='9:16')
a.add_argument('--resolution', default='1K')
a = a.parse_args()

out = os.path.join(a.dir, 'frame0.png')
if os.path.exists(out):
    raise SystemExit(out + ' exists. Move it away first if you want a new first frame.')
os.makedirs(a.dir, exist_ok=True)
with open(a.prompt) as f:
    prompt = f.read().strip()

r = fal.run(a.model, {
    'prompt': prompt,
    'image_urls': [fal.datauri(a.ref)],
    'aspect_ratio': a.aspect,
    'resolution': a.resolution,
    'output_format': 'png',
    'num_images': 1,
})
print(json.dumps({k: v for k, v in r.items() if k != 'images'})[:400])
fal.fetch(r['images'][0]['url'], out)
