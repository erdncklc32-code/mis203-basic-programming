Week 07 Lab/Quiz — Inventory Desk

Test Run
- Ran `sell` with product code `P102` and quantity `2` (initial stock `12`).
- Result: Stock updated to `10` and session revenue increased by `1300.00`.

Change After Testing
- Added input validation to reject non-integer and zero/negative quantities during `sell` and `restock`, and normalized product codes with `.strip().upper()`.
