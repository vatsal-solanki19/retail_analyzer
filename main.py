import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

sns.set_theme(style="whitegrid", palette="viridis")

class RetailAnalyzer:

    def __init__(self):
        self.data = None
        self.sales_col = None
        self.quantity_col = None
        self.product_col = None
        self.category_col = None
        self.date_col = None
        self.price_col = None

    def load_data(self):
        path = input("\nEnter CSV File Name: ").strip()
        try:
            self.data = pd.read_csv(path)
            self.data.columns = (self.data.columns.str.strip().str.lower())
            print("\nData Loaded Successfully!")
            print("Total Records:", len(self.data))
            self.detect_columns()
        except:
            print("Error: CSV File Not Found!")

    def detect_columns(self):
        columns = self.data.columns
        aliases = {
            "sales_col": ["total sales", "sales", "revenue"],
            "quantity_col": ["quantity sold", "quantity", "qty"],
            "product_col": ["product", "product name"],
            "category_col": ["category", "product category"],
            "date_col": ["date", "order date"],
            "price_col": ["price", "unit price"]
        }

        for attribute, names in aliases.items():
            value = next((name for name in names if name in columns),None)
            setattr(self, attribute, value)

        for col in [self.sales_col, self.quantity_col, self.price_col]:
            if col:
                self.data[col] = pd.to_numeric(self.data[col], errors="coerce")
        if self.date_col:
            self.data[self.date_col] = pd.to_datetime(self.data[self.date_col], errors="coerce")

    def check_data(self):
        if self.data is None:
            print("\nPlease Load Data First!")
            return False
        if self.data.empty:
            print("\nDataset Is Empty!")
            return False
        return True

    def explore_data(self):
        if not self.check_data():
            return
        while True:
            print("\n========== EXPLORE DATA ==========")
            print("1. First 5 Records")
            print("2. Last 5 Records")
            print("3. Complete Dataset")
            print("4. Dataset Information")
            print("5. Column Data Types")
            print("6. Statistical Summary")
            print("7. Back To Main Menu")

            ch = input("Enter Choice: ").strip()

            if ch == "1":
                print(self.data.head())

            elif ch == "2":
                print(self.data.tail())

            elif ch == "3":
                print(self.data.to_string(index=False))

            elif ch == "4":
                self.data.info()

            elif ch == "5":
                print(self.data.dtypes)

            elif ch == "6":
                print(self.data.describe(include="all"))

            elif ch == "7":
                break

            else:
                print("Invalid Choice!")

    def clean_data(self):

        if not self.check_data():
            return
        while True:
            print("\n========== DATA CLEANING ==========")
            print("1. Check Missing Values")
            print("2. Remove Missing Records")
            print("3. Fill Missing Values")
            print("4. Show Duplicate Records")
            print("5. Remove Duplicate Records")
            print("6. Back To Main Menu")

            ch = input("Enter Choice: ").strip()

            if ch == "1":
                print(self.data.isnull().sum())

            elif ch == "2":
                before = len(self.data)
                self.data.dropna(inplace=True)
                print("Removed Records:", before - len(self.data))

            elif ch == "3":
                print("1. Fill With Zero")
                print("2. Fill Numeric Columns With Mean")
                print("3. Fill Numeric Columns With Median")
                print("4. Fill All Columns With Mode")

                option = input("Enter Choice: ").strip()

                if option == "1":
                    self.data.fillna(0, inplace=True)

                elif option == "2":
                    for col in self.data.select_dtypes(include="number"):
                        self.data[col] = self.data[col].fillna(self.data[col].mean())

                elif option == "3":
                    for col in self.data.select_dtypes(include="number"):
                        self.data[col] = self.data[col].fillna(self.data[col].median())

                elif option == "4":
                    for col in self.data.columns:
                        mode = self.data[col].mode()
                        if not mode.empty:
                            self.data[col] = self.data[col].fillna(mode.iloc[0])
                else:
                    print("Invalid Choice!")
                    continue
                print("Missing Values Handled Successfully!")

            elif ch == "4":
                print(self.data[self.data.duplicated()])

            elif ch == "5":
                before = len(self.data)
                self.data.drop_duplicates(inplace=True)
                print("Duplicates Removed:", before - len(self.data))

            elif ch == "6":
                break

            else:
                print("Invalid Choice!")

    def sales_analysis(self):
        if not self.check_data():
            return
        
        if not self.sales_col:
            print("Sales Column Not Found!")
            return
        sales = self.data[self.sales_col].dropna()

        if sales.empty:
            print("No Valid Sales Data!")
            return

        while True:
            print("\n========== SALES ANALYSIS ==========")
            print("1. Total Sales")
            print("2. Average Sales")
            print("3. Maximum Sales")
            print("4. Minimum Sales")
            print("5. Total Quantity Sold")
            print("6. Most Popular Product")
            print("7. Category Wise Sales")
            print("8. Product Wise Sales")
            print("9. Back To Main Menu")

            ch = input("Enter Choice: ").strip()

            if ch == "1":
                print("Total Sales:", round(sales.sum(), 2))

            elif ch == "2":
                print("Average Sales:", round(sales.mean(), 2))

            elif ch == "3":
                print("Maximum Sales:", sales.max())

            elif ch == "4":
                print("Minimum Sales:", sales.min())

            elif ch == "5":
                if self.quantity_col:
                    print("Total Quantity:",self.data[self.quantity_col].sum())
                else:
                    print("Quantity Column Not Found!")

            elif ch == "6":
                if self.product_col and self.quantity_col:
                    product = self.data.groupby(self.product_col)[self.quantity_col].sum()
                    print("Most Popular Product:", product.idxmax())
                else:
                    print("Product Or Quantity Column Not Found!")

            elif ch == "7":
                        if self.category_col:
                            result = self.data.groupby(self.category_col)[self.sales_col].sum().sort_values(ascending=False)
        
                            print(result)
        
                        else:
                            print("Category Column Not Found!")
        
            elif ch == "8":
        
                        if self.product_col:
        
                            result = self.data.groupby(self.product_col)[self.sales_col].sum().sort_values(ascending=False
                            )
        
                            print(result)
        
                        else:
                            print("Product Column Not Found!")
        
            elif ch == "9":
                        break
        
            else:
                print("Invalid Choice!")

    def visualization(self):
        if not self.check_data():
            return
        if not self.sales_col:
            print("Sales Column Not Found!")
            return

        while True:
            print("\n========== DATA VISUALIZATION ==========")
            print("1. Category Wise Bar Chart")
            print("2. Sales Pie Chart")
            print("3. Sales Trend Line Chart")
            print("4. Price vs Sales Scatter Plot")
            print("5. Sales Distribution Histogram")
            print("6. Product Wise Sales Chart")
            print("7. Back To Main Menu")

            ch = input("Enter Choice: ").strip()

            try:

                if ch == "1":

                    if not self.category_col:
                        print("Category Column Not Found!")
                        continue

                    result = self.data.groupby(self.category_col)
                    [self.sales_col].sum().sort_values(ascending=False)
                    result.plot(kind="bar", figsize=(10, 5))
                    plt.title("Category Wise Sales")
                    plt.xlabel("Category")
                    plt.ylabel("Total Sales")
                    plt.xticks(rotation=45)
                    plt.tight_layout()
                    plt.show()

                elif ch == "2":

                    if not self.category_col:
                        print("Category Column Not Found!")
                        continue
                    result = self.data.groupby(self.category_col)[self.sales_col].sum()
                    result.plot(
                        kind="pie",
                        autopct="%1.1f%%",
                        figsize=(8, 8)
                    )
                    plt.title("Category Wise Sales Distribution")
                    plt.ylabel("")
                    plt.tight_layout()
                    plt.show()

                elif ch == "3":
                    if not self.date_col:
                        print("Date Column Not Found!")
                        continue
                    daily = self.data.groupby(self.date_col)[self.sales_col].sum().sort_index()
                    daily.plot(figsize=(10, 5), marker="o")
                    plt.title("Daily Sales Trend")
                    plt.xlabel("Date")
                    plt.ylabel("Total Sales")
                    plt.tight_layout()
                    plt.show()

                elif ch == "4":
                    if not self.price_col:
                        print("Price Column Not Found!")
                        continue
                    sns.scatterplot(
                        data=self.data,
                        x=self.price_col,
                        y=self.sales_col
                    )
                    plt.title("Price vs Total Sales")
                    plt.tight_layout()
                    plt.show()

                elif ch == "5":
                    self.data[self.sales_col].dropna().plot(
                        kind="hist",
                        bins=15,
                        figsize=(9, 5)
                    )
                    plt.title("Sales Distribution")
                    plt.xlabel("Sales")
                    plt.tight_layout()
                    plt.show()

                elif ch == "6":
                    if not self.product_col:
                        print("Product Column Not Found!")
                        continue
                    result = self.data.groupby(self.product_col)[self.sales_col].sum().sort_values(ascending=False).head(10)
                    result.plot(kind="bar", figsize=(10, 5))
                    plt.title("Top 10 Products By Sales")
                    plt.xlabel("Product")
                    plt.ylabel("Sales")
                    plt.xticks(rotation=45)
                    plt.tight_layout()
                    plt.show()

                elif ch == "7":
                    break

                else:
                    print("Invalid Choice!")

            except Exception as e:
                print("Visualization Error:", e)

    def generate_report(self):
        if not self.check_data():
            return
        print("\n" + "=" * 45)
        print("RETAIL SALES ANALYSIS REPORT")
        print("=" * 45)
        print("Generated On:", datetime.now().strftime("%d-%m-%Y %H:%M"))
        print("Total Records:", len(self.data))
        print("Total Columns:", len(self.data.columns))
        print("Missing Values:", self.data.isnull().sum().sum())
        print("Duplicate Records:", self.data.duplicated().sum())

        if self.sales_col:
            sales = self.data[self.sales_col].dropna()
            print("\n---------- SALES SUMMARY ----------")
            print("Total Sales:", round(sales.sum(), 2))
            print("Average Sales:", round(sales.mean(), 2))
            print("Maximum Sales:", sales.max())
            print("Minimum Sales:", sales.min())

        if self.quantity_col:
            print("Total Quantity Sold:",self.data[self.quantity_col].sum())

        if self.product_col and self.quantity_col:
            popular = self.data.groupby(self.product_col)[self.quantity_col].sum()
            if not popular.empty:
                print("Most Popular Product:", popular.idxmax())

        if self.category_col and self.sales_col:
            print("\n---------- CATEGORY SUMMARY ----------")
            print(self.data.groupby(self.category_col)[self.sales_col].sum().sort_values(ascending=False))
        print("\n" + "=" * 45)

        save = input("Save Report? (y/n): ").lower()

        if save == "y":

            filename = "Retail_Sales_Report.txt"

            with open(filename, "w", encoding="utf-8") as file:
                file.write("RETAIL SALES ANALYSIS REPORT\n")
                file.write("=" * 40 + "\n")
                file.write(f"Generated: {datetime.now()}\n")
                file.write(f"Records: {len(self.data)}\n")
                file.write(f"Missing Values: {self.data.isnull().sum().sum()}\n")

                if self.sales_col:
                    file.write(f"Total Sales: {self.data[self.sales_col].sum()}\n")
                    file.write(f"Average Sales: {self.data[self.sales_col].mean()}\n")
                file.write("\n")
                file.write(self.data.describe().to_string())
            print("Report Saved Successfully:", filename)

    def export_data(self):
        if not self.check_data():
            return
        filename = input("Enter Export File Name (cleaned_sales.csv): ").strip()

        if not filename:
            filename = "cleaned_sales.csv"
        if not filename.lower().endswith(".csv"):
            filename += ".csv"
        self.data.to_csv(filename, index=False)
        print("Data Exported Successfully:", filename)

    def menu(self):
        while True:
            print("\n" + "=" * 45)
            print("       RETAIL SALES DATA ANALYZER")
            print("=" * 45)
            print("1. Explore Data")
            print("2. Data Cleaning")
            print("3. Sales Analysis")
            print("4. Data Visualization")
            print("5. Generate Sales Report")
            print("6. Export Cleaned Data")
            print("7. Load Another CSV File")
            print("8. Exit")

    def start_program(self):
            
            choice = input("\nEnter Choice (1-8): ").strip()

            if choice == "1":
                self.explore_data()

            elif choice == "2":
                self.clean_data()

            elif choice == "3":
                self.sales_analysis()

            elif choice == "4":
                self.visualization()

            elif choice == "5":
                self.generate_report()

            elif choice == "6":
                self.export_data()

            elif choice == "7":
                self.load_data()

            elif choice == "8":
                print("\nThank You For Using Retail Sales Data Analyzer!")
            

            else:
                print("Invalid Choice! Enter Between 1-8.")

s1 = RetailAnalyzer()
while True:
    print("\n" + "=" * 45)
    print("       RETAIL SALES DATA ANALYZER")
    print("=" * 45)
    print("1. Explore Data")
    print("2. Data Cleaning")
    print("3. Sales Analysis")
    print("4. Data Visualization")
    print("5. Generate Sales Report")
    print("6. Export Cleaned Data")
    print("7. Load Another CSV File")
    print("8. Exit")

    
    choice = input("\nEnter Choice (1-8): ").strip()

    if choice == "1":
        s1.explore_data()

    elif choice == "2":
        s1.clean_data()

    elif choice == "3":
        s1.sales_analysis()

    elif choice == "4":
        s1.visualization()

    elif choice == "5":
        s1.generate_report()

    elif choice == "6":
        s1.export_data()

    elif choice == "7":
        s1.load_data()

    elif choice == "8":
        print("\nThank You For Using Retail Sales Data Analyzer!")
        break

    else:
        print("Invalid Choice! Enter Between 1-8.")