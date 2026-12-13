
# Week 08 - Campus Cafe Order Desk

## AI Tool Used
ChatGPT

## Prompt Used
Help me create a Python cafe order management program using three files: main.py, cafe.py and storage.py. The program should manage menu items, customer orders, stock, discounts and reports.

## What I Changed
I tested the program and checked the menu, order and report commands. I also tested the 10% discount system for orders over 300 TRY.

## Tests

1. Menu Test:
   - Input: menu
   - Result: All 6 menu items were displayed successfully.

2. Order Test:
   - Input: Customer name: Erdinç, Item code: C01, Quantity: 2
   - Result: Order was created successfully and stock was updated.

3. Discount Test:
   - Input: C03, Quantity: 3
   - Result: Subtotal was 330 TRY, discount was 33 TRY and total was 297 TRY.

## File Explanations

- **main.py:** Controls the program and handles menu, orders, history and reports.
- **cafe.py:** Contains MenuItem and Order classes. It handles stock, prices and discounts.
- **storage.py:** Reads and writes menu, order and report files.
