
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def sales_analysis(orders):

    if not orders:
        print("No sales available.")
        return

    data = pd.DataFrame(orders)

    print("\n========== SALES ANALYSIS ==========")

    total_sales = data["total"].sum()
    average_sales = data["total"].mean()

    print("Total Revenue: Rs.", total_sales)
    print("Average Order Value: Rs.", average_sales)

    sales = np.array(data["total"])

    print("Highest Sale: Rs.", np.max(sales))
    print("Lowest Sale: Rs.", np.min(sales))

    data.to_csv("reports/sales_report.csv", index=False)

    print("\nSales report saved successfully!")

    plt.bar(data.index + 1, data["total"])

    plt.xlabel("Order Number")
    plt.ylabel("Sales Amount")
    plt.title("Brew & Bean Sales Report")

    plt.savefig("reports/sales_chart.png")
    plt.show()
