"""Screenshots with headless Chrome.

  python3 shot.py page board.html out.png --size 1338x1820
      One screenshot of a static page (the board).

  python3 shot.py film index.html OUTDIR --states 6 [--card] [--mids]
      One screenshot of the scroll page at each state (through its ?k= test hook), then a contact
      sheet OUTDIR/sheet.png. --mids adds the middle of each move. --card adds the summary card.

Chrome is found at the macOS default path; set CHROME to use another binary.
"""
import argparse
import os
import subprocess
import sys

CHROME = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')


def shoot(url, out, w, h):
    if os.path.exists(out):
        os.remove(out)
    subprocess.run(
        [CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
         '--window-size=%d,%d' % (w, h), '--virtual-time-budget=12000', '--screenshot=' + out, url],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    if not os.path.exists(out):
        sys.exit('No screenshot for ' + url + '. Is Chrome at ' + CHROME + '?')


def size(s):
    w, h = s.lower().split('x')
    return int(w), int(h)


p = argparse.ArgumentParser()
sub = p.add_subparsers(dest='cmd', required=True)
a = sub.add_parser('page')
a.add_argument('html')
a.add_argument('out')
a.add_argument('--size', default='1280x800')
b = sub.add_parser('film')
b.add_argument('html')
b.add_argument('outdir')
b.add_argument('--states', type=int, required=True)
b.add_argument('--card', action='store_true')
b.add_argument('--mids', action='store_true')
b.add_argument('--size', default='500x800')
args = p.parse_args()

url = 'file://' + os.path.abspath(args.html)
w, h = size(args.size)
if args.cmd == 'page':
    shoot(url, os.path.abspath(args.out), w, h)
    print('saved', args.out)
else:
    out = os.path.abspath(args.outdir)
    os.makedirs(out, exist_ok=True)
    ks = []
    for k in range(args.states):
        ks.append(str(k))
        if args.mids and k < args.states - 1:
            ks.append('%d.5' % k)
    if args.card:
        ks.append('card')
    for k in ks:
        shoot(url + '?k=' + k, os.path.join(out, 'k%s.png' % k), w, h)
    tw = 450 if len(ks) <= 8 else 360
    th = tw * h // (w - 50)
    cols = min(len(ks), 4 if tw == 450 else 5)
    rows = -(-len(ks) // cols)
    sheet = os.path.join(out, 'sheet.html')
    with open(sheet, 'w') as f:
        f.write('<body style="margin:0;background:#040409;display:flex;flex-wrap:wrap">' + ''.join(
            '<img src="k%s.png" style="width:%dpx;height:%dpx;object-fit:cover">' % (k, tw, th) for k in ks) + '</body>')
    shoot('file://' + sheet, os.path.join(out, 'sheet.png'), cols * tw, rows * th)
    print('saved', os.path.join(out, 'sheet.png'), 'order:', ' '.join(ks))
