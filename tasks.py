from crewai import Task


def marketing_plan_task(agent):
    description = (
        """
You will craft a complete marketing strategy and campaign plan for the following brief.

Company/Product: {product}
Objective: {objective}
Target audience: {audience}
Brand tone/voice: {tone}
Primary channels: {channels}
Budget: {budget}
Timeline: {timeline}
Key markets: {markets}

Requirements:
- Summarize market landscape and customer insights.
- Define ICP and 2-3 buyer personas with pains, gains, and jobs-to-be-done.
- Provide positioning, value props, and messaging pillars.
- Recommend a channel mix with rationale and budget split (if budget given).
- Deliver a 30-day content plan (titles, hooks, CTAs) where relevant.
- Propose a flagship campaign concept with sample ad copy for 2 channels.
- Specify KPIs, measurement plan, and simple experiment roadmap.
- List risks/assumptions and clear next steps.
        """
    )

    expected_output = (
        """
A structured Markdown document with top-level sections in this order:
1. Market Summary & Insights
2. ICP & Buyer Personas
3. Positioning & Messaging
4. Channel Mix & Budget Recommendation
5. 30-Day Content Plan
6. Campaign Concept & Sample Copy
7. KPIs, Measurement & Experiments
8. Risks, Assumptions & Next Steps
        """
    )

    return Task(
        description=description,
        expected_output=expected_output,
        agent=agent,
    )
