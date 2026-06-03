#Problem: A cash register's final daily balance sheet showed $1,200. However, the auditor found that three transactions were logged incorrectly:
#Item 1: Logged as a $10 sale, but it was actually a $15 sale.
#Item 2: Logged as a $45 sale, but it was actually a $30 sale.
#Item 3: Logged as a $20 refund, but it was actually a $50 refund
orig_balance = 1200
wrong_val1 = 10
wrong_val2 = 45
wrong_val3 = -20  
correct_val1 = 15
correct_val2 = 30
correct_val3 = -50 
wrong_total = wrong_val1 + wrong_val2 + wrong_val3
correct_total = correct_val1 + correct_val2 + correct_val3
new_balance = orig_balance - wrong_total + correct_total
print("Original balance was:", orig_balance)
print("The correct final balance is:", new_balance)