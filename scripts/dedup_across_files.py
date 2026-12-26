from glob import iglob

seen = set()
seen_add = seen.add

# Priority order: proper_nouns.csv -> word.csv -> phrase.csv -> lettered.csv -> fragment.csv
priority = ['proper_nouns.csv', 'word.csv', 'phrase.csv', 'lettered.csv', 'fragment.csv']
all_csvs = sorted(iglob('*.csv'), key=lambda fn: (priority.index(fn) if fn in priority else 99, fn))

for filename in all_csvs:
    if filename == 'char.csv':
        continue
    with open(filename, encoding='utf-8') as f:
        header = next(f).rstrip('\n')
        if not header.startswith('char,jyutping'):
            continue
        entries = []
        entries_append = entries.append
        for line in f:
            line = line.rstrip('\n')
            parts = line.split(',')
            key = (parts[0], parts[1])
            if key not in seen:
                entries_append(line)
                seen_add(key)

    with open(filename, 'w', encoding='utf-8') as f:
        print(header, file=f)
        for line in entries:
            print(line, file=f)
