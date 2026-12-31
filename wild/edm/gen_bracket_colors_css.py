# bump by 12

# 128 points around the rainbow
import math

def hex(d):
    assert 0 <= d <256
    

def color_from(start_color, dist):
    return 

def rainbow_colors(n, start_color):
    colors = []
    colors.append(start_color)
    dist = TOTAL_DIST // n
    return [color_from(start_color, dist)]


def css(n_round):
    n_entries = int(math.pow(2, 8-n_round))
    for i in range(n_entries):
        x = (( 360 / n_entries * (i+0.5) ) + 210 ) % 360
        template = f'.bracket .bracket-round:nth-child({n_round}) .entry:nth-child({i+1}) .title {{ color: hsl({x} 100% 50%) }}'
        print(template)   

css(1)
css(2)
css(3)
css(4)
css(5)
css(6)
css(7)
css(8)