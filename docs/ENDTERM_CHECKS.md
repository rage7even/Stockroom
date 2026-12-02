# End-term verification

Local classroom run on 1 December 2026 using fictional seed data. Current screenshots are from a disposable database. The same Angular source and inventory business modules are present on the published main and study branches at the time of verification.

| Check | What was observed | Evidence |
| --- | --- | --- |
| Inventory regression suite | 76 tests passed. Two competing orders for seven of ten units leave three available. | [Concurrency assertions](../backend/inventory/test_concurrency.py) |
| Three languages | The product view switched from English to Russian to Kazakh. Reloading retained Kazakh. Product names remain catalogue data. | [Russian](endterm/ru.png) · [Kazakh after reload](endterm/kk.png) |
| Product search | Searching BAS-C65W-WHT returned one charger with 10 on hand, 6 reserved and 4 available. | [Filtered catalogue](endterm/search.png) |
| Admin panel | An Admin session opened the employee list and the Add employee action. The API regression suite covers restricted staff actions. | [Staff administration](endterm/staff.png) · [Tests](../backend/inventory/test_warehouse.py) |
| Purchasing and stock | Seeded purchase orders were visible. The automated split-receipt test posted 6 and 4 units and checked the stock history. | [Purchases screen](endterm/purchase.png) · [Receipt test](../backend/inventory/test_week12.py) |

## Reproduce the checks

Run `python backend/manage.py test inventory --noinput` in the project virtual environment. Prepare demo data following the [seed instructions](../seed/README.md), start the app and choose a demo role on the sign-in screen. As Admin, use Products, the language selector and Staff & access. The [Week 12 report](../qa/WEEK12_TEST_REPORT.md) gives the partial receipt scenario. The [Week 13 report](../qa/WEEK13_TEST_REPORT.md) records virtual-camera and test-mail checks. Physical scanner performance and external mail delivery still need a device and a configured sender.
