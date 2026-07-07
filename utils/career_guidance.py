def get_guidance(skills):

    roadmap = []

    if "Python" in skills:
        roadmap.append(
            "Learn Flask and Django"
        )

    if "Machine Learning" in skills:
        roadmap.append(
            "Learn Deep Learning"
        )

    if "SQL" in skills:
        roadmap.append(
            "Learn Database Optimization"
        )

    return roadmap