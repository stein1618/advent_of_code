from pathlib import Path
import re   
import numpy as np


## Part 1
# Parse the input to extract the seeds and the various mappings.    
def parse_input(input_text):
    sections = input_text.strip().split('\n\n')
    seeds = list(map(int, sections[0].split(':')[1].split()))
    maps = []

    for section in sections[1:]:
        ranges = []
        for line in section.split('\n')[1:]:
            ranges.append(list(map(int, line.split())))
        maps.append(ranges)

    return seeds, maps
    

def apply_mapping(number, mapping):
    for dest_start, src_start, length in mapping:
        if src_start <= number < src_start + length:
            return dest_start + (number - src_start)
    return number

def find_lowest_location(seeds, maps):
    lowest_location = float('inf')
    for seed in seeds:
        current = seed
        for mapping in maps:
            current = apply_mapping(current, mapping)
        lowest_location = min(lowest_location, current)
    return lowest_location

## Part 2
def parse_input2(input_text):
    sections = input_text.strip().split('\n\n')
    seed_ranges = list(map(int, sections[0].split(':')[1].split()))
    maps = []
    for section in sections[1:]:
        ranges = []
        for line in section.split('\n')[1:]:
            ranges.append(list(map(int, line.split())))
        maps.append(ranges)
    return seed_ranges, maps

def apply_mapping2(start, length, mapping):
    result = []
    end = start + length
    for dest_start, src_start, map_length in mapping:
        src_end = src_start + map_length
        if start < src_end and end > src_start:
            overlap_start = max(start, src_start)
            overlap_end = min(end, src_end)
            result.append((
                dest_start + (overlap_start - src_start),
                overlap_end - overlap_start
            ))
    if not result:
        result.append((start, length))
    return result

def process_ranges2(seed_ranges, maps):
    ranges = [(seed_ranges[i], seed_ranges[i+1]) for i in range(0, len(seed_ranges), 2)]
    for mapping in maps:
        new_ranges = []
        for start, length in ranges:
            new_ranges.extend(apply_mapping2(start, length, mapping))
        ranges = new_ranges
    return ranges

def find_lowest_location2(seed_ranges, maps):
    final_ranges = process_ranges2(seed_ranges, maps)
    return min(start for start, _ in final_ranges)
           
    
    


def main():
    
    data_folder = Path(".").resolve()
    data = data_folder.joinpath('2023').joinpath('05').joinpath('input.txt')
    
    file = open(data, 'r')
    
    # Find the number of lines in the input file
    input_text = file.read()    

    ## Part 1   
    # Parsing input into seeds and maps:
    seed, maps = parse_input(input_text)
    low = find_lowest_location(seed, maps)

    print("Part 1")
    print(f"The lowest location number that corresponds to any of the initial seed numbers is {low}")
    print()

    ## Part 2
    # Parsing input into seeds and maps:
    seed_ranges2, maps2 = parse_input(input_text)
    low2 = find_lowest_location2(seed_ranges2, maps2)

    print("Part 2")
    print(f"The lowest location number that corresponds to any of the initial seed ranges is {low2}")
    print()   

    file.close()       
            
if __name__ == "__main__":
    main()
