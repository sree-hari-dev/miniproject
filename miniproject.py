cust_name=input("Enter customer name: ")
pr_name=input("Enter product name: ")
pr_price=float(input("Enter product price: "))
quantity=int(input("Enter quantity: "))
sub_tot=pr_price*quantity
if pr_price<=0 or quantity<=0:
    print("Invalid price or quantity")
else:
    if sub_tot>=10000:
        dis_rate=25
    elif sub_tot>=5000:
         dis_rate=20
    elif sub_tot>=3000:
        dis_rate=15
    elif sub_tot>=1000:
        dis_rate=10
    else:
        dis_rate=0
    
    dis_amount=(sub_tot*dis_rate)/100
    taxable_amount=sub_tot-dis_amount
    tax_percentage=5
    tax_amount=(taxable_amount*tax_percentage)/100
    final_amount=taxable_amount + tax_amount
    print("================================")
    print("          SHOPPING BILL         ")
    print("================================")
    print("Customer: ",cust_name)
    print("Product: ",pr_name)
    print("Unit Price: ",pr_price)
    print("Quantity: ",quantity)
    print("--------------------------------")
    print("Subtotal: ",sub_tot)
    print("Discount Percentage: ",dis_rate,"%")
    print("Discount Amount: ",dis_amount)
    print("Taxable Amount: ",taxable_amount)
    print("Tax Percentage: ",tax_percentage,"%")
    print("Tax Amount: ",tax_amount)
    print("-------------------------------")
    print("Final Amount: ",final_amount)
    print("================================")
    print("Thank you for shopping!")
    print("================================")