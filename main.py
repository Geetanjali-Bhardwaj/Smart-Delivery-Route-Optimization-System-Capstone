        test_graph[second].append((first, 1))

    for number in range(size - 2):
        first = "N" + str(number)
        second = "N" + str(number + 2)
        test_graph[first].append((second, 3))
        test_graph[second].append((first, 3))

    return test_graph


def performance_test():
    print("\nPERFORMANCE TEST")
    print("Graph size | Execution time (milliseconds)")

    sizes = [10, 25, 50, 100]

    for size in sizes:
        test_graph = create_test_graph(size)
        start_time = time.perf_counter()
        shortest_path("N0", "N" + str(size - 1), test_graph)
        end_time = time.perf_counter()

        elapsed = (end_time - start_time) * 1000
        print(size, "|", round(elapsed, 4), "ms")

    print("\nNote: Execution times depend on the computer being used.")


# -------------------- PHASE 4: TESTING AND VALIDATION --------------------

def run_test_cases():
    print("\nTEST CASE VALIDATION")

    path, distance = shortest_path("Warehouse", "Warehouse", graph)
    if path == ["Warehouse"] and distance == 0:
        print("Test 1 - Same start and destination: PASSED")
    else:
        print("Test 1 - Same start and destination: FAILED")

    path, distance = shortest_path("Warehouse", "Hospital", graph)
    if path is not None and distance > 0:
        print("Test 2 - Valid connected route: PASSED")
    else:
        print("Test 2 - Valid connected route: FAILED")

    path, distance = shortest_path("Unknown", "Hospital", graph)
    if path is None:
        print("Test 3 - Invalid location: PASSED")
    else:
        print("Test 3 - Invalid location: FAILED")

    disconnected_graph = {
        "A": [("B", 2)],
        "B": [("A", 2)],
        "C": []
    }
    path, distance = shortest_path("A", "C", disconnected_graph)
    if path is None:
        print("Test 4 - Disconnected locations: PASSED")
    else:
        print("Test 4 - Disconnected locations: FAILED")

    path, distance = shortest_path("Warehouse", "Market", graph)
    if path is not None and distance == 7:
        print("Test 5 - Shortest distance check: PASSED")
    else:
        print("Test 5 - Shortest distance check: FAILED")


# -------------------- PHASE 5: RESULTS AND USER INTERACTION --------------------

print("=" * 55)
print("       SMART DELIVERY ROUTE OPTIMIZATION SYSTEM")
print("=" * 55)

while True:
    print("\nMAIN MENU")
    print("1. View delivery locations")
    print("2. View road network")
    print("3. Find shortest route")
    print("4. Generate greedy delivery schedule")
    print("5. Run performance test")
    print("6. Run test cases")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ").strip()

    if choice == "1":
        show_locations()
    elif choice == "2":
        show_graph()
    elif choice == "3":
        find_shortest_route()
    elif choice == "4":
        create_delivery_schedule()
    elif choice == "5":
        performance_test()
    elif choice == "6":
        run_test_cases()
    elif choice == "7":
        print("Thank you for using the Smart Delivery Route Optimization System.")
        break
    else:
        print("Invalid choice. Please enter a number from 1 to 7.")
