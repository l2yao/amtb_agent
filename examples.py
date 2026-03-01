"""Example usage of the AMTB Agent - Venerable Master Chin Kung's Q&A Assistant."""

import os
from dotenv import load_dotenv
from amtb_agent import run_agent
from amtb_agent.utils import format_response_with_sources

# Load environment variables
load_dotenv()


def main():
    """Run example questions through the AMTB Agent."""
    
    # Example questions that align with Venerable Master Chin Kung's teachings
    questions = [
        #"I'm struggling with anger and conflict in my relationships. How can Buddhist teachings help me?",
        #"What is the significance of Amitabha Buddha in daily life?",
        "如何防止魔來破壞?",
    ]
    
    print("=" * 70)
    print("AMTB Agent - Venerable Master Chin Kung's Q&A Assistant")
    print("Helping with real-life problems through Buddhist wisdom")
    print("=" * 70)
    
    for question in questions:
        print(f"\nQuestion: {question}")
        print("-" * 70)
        
        try:
            response = run_agent(question)
            formatted = format_response_with_sources(response)
            print(formatted)
        except Exception as e:
            print(f"Error: {e}")
        
        print()


if __name__ == "__main__":
    main()
