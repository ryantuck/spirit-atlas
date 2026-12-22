import sys, json


def stdin():
    for line in sys.stdin:
        yield line.strip()


def read_rankings():
    return [json.loads(line) for line in stdin()]


BATCH_SIZE = 64

def seed(batch):
    assert len(batch) == BATCH_SIZE
    indexes = []
    for i in range(BATCH_SIZE // 2):
        grp = [(i, 0), (63-i, 1), (31-i, 1), (32+i, 0)]
        indexes.append(grp)
    groups = [
        [batch[g][r] for g, r in grp]
        for grp in indexes
    ]
    return groups



if __name__ == '__main__':
    rankings = read_rankings()
    x = len(rankings) // BATCH_SIZE
    rankings = rankings[:x*BATCH_SIZE]
    for i in range(x):
        idx = i * BATCH_SIZE
        batch = rankings[idx:idx+BATCH_SIZE]
        groups = seed(batch)
        for group in groups:
            print(json.dumps(group))
