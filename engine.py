# Separate explanations:
# This is the Logic Engine for the ARCH Framework.
# It stores the systemic definitions and recovery protocols.
# Decoupling this from the UI allows for easier logic updates and scaling.

ARCH_LOGIC = {
    "Alignment": {
        "title": "Strategic & Business Alignment",
        "symptom": "L&D is seen as a cost center; 'learning activity' is high but business impact is zero.",
        "fix": "Stop content production. Interview the C-suite to map business KPIs to performance behaviors.",
        "grit": "If you can't link a course to a dollar saved or earned, don't build it."
    },
    "Governance": {
        "title": "Governance & Operating Model",
        "symptom": "L&D is a 'Vending Machine' for every manager's random request.",
        "fix": "Implement a 'Constraint Gate'. Every request must prove the bottleneck is a skill gap, not a resource or management issue.",
        "grit": "Learn to say 'No' to projects that don't have a clear Outcome Lens signature."
    },
    "Architecture": {
        "title": "Capability & Skills Architecture",
        "symptom": "The skills taxonomy is abstract and has no 'pull' from the business.",
        "fix": "Map capabilities to specific high-value workflows. Use 'Critical Role' mapping to focus your architecture.",
        "grit": "A skill list is just a list. A capability is a business asset."
    },
    "Experience": {
        "title": "Learning & Performance Experience",
        "symptom": "High completion rates, but behavior in the workplace never changes.",
        "fix": "Move learning into the 'Flow of Work'. Shift from knowledge transfer to practice and feedback loops.",
        "grit": "Stop worrying about 'completion' and start measuring 'proficiency'."
    },
    "Enablement": {
        "title": "Platform, Data & AI Enablement",
        "symptom": "The tech stack is fragmented; data is manually tracked in spreadsheets.",
        "fix": "Automate the data feedback loop. Integrate your LMS/LXP with operational tools (CRM, Jira, etc.).",
        "grit": "Don't buy AI to fix a manual mess. Fix the data flow, then automate."
    }
}

def get_constraint_analysis(layer_name):
    """
    Returns the diagnostic plan for a specific layer.
    """
    return ARCH_LOGIC.get(layer_name, None)

def identify_bottleneck(scores):
    """
    Input: Dictionary of {LayerName: Score}
    Output: The name of the layer that is the binding constraint.
    Logic: Returns the first layer (foundational priority) with the minimum score.
    """
    min_score = min(scores.values())
    # This list comprehension ensures we respect the foundational order (L1 -> L5)
    for layer in ["Alignment", "Governance", "Architecture", "Experience", "Enablement"]:
        if scores[layer] == min_score:
            return layer
    return "Alignment"