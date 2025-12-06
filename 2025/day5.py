import tqdm


def main():
    lines = read_lines("input5.txt")
    
    ranges, start_index = process_ranges(lines)
    # count = count_ids_in_ranges(lines, start_index, ranges)
    count = count_fresh_ids(ranges)

    print(count)

def read_lines(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
        lines = [line.strip() for line in lines]
        return lines
    
def process_ranges(lines):
    ranges = []
    i = 1
    for line in lines:
        if '-' in line:
            start, end = map(int, line.split('-'))
            ranges.append((start, end))
            i += 1
        else:
            break
        
    return ranges, i

def count_ids_in_ranges(lines, start_index, ranges):
    count = 0
    for id in lines[start_index:]:
        id = int(id)
        for r in ranges:
            if r[0] <= id <= r[1]:
                count += 1
                break
    return count

def count_fresh_ids(ranges):
    ranges = sorted(ranges, key=lambda r: r[0])
    print("Checking end ranges")
    fresh_count = 0
    idx = 0
    current_start = 0
    current_end = -1
    with tqdm.tqdm(total=len(ranges)) as pbar:
        while idx < len(ranges):
            start, end = ranges[idx]
            if current_start <= start <= current_end:
                current_end = max(current_end, end)
                idx += 1
            else:
                add_count = current_end - current_start + 1
                fresh_count += current_end - current_start + 1
                current_start = start
                current_end = end
                idx += 1
            pbar.update(1)
    add_count = current_end - current_start + 1
    fresh_count += add_count

    return fresh_count

if __name__ == "__main__":
    main()