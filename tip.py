def total_calc(bill_amount,tip_perc):
    #define function to calcuate the tip on bill
    total = bill_amount*(1+0.01*tip_perc) #bill x 120%; 29 x 1.20 (full value + tip percent of 20)
    total=round(total,2) #rounds to 2 decimal digits  
    print(f"Please pay ${total}")

    #specify only bill_amount
    #default value of tip percenage is used

total_calc(29,20) #not indented because it is function call (no output); it will become a recursion if indented (infite loop)

