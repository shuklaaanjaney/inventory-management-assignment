## Approach
To implement the low stock alerts:
- I fetch all inventory records for a company
- Then I check which products have stock less than a threshold
- I also attach supplier details for reordering
- I assumed a fixed threshold value for simplicity

## Implementation

```python
@app.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
def low_stock_alerts(company_id):
    try:
        alerts = []

        inventories = db.session.query(Inventory).join(Warehouse).filter(
            Warehouse.company_id == company_id
        ).all()

        for inv in inventories:
            product = Product.query.get(inv.product_id)

            threshold = 20  # assumed value

            if inv.quantity < threshold:
                supplier = ProductSupplier.query.filter_by(product_id=product.id).first()
                supplier_data = None

                if supplier:
                    sup = Supplier.query.get(supplier.supplier_id)
                    supplier_data = {
                        "id": sup.id,
                        "name": sup.name,
                        "contact_email": sup.contact_email
                    }

                alerts.append({
                    "product_id": product.id,
                    "product_name": product.name,
                    "sku": product.sku,
                    "warehouse_id": inv.warehouse_id,
                    "current_stock": inv.quantity,
                    "threshold": threshold,
                    "supplier": supplier_data
                })

        return {
            "alerts": alerts,
            "total_alerts": len(alerts)
        }

    except Exception as e:
        return {"error": str(e)}, 500