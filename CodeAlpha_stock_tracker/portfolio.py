# Stock Portfolio Tracker
# This program helps you calculate your stock investment value

# Dictionary storing stock prices (price per share in dollars)
stock_prices = {
    "AAPL": 180,    # Apple
    "TSLA": 250,    # Tesla
    "GOOGL": 140,   # Google
    "MSFT": 320,    # Microsoft
    "AMZN": 150     # Amazon
}

# Welcome message
print("=" * 50)
print("📊 STOCK PORTFOLIO TRACKER")
print("=" * 50)
print("\nAvailable stocks:")

# Display all available stocks with their prices
for stock, price in stock_prices.items():
    print(f"  {stock}: ${price} per share")

print("\n" + "=" * 50)

# List to store all investments
portfolio = []

# Variable to store total investment value
total_value = 0

# Ask user if they want to save results to a file
save_to_file = input("\nDo you want to save results to a file? (yes/no): ").lower()

# Main loop - keeps asking for stocks until user wants to stop
while True:
    # Ask for stock name
    stock_name = input("\nEnter stock name (or type 'done' to finish): ").upper()
    
    # Check if user wants to stop
    if stock_name == "DONE":
        break
    
    # Check if the stock exists in our dictionary
    if stock_name not in stock_prices:
        print(f"❌ Sorry, '{stock_name}' is not in our database.")
        print(f"Available stocks: {', '.join(stock_prices.keys())}")
        continue
    
    # Ask for quantity
    try:
        quantity = int(input(f"Enter quantity of {stock_name} shares: "))
        
        # Check if quantity is positive
        if quantity <= 0:
            print("⚠️ Quantity must be greater than 0!")
            continue
        
        # Calculate investment for this stock
        price_per_share = stock_prices[stock_name]
        investment = price_per_share * quantity
        
        # Add to total value
        total_value += investment
        
        # Store this investment in portfolio
        portfolio.append({
            "stock": stock_name,
            "quantity": quantity,
            "price": price_per_share,
            "total": investment
        })
        
        # Show confirmation
        print(f"✅ Added {quantity} shares of {stock_name} at ${price_per_share} = ${investment}")
        
    except ValueError:
        print("⚠️ Please enter a valid number for quantity!")
        continue

# Display results
print("\n" + "=" * 50)
print("📈 YOUR PORTFOLIO SUMMARY")
print("=" * 50)

if len(portfolio) == 0:
    print("No stocks added to portfolio.")
else:
    # Display each stock investment
    for item in portfolio:
        print(f"\n{item['stock']}:")
        print(f"  Quantity: {item['quantity']} shares")
        print(f"  Price per share: ${item['price']}")
        print(f"  Total Investment: ${item['total']}")
    
    # Display total
    print("\n" + "=" * 50)
    print(f"💰 TOTAL PORTFOLIO VALUE: ${total_value}")
    print("=" * 50)
    
    # Save to file if user wanted it
    if save_to_file == "yes":
        # Create filename
        filename = "portfolio_report.txt"
        
        # Open file and write results
        with open(filename, "w") as file:
            file.write("=" * 50 + "\n")
            file.write("STOCK PORTFOLIO REPORT\n")
            file.write("=" * 50 + "\n\n")
            
            for item in portfolio:
                file.write(f"{item['stock']}:\n")
                file.write(f"  Quantity: {item['quantity']} shares\n")
                file.write(f"  Price per share: ${item['price']}\n")
                file.write(f"  Total Investment: ${item['total']}\n\n")
            
            file.write("=" * 50 + "\n")
            file.write(f"TOTAL PORTFOLIO VALUE: ${total_value}\n")
            file.write("=" * 50 + "\n")
        
        print(f"\n✅ Results saved to '{filename}'")

print("\nThank you for using Stock Portfolio Tracker!")