import pandas as pd
import matplotlib.pyplot as plt

print("=" * 50)
print("DATA DETECTIVE - WEEK 4")
print("=" * 50)

file = input("Enter CSV filename: ")

try:
    data = pd.read_csv(file)

    while True:
        print("\nWhat do you want to do?")
        print("1. Show dataset information")
        print("2. Check missing values")
        print("3. Remove extra spaces")
        print("4. Fill missing values")
        print("5. Drop incomplete rows")
        print("6. Show current data")
        print("7. Make a histogram")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Rows:", data.shape[0])
            print("Columns:", data.shape[1])
            print("Column names:", data.columns.tolist())
            print(data.head())

        elif choice == "2":
            print("Missing values:")
            print(data.isnull().sum())

        elif choice == "3":
            for column in data.select_dtypes(include="object").columns:
                data[column] = data[column].str.strip()
            print("Extra spaces removed.")

        elif choice == "4":
            data = data.fillna(0)
            print("Missing values filled with 0.")

        elif choice == "5":
            before = len(data)
            data = data.dropna()
            print("Rows removed:", before - len(data))

        elif choice == "6":
            print(data)

        elif choice == "7":
            numeric = data.select_dtypes(include="number").columns.tolist()
            print("Numeric columns:", numeric)
            column = input("Enter numeric column: ")
            if column in numeric:
                plt.hist(data[column])
                plt.title("Distribution of " + column)
                plt.xlabel(column)
                plt.ylabel("Frequency")
                plt.tight_layout()
                plt.savefig("final_chart.png")
                print("Saved as final_chart.png")
                plt.show()
            else:
                print("Invalid numeric column.")

        elif choice == "8":
            print("Week 4 completed! Data Detective v1.0")
            break
        else:
            print("Invalid choice.")

except FileNotFoundError:
    print("File not found. Check the CSV filename.")
except Exception as error:
    print("Something went wrong:", error)