import heapq

def merge_k_lists(lists):
    min_heap = []
    
    for list_item in lists:
        for value in list_item:
            heapq.heappush(min_heap, value)
    
    merged_list = []
    while min_heap:
        smallest = heapq.heappop(min_heap)
        merged_list.append(smallest)
    
    return merged_list

def main():
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_list = merge_k_lists(lists)
    print("Відсортований список:", merged_list)


if __name__ == "__main__":
    main()