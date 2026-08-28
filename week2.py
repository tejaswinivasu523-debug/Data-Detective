import pandas as pd

print("=" * 50)
print("DATA DETECTIVE - WEEK 2")
print("=" * 50)

file = input("Enter CSV filename (example: data.csv): ")

try:
    data = pd.read_csv(file)

    while True:
        print("\nWhat do you want to know?")
        print("1. Number of records")
        print("2. Average of a column")
        print("3. Highest value")
        print("4. Lowest value")
        print("5. Find top scorer")
        print("6. Filter values")
        print("7. Average score by city")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Number of records:", len(data))

        elif choice == "2":
            print("Numeric columns:", data.select_dtypes(include="number").columns.tolist())
            column = input("Enter numeric column: ")
            if column in data.columns:
                print("Average:", data[column].mean())
            else:
                print("Column not found.")

        elif choice == "3":
            column = input("Enter numeric column: ")
            if column in data.columns:
                print("Highest:", data[column].max())
            else:
                print("Column not found.")

        elif choice == "4":
            column = input("Enter numeric column: ")
            if column in data.columns:
                print("Lowest:", data[column].min())
            else:
                print("Column not found.")

        elif choice == "5":
            if "name" in data.columns and "score" in data.columns:
                top = data["score"].idxmax()
                print("Top scorer:", data.loc[top, "name"])
                print("Score:", data.loc[top, "score"])
            else:
                print("This option needs name and score columns.")

        elif choice == "6":
            column = input("Enter numeric column: ")
            if column in data.columns:
                try:
                    number = float(input("Show values above: "))
                    print(data[data[column] > number])
                except ValueError:
                    print("Enter a valid number.")
            else:
                print("Column not found.")

        elif choice == "7":
            if "city" in data.columns and "score" in data.columns:
                print(data.groupby("city")["score"].mean())
            else:
                print("This option needs city and score columns.")

        elif choice == "8":
            print("Week 2 completed!")
            break
        else:
            print("Invalid choice.")

except FileNotFoundError:
    print("File not found. Check the CSV filename.")