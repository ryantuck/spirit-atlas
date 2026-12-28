# SOURCE https://open.spotify.com/playlist/3unfcz2U6Y0bSqtAFjPm6B
# SHUFFLED https://open.spotify.com/playlist/4AuzWWD4udbfKsDRdXprqV
# Round of 2048 https://open.spotify.com/playlist/2JT5x5Nb7QaZnddFHhpRdg
# Round of 1024 https://open.spotify.com/playlist/6iUIgndhVGCNA9Pm7wtVbc
# Round of 512 	https://open.spotify.com/playlist/79J8kvEVnrT8ylyCL7GAaA
# Round of 256  https://open.spotify.com/playlist/6Q1EVf2ZJIEQSwO1bkYCoL
# Round of 128  https://open.spotify.com/playlist/0GqIYI2WhNdaU4V8MzW7Ze

html/index.html : html/title.html html/round-1.html html/round-2.html html/round-3.html html/round-4.html html/round-5.html html/bracket.html
	cat html/title.html > $@
	cat html/bracket.html >> $@
	cat html/round-5.html >> $@
	cat html/round-4.html >> $@
	cat html/round-3.html >> $@
	cat html/round-2.html >> $@
	cat html/round-1.html >> $@

html/bracket.html : tracks-round-6-bracket-128.jsonl \
	 				tracks-round-7-bracket-64.jsonl \
					tracks-round-8-bracket-32.jsonl \
					tracks-round-9-bracket-16.jsonl \
					tracks-round-10-bracket-8.jsonl \
					tracks-round-11-bracket-4.jsonl \
					tracks-round-12-bracket-2.jsonl \
					tracks-round-13-bracket-1.jsonl \
					html_bracket_round.py
	echo '<div class="bracket">' > $@
	cat tracks-round-6-bracket-128.jsonl | python html_bracket_round.py >> $@
	cat tracks-round-7-bracket-64.jsonl | python html_bracket_round.py >> $@
	cat tracks-round-8-bracket-32.jsonl | python html_bracket_round.py >> $@
	cat tracks-round-9-bracket-16.jsonl | python html_bracket_round.py >> $@
	cat tracks-round-10-bracket-8.jsonl | python html_bracket_round.py >> $@
	cat tracks-round-11-bracket-4.jsonl | python html_bracket_round.py >> $@
	cat tracks-round-12-bracket-2.jsonl | python html_bracket_round.py >> $@
	cat tracks-round-13-bracket-1.jsonl | python html_bracket_round.py >> $@
	echo '</div>' >> $@

html/round-%.html : rankings-round-%.jsonl build_html.py
	cat $< | python build_html.py $* > $@

tracks-round-13-bracket-1.jsonl : results-round-12-bracket-2.txt tracks-round-12-bracket-2.jsonl
	python parse_bracket_round.py $^ | jq -c > $@

tracks-round-12-bracket-2.jsonl : results-round-11-bracket-4.txt tracks-round-11-bracket-4.jsonl
	python parse_bracket_round.py $^ | jq -c > $@

tracks-round-11-bracket-4.jsonl : results-round-10-bracket-8.txt tracks-round-10-bracket-8.jsonl
	python parse_bracket_round.py $^ | jq -c > $@

tracks-round-10-bracket-8.jsonl : results-round-9-bracket-16.txt tracks-round-9-bracket-16.jsonl
	python parse_bracket_round.py $^ | jq -c > $@

tracks-round-9-bracket-16.jsonl : results-round-8-bracket-32.txt tracks-round-8-bracket-32.jsonl
	python parse_bracket_round.py $^ | jq -c > $@

tracks-round-8-bracket-32.jsonl : results-round-7-bracket-64.txt tracks-round-7-bracket-64.jsonl
	python parse_bracket_round.py $^ | jq -c > $@

tracks-round-7-bracket-64.jsonl : results-round-6-bracket-128.txt tracks-round-6-bracket-128.jsonl
	python parse_bracket_round.py results-round-6-bracket-128.txt tracks-round-6-bracket-128.jsonl | jq -c > $@

tracks-round-6-bracket-128.jsonl : tracks-round-6-bracket-128-seeds.jsonl
	cat $< | jq -c '.[]' > $@

tracks-round-6-bracket-128-seeds.jsonl : rankings-round-5.jsonl
	cat $< | python seed_round_6_bracket.py | jq -c > $@

rankings-round-5.jsonl : results-round-5.txt tracks-round-5-256.jsonl
	python parse_round_5.py results-round-5.txt tracks-round-5-256.jsonl | jq -c > $@

tracks-round-5-256.jsonl : tracks-round-5-256-seeds.jsonl
	cat $< | jq -c '.[]' > $@

tracks-round-5-256-seeds.jsonl : rankings-round-4.jsonl
	cat $< | python seed_round_5.py | jq -c > $@

rankings-round-4.jsonl : results-round-4.txt tracks-round-4-512.jsonl
	python parse_round_4.py results-round-4.txt tracks-round-4-512.jsonl | jq -c > $@

tracks-round-4-512.jsonl : tracks-round-4-512-seeds.jsonl
	cat $< | jq -c '.[]' > $@

tracks-round-4-512-seeds.jsonl : rankings-round-3.jsonl
	cat $< | python seed_round_4.py | jq -c > $@

rankings-round-3.jsonl : results-round-3.txt tracks-round-3-1024.jsonl
	python parse_round_3.py results-round-3.txt tracks-round-3-1024.jsonl | jq -c > $@

tracks-round-3-1024.jsonl : tracks-round-3-1024-seeds.jsonl
	cat $< | jq -c '.[]' > $@

tracks-round-3-1024-seeds.jsonl : rankings-round-2.jsonl
	cat $< | python seed_round_3.py | jq -c > $@

rankings-round-2.jsonl : results-round-2.txt tracks-round-2-2048.jsonl
	python parse_round_2.py results-round-2.txt tracks-round-2-2048.jsonl | jq -c > $@

tracks-round-2-2048.jsonl : tracks-round-2-2048-seeds.jsonl
	cat $< | jq -c '.[]' > $@

tracks-round-2-2048-seeds.jsonl : rankings-round-1.jsonl
	cat $< | python seed_round_2.py | jq -c > $@

rankings-round-1.jsonl : results-round-1.txt tracks-round-1-2547.jsonl
	python parse_round_1.py results-round-1.txt tracks-round-1-2547.jsonl | jq -c > $@

tracks-round-1-2547.jsonl : tracks-all.jsonl
	cp $< $@

tracks-all.jsonl : playlist-shuffled.jsonl
	cat $< | jq -c '{id: .track.id, title: .track.name, artist: .track.artists[0].name, album: .track.album.name}' > $@

# ONE-TIME SHUFFLE
# playlist-shuffled.jsonl : playlist.jsonl
# 	cat $< | sort -R > $@

playlist.jsonl : 
	python spotify.py playlist-tracks 3unfcz2U6Y0bSqtAFjPm6B > $@
