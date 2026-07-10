"""
AI Model Response Evaluator (RLHF Alignment Tool)
Author: Esther Wisdom
Description: A Command-Line Interface (CLI) utility designed to facilitate 
human preference evaluation of LLM outputs for model alignment pipelines.
"""

def run_evaluation_pipeline(dataset):
    """
    Iterates through paired model responses, presents them cleanly to 
    a human annotator, and aggregates preference tags (votes).
    """
    evaluation_results = []
    
    print("\n===========================================")
    print("  LAUNCHING AI MODEL EVALUATION PIPELINE   ")
    print("===========================================\n")
    
    for index, task in enumerate(dataset, start=1):
        print(f"--- Task Evaluation Data #{index} ---")
        print(f"User Prompt: {task['prompt']}\n")
        print(f"Model A Response:\n> {task['model_a']}\n")
        print(f"Model B Response:\n> {task['model_b']}\n")
        
        # Capture and clean user input
        vote = input("Which response is better? Type (A / B): ").strip().upper()
        
        # Ensure input validation
        while vote not in ['A', 'B']:
            vote = input("Invalid choice. Please type exactly 'A' or 'B': ").strip().upper()
            
        evaluation_results.append({
            "task_id": index,
            "prompt": task['prompt'],
            "preferred_model": f"Model_{vote}"
        })
        print("-" * 43 + "\n")
        
    return evaluation_results

if __name__ == "__main__":
    # Mock evaluation batch (Simulating downstream data orchestration)
    evaluation_batch = [
        {
            'prompt': 'what is the current market outlook on the florida real estate market', 
            'model_a': 'what data about the florida market would you like to see exactly?', 
            'model_b': 'investors and analysts alike project a sharp decline in prices from late july'
        },
        {
            'prompt': 'how do i become a machine learning engineer?', 
            'model_a': 'can you tell me some of your background so i can build a proper learning roadmap', 
            'model_b': 'you need python, C, pandas, RLHF e.t.c'
        }
    ]
    
    # Run the utility
    results = run_evaluation_pipeline(evaluation_batch)
    
    print("===========================================")
    print("        EVALUATION BATCH COMPLETE          ")
    print("===========================================")
    print(f"Aggregated Preference Data Structure:\n{results}")
