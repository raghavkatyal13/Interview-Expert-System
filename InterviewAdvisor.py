# INTERVIEW ADVISOR QUESTION GENERATOR SYSTEM

# 1. KNOWLEDGE BASE (Rules)
rules = [
    # R1: Highest Specificity (Director/Leadership/Conflict)
    {"competency": "Leadership", "level": "Director", "risk": "Conflict",
     "status": "Targeted Probe (L1)",
     "question": "Describe a time you had to deliver unpopular strategic news to a high-level team, and how you managed the long-term fallout."},
    
    # R2: Junior/Simple (Teamwork/Accountability)
    {"competency": "Teamwork", "level": "Junior", "risk": "Failure",
     "status": "Targeted Probe (J)",
     "question": "Tell me about a time you made a small error on a team project. What was the immediate outcome and how did you communicate it?"},

    # R3: Mid-Level Complexity (Adaptability)
    {"competency": "Adaptability", "complexity": "Moderate",
     "status": "Targeted Probe (M)",
     "question": "Describe a project where the requirements changed halfway through—how did you adjust your timeline and manage stakeholder expectations?"},

    # R4: Efficiency/Prioritization (Time Management)
    {"competency": "Time Management", "level": ["Mid", "Senior", "Director"],
     "status": "Targeted Probe (H)",
     "question": "Give an example of when you had three competing priorities with the same deadline. How did you choose which one to delegate or defer?"},

    # R5: Default/Catch-all Rule (Must be last to ensure more specific rules fire first)
    {"status": "General Behavioral",
     "question": "Tell me about your proudest professional accomplishment this year."}
]

# 2. INFERENCE ENGINE (Handles lists and categorical facts)
def generate_interview_question(facts):
    """
    Runs forward chaining on the rules to generate the most appropriate behavioral question.
    """
    print(f"\n--- Question Generation for Competency: {facts.get('competency', 'Unknown')} ---")
    
    for rule in rules:
        is_match = True
        
        for key, value in rule.items():
            if key in facts and key not in ["status", "question"]:
                fact_value = facts[key]
                rule_condition = value

                # Handle lists for multiple levels (e.g., Mid, Senior, Director)
                if isinstance(rule_condition, list):
                    if fact_value not in rule_condition:
                        is_match = False
                        break
                
                # Simple categorical string match
                elif fact_value != rule_condition:
                    is_match = False
                
                if not is_match:
                    break
        
        if is_match:
            print(f"**Recommendation Status:** {rule['status']}")
            print(f"*Generated Question:* {rule['question']}")
            print(f"(Rule Matched: R{rules.index(rule) + 1})")
            return
            
    # Fallback if no rules match (should be covered by R5)
    print("No specific rule matched. Returning default question.")
    print(f"*Generated Question:* {rules[-1]['question']}")


# 3. TEST CASE

# Scenario 1: Director-level risk (R1)
facts1 = {
    "competency": "Leadership",
    "level": "Director",
    "complexity": "High",
    "risk": "Conflict"
}

# Scenario 2: Mid-level adaptability (R3)
facts2 = {
    "competency": "Adaptability",
    "level": "Mid",
    "complexity": "Moderate",
    "risk": "Change"
}

# Scenario 3: Senior-level prioritization (R4)
facts3 = {
    "competency": "Time Management",
    "level": "Senior",
    "complexity": "High",
    "risk": "Deadline"
}

# Scenario 4: Simple Junior-level question (R2)
facts4 = {
    "competency": "Teamwork",
    "level": "Junior",
    "complexity": "Simple",
    "risk": "Failure"
}

# Run the tests
generate_interview_question(facts1)
generate_interview_question(facts2)
generate_interview_question(facts3)
generate_interview_question(facts4)
