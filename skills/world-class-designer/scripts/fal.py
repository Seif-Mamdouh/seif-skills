"""fal.ai queue helper for first_frame.py and clip.py.

The key comes from the environment variable FAL_KEY, or from the file that FAL_KEY_FILE names
(a file that holds only the key). The key is never printed and never written to disk here.
"""
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request

QUEUE = 'https://queue.fal.run/'
MIME = {'png': 'image/png', 'jpg': 'image/jpeg', 'jpeg': 'image/jpeg', 'webp': 'image/webp'}


def key():
    k = os.environ.get('FAL_KEY', '').strip()
    if not k and os.environ.get('FAL_KEY_FILE'):
        with open(os.environ['FAL_KEY_FILE']) as f:
            k = f.read().strip()
    if not k:
        sys.exit('No fal.ai key. Set FAL_KEY, or set FAL_KEY_FILE to a file that holds only the key.')
    return k


def call(url, body=None):
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode() if body is not None else None,
        headers={'Authorization': 'Key ' + key(), 'Content-Type': 'application/json'},
        method='POST' if body is not None else 'GET',
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        sys.exit('HTTP %s: %s' % (e.code, e.read().decode()[:1500]))


def datauri(path):
    ext = path.rsplit('.', 1)[1].lower()
    with open(path, 'rb') as f:
        return 'data:%s;base64,%s' % (MIME[ext], base64.b64encode(f.read()).decode())


def run(model, body, wait=1200):
    """Submit to the queue, poll until the request completes, return the result."""
    q = call(QUEUE + model, body)
    print('request', q.get('request_id'), flush=True)
    t0 = time.time()
    while True:
        st = call(q['status_url'])
        if st.get('status') == 'COMPLETED':
            break
        if st.get('status') not in ('IN_QUEUE', 'IN_PROGRESS'):
            sys.exit('status: ' + json.dumps(st)[:1500])
        if time.time() - t0 > wait:
            sys.exit('timeout; the request can still complete. status_url=' + q['status_url'])
        time.sleep(5)
    print('done in %ds' % (time.time() - t0), flush=True)
    return call(q['response_url'])


def fetch(url, path):
    urllib.request.urlretrieve(url, path)
    print('saved', path, os.path.getsize(path), flush=True)
