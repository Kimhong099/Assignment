total_amount_in_seconds = int (input("Enter the  total amount in second: "))
minutes = total_amount_in_seconds // 60

seconds = total_amount_in_seconds % 60
print(f"Duration: {minutes} minutes and {seconds} seconds")