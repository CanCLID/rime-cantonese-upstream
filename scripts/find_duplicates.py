from collections import defaultdict
from glob import iglob
import sys

key_to_locations = defaultdict(list)

has_error = False
i = 0

for filename in sorted(iglob('*.csv')):
    with open(filename, encoding='utf-8') as f:
        header = next(f).rstrip('\n')
        use_char_jp_key = header.startswith('char,jyutping') and filename != 'char.csv'
        for line_num, line in enumerate(f, 2):
            line = line.rstrip('\n')
            if use_char_jp_key:
                parts = line.split(',')
                key = f'{parts[0]},{parts[1]}'
            else:
                key = f'{filename}::{line}'
            location = f'{filename}:{line_num}'
            key_to_locations[key].append(location)

for key, locations in key_to_locations.items():
    if len(locations) > 1:
        display = key.split('::', 1)[-1]
        locations_str = ', '.join(locations)
        print(f'[{i:04}] \033[91mERROR: "{display}" is duplicated in [{locations_str}]\033[0m', file=sys.stderr)
        has_error = True
        i += 1

if has_error:
    sys.exit(1)
