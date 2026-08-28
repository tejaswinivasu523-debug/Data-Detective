import pandas as pd
import matplotlib.pyplot as plt

print("=" * 50)
print("DATA DETECTIVE - WEEK 3")
print("=" * 50)

file = input("Enter CSV filename (example: data.csv): ")

try:
    data = pd.read_csv(file)

    while True:
        print("\nWhat do you want to do?")
        print("1. Show data")
        print("2. Bar chart")
        print("3. Line chart")
        print("4. Histogram")
        print("5. Save bar chart")
        print("6. Chart a selected numeric column")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print(data)

        elif choice == "2":
            if "name" in data.columns and "score" in data.columns:
                plt.bar(data["name"], data["score"])
                plt.title("Score by Person")
                plt.xlabel("Name")
                plt.ylabel("Score")
                plt.xticks(rotation=30)
                plt.tight_layout()
                plt.show()
            else:
                print("Needs name and score columns.")

        elif choice == "3":
            if "name" in data.columns and "score" in data.columns:
                plt.plot(data["name"], data["score"], marker="o")
                plt.title("Score Trend")
                plt.xlabel("Name")
                plt.ylabel("Score")
                plt.xticks(rotation=30)
                plt.tight_layout()
                plt.show()
            else:
                print("Needs name and score columns.")

        elif choice == "4":
            if "score" in data.columns:
                plt.hist(data["score"])
                plt.title("Score Distribution")
                plt.xlabel("Score")
                plt.ylabel("Frequency")
                plt.show()
            else:
                print("Needs a score column.")

        elif choice == "5":
            if "name" in data.columns and "score" in data.columns:
                plt.bar(data["name"], data["score"])
                plt.title("Score by Person")
                plt.xlabel("Name")
                plt.ylabel("Score")
                plt.tight_layout()
                plt.savefig("score_chart.png")
                print("Saved as score_chart.png")
                plt.show()
            else:
                print("Needs name and score columns.")

        elif choice == "6":
            numeric = data.select_dtypes(include="number").columns.tolist()
            print("Numeric columns:", numeric)
            column = input("Enter numeric column: ")
            if column in numeric:
                plt.hist(data[column])
                plt.title("Distribution of " + column)
                plt.xlabel(column)
                plt.ylabel("Frequency")
                plt.show()
            else:
                print("Invalid numeric column.")

        elif choice == "7":
            print("Week 3 completed!")
            break
        else:
            print("Invalid choice.")

except FileNotFoundError:
    print("File not found. Check the CSV filename.")