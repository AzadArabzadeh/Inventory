import pyodbc
from config import Config

def get_inventory_balance():
    conn = pyodbc.connect(Config.CONNECTION_STRING)
    try:
        cursor = conn.cursor()
        cursor.execute("EXEC inventory.usp_InventoryBalance")
        rows = cursor.fetchall()
        columns = [column[0] for column in cursor.description]
        return columns, rows
    except Exception as e:
        print("Error:", e)
        return [], []
    finally:
        conn.close()

if __name__ == "__main__":
    columns, rows = get_inventory_balance()

    if rows:
        print(f"{'SKUCode':<10} {'SKUName':<20} {'FaceValue':<15} {'Category':<15} {'TotalIn':<10} {'TotalOut':<10} {'Balance':<10} {'BalanceValue':<20}")
        print("-" * 120)

        for row in rows:
            print(f"{row.SKUCode:<10} {row.SKUName:<20} {str(row.FaceValue):<15} {row.CategoryName:<15} {row.TotalIn:<10} {row.TotalOut:<10} {row.Balance:<10} {str(row.BalanceValue):<20}")
    else:
        print("No data found.")
