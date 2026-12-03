def read_file_to_list(fpath, type):
    data = list(map(type, open(f"inputs/{fpath}").read().split()))
    return data

def _get_id_counts(ids):
    unique_ids = list(set(ids))
    id_counts = [ids.count(id) for id in unique_ids]
    return unique_ids, id_counts

def _sort_counts(unique_ids, id_counts):
    """sort by count, and also keep the corresponding id in the right index."""
    #bubblesort ??
    no_of_ids = len(unique_ids)
    for i in range(no_of_ids-1):
        for j in range(no_of_ids-i-1):
            if id_counts[j] < id_counts[j+1]:
                id_counts[j], id_counts[j+1] = id_counts[j+1], id_counts[j]
                #also swap id list
                unique_ids[j], unique_ids[j+1] = unique_ids[j+1], unique_ids[j]
    return unique_ids, id_counts

if __name__ == "__main__":
    #part 1
    ids = read_file_to_list("input1.txt", int)
    uniques, counts = _sort_counts(*_get_id_counts(ids))
    print(uniques[0]*uniques[1]*uniques[2])
    #part 2
    print(uniques[-1]*uniques[-2]*uniques[-3])

