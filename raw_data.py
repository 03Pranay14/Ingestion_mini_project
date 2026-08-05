dirty_batch = [
    # A perfect record
    {"transaction_id": 1001, "store_location": "Delhi", "sale_amount": 250.50, "is_discounted": False},
    
    # Corrupted: Negative sale amount
    {"transaction_id": 1002, "store_location": "Mumbai", "sale_amount": -15.00, "is_discounted": True},
    
    # Corrupted: Missing transaction_id entirely
    {"store_location": "Bangalore", "sale_amount": 99.99, "is_discounted": False},
    
    # A perfect record
    {"transaction_id": 1004, "store_location": "Pune", "sale_amount": 1200.00, "is_discounted": True},
    
    # Corrupted: String instead of boolean for discount
    {"transaction_id": 1005, "store_location": "Chennai", "sale_amount": 45.00, "is_discounted": "Yes"}
]