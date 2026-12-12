
FLOWER = b"\xe2\x9a\x98"
DIRT = b"\xe2\xb8\xab"

TREE = b"\xf0\x9f\x8c\xb2"
POO = b"\xf0\x9f\x92\xa9"

RABBIT = b"\xf0\x9f\x90\x87"
DOG = b"\xf0\x9f\x90\x95"

with open("real_input.txt", "r") as file:
    lines = file.read().splitlines()
    park = [ [ _.encode('utf-8')
               .replace(FLOWER, b'F')
               .replace(DIRT, b'E')
               .replace(TREE, b'T') # this is major bodge, there has to be a better way
               .replace(POO, b'P')
               .replace(RABBIT, b'R')
               .replace(DOG, b'D')
               .decode('utf-8') for _ in _ ] for _ in lines ]

    # because saving strips spaces ..
    for p in park:
        while len(p) < 37:
            p.append(' ')

# print(park)

pos = 0
poops_stepped_in = 0

for i in range(len(park)):
    if park[i][pos % 37] == 'P':
        poops_stepped_in += 1
    pos += 2

print(poops_stepped_in)
