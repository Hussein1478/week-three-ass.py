def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    
    Args:
        price (float): The original price of the item
        discount_percent (float): The discount percentage
    
    Returns:
        float: Final price after discount (if discount >= 20%) or original price
    """
    # Check if discount is 20% or higher
    if discount_percent >= 20:
        # Calculate discount amount
        discount_amount = price * (discount_percent / 100)
        # Return final price after discount
        final_price = price - discount_amount
        return final_price
    else:
        # Return original price if discount is less than 20%
        return price


def main():
    """
    Main function to interact with the user and calculate discounts.
    """
    print("Welcome to the Discount Calculator!")
    print("=" * 40)
    
    try:
        # Prompt user for original price
        original_price = float(input("Enter the original price of the item: $"))
        
        # Validate that price is positive
        if original_price < 0:
            print("Error: Price cannot be negative!")
            return
        
        # Prompt user for discount percentage
        discount_percentage = float(input("Enter the discount percentage: "))
        
        # Validate that discount percentage is not negative
        if discount_percentage < 0:
            print("Error: Discount percentage cannot be negative!")
            return
        
        # Calculate the final price using the function
        final_price = calculate_discount(original_price, discount_percentage)
        
        # Display results
        print("\n" + "-" * 40)
        print("CALCULATION RESULTS:")
        print("-" * 40)
        print(f"Original Price: ${original_price:.2f}")
        print(f"Discount Percentage: {discount_percentage}%")
        
        if discount_percentage >= 20:
            discount_amount = original_price - final_price
            print(f"Discount Applied: ${discount_amount:.2f}")
            print(f"Final Price: ${final_price:.2f}")
            print(f"You saved: ${discount_amount:.2f}!")
        else:
            print("No discount applied (discount must be 20% or higher)")
            print(f"Final Price: ${final_price:.2f}")
    
    except ValueError:
        print("Error: Please enter valid numeric values!")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()