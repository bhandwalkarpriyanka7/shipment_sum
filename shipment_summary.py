import csv


# Read the CSV file and calculate order statistics.
def process_orders(filename):
    shipped_revenue = {}
    pending_orders = {}
    cancelled_orders = 0

    # Open the CSV file and read its rows as dictionaries.
    with open(filename, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        # Process each order and group results by warehouse.
        for order in reader:
            warehouse = order["warehouse"]
            status = order["status"].strip()

            # Initialize warehouse totals if this is a new warehouse.
            if warehouse not in shipped_revenue:
                shipped_revenue[warehouse] = 0.0
                pending_orders[warehouse] = 0

            # Add revenue only for shipped orders.
            if status == "Shipped":
                quantity = int(order["quantity"])
                unit_price = float(order["unit_price"])
                shipped_revenue[warehouse] += quantity * unit_price

            # Count pending orders for each warehouse.
            elif status == "Pending":
                pending_orders[warehouse] += 1

            # Count cancelled orders without adding revenue.
            elif status == "Cancelled":
                cancelled_orders += 1

    return shipped_revenue, pending_orders, cancelled_orders


# Create the summary lines in the required order.
def create_summary(shipped_revenue, pending_orders, cancelled_orders):
    summary_lines = []

    # Add the heading for shipped revenue.
    summary_lines.append("Shipped revenue by warehouse:")

    # Add revenue for each warehouse in alphabetical order.
    for warehouse in sorted(shipped_revenue):
        revenue = shipped_revenue[warehouse]
        summary_lines.append(f"{warehouse}: Rs {revenue:.2f}")

    # Add the total number of cancelled orders.
    summary_lines.append(f"Orders cancelled: {cancelled_orders}")

    # Find the warehouse with the most pending orders.
    if pending_orders:
        most_pending_warehouse = max(
            pending_orders,
            key=pending_orders.get
        )
        most_pending_count = pending_orders[most_pending_warehouse]
    else:
        most_pending_warehouse = "None"
        most_pending_count = 0

    # Add the warehouse with the most pending orders.
    summary_lines.append(
        f"Warehouse with most pending orders: "
        f"{most_pending_warehouse} ({most_pending_count})"
    )

    # Calculate and add total shipped revenue.
    total_revenue = sum(shipped_revenue.values())
    summary_lines.append(f"Total shipped revenue: Rs {total_revenue:.2f}")

    return summary_lines


# Print the summary and save the same lines to summary.txt.
def save_and_print_summary(summary_lines):
    # Print each summary line to the screen.
    for line in summary_lines:
        print(line)

    # Write each summary line to the output file.
    with open("summary.txt", mode="w", encoding="utf-8") as file:
        for line in summary_lines:
            file.write(line + "\n")


# Run the program when this file is executed as a script.
def main():
    # Process the orders from orders.csv.
    shipped_revenue, pending_orders, cancelled_orders = process_orders(
        "orders.csv"
    )

    # Create the summary report.
    summary_lines = create_summary(
        shipped_revenue,
        pending_orders,
        cancelled_orders
    )

    # Display and save the summary report.
    save_and_print_summary(summary_lines)


# Start the program.
if __name__ == "__main__":
    main()
