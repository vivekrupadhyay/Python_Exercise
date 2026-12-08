from sys import argv
print(type(argv))
sum=0
argvs=argv[1:]
for x in argvs:
    n=int(x)
    sum +=n
    print(f"Sum:{sum}")


import sys
argv = sys.argv
argvs = argv[1:]

print(argv)
print(argvs)