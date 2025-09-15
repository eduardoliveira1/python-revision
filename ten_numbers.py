def get_bigger_and_smaller(integers: list):
    bigger:int=integers[0]
    smaller:int=integers[0]
    sum = 0
    
    for i in integers:
        sum += i 
        if i > bigger:
            bigger = i
        elif i < smaller:
            smaller = i

    media = sum/len(integers)

    return bigger, smaller, media


# main
integers: list = [0,1,2,3,4,5,6,7,8,9]

res = get_bigger_and_smaller(integers)
print(f"The bigger number was {res[0]}\nThe smaller number was {res[1]}\nThe average was {res[2]} ")