from datetime import datetime
import uuid


class StoreLinkClient:


    def __init__(self):
        self.stores = {
            47: {
                "id": 47,
                "name": "Praque Downtown"
            },
            102: {
                "id": 102,
                "name": "Brno Central"
            }
        }

        self.inventory = {
            (47, "8847291"): 4,
            (102, "8847291"): 2,
        }

        self.pos = {
            (47, "8847291"): 13,
            (102, "8847291"): 102,
        }

        self.skus = {
            "8847291": {
                "sku": "8847291",
                "name": "Madeta Butter 250g",
                "category": "Dairy",
                "supplier_id": "SUP-001"
            }
        }
        self.suppliers = {
            "SUP-001" : {
                "id": "SUP-001",
                "name": "Medeta",
                "lead_time_days":2
            }
        }

        self.orders = {}

    # Store API
    def list_stores(self):
        return list(self.stores.values())

    def get_store(self, store_id):
        return self.stores.get(store_id)

    # Inventory API

    def get_inventory(self, store_id, sku):
        return self.inventory.get((store_id, sku), 0)

    # POS API
    def get_pos(self, store_id, sku):
        return self.pos.get((store_id, sku), 0)

    # SKU API
    def get_sku(self, sku):
        return self.skus.get(sku)


    # Supplier API
    def get_supplier(self, supplier_id):
        return self.suppliers.get(supplier_id)

    # Replenishment API
    def create_replenishment(self, store_id, sku, quantity):
        order_id = str(uuid.uuid4())[:8]

        order = {
            "order_id": order_id,
            "store_id": store_id,
            "sku": sku,
            "quantity": quantity,
            "status": "CREATED",
            "created_at": datetime.utcnow().isoformat()
        }
        self.orders[order_id] = order

        return order_id
    def get_replenishment(self, order_id):
        return self.orders.get(order_id)