import plotly.graph_objects as go


def health_gauge(score: int):

    if score >= 90:
        color = "#22c55e"
        status = "Excellent"
    elif score >= 75:
        color = "#3b82f6"
        status = "Good"
    elif score >= 60:
        color = "#f59e0b"
        status = "Fair"
    else:
        color = "#ef4444"
        status = "Needs Attention"

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            number={
                "suffix": "/100",
                "font": {"size": 42},
            },
            title={
                "text": f"<b>{status}</b>",
                "font": {"size": 24},
            },
            gauge={
                "axis": {
                    "range": [0, 100],
                    "tickwidth": 1,
                    "tickcolor": "darkgray",
                },
                "bar": {
                    "color": color,
                    "thickness": 0.4,
                },
                "steps": [
                    {
                        "range": [0, 60],
                        "color": "#fee2e2",
                    },
                    {
                        "range": [60, 75],
                        "color": "#fef3c7",
                    },
                    {
                        "range": [75, 90],
                        "color": "#dbeafe",
                    },
                    {
                        "range": [90, 100],
                        "color": "#dcfce7",
                    },
                ],
            },
        )
    )

    fig.update_layout(
        height=330,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20,
        ),
    )

    return fig