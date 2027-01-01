import re

try:
    handle = open('regex_sum_2503958.txt')
except:
    print("File cannot be opened:", 'regex_sum_2503958.txt')
    exit()

# matches = list()

# for line in handle:
#     line = line.strip()
#     x = re.findall('[0-9]+', line)
#     if len(x) > 0:
#         for i in x:
#             matches.append(int(i))
# print(matches)
# print(sum(matches))


matches = [int(i) for line in handle for i in re.findall('[0-9]+', line)]
print(sum(matches))