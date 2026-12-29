import sys, json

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

def div_track(track):
    track_id = track['id']
    track_title = _tidy_title(track['title'])
    track_artists = _tidy_artists(track['artists'])
    return f'<div class="entry" data-track-id="{track_id}"><span class="title">{track_title}</span> <span class="artists">{track_artists}</span></div>'

def div_bracket_round(tracks):
    return [f'<div class="bracket-round">'] + [div_track(t) for t in tracks] + ['</div>']

tracks = [json.loads(line) for line in sys.stdin]
for line in div_bracket_round(tracks):
    print(line)