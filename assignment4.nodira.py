stock = {"Ball": 6, "Puzzle": 4, "Doll": 7, "Robot": 3}
# text = (input('Enter a sale: '))
def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError('Amount must be a whole number')
    cat = int(text)
    if cat <1 or cat >8:
        raise ValueError('Amount must be from 1 to 8')
    return(cat)
# assert read_amount("3") == 3
# assert read_amount("8") == 8

def sell(stock, toy, amount):
    if amount > stock[toy]:
        raise ValueError(f'Only {stock[toy]} left')
    else:
        stock[toy] -= amount
    

# sell(test, "Ball", 2)
# assert test == {"Ball": 4, "Puzzle": 4}

def handle_line(stock, line):
    cat = line.split(":")
    if len(cat) != 2:
        raise ValueError('Use the format "toy: amount" ')
    toy = cat[0].strip().lower()
    value = cat[1]
    amount = read_amount(value)
    sell(stock, toy, amount)
    return toy, amount

stock = {"ball": 6, "puzzle": 4, "doll": 7, "robot": 3}
sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    try:
        toy, amount = handle_line(stock, line)
        sold[toy] = sold.get(toy, 0) + amount
        accepted += 1
        print(line, "-> sold")
    except ValueError as err:
        rejected += 1
        print(line, "->", err)
    except KeyError as error:
        rejected += 1
        print(line, "-> unknownn toy", f"{line.split()[0].strip().lower()}")


print("Accepted sales: ", accepted)
print("Rejected sales: ", rejected)

    
# sold = stock[toy]
if len(sold) == 0:
    print("Sold: none")
else:
    print(f"Sold:{sold} ")


the_best_sold = ""
the_best_amount = 0

for toy, boxes in stock.items():
    if boxes > the_best_amount:
        the_best_amount = boxes
        the_best_sold = toy
    print(" ", f"{toy}:", boxes)

out_of_stock = []
for toy, boxes in stock.items():
    if boxes == 0:
        out_of_stock.append(toy)
print("Out of stock: ", ",".join(out_of_stock) or "none")
    