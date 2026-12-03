import bisect
import heapq


# 1. heapq: Min-heap priority queue for job scheduling
print("--- 1. heapq Priority Queue ---")
job_queue: list[tuple[int, str]] = []
heapq.heappush(job_queue, (3, "Generate weekly report"))
heapq.heappush(job_queue, (1, "Fix critical auth bug"))
heapq.heappush(job_queue, (2, "Deploy staging build"))
heapq.heappush(job_queue, (1, "Restart failing worker"))

print("Processing jobs by priority (lowest number = highest urgency):")
while job_queue:
    priority, task = heapq.heappop(job_queue)
    print(f"  [P{priority}] {task}")

print()

# 2. heapq.nlargest & heapq.nsmallest
scores = [
    {"student": "Aditya", "marks": 94},
    {"student": "Rohan", "marks": 78},
    {"student": "Priya", "marks": 97},
    {"student": "Kabir", "marks": 85},
    {"student": "Meera", "marks": 91},
]
top_2 = heapq.nlargest(2, scores, key=lambda s: s["marks"])
bottom_2 = heapq.nsmallest(2, scores, key=lambda s: s["marks"])
print("--- 2. Top-K Selection ---")
print("Top 2 students:", top_2)
print("Bottom 2 students:", bottom_2)

print()

# 3. bisect: Binary search & grade-band lookup
print("--- 3. bisect Sorted Insertion & Grade Lookup ---")
sorted_nums = [10, 20, 35, 50, 75]
bisect.insort(sorted_nums, 42)
bisect.insort(sorted_nums, 15)
print("Sorted list after insort(42, 15):", sorted_nums)

def grade_for_score(score: int) -> str:
    breakpoints = [60, 70, 80, 90]
    grades = ["F", "D", "C", "B", "A"]
    idx = bisect.bisect_right(breakpoints, score)
    return grades[idx]

for test_score in [55, 60, 74, 89, 95]:
    print(f"  Score {test_score} -> Grade {grade_for_score(test_score)}")
