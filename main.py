import numpy as np

sales = np.genfromtxt(
    "data/--file--name.csv",
    delimiter=",",
    dtype=None,
    names=True,
    encoding="utf-8"
)

total_sales = np.nansum(sales["Total_Revenue"])

total_units_sold = np.nansum(sales["Units_Sold"])

avg_sales = np.nanmean(sales["Total_Revenue"])

min_sales = np.nanmin(sales["Total_Revenue"])

max_sales = np.nanmax(sales["Total_Revenue"])

best_indexing = np.argmax(sales["Units_Sold"])
best_product = sales["Item_Type"][best_indexing]
best_units_sold = sales["Units_Sold"][best_indexing]

product_with_highest_revenue_index = np.nanargmax(sales["Total_Revenue"])
best_product_revenue = sales["Item_Type"][product_with_highest_revenue_index]
best_product_revenue_amount = sales["Total_Revenue"][product_with_highest_revenue_index]

product_with_lowest_revenue_index = np.nanargmin(sales["Total_Revenue"])
lowest_product_revenue = sales["Item_Type"][product_with_lowest_revenue_index]
lowest_product_revenue_amount = sales["Total_Revenue"][product_with_lowest_revenue_index]


while True:
    print("\n----Sales_Analysis----\n")
    print("1. Total sales")
    print("2. Total units sold")
    print("3. Average sales")
    print("4. Minimum sales")
    print("5. Maximum sales")
    print("6. Best selling product")
    print("7. Product with highest revenue")
    print("8. Product with lowest  revenue")
    print("9. EXIT")

    print()
    user = (input("ENTER YOUR CHOUSE :"))

    if user == "1":
        print("Total_sales: $",round(total_sales,2))
    elif user == "2":
        print("Total units sold:",total_units_sold)
    elif user == "3":
        print("Average sales: $", round(avg_sales, 2))
    elif user == "4":
        print("Minimum sales: $", min_sales)
    elif user == "5":
        print("Maximum_sales: $", max_sales)
    elif user == "6":
        print("Best_selling_product:",best_product)
        print("Units sold:", best_units_sold)
    elif user == "7":
        print("Product with highest revenue:", best_product_revenue)
        print("Revenue amount:", best_product_revenue_amount)
    elif user == "8":
        print("Product with lowest revenue:", lowest_product_revenue)
        print("Revenue amount:", lowest_product_revenue_amount)
    elif user == "9":
        print("Thank You!")
        break


