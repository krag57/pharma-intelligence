from pharma_intelligence.agents.clinical_research.agent import create_clinical_research_agent


def test_clinical_research_agent():

    agent = create_clinical_research_agent()

    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": """
                    Find clinical trials studying pembrolizumab
                    for breast cancer.

                    Identify the trial phases, recruitment status,
                    sponsors, and primary outcomes.
                    """
                }
            ]
        }
    )

    print("\nClinical Research Agent Response:")
    print(response["messages"][-1].content)

    assert response["messages"]