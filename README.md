# Discount Calculator

A Python program that calculates the final price of an item after applying a discount, with a minimum threshold requirement.

## Description

This program implements a discount calculation system where discounts are only applied if they meet a minimum threshold of 20%. The program includes a `calculate_discount()` function that determines whether to apply the discount based on the percentage provided, and a user-friendly interface for input and output.

## Features

- ✅ Function-based discount calculation
- ✅ Minimum 20% discount threshold
- ✅ User input validation
- ✅ Error handling for invalid inputs
- ✅ Detailed calculation results
- ✅ Savings calculation display
- ✅ Professional output formatting

## Requirements

- Python 3.x

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/discount-calculator.git
```

2. Navigate to the project directory:
```bash
cd discount-calculator
```

## Usage

Run the program using Python:

```bash
python discount_calculator.py
```

### Example Usage

**Scenario 1: Discount Applied (≥20%)**
```
Welcome to the Discount Calculator!
========================================
Enter the original price of the item: $100
Enter the discount percentage: 25

----------------------------------------
CALCULATION RESULTS:
----------------------------------------
Original Price: $100.00
Discount Percentage: 25%
Discount Applied: $25.00
Final Price: $75.00
You saved: $25.00!
```

**Scenario 2: No Discount Applied (<20%)**
```
Welcome to the Discount Calculator!
========================================
Enter the original price of the item: $50
Enter the discount percentage: 15

----------------------------------------
CALCULATION RESULTS:
----------------------------------------
Original Price: $50.00
Discount Percentage: 15%
No discount applied (discount must be 20% or higher)
Final Price: $50.00
```

**Scenario 3: Error Handling**
```
Enter the original price of the item: -10
Error: Price cannot be negative!
```

## Function Documentation

### `calculate_discount(price, discount_percent)`

Calculates the final price after applying a discount with a minimum threshold.

**Parameters:**
- `price` (float): The original price of the item
- `discount_percent` (float): The discount percentage

**Returns:**
- `float`: Final price after discount (if discount ≥ 20%) or original price

**Logic:**
- If `discount_percent >= 20`: Apply discount and return `price - (price * discount_percent / 100)`
- If `discount_percent < 20`: Return original `price`

### `main()`

Main function that handles user interaction and program flow.

**Features:**
- Input validation for numeric values
- Price and discount percentage validation
- Comprehensive error handling
- Formatted output display

## File Structure

```
discount-calculator/
│
├── discount_calculator.py    # Main program file
└── README.md                # Project documentation
```

## Algorithm Flow

1. **Input Collection**
   - Prompt for original price
   - Prompt for discount percentage
   - Validate inputs (positive numbers)

2. **Discount Calculation**
   - Check if discount ≥ 20%
   - If yes: Calculate `final_price = price - (price × discount/100)`
   - If no: Return original price

3. **Output Display**
   - Show original price and discount percentage
   - Display final price
   - Show savings amount (if discount applied)

## Input Validation

The program includes robust validation for:

- **Numeric Input**: Ensures price and discount are valid numbers
- **Negative Values**: Prevents negative prices and discount percentages
- **Type Errors**: Handles non-numeric input gracefully
- **Edge Cases**: Manages unexpected errors

## Mathematical Examples

**Example 1: 25% Discount on $100**
```
Original Price: $100.00
Discount: 25%
Calculation: $100 - ($100 × 0.25) = $100 - $25 = $75.00
Final Price: $75.00
```

**Example 2: 15% Discount on $50 (No Discount Applied)**
```
Original Price: $50.00
Discount: 15% (below 20% threshold)
Calculation: No discount applied
Final Price: $50.00
```

## Learning Objectives

This program demonstrates:

- **Function Definition**: Creating reusable functions with parameters
- **Conditional Logic**: Using if-else statements for decision making
- **User Input**: Collecting and validating user input
- **Error Handling**: Managing exceptions and invalid inputs
- **String Formatting**: Professional output formatting
- **Mathematical Calculations**: Percentage and discount calculations

## Business Logic

The 20% minimum discount threshold simulates real-world scenarios where:
- Businesses set minimum discount requirements
- Small discounts may not be worth processing fees
- Promotional campaigns have threshold requirements
- Customer loyalty programs have tier-based benefits

## Potential Enhancements

Future versions could include:
- Multiple discount tiers
- Tax calculations
- Bulk discount options
- Product category-specific rules
- Coupon code integration
- Maximum discount limits
- Customer tier discounts

## Testing Examples

Test the program with these scenarios:

| Original Price | Discount % | Expected Result | Reason |
|---------------|------------|-----------------|---------|
| $100 | 25% | $75.00 | Discount applied |
| $50 | 15% | $50.00 | Below threshold |
| $200 | 30% | $140.00 | Discount applied |
| $75 | 20% | $60.00 | Exactly at threshold |
| $0 | 50% | $0.00 | Edge case |

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Author

Created as a Python programming exercise demonstrating function creation, conditional logic, and user interaction.

## Related Concepts

- Python functions and parameters
- Conditional statements (if-else)
- User input validation
- Exception handling
- Mathematical operations in programming
- Business logic implementation
