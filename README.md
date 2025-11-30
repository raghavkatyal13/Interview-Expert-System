Behavioral Interview Question Generator Expert System

This project implements a Rule-Based Expert System designed to assist recruiters and hiring managers in conducting highly effective behavioral interviews. 
The system moves beyond generic questions by mimicking the strategic judgment of a senior HR professional, 
generating STAR-format compliant questions that are precisely tailored to the job's required competency and the candidate's seniority level.



Key Features

Rule-Based Strategic Guidance: Uses Forward Chaining to process input facts (Competency, Job Level, Risk Area) and fire the most specific, appropriate rule.

Targeted Question Generation: Generates questions focused on specific behavioral competencies (e.g., Leadership, Adaptability, Time Management).

Level Calibration: Rules are designed to increase the scope and stakes of the question based on the Job_Level (Junior vs. Director).

Conflict Resolution: The knowledge base includes complex rules (like R1) that prioritize strategic risk areas to probe for high-level decision-making under pressure.


Usage and How to Run

Requirements

Python 3.x (No external libraries required)

Execution Steps

Save the provided code into a file named InterviewAdvisor.py.
Open your terminal or command prompt.

Run the script:

Bash
python InterviewAdvisor.py