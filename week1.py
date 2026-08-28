import pandas as pd

print("=" * 50)
print("DATA DETECTIVE - WEEK 1")
print("=" * 50)

file = input("Enter CSV filename (example: data.csv): ")

try:
    data = pd.read_csv(file)

    while True:
        print("\nWhat do you want to see?")
        print("1. Show complete data")
        print("2. Show first 3 rows")
        print("3. Show dataset size")
        print("4. Show column names")
        print("5. Show one column")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print(data)
        elif choice == "2":
            print(data.head(3))
        elif choice == "3":
            print("Rows:", data.shape[0])
            print("Columns:", data.shape[1])
        elif choice == "4":
            print("Columns:", data.columns.tolist())
        elif choice == "5":
            print("Available columns:", data.columns.tolist())
            column = input("Enter column name: ")
            if column in data.columns:
                print(data[column])
            else:
                print("Column not found.")
        elif choice == "6":
            print("Week 1 completed!")
            break
        else:
            print("Invalid choice.")

except FileNotFoundError:
    print("File not found. Keep the CSV in the same folder.")