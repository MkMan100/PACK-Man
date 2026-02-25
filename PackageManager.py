# 1. Ask for max items
max_items = 0
while max_items <= 0:
    max_items_str = input("Enter the maximum number of items: ")

    if max_items_str.isdigit():
        max_items = int(max_items_str)
        if max_items <= 0:
            print("Error: Please enter a number greater than 0.")
    else:
        print("Error: Invalid input. Please enter a whole number.")

current_package_weight = 0
packages_sent = 0
total_weight_sent = 0
max_unused_capacity = -1
worst_package_number = 0
item_count = 0
keep_going = True

# 2. loop for items
while item_count < max_items and keep_going == True:
    item_weight_str = input(f"Enter weight for item {item_count + 1} (1-10 kg, or 0 to stop): ")

    if item_weight_str.isdigit():
        weight = int(item_weight_str)

        if weight == 0:
            keep_going = False
        else:
            if weight >= 1 and weight <= 10:
                # 3. Package logic
                if current_package_weight + weight > 20:
                    packages_sent = packages_sent + 1
                    total_weight_sent = total_weight_sent + current_package_weight

                    unused = 20 - current_package_weight
                    if unused > max_unused_capacity:
                        max_unused_capacity = unused
                        worst_package_number = packages_sent

                    current_package_weight = weight
                else:
                    current_package_weight = current_package_weight + weight

                item_count = item_count + 1
            else:
                print("Error: Weight must be between 1 and 10 kg.")
    else:
        print("Error: Invalid input. Please enter a whole number.")

# 4. Handle the last package
if current_package_weight > 0:
    packages_sent = packages_sent + 1
    total_weight_sent = total_weight_sent + current_package_weight
    unused = 20 - current_package_weight
    if unused > max_unused_capacity:
        max_unused_capacity = unused
        worst_package_number = packages_sent

# 5. Display Results
if packages_sent > 0:
    total_unused = (packages_sent * 20) - total_weight_sent
    print("\n--- FINAL RESULTS ---")
    print("Number of packages sent:", packages_sent)
    print("Total weight sent:", total_weight_sent, "kg")
    print("Total unused capacity:", total_unused, "kg")
    print("Package with most unused capacity: #", worst_package_number, " (", max_unused_capacity, "kg)")
else:
    print("No items were shipped.")