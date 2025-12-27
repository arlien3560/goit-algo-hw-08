import heapq

def main():
    wires = [4, 10, 3, 5, 1, 12, 7]
    heapq.heapify(wires)

    print("Heap:", wires)

    total_cost = 0
    
    while len(wires) > 1:
        first = heapq.heappop(wires)
        second = heapq.heappop(wires)
        combined = first + second
        total_cost += combined     
        heapq.heappush(wires, combined)
        print(f"Комбінуємо {first} та {second} в {combined}. Поточний heap: {wires}")

    print("Загальна вартість комбінування дротів:", total_cost)

if __name__ == "__main__":
    main()