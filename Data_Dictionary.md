# Project Data Dictionary

This document outlines the schema of the generated retail dataset.

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| **Order_ID** | `str` | Unique identifier for the transaction. |
| **Order_Date** | `str` | Date the order was placed. |
| **Region** | `str` | Geographic region of the customer. |
| **Category** | `str` | Product category (Electronics, Apparel, etc.). |
| **Units** | `float64` | Number of items purchased. |
| **Price** | `float64` | Selling price per unit. |
| **Discount** | `float64` | No description available. |
| **Shipping** | `str` | No description available. |
| **Gross_Revenue** | `float64` | No description available. |
| **Discount_Amount** | `float64` | No description available. |
| **Net_Revenue** | `float64` | Total revenue after discounts. |
| **Unit_Cost** | `float64` | No description available. |
| **Total_Cost** | `float64` | No description available. |
| **Profit** | `float64` | Net revenue minus product cost and shipping. |
| **Profit_Margin** | `float64` | Percentage of profit relative to revenue. |
| **Month** | `str` | No description available. |

**Total Rows:** 6000
