names  = ["Ved", "Vibha", "Bhavi", "Shivam", "Vidhi"]
scores = [90,     98,      75,      88,       85]
n = len(scores)
print("=== Score Tracker (n =", n, "players) ===")
for i in range(n):
    print(i + 1, ". " , names[i], " : ", scores[i], sep="")
print()

steps = 1
print("Score At Index 0 :", scores[0], "| Steps =", steps, "| Theta(1) - Tight Bound")
print()

target = "Vibha"
steps = 0
for name in names:
    steps += 1
    if name == target:
        break
print("Search For", target, "| Steps =", steps, "| Omega(1) - Best Case Lower Bound")

target = "Ved"
steps = 0
for name in names:
    steps += 1
    if name == target:
        break
print("Search For", target, "| Steps =", steps, "| O(n) =", n,  "- Worst Case Upper Bound")
print()


steps = 0 
target_sum = 150
print("Pairs With Total Score =", target_sum, ":")
for i in range(n):
    for j in range(i + 1, n):
        steps += 1
        if scores[i] + scores[j] == target_sum:
            print(" ", names[i], "+", names[j], "=", scores[i] + scores[j])
print("Total Comparisons :", steps, "| O(n^2) - drop constants, keep n^2")
print()

print("=== Asymptotic Summary ===")
print("Theta(1) : index access - always 1 step, tight bound")
print("Omega(1) : best case    - found in 1 step, lower bound")
print("O(n)     : worst case   - found after n =", n, "steps, upper bound")
print("O(n^2)   : pair check   - n*(n-1)/2 =", n * (n - 1) // 2, "comparisons")
print()
print("Drop Constants. Keep The Dominant Term. That Is Asymptotic Analysis!")
