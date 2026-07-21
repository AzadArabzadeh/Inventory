# inventory_service.py
from database.db_helper import execute_procedure, execute_procedure_fetch
import pyodbc
from config import Config


def initial_inventory(warehouse_code, sku_code, quantity, reference_no=None, user_name="admin", notes=None):
    params = [
        warehouse_code,
        sku_code,
        quantity,
        reference_no,
        user_name,
        notes
    ]
    return execute_procedure("inventory.usp_InitialInventory", params)


def buy_inventory(warehouse_code, sku_code, quantity, reference_no=None, user_name="admin", notes=None):
    params = [
        warehouse_code,
        sku_code,
        quantity,
        reference_no,
        user_name,
        notes
    ]
    return execute_procedure("inventory.usp_BuyInventory", params)


def sell_inventory(warehouse_code, sku_code, quantity, reference_no=None, user_name="admin", notes=None):
    params = [
        warehouse_code,
        sku_code,
        quantity,
        reference_no,
        user_name,
        notes
    ]
    return execute_procedure("inventory.usp_SellInventory", params)


def add_inventory(warehouse_code, sku_code, quantity, reference_no=None, notes=None, user_name="admin"):
    params = [
        warehouse_code,
        sku_code,
        quantity,
        reference_no,
        notes,
        user_name
    ]
    return execute_procedure("inventory.usp_AddInventory", params)


def less_inventory(warehouse_code, sku_code, quantity, reference_no=None, notes=None, user_name="admin"):
    params = [
        warehouse_code,
        sku_code,
        quantity,
        reference_no,
        notes,
        user_name
    ]
    return execute_procedure("inventory.usp_LessInventory", params)


# ✅ FIXED DAMAGE FUNCTION
def damage_inventory(warehouse_code, sku_code, quantity, reference_no=None, notes=None, user_name="admin"):
    """
    Records damaged inventory.
    Parameter order MUST match stored procedure:
    WarehouseCode, SKUCode, Quantity, ReferenceNo, Notes, UserName
    """

    params = [
        warehouse_code,
        sku_code,
        quantity,
        reference_no,
        notes,
        user_name
    ]

    return execute_procedure("inventory.usp_DamageInventory", params)


def expiry_inventory(warehouse_code, sku_code, quantity, reference_no=None, user_name="admin", notes=None):
    params = [
        warehouse_code,
        sku_code,
        quantity,
        reference_no,
        user_name,
        notes
    ]
    return execute_procedure("inventory.usp_ExpiryInventory", params)


def return_inventory(warehouse_code, sku_code, quantity, reference_no=None, user_name="admin", notes=None):
    params = [
        warehouse_code,
        sku_code,
        quantity,
        reference_no,
        user_name,
        notes
    ]
    return execute_procedure("inventory.usp_ReturnInventory", params)


def transfer_inventory(from_warehouse, to_warehouse, sku_code, quantity, reference_no=None, user_name="admin", notes=None):
    params = [
        from_warehouse,
        to_warehouse,
        sku_code,
        quantity,
        reference_no,
        user_name,
        notes
    ]
    return execute_procedure("inventory.usp_WarehouseTransfer", params)


#----------------------------


def get_inventory_flow():
    """
    Returns the full inventory transaction flow report.
    Uses execute_procedure_fetch to return a list of record dicts.
    """
    return execute_procedure_fetch("inventory.usp_InventoryFlow", [])

#----------------------------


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