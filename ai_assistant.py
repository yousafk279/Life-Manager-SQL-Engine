
# AI Personal Assistant Engine
# Created: 2026

def run_assistant_logic(tasks):
    # 1. Sort by Priority
    sorted_list = sorted(tasks, key=lambda x: x['priority'])
    
    # 2. Identify Top Priority
    top = sorted_list[0]
    
    # 3. Output Result
    print(f"--- DAILY PLAN ---")
    print(f"Top Task: {top['name']}")
    print(f"Total Tasks: {len(tasks)}")

# Sample Data
my_data = [
    {'name': 'Pay Phone Bill', 'priority': 1, 'due': 'Today'},
    {'name': 'Study for Exam', 'priority': 2, 'due': 'Monday'}
]

run_assistant_logic(my_data)
