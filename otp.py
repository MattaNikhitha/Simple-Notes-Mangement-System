import random
def genotp():
    otp=''
    for i in range(2):
        a=random.randint(65,91)         ##if we dont the values then we can-- random.randint(ord('A'),ord('Z')+1)
        b=random.randint(0,9)
        c=random.randint(97,123)          ##if we dont the values then we can-- random.randint(ord('a'),ord('z')+1)
        otp=otp+chr(a)+str(b)+chr(c)
    return otp


