def generate_insight(city, flood, heat, air, year, best_green):
    text = []

    # Flood
    if flood > 65:
        text.append(
            f"{city} exhibits high flood vulnerability likely linked to precipitation variability and urban density."
        )
    elif flood > 45:
        text.append(
            f"{city} shows moderate flood exposure with localized drainage sensitivity."
        )
    else:
        text.append(
            f"{city} maintains relatively low flood risk under current conditions."
        )

    # Heat
    if heat > 65:
        text.append(
            "Heat stress is significant and may impact health and energy demand."
        )
    elif heat > 45:
        text.append(
            "Heat risk remains moderate but is projected to intensify."
        )
    else:
        text.append(
            "Urban heat conditions remain within manageable bounds."
        )

    # Air
    if air > 65:
        text.append(
            "Air quality pressure suggests emission and mobility interventions."
        )
    elif air > 45:
        text.append(
            "Air quality presents moderate exposure patterns."
        )
    else:
        text.append(
            "Air quality conditions appear resilient."
        )

    # Projection
    text.append(
        f"By {year}, climate and urban pressures collectively shape resilience trajectories."
    )

    # Optimization insight
    text.append(
        f"Model optimization indicates green infrastructure expansion toward {round(best_green,1)}% provides strong resilience gains."
    )

    return " ".join(text)