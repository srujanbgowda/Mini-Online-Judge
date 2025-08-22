test_cases = [
    {"input": (2, 3), "expected": 5},
    {"input": (10, 20), "expected": 30},
    {"input": (7, -3), "expected": 4},
    {"input": (100, 200), "expected": 300}

]

def solve(a,b):
    return a + b

def run_judge(test_cases):
    passed = 0
    for i, case in enumerate(test_cases,1):

        try:
            result = solve(*case["input"])
            if result == case["expected"]:
                print(f"Test case {i}: Passed ✅")

                passed += 1

            else:
                print(f"Test case {i}: Failed ❌ (Got {result}, Expected {case['expected']})")
        except Exception as e:
            print(f"Test case {i}: Error ⚠ ({e})")
    
    print(f"\n Final Result:{passed}/{len(test_cases)} test cases passed.")

run_judge(test_cases)
                        
