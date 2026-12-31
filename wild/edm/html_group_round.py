def _tidy_artists(track_artists):
    track_artists = [a.title() for a in track_artists]
    return ', '.join(track_artists)

def _tidy_title(track_title):
    just_track = track_title.split(' - ')[0]
    just_track = just_track.split('feat')[0]
    just_track = just_track.split('(')[0]
    just_track = just_track.split('(feat')[0]
    just_track = just_track.split('[')[0]
    return just_track

def _track_str(track):
    title = _tidy_title(track['title'])
    artists = _tidy_artists(track['artists'])
    track_id = track['id']
    return f'<div class="group-entry" data-track-id="{track_id}"><span class="title">{title}</span> - <span class="artists">{artists}</span></div>'


def _h(num, text):
    assert num in range(1,7)
    tag = f'h{num}'
    return f'<{tag}>{text}</{tag}>'


def h1(text): return _h(1, text)
def h2(text): return _h(2, text)


def lis(items):
    lines = []
    for item in items:
        line = f'<li>{item}</li>'
        lines.append(line)
    return lines


def ol(items):
    lines = []
    lines.append('<ol>')
    lines.extend(lis(items))
    lines.append('</ol>')
    return lines


def ul(items):
    lines = []
    lines.append('<ul>')
    lines.extend(lis(items))
    lines.append('</ul>')
    return lines



def group_html(group_num, tracks, ordered=False):
    lines = [
        f'<div class="group" id="group-{group_num}">',
        h2(f'#{group_num} <span class="denom"> /{len(data)} </span>')
    ]
    track_strs = [_track_str(t) for t in tracks]
    if ordered:
        lines.extend(ol(track_strs))
    else:
        lines.extend(ul(track_strs))
    lines.append('</div>')
    return '\n'.join(lines)

def _round_title(round_num):
    x = 2547
    round_num = int(round_num)
    if round_num > 1:
        x = int(math.pow(2,11 + 2 - round_num))
    return f'Round of {x}'

def round_html(round_num, data):
    """
    data = [{},{},{},{}]
    """
    body = []
    round_title = _round_title(round_num)
    body.append(f'<div id="div-round-{round_num}">')
    body.append(h1(round_title))
    body.append(f'<div class="div-round">')
    for idx, tracks in enumerate(data):
        html = group_html(idx+1, tracks, ordered=True)
        body.append(html)
    body.append('</div>')
    body.append('</div>')
    return '\n\n'.join(body)

import math
import sys, json
data = [json.loads(line) for line in sys.stdin]
round_num = sys.argv[1]
output = round_html(round_num, data)
print(output)
