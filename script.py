import csv

def analyze_inventory():
    file_path = 'inventory_data.csv'
    # Printing the header for the output
    print(f"{'Product ID':<15} | {'Category':<15}")
    print("-" * 35)
    
    try:
        with open(file_path, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Core logic: check if stock_level is below reorder_threshold
                if float(row['stock_level']) < float(row['reorder_threshold']):
                    print(f"{row['product_id']:<15} | {row['category']:<15}")
    except FileNotFoundError:
        print("Error: inventory_data.csv not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    analyze_inventory()