
# print(" basic greedy ATM MACHINE  case distribusion program\n it is taking more number of line but the time complexity= 0(1),space complexity = o(1)")
def Num_notes(n):
    if n<=0 or  n>100000:
      print("Please Enter Valid Input above 0 and <1,00,000")
    else:
      # n_d=note of digit (n_100=100)
      n_1=0
      n_10=0
      n_50=0
      n_100=0
      n_200=0
      n_500=0

      if n>=500:
        n_500=n//500
        n=n%500 

      if n>=200:
        n_200=n//200
        n=n%200 

      if n>=100:
        n_100=n//100
        n=n%100 

      if n>=50:
        n_50=n//50
        n=n%50 

      if n>=10:
        n_10=n//10
        n=n%10  

      if n>=1:
        n_1=n
      
      print(f"500 = {n_500}\n200 = {n_200}\n100 = {n_100}\n50  = {n_50}\n10  = {n_10}\n1   = {n_1}")

def main():
    n=int(input("Enter Your  Amount: "))
    Num_notes(n)

if __name__ == "__main__":
    main()
