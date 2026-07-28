from pydantic.v1.validators import ordered_dict_validator

from app.storelink import StoreLinkClient

from app.audit import app_logger, audit_logger
storelink = StoreLinkClient()

def get_inventory(store_id: int, sku: str):
    inventory = storelink.get_inventory(store_id, sku)

    return {
        "store_id": store_id,
        "sku": sku,
        "inventory": inventory
    }
def get_pos(store_id: int, sku: str):
    sales = storelink.get_pos(store_id, sku)
    return {
        "store_id": store_id,
        "sku": sku,
        "last_24_sales": sales
    }
def get_store(store_id: int):
    return storelink.get_store(store_id)

def get_sku(sku: str):
    return storelink.get_sku(sku)

def get_supplier(supplier_id: str):
    return storelink.get_supplier(supplier_id)
def create_replenishment(store_id: int, sku: str, quantity: int):
    return storelink.create_replenishment(
        store_id,
        sku,
        quantity
    )

def analyze_inventory(sku:str, store_ids: list[int], threshold: int = 6):
    results =[]

    for store_id in store_ids:
        inventory = storelink.get_inventory(store_id, sku)
        sales = storelink.get_pos(store_id, sku)
        gap = sales - inventory
        needs_replenishment = gap > threshold
        order = None

        app_logger.info(f"Checking inventory | store={store_id} sku={sku}")
        audit_logger.info(
            f"Store {store_id}: "
            f"Inventory={inventory}, "
            f"Sales={sales}, "
            f"Gap={gap}"
        )
        if needs_replenishment:
            order = storelink.create_replenishment(
                store_id,
                sku,
                gap
            )
            app_logger.info(
                f"Order created | store={store_id} "
                f"order={order['order_id']}"
            )
            audit_logger.info(
                f"Created replenishment order "
                f"{order['order_id']} "
                f"for Store {store_id}"
            )

        results.append({
            "store_id": store_id,
            "inventory": inventory,
            "last_24_sales": sales,
            "gap": gap,
            "needs_replenishment": needs_replenishment,
            "order": order
        }
        )
    return {
        "sku":sku,
        "threshold":threshold,
        "stores": results
    }