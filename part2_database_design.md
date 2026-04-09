## Schema Design

### Company
- id (Primary Key)
- name

### Warehouse
- id (Primary Key)
- company_id (Foreign Key)
- name

### Product
- id (Primary Key)
- name
- sku (Unique)
- price

### Inventory
- id (Primary Key)
- product_id (Foreign Key)
- warehouse_id (Foreign Key)
- quantity

### Supplier
- id (Primary Key)
- name
- contact_email

### ProductSupplier
- product_id (Foreign Key)
- supplier_id (Foreign Key)

### InventoryLog
- id (Primary Key)
- product_id
- warehouse_id
- change_quantity
- timestamp

### Bundle
- id (Primary Key)
- name

### BundleItems
- bundle_id (Foreign Key)
- product_id (Foreign Key)
- quantity

---

## Gaps / Questions

- Can a product have multiple suppliers or only one?
- What exactly is considered "recent sales activity"?
- Can inventory go negative or should it be restricted?
- Are bundles treated like normal products?
- Do we need to keep deleted data (soft delete)?

---

## Design Decisions

- SKU is kept unique to avoid duplicate products
- Separate Inventory table is used to handle multiple warehouses
- InventoryLog helps in tracking stock changes over time
- Many-to-many relationship is used between product and supplier
- Bundle tables are added to support grouped products