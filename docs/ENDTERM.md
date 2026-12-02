# Stockroom design and analysis

## Problem and aim

Sales and warehouse staff at a phone-accessories wholesaler need to know how much stock they can still promise while orders from different channels are open. Counting everything on the shelf as available can commit the same charger twice.

**Aim.** Keep each order, receipt and reservation consistent with the physical stock and its movement history in one warehouse.

| Objective | Observable result |
| --- | --- |
| Prevent an order from consuming previously reserved stock | With 10 physical and 6 reserved, a request for 5 is rejected and availability stays at 4. |
| Receive a supplier delivery in parts | Receive 6 of 10, retry the same receipt, then receive 4. Two receipts account for 10 units. |
| Make catalogue lookup usable by multilingual staff | Searching the charger SKU returns one row. Changing to Russian or Kazakh updates the controls and survives a reload. |
| Keep administrative decisions traceable | An authorised administrator can change staff access with a reason. The audit record identifies the actor. A manager cannot perform the same change. |

## Competitor analysis

| Product | Capability in the source | Limitation for our one-warehouse demo | Stockroom decision |
| --- | --- | --- | --- |
| [Shopify inventory](https://help.shopify.com/en/manual/inventory-and-locations/fundamentals/inventory-states) | Shows on-hand, available, committed, unavailable and incoming units by location. | A broader set of states takes more explanation for our shelf-and-reserve exercise. | Show on-hand, reserved and available side by side. Expose the movement behind each change. |
| [Odoo Inventory](https://github.com/odoo/odoo/blob/19.0/addons/stock/models/stock_move.py#L1914-L1919) | The stock move reservation method can produce partial availability. | A partially assigned move is an additional case for a salesperson promising a complete customer order. | Check all requested lines together. Refuse the whole order if any line is short. |
| [ERPNext](https://docs.frappe.io/erpnext/purchase-receipt) | Links partial purchase receipts to an order, records accepted and rejected goods and supports accounting workflows. | Valuation and accounting fields add setup outside our purchasing exercise. | Record the supplier, ordered units, each receipt, and the balance still due. |

The limitations are our assessment of classroom fit. The linked sources describe each vendor’s own system.

## SWOT

| | Helpful | Limiting |
| --- | --- | --- |
| Internal | Transactions, distinct shelf and reserved counts, and a movement history make a discrepancy traceable to a specific operation. | SQLite permits one active writer at a time. The stock model covers a single warehouse. |
| External | A warehouse partner could pilot phone scanning or contribute anonymised receiving scenarios. | Intermittent warehouse Wi-Fi can interrupt a receipt submission. A host with ephemeral storage can discard local demo data. |

## Use cases

![Sales, warehouse and administrator use cases](endterm/use-cases.png)

## Entity relationships

![Six core entities with primary keys, foreign keys and relationship multiplicities](endterm/er.png)

The diagram follows the outbound order and its movement history. Each order line references one product and stores its price at confirmation. A movement can also come from a receipt or correction without a sales order. [Django models](../backend/inventory/models.py)

## Architecture

![Browser, API and database](endterm/architecture.png)

Angular sends session-authenticated requests to Django. Django checks the user role and the requested quantity and commits related changes to SQLite in a single transaction. [API routing](../backend/config/urls.py) · [Stock reservation](../backend/inventory/services.py)
